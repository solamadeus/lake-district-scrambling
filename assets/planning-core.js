/* Nominal duration/daylight comparisons, not completion forecasts. */
'use strict';
const AtlasPlanningCore=(()=>{
 const uk=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'});
 function localEpochs(date,time){if(!/^\d{4}-\d{2}-\d{2}$/.test(date)||!/^\d{2}:\d{2}$/.test(time)||+time.slice(0,2)>23||+time.slice(3)>59)return[];const target=Date.parse(date+'T'+time+':00Z')/1000;if(!Number.isFinite(target))return[];const a=[];for(let offset=-120;offset<=120;offset+=30){const t=target+offset*60,p=uk.formatToParts(new Date(t*1000)),v=k=>p.find(x=>x.type===k).value;if(v('year')+'-'+v('month')+'-'+v('day')===date&&v('hour')+':'+v('minute')===time)a.push(t)}return a}
 function daylight(hours,depart,sun,reserveMinutes=30){const n=String(hours??'').match(/\d+(?:\.\d+)?/g)?.map(Number);if(!n?.length||!Number.isFinite(depart)||!Number.isFinite(sun?.rise)||!Number.isFinite(sun?.set)||sun.set<=sun.rise)return null;const range=[Math.min(...n),Math.max(...n)],end=range.map(h=>depart+h*3600),reserve=Math.max(0,reserveMinutes)*60,available=Math.max(0,(sun.set-Math.max(depart,sun.rise)-reserve)/3600);let status=depart<sun.rise?'Departure before sunrise':depart>=sun.set?'Departure at/after sunset':end[1]<=sun.set-reserve?'Both estimate endpoints within the window':end[0]<=sun.set-reserve?'Only the lower estimate endpoint within the window':'Both estimate endpoints beyond the window';return{range,end,available,status,reserveMinutes:reserve/60}}
 return{localEpochs,daylight};
})();
if(typeof module!=='undefined')module.exports=AtlasPlanningCore;
