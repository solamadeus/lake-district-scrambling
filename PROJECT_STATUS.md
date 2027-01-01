# Lake District Atlas - autonomous publication checkpoint

## Phone viewer correction / 31 December 2026

Latest user steering explicitly prioritises fixing the mobile viewer. Added persistent Browse/Map/Route navigation, separate full-height phone views, immediately visible search/results, collapsed filters/tools, collapsed map key/options, readable touch controls and route notes, GPX/PDF actions near the top, expandable save-list controls, section jumps and a selected-objective map preview. Selecting from Browse opens notes; selecting on the map retains map context and updates the preview. Orientation changes refit the selected objective after map sizing. Restored three missing official Leaflet marker images. Desktop layout/data/GPXs/PDFs unchanged by this UI increment.

Browser-tested390x844 portrait,320x568,844x390 landscape and1280px desktop restoration. Search/select, route/log jumps, downloads modal, map toggles, save-list expansion and marker loading verified; no console errors. No planning flags changed. QA:research/mobile_viewer_validation.json. Phone viewport override reset after testing. No claim of testing every physical phone/Safari version.

The preceding route commit40a3c91 adds23 Steel/Wetherlam and24 Fleetwith. It is committed locally and will be published with this tested phone fix. Main/live currently1b6cfc5 until this batch is merged/pushed. Current inventory30plans/23 available principal GPXs/5 map-only/1 historical closed-access plan/1 public-example-only plan. Sources115, records389, dossiers125. Original detailed/compact atlases and every prior GPX preserved. No personal Komoot changes or purchases.

Next step: commit phone fix, fast-forward main, push main and development branch, verify actual public phone UI and current GPX/PDF downloads. Record the deployment/run/HTTP results. Then remaining25–29 evidence, original Coniston/Gable/Cam/Jack’s/Tarn logs and unreviewed connections>500m; no premature expansion beyond30 or unrelated Outdoor Atlas modules.


## Two additional principal planning GPXs / 31 December 2026

Blencathra evidence release1b6cfc5 is published: Pages run52940245339 succeeded; actual live route17 metrics/actions and11 public data/download files were checked byte-for-byte. The earlier Church Beck access correction4ff4cff remains live and retained.

Circuits23 and24 now have one complete planning GPX each.23 follows the independently described Steel Edge ascent / Wetherlam Edge descent, with mapped walking approach, upper shoulder and Birk Fell/Dry Cove continuation. Technical ridge connections remain indicative between published/named landmarks; no hands-on line or technical profile invented.24 retains the173-node licensed Fleetwith Edge footway only as a dashed approximate ridge corridor and returns via Dubs/north-side Warnscale. The public Komoot example is a longer Haystacks/Scarth Gap outing; its geometry was not copied and no personal account was changed.

Current inventory:30 principal entries,23 currently available principal planning GPXs,1 historical closed-access circuit11,1 public-example-only entry16,5 map-only proposals25–29. Eight additional planning GPXs17–24 sit alongside the retained original circuits. All original GPX files and detailed/compact atlases remain unchanged. Current30-field-sheetZIP, geographical overview, Coniston and Buttermere regional companions use the updated sheets.23:7–9km/650–800m/4–6h;24:6–8km/550–700m/3–5h are planning ranges, not measured complete totals. Original catalogue records remain unchanged;115 unique source-register entries,389 records,125 dossiers with19 source syntheses and106 scaffolds.

588 checks passed: original GPX/PDF bytes, GPX1.1 schema, one track per day, role-labelled segments, no technical elevations, mapped-edge integrity/access flags, explicit ascent/descent direction, anchor continuity, walking-only profiles,23/8 GPX collection counts and CRC,30-sheetZIP, absolute PDF links and retained Church closure notice. Both new two-page sheets were visually inspected. Browser preview verified metrics, current GPX/PDF actions and keyboard map selection. All-circuits fitting now stops any in-progress zoom so rapid return to overview is reliable. Mobile/public release verification follows commit/push.

