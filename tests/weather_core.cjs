const assert=require('node:assert/strict'),W=require('../assets/weather-core.js');let passed=0;function test(name,fn){fn();passed++;console.log('PASS',name)}
const epoch=s=>Date.parse(s)/1000;
test('UK spring clock change',()=>{assert.match(W.clock(epoch('2027-03-28T00:30Z')),/00:30.*GMT/);assert.match(W.clock(epoch('2027-03-28T01:30Z')),/02:30.*BST/)});
test('UK repeated autumn hour is distinguished',()=>{assert.match(W.clock(epoch('2027-10-31T00:30Z')),/01:30.*BST/);assert.match(W.clock(epoch('2027-10-31T01:30Z')),/01:30.*GMT/)});
test('Local dates cross UTC midnight in summer',()=>assert.equal(W.dateKey(epoch('2027-07-01T23:30Z')),'2027-07-02'));
test('Local spring/autumn day lengths',()=>{assert.equal(W.hoursInDate('2027-03-28'),23);assert.equal(W.hoursInDate('2027-10-31'),25)});
test('Direction wrap and opposing winds',()=>{assert.equal(W.direction([359,1]),'N');assert.equal(W.direction([90,270]),'variable');assert.equal(W.direction([]),'unavailable')});
let d={hourly:{time:Array.from({length:80},(_,i)=>epoch('2027-03-27T00:00Z')+i*3600),precipitation:Array(80).fill(1)},daily:{time:[epoch('2027-03-28T00:00Z')],sunrise:[epoch('2027-03-28T06:00Z')],sunset:[epoch('2027-03-28T18:00Z')]}};
test('Rolling24/48h use elapsed hours across DST',()=>{const n=epoch('2027-03-29T04:35Z');assert.equal(W.recentRain(d,24,n).sum,24);assert.equal(W.recentRain(d,48,n).sum,48)});
test('Missing rainfall never becomes a complete total',()=>{let c=structuredClone(d);c.hourly.precipitation[50]=null;const r=W.recentRain(c,48,epoch('2027-03-29T04:35Z'));assert.equal(r.samples,47);assert.equal(r.sum,47)});
test('Default switches at sunset only',()=>{assert.equal(W.defaultDate(d,epoch('2027-03-28T17:59Z')),'2027-03-28');assert.equal(W.defaultDate(d,epoch('2027-03-28T18:00Z')),'2027-03-29')});
test('Summary uses local calendar date and reports missing variables',()=>{const s=W.summary(d,'2027-03-28');assert.equal(s.all.length,23);assert.equal(s.rain,23);assert.equal(s.gust,null);assert.equal(s.expectedHours,23)});
test('Wrong unit not interpreted as mph',()=>{const c=W.validate({hourly:{time:[1],wind_speed_10m:[20]},hourly_units:{wind_speed_10m:'km/h'}});assert.deepEqual(c.hourly.wind_speed_10m,[]);assert(c.missing_variables.includes('wind_speed_10m'))});
const sample={hourly:{time:[1798761600],temperature_2m:[2],wind_speed_10m:[10],wind_gusts_10m:[20],wind_direction_10m:[90],precipitation:[1],freezing_level_height:[800],visibility:[10000]},hourly_units:{temperature_2m:'°C',wind_speed_10m:'mp/h',wind_gusts_10m:'mp/h',wind_direction_10m:'°',precipitation:'mm',freezing_level_height:'m',visibility:'m'},daily:{time:[1798761600],sunrise:[1798792200],sunset:[1798819200]}};
test('Provider-shaped payload compatibility',()=>{const c=W.validate(structuredClone(sample));assert.equal(c.missing_variables.length,0);assert(Number.isFinite(c.daily.sunset[0]))});
console.log('Passed',passed,'weather calculation checks');
