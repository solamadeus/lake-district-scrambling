/* Explicit catalogue/log associations and proximity calculations; no route synthesis. */
'use strict';
const AtlasScrambleCore=(()=>{
 const normal=s=>String(s||'').toLowerCase().replace(/descent$/,'').replace(/[^a-z0-9]/g,'');
 function recordForLog(log,records){if(log.scramble_id)return records.find(s=>s.scramble_id===log.scramble_id)||null;const a=records.filter(s=>normal(s.name)===normal(log.name));return a.length===1?a[0]:null}
 function distance(a,b){const rad=Math.PI/180,dlat=(b[0]-a[0])*rad,dlon=(b[1]-a[1])*rad,x=Math.sin(dlat/2)**2+Math.cos(a[0]*rad)*Math.cos(b[0]*rad)*Math.sin(dlon/2)**2;return 6371000*2*Math.atan2(Math.sqrt(x),Math.sqrt(1-x))}
 function near(a,b,m=25){return!!a&&!!b&&distance(a,b)<=m}
 function sections(route,log){const name=normal(log.name),key=route.id+'.'+Number(log.number);return(route.segments||[]).filter(s=>{const n=normal(s.attributes.name),p=s.points||[],start=p[0]&&[p[0][1],p[0][0]],end=p.at(-1)&&[p.at(-1)[1],p.at(-1)[0]];return(name.length>5&&n.includes(name))||String(s.attributes.name).includes(key+' ')||near(start,log.entry)||near(end,log.entry)||near(start,log.onward)||near(end,log.onward)})}
 function exitKind(log){if(log?.technical_exit?.confirmed&&log.technical_exit.coordinates)return'confirmed';const t=String(log?.finish_status||'');if(/not|unconfirmed|unknown|approximate/i.test(t))return'onward';return /confirmed technical exit|surveyed technical exit/i.test(t)?'confirmed':'onward'}
 function nearby(origin,records,{radius=3000,grade='',quality=0,type='',archive=false}={}){return records.filter(s=>s.scramble_id!==origin.scramble_id&&!s.coordinate_issue&&Number.isFinite(s.latitude)&&Number.isFinite(s.longitude)&&(archive||!s.current_access?.closed)&&!s.environmental_exclusion&&(!type||s.type===type)&&(!grade||!s.is_rock_climb&&!/S/.test(s.grade)&&Math.max(...(String(s.grade).match(/[1-3](?:\.[0-9]+)?/g)||[]).map(Number))<=+grade)&&(+s.quality_stars||0)>=quality).map(s=>({s,metres:distance([origin.latitude,origin.longitude],[s.latitude,s.longitude])})).filter(x=>x.metres<=radius).sort((a,b)=>a.metres-b.metres)}
 return{normal,recordForLog,distance,sections,exitKind,nearby};
})();
if(typeof module!=='undefined')module.exports=AtlasScrambleCore;