Next highest-value work: evidence review of map-only25 Warnscale,26 Sourmilk/HighStile,27 Pisgah,28 CocklyPike and29 IllCragSE; preserve their unknown boundaries and climbing distinctions. Revisit original Coniston/Gable/Cam/Jack’s/Tarn logs and the remaining11 original connections>500m after the six longest review. Do not expand towards40–60 or broader Wainwright modules before substantial improvement of these existing plans. No personal Komoot mutations, purchases, unrelated repos or SeaSat work.

One-time scripts work/p4_* mutate current proposals/registers/distributions; do not rerun apply scripts blindly (they assert old map-only status). atlas_route_util.py contains isolated pure length/profile/GPX helpers. Existing licensed OSM/DEM/context reused; no dataset redownload. Keep checkpoint and source provenance, then commit/publish/live-verify sensible batches.


## Route evidence release / 31 December 2026

Published baseline: v2 2faa093 and Church Beck access correction 4ff4cff. Both Pages runs succeeded; actual public UI and ten download/data URLs were verified. Church Beck remains historical and excluded from the current GPX collection. Rollback tag atlas-v1-before-v2-2026-12-31 remains available.

Blencathra17 now uses a small licensed path supplement extracted from the existing Cumbria PBF; no dataset redownload. The previous extract ended at54.64N, causing a long eastern detour and incomplete Sharp approach. New walking follows the described Scales Fell/Scales Tarn approach and the upper Atkinson Pike continuation. Technical ridge ways and north-side false paths are excluded from walking geometry. Both ridges remain indicative ascents. New single-file17_Scramble_Halls_Fell_Sharp_Edge_v3.gpx preserves the originalv2 GPX. Current plan:7.659km supported,1.130km indicative,646m longest,5 unresolved mapped connections;9–11km/1000–1200m/6–9h whole-day planning range. Comparator source totals have different starts/returns and are not adopted as exact circuit totals. Hall’s244m route-card gain has a different scope from the original catalogue110m; original facts unchanged.

Six longest original gaps have source-specific reviews and a concise three-page Geometry_Review_Update.pdf. None was shortened without a defensible technical exit. In particular lower Dungeon Ghyll Grade1 descriptions do not establish the catalogue3S section, and adjacent gorge footpaths do not establish technical lines. Original90/17/6 baseline remains unchanged.14 newer entries had inherited Coniston metadata repaired (parking, objective arrays, URLs, source links, gain totals); no source-record facts changed.125 dossiers now include19 short independent syntheses and106 factual scaffolds. Source register107 unique entries, V248–V251 add the latest gap evidence.

415 route/GPX/PDF/preservation checks passed, including GPX1.1 schema, mapped-edge integrity, exclusion of technical/false paths, connected planning anchors, four walking-only profiles, current ZIP counts/CRC, original file bytes, source IDs and96 absolute PDF links. Browser preview verified revised metrics, expandable comparison evidence and current GPX/PDF actions. Circuit17 sheet and updated overview/regional bundle reviewed; current30-sheetZIP and21-principalGPXZIP refreshed. No personal Komoot mutations or paid services.

Next: verify this release live after commit/push, then address map-only24 Fleetwith and23 Steel/Wetherlam from documented ridge/return locations and existing walking data. Research public route examples before independently producing a new GPX. Keep one mountain day/one file; no invented technical line. Continue remaining gap boundaries and priority dossiers before expanding beyond30. Do not blindly rerun historical builders or p2/p3 one-time mutation scripts. Validation scripts describe the release state, not a generic rebuild pipeline.


## Published v2 and current access correction / 31 December 2026

V2 commit 2faa093 is published on main. Pages run 52937100748 succeeded and the actual public site was checked: 30 plans, all/selected context controls, independent source locations, Fleetwith map-marker selection and availability/geometry panels. Rollback tag: atlas-v1-before-v2-2026-12-31.

