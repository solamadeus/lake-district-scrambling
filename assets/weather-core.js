/* Shared forecast calculations: timestamps stay UTC epochs, display uses UK civil time. */
'use strict';
const AtlasWeatherCore=(()=>{
 const zone='Europe/London',vars=['temperature_2m','wind_speed_10m','wind_gusts_10m','wind_direction_10m','precipitation','freezing_level_height','visibility'];
 const dateFormat=new Intl.DateTimeFormat('en-CA',{timeZone:zone,year:'numeric',month:'2-digit',day:'2-digit'}),timeFormat=new Intl.DateTimeFormat('en-GB',{timeZone:zone,hour:'2-digit',minute:'2-digit',timeZoneName:'short'});
 function dateKey(seconds){const parts=dateFormat.formatToParts(new Date(seconds*1000));const get=k=>parts.find(p=>p.type===k).value;return get('year')+'-'+get('month')+'-'+get('day')}
 function addDate(date,days){const d=new Date(date+'T12:00:00Z');d.setUTCDate(d.getUTCDate()+days);return d.toISOString().slice(0,10)}
 function days(now=Date.now()/1000){const today=dateKey(now);return Array.from({length:7},(_,i)=>addDate(today,i))}
 function clock(seconds){return Number.isFinite(seconds)?timeFormat.format(new Date(seconds*1000)):'unavailable'}
 function stamp(ms){return new Intl.DateTimeFormat('en-GB',{timeZone:zone,day:'2-digit',month:'short',hour:'2-digit',minute:'2-digit',timeZoneName:'short'}).format(new Date(ms))}
 function dayLabel(date,now=Date.now()/1000){const today=dateKey(now);return(date===today?'Today':date===addDate(today,1)?'Tomorrow':new Intl.DateTimeFormat('en-GB',{timeZone:zone,weekday:'short'}).format(new Date(date+'T12:00:00Z')))+' · '+new Intl.DateTimeFormat('en-GB',{timeZone:zone,day:'numeric',month:'short'}).format(new Date(date+'T12:00:00Z'))}
 function sun(data,date){const d=data.daily||{},i=(d.time||[]).findIndex(t=>dateKey(t)===date);return{rise:d.sunrise?.[i],set:d.sunset?.[i]}}
 function defaultDate(data,now=Date.now()/1000){const today=dateKey(now),s=sun(data,today);return Number.isFinite(s.set)&&now>=s.set?addDate(today,1):today}
 function values(data,indices,key){return indices.map(i=>data.hourly?.[key]?.[i]).filter(Number.isFinite)}
 function range(a){return a.length?[Math.min(...a),Math.max(...a)]:null}
 function direction(a){if(!a.length)return'unavailable';const x=a.reduce((n,d)=>n+Math.cos(d*Math.PI/180),0),y=a.reduce((n,d)=>n+Math.sin(d*Math.PI/180),0);if(Math.hypot(x,y)/a.length<.25)return'variable';return['N','NE','E','SE','S','SW','W','NW'][Math.round((Math.atan2(y,x)*180/Math.PI+360)%360/45)%8]}
 function recentRain(data,hours,now=Date.now()/1000){const end=Math.floor(now/3600)*3600,start=end-hours*3600;const indices=(data.hourly?.time||[]).map((t,i)=>({t,i})).filter(x=>x.t>start&&x.t<=end).map(x=>x.i),a=values(data,indices,'precipitation');return{sum:a.length?a.reduce((n,x)=>n+x,0):null,samples:a.length,expected:hours,end}}
 function hoursInDate(date){const start=Date.parse(date+'T00:00:00Z')/1000;return Array.from({length:28},(_,i)=>start+(i-2)*3600).filter(t=>dateKey(t)===date).length}
 function summary(data,date){const h=data.hourly||{},all=(h.time||[]).map((t,i)=>({t,i})).filter(x=>dateKey(x.t)===date).map(x=>x.i),s=sun(data,date),light=all.filter(i=>h.time[i]>=s.rise&&h.time[i]<=s.set),v=k=>values(data,light,k),rain=values(data,all,'precipitation');return{all,light,sun:s,wind:range(v('wind_speed_10m')),gust:v('wind_gusts_10m').length?Math.max(...v('wind_gusts_10m')):null,temp:range(v('temperature_2m')),direction:direction(v('wind_direction_10m')),visibility:v('visibility').length?Math.min(...v('visibility')):null,freezing:range(v('freezing_level_height')),rain:rain.length?rain.reduce((n,x)=>n+x,0):null,rainSamples:rain.length,hourCount:all.length,expectedHours:hoursInDate(date)}}
 function validate(data){if(!Array.isArray(data.hourly?.time)||!data.hourly.time.length||!data.hourly.time.every(Number.isFinite))throw Error('Forecast time series unavailable');const units=data.hourly_units||{},expected={temperature_2m:'°C',wind_speed_10m:'mp/h',wind_gusts_10m:'mp/h',wind_direction_10m:'°',precipitation:'mm',freezing_level_height:'m',visibility:'m'};data.missing_variables=[];for(const k of vars){if(units[k]!==expected[k]||!Array.isArray(data.hourly[k])){data.hourly[k]=[];data.missing_variables.push(k)}}return data}
 return{zone,vars,dateKey,addDate,days,clock,stamp,dayLabel,sun,defaultDate,values,range,direction,recentRain,summary,hoursInDate,validate};
})();
if(typeof module!=='undefined')module.exports=AtlasWeatherCore;
