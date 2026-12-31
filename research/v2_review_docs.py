from pathlib import Path
import json,csv,shutil,re
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2';R=json.loads((V/'data/circuits.json').read_text());SC=json.loads((V/'data/scrambles.json').read_text());src=list(csv.DictReader((V/'data/source_register.csv').open()));principal=sorted([r for r in R if r['principal']],key=lambda r:(int(re.search(r'\d+',r['id'])[0]),r['id']));rows=[]
for r in principal:rows.append({'circuit_id':r['id'],'title':r['title'],'region':r['region'],'maximum_grade':r['max_grade'],'decision':r.get('decision','retained v1'),'status':r.get('development_status','Existing planning circuit; technical uncertainty retained'),'planning_distance_km':r['range_km'],'planning_ascent_m':r['range_ascent'],'planning_hours':r['hours'],'supported_geometry_km':r['supported_section_km'],'gpx_file':r['gpx'],'field_sheet':r.get('review_pdf',r['pdf']),'komoot_url':r['komoot_url'],'source_ids':r.get('source_ids',''),'remaining_evidence':r['missing']})
with(V/'data/route_inventory_v2.csv').open('w')as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
with(V/'research/circuit_decisions_evidence.csv').open('w')as f:
 w=csv.DictWriter(f,fieldnames=['id','decision','source_ids','geometry_basis','terrain_limit','public_link_scope','personal_komoot_action']);w.writeheader();w.writerows({'id':r['id'],'decision':r['decision'],'source_ids':r['source_ids'],'geometry_basis':r['geometry_status'],'terrain_limit':r['connection_review'],'public_link_scope':'Objective/waypoint match only; detour/winter recording; exact geometry visual review pending'if r['decision']=='A'else'No third-party geometry copied; independent GIS adds role-separated planning value'if r['decision']=='B'else'Insufficient boundary/approach evidence for complete GPX','personal_komoot_action':'none; prohibited'}for r in R if r.get('decision'))