New primary evidence V238: Church Beck Access Area closed under a landowner notice effective 30 September 2025; no reopening established. Circuit 11 and SC083 now carry current-access metadata and prominent warnings. Circuit 11 remains a historical scrambling plan; its active GPX and Komoot links are suppressed. All original GPX/PDF bytes remain available as explicitly historical archives. Current principal GPX ZIP contains 21 files, excluding 11. Updated two-page companion and Coniston regional notice are distributed in current downloads. This is not a claim that separate public walking paths are closed. Sources V238–V243 bring the register to 99 entries. No geometry changed in this correction. 545 targeted preservation/access checks passed; companion and regional notice visually reviewed.

Access correction publication follows this checkpoint; consult the latest report/git rather than assuming a pending build is live. No personal Komoot changes or purchases. Next highest-value work: evidence-based long-gap review, Blencathra metric correction, then map-only circuits. Do not rerun historical builders or p2_access.py: they can erase fixes or duplicate notices.


Latest authority:user attachment7020004d-4199-40f6-92d0-c8a325cb6bc5 explicitly authorises tested publication to the existing GitHub Pages site and continued autonomous incremental work. No routine approval needed. No personal Komoot mutations, purchases, unrelated repositories or SeaSat work.

## Phase1 - publication candidate validated

Development:development/atlas-discovery-v2, based on64fa009. Existing production/main108be46 Pages build has completed successfully. Candidate contains389 source records,30 principal plans,125 dossiers (18 new short independent syntheses),12 reference venues,22 principal GPXs plus6 retained variants/backups. Original92/34-page atlases and all original GPXs/PDFs preserved.

Added explicit all-circuits/selected-only controls; selected-route contrast while retaining context; independently visible scramble locations; accessible clickable circuit geometry and numbered map-only plan markers; filter changes preserve map position; understandable availability labels; compact optional route-specific forecast summary with3 UTC-day choices and hidden hourly detail. Site identity/layout retained.

Four-page PDF now has a proper simplified geographical map using existing OS/OSM context and actual circuit shapes/locations. New/region PDF links use absolute published destinations.32 unique pages rendered/reviewed;303 absolute links validated. Existing large atlases unchanged. Full candidate checks in research/phase1_validation.json, publication record in research/phase1_publication_report.json. Live verification follows push; do not claim deployed until checked.

## Phase2 - independently recalculated baseline

Original16 circuits contain90 stored indicative polylines,17 longer than500m and6 longer than1km. EPSG27700 polyline lengths reproduce the user's audit to small projection/rounding differences. Longest:15 Lingcove2927.5m;11 Church1780.4m;05 DarkSlabs1251.3m;09 Esk1167.3m;13 Dungeon1128.1m;14 Lorton1095.9m. See research/current_indicative_connections.csv and geometry_audit_phase2.json. No technical line invented or walking bypass substituted. No circuit geometry changed in Phase1.

Quality summaries on every circuit distinguish supported and indicative distance, longest connection, unresolved mapped sections and sources/limits. Map-only plans have no complete totals; they are not reported as zero unresolved sections. Source-supported does not mean field verification or a safety score.

## Continue after first live release

Prioritise source/terrain investigation for long connections, resolving only documented walking portions while retaining true technical uncertainty. Version revised GPXs separately and preserve original files until validated. Then review30 existing circuits, especially Blencathra ascent, map-only23–29, short Cam,Jack's/Tarn,Coniston,Gable/Pisgah. Deepen the125 priority dossiers (107 remain mostly factual scaffolds). Expand towards40–60 only after improving existing plans. Wainwrights and unrelated activities remain later gated work.

Reuse existing Data/open_data and canonical geometries. Do not redownload/rebuild terrain/database unnecessarily. Do not blindly run historicalv2 builders:they can erase later source/role/geometry/PDF fixes. Current Phase1 scripts are work/p1_*.py; check them before reuse. Preserve provenance, coordinate quarantines/environmental exclusions and current-access caveats. Source register contains93 entries. Public Komoot example726073603 remains only an objective/waypoint match, not exact geometry equivalence.
