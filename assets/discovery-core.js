/* Data filters describe published evidence, never technical suitability. */
'use strict';
const AtlasDiscoveryCore=(()=>{
 function range(v){const ns=String(v??'').match(/\d+(?:\.\d+)?/g)?.map(Number);return ns?.length?[Math.min(...ns),Math.max(...ns)]:null}
 function closed(s){return!!s.current_access?.closed}
 function grade(s){return String(s.max_grade||s.grade||'')}
 function stars(s){return s.quality_stars??Math.max(0,...(s.logs||[]).map(l=>(String(l.quality||'').match(/\*/g)||[]).length))}
 function form(s,records){return s.id?(s.logs||[]).map(l=>records.find(r=>r.name===l.name)?.scramble_form||l.name).join(' ').toLowerCase():String(s.scramble_form||s.name||'').toLowerCase()}
 function preset(s,key,records=[]){if(!key)return true;const g=grade(s),c=!!s.id;
  if(key==='short'){const r=range(s.hours);return!!r&&r[1]<=4}
  if(key==='classic')return /^1(?:[-+−–])?$/.test(g)&&stars(s)>=2&&!s.is_rock_climb&&!s.environmental_exclusion;
  if(key==='grades23')return /^[23](?:[-+−–])?$/.test(g)&&!s.is_rock_climb&&!s.environmental_exclusion;
  if(key==='gill')return /gill|ghyll|gorge|beck/.test(form(s,records));
  if(key==='multiple')return c&&(s.logs||[]).length>=2;
  if(key==='confidence')return c?!!s.gpx&&!!s.segments?.length&&Number.isFinite(s.geometry_summary?.longest_indicative_m)&&s.geometry_summary.longest_indicative_m<=500:!s.coordinate_issue&&s.source_confidence==='High'&&!s.environmental_exclusion&&!s.is_rock_climb;
  return true;
 }
 return{range,closed,grade,stars,form,preset};
})();
if(typeof module!=='undefined')module.exports=AtlasDiscoveryCore;