# Complete incremental source register; original26 rows retained,11 additions are separated by IDs.
with(V/'research/source_register_v2.csv').open('w')as f:
 fields=['source_id','title','url','evidence_and_limit','checked_on','reuse'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows({'source_id':s['source_id'],'title':s['title'],'url':s['url'],'evidence_and_limit':s['use_and_limit'],'checked_on':s['checked_on'],'reuse':s['licence']}for s in src if s['source_id'].startswith('V2'))
qa='''# Review QA and scope

Automated checks are in research/validation_checks.json. They compare original385 source facts, original22 route objects and all existing GPX/PDF bytes with the untouched production checkout; validate the six new one-track/multiple-segment XML files and their evidence waypoints/role annotations; verify supported-only profile/distance accounting, IDs, dossier/source references, current local resource links, JS syntax and PDF text bounds.

Visual checks:all32 unique new PDF pages rendered and inspected; map labels, paired endpoints, legends, grid north, scales, profiles and page layout reviewed. Regional PDFs reuse these sheets and the original16 two-page sheets; no new rendering of the219MB original atlas was needed. Original92/34-page editions remain byte-identical.

Browser checks at desktop1280x720 and phone390x844:overview; map-only27 without misleading GPX; Swirral lazy dossier with explicit upper-locator role; circuit18 sources/profile; new PDF download; crag3 sector-only aspect/altitude; forecast retrieval/valid times/units and null/error handling code; local favourite/comparison persistence after reload and cleanup; half-day plus maximum5km produces18 and21; low-data mode; no phone body overflow. Detailed label collision suppression retains hover labels.

A local server delayed terrain requests200ms and limited them to125000 bytes/s (about1Mbps per stream). Core route cards and overview opened before terrain completed, and later controls/filters remained responsive. This tests terrain-only progressive loading, not every asset over a real mobile network. Comprehensive outage/storage-denial/provider-timeout fault injection remains future QA. JS catches unavailable terrain/dossiers/weather; it does not silently substitute an old weather forecast.

Live Open-Meteo comparison retrieved Helvellyn/Glenridding successfully on2026-12-31 UTC; numerical values are not stored as permanent route advice. MWIS/Met Office/Weatherline endpoints and current free API terms were consulted. No API key, account, paid tier or location permission introduced.

The public Komoot example was inspected signed out by publisher/waypoint list. Exact climbing geometry is not fully visually verified. No personal Komoot account mutation, no new uploads/deletions/comments, no third-party GPX/photo/topo fetches in v2. Original licensing/access caveats remain. Current restrictions still require a trip-specific source check.

Not a release clearance:seven proposals are map/notes-only, Blencathra17 retains a long uncertain access segment,107 of125 dossiers need deeper independent narrative research, the crag layer is a seed and geology is linked externally. The local development build is ready for review, not asserted to complete every research ambition or to be ready for merge.
'''
(V/'docs/QA.md').write_text(qa)
status='''# Atlas v2 review checkpoint

Branch: development/atlas-discovery-v2 (local, unmerged, unpublished). Worktree: Development/atlas-v2/. Production Share_Web remains clean on main108be4698523d509af2b7d4166c91af0f958ce1a. Existing Pages deployment was not cancelled/restarted. No personal Komoot account change or paid feature in v2.

## Sequential stages

A - audit complete:385 records/12 geographic areas;0 exact duplicate names;33 shared-grid groups retained;179 missing guide-volume fields,83 missing quality cells,1 missing grade,3 missing gains;5 original coordinate quarantines,3 environmental exclusions,67 rock-climb records. Swirral/Steel/Wetherlam/Fleetwith added later. Source/grade/location conflicts retained.

B - first research pass:14 proposals reach30 principal entries, not30 fully verified circuits.1 public Helvellyn example (objective sequence only; exact geometry review pending),6 independent draft GPXs,7 map/notes-only plans. Each GPX is one track with role-labelled sections.17 includes mapped Atkinson Pike bend but still needs486m Sharp access/locator review. Six draft geometry maps inspected. Existing16 principal circuits/6 variants preserved.

C - first enrichment pass:389 stable records;125 lazy priority dossiers;18 new short independent source syntheses,107 mainly factual scaffolds/existing circuit context. Unknown field provenance explicit. Published gain/quality facts used where supported. Original385 factual fields preserved. No precise lower Wetherlam entry or Swirral-col exit invented; optional Catstycam not made mandatory.

D - functional review prototype:all-circuit overview, visible-map filtering, form/day-length/metric/coarse altitude-aspect/source-context filters and shared discovery.1.56MB overview topography instead of34.3MB eager topography (95.5% reduction in that payload);61 lazy detail tiles, bounded cache, low-data option, lazy dossiers. Existing attribution and map-led layout retained. Desktop/phone and terrain-only slow-download checks performed.

E - initial reference layer:12 climbing/bouldering venues, with Grey/Eagle/Chapel Buttermere independently researched. Sector-specific facts scoped. Bowder Stone car-park marker explicitly labelled. BGS geology viewer linked; no local geology polygons, proprietary topos or unlicensed photos copied. Wider venue/boulder coverage remains incomplete.

F - functional review prototype:local favourites/todo/completed/comparison, JSON backup, ID-only share selections; no backend. Live MWIS/Met Office/Weatherline links plus optional Open-Meteo summit/valley-point comparison with UTC times/units/daylight/freezing/precip/wind/gusts. Model limitations and non-commercial free terms explicit. No automated safety/shelter/drying recommendation. Persistence/live retrieval tested; comprehensive fault injection pending.

G - review companions:14 new two-page sheets, original16 two-page sheets unchanged,8 regional bundles (60 total reused/new pages) and concise4-page overview. All32 unique new pages rendered and visually inspected. PDF relative link merge issue fixed. All original PDFs/GPXs byte-preserved. Review package and route inventory prepared; this is a checkpoint, not a fully field-verified publication.

## Evidence and continuation

Read docs/REVIEW_GUIDE.md, docs/QA.md, docs/AUDIT.md and data/route_inventory_v2.csv. Source register includes original56+37 new references; walking-way evidence remains research/route_evidence_register.csv and14 decisions are research/circuit_decisions_evidence.csv. Exact page/rock/aspect/escape/access unknowns remain in the records. Do not equate terrain slope/aspect with cliff or wind shelter.

Highest-value next research:Blencathra17 Sharp boundary/access;23 Steel/Wetherlam controls;24 Fleetwith exact entry/classification;25 Warnscale and26 Buttermere Sourmilk exits/crossings;27 Pisgah approach/retreat without High Man climbing;28/29 Ill Crag approaches/distinct lines. Original12 Seathwaite/Little Blake Rigg/Grey Friar unresolved connection retained. Deepen125 dossiers before inflating record counts; check current restrictions and licences before any release.
'''
nextprompt='''# Continue the Atlas v2 review branch

Master: /Users/solwhite/Documents/Codex/2026-12-30/new-chat/outputs/Lake_District_Scrambles/
Worktree: Development/atlas-v2/ on development/atlas-discovery-v2. Production Share_Web/main108be46 remains untouched. Read PROJECT_STATUS.md, docs/REVIEW_GUIDE.md and docs/QA.md first. Latest user attachment29f4e2cd-dc65-4cf5-93a6-061da58d977b defines sequential A-G development, no merge/publication until review, and NO personal Komoot mutation. Do not upload, edit, delete or comment on saved routes. No paid features.

This is a review checkpoint across all stages, not full research completion:389 records;30 principal entries+6 original variants;125 lazy dossiers (18 new short syntheses/107 largely factual scaffolds);14 proposals16-29 with A/B/C counts1/6/7;6 new single-file GPXs;12 seed climbing/bouldering venues; overview/discovery filters/lazy topography/local planning/optional weather;14 new2-page sheets+8 regional bundles+4-page overview. Existing92/34-page PDFs and original22 GPXs preserved byte-for-byte. Reports/inventory in branchdata and research. No new terrain/dataset download or underlying rebuild needed.

Authoritative current files: data/circuits.json, data/scrambles.json, data/dossiers/*.json, research/new_circuit_proposals.json, data/source_register.csv (S01-S56 plusV201-V237), data/route_inventory_v2.csv. Source/register counts should be read, not assumed if changed. The new files are drafts/notes, not all GPX-ready.

DO NOT blindly rerun work/v2_build_routes.py, v2_enrich.py or v2_prepare_review.py:they are historical mutating stages and can erase later corrections, lazy dossier fields and PDF links. Current maintenance scripts are work/v2_fill_log_facts.py, v2_field_sheets.py (cached map PNGs in work/v2_pdf), v2_validate.py, v2_review_docs.py and v2_package.py; inspect before running. Final data includes Catstycamoptional/Swirral exit withheld, Wetherlam lower-entry withheld, Bell source corrected, gain/quality copied only from published catalog facts, and17 Atkinson bend.

Highest priority:review/refine existing additions, not expand to hit50.17 long Sharp486m access connection/source locator needs guide review. Seven C plans need exact boundaries/approach terrain. Deepen107 unfinished dossier narratives and source-specific escapes/access. Public Komoot726073603 is only an objective/waypoint example with detour/winter recording; geometry visual check incomplete; no geometry copied. Original12 Little Blake Rigg link still unresolved. Current access needs live checks; no future-season clearance claimed.

Website modules in assets/*-v2.js:topography/discovery/dossiers/climbing/planning/weather. Lazy topo61tiles under assets/topo; overview1.56MB vs34.3MB eager originals retained but not fetched. Default detail threshold12, low-data toggle,32tile cache. Weather requests use public names only and load on button; CC BY4.0/Open-Meteo free non-commercial terms, UTC retrieval/valid times; do not treat10m model winds as summit observations or assign suitability. Personal key lakeDistrictAtlas.planning.v2; export only, no import/sync. Shared links ID-only, no personal flag mutation. Geology is an external BGS link, not polygons;12 venues are a seed.

Browser testing uses CUA only. Existing workspace server8767 may still be running; create/inspect preview at /outputs/Lake_District_Scrambles/Development/atlas-v2/. Temporary slow server8770 was only a terrain1Mbps/200ms test. Do not export browser screenshots through data URLs; a prior security policy explicitly blocked that and no workaround is allowed. Desktop/390x844/mobile/persistence/live weather/filter/slow-terrain checks and32 PDF page visual reviews completed; comprehensive provider/network/storage failure injection remains pending.

Originalv1 handover archived docs/V1_*.md. Work only on development branch and prepare review before merging/publishing. No need to interrupt existing GitHub Pages queues. User is currently asking to continue, not cancelling any scope.
'''
for target in [P,V]:
 (target/'PROJECT_STATUS.md').write_text(status);(target/'NEXT_CHAT_PROMPT.md').write_text(nextprompt)
if not(V/'docs/V1_README.md').exists():shutil.copy2(V/'README.md',V/'docs/V1_README.md')
(V/'README.md').write_text('# Lake District Scrambling Atlas v2 - review build\n\nLocal development branch; unmerged/unpublished. Production and your personal Komoot account remain unchanged.\n\nStart with [the review guide](docs/REVIEW_GUIDE.md), [project status](PROJECT_STATUS.md) and [QA/scope](docs/QA.md). Serve this folder over local HTTP, then open index.html.\n\n389 records;30 principal circuit entries;14 proposals with1 public example/6 independent draft GPXs/7 map-only plans;125 priority dossiers (18 new short independent summaries);12 seed crag/boulder venues. New maps, filtering, local lists and weather are review prototypes, not route-safety recommendations.\n\n[Four-page overview](downloads/Lake_District_V2_Review_Overview.pdf) · [30-plan inventory](data/route_inventory_v2.csv) · [Sources](data/source_register.csv) · [Originalv1 README](docs/V1_README.md).\n\nOriginal92-page/34-page editions and all existing GPXs/PDFs are preserved. No technical line invented. No additional Komoot routes uploaded. Review the documented limitations before any release.\n')
# Current-stage copies for continuity; historical scripts are explicitly marked in the guide.
for p in Path('work').glob('v2_*.py'):
 if p.name!='v2_slow_preview.py':shutil.copy2(p,V/'research'/p.name)
print('Updated inventories,37-source additions, QA, stage checkpoints and continuation prompts.')
