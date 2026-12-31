# Continue Lake District Scrambling Atlas publication

Master: /Users/solwhite/Documents/Codex/2026-12-30/new-chat/outputs/Lake_District_Scrambles/
Workspace: /Users/solwhite/Documents/Codex/2026-12-30/new-chat/
Read PROJECT_STATUS.md first. Continue from actual files; do not restart research, redownload terrain, rebuild the385-record database or blindly run revise_circuit_plans.py / the old full rebuild.

Latest user instruction: publish the complete checked project-facing material to GitHub Pages. Redistribution rights are checked per user; retain source attribution and route08 CC BY-NC-SA4.0 conditions. Publication to https://github.com/solamadeus/lake-district-scrambling (main/root) is authorised. No further general approval needed. No SeaSat work, paid services or Premium.

A complete static Leaflet site is built at Share_Web/; it is also the local Git checkout. It contains385 records,16 principal circuits,22 GPXs,40 PDFs, source evidence and all mapping assets (~308MB). Largest file is85MB, below100MiB. Main field atlas and phone edition are34 pages; phone~8.1MB. Detailed92-page master is untouched; complete reference download raster-compressed to85MB with selectable text and external links.

Stage B complete:all16 existing Komoot routes have saved planning comments and circuit website links.01 is concise; the other15 use existing descriptions. Do not duplicate comments or routes. Do not rename, alter geometry or change privacy. Circuit15 still shows the older title; intentionally left alone under explicit instruction. User reports naming/sharing complete; local sharing table only recovered01/03 share-token links.14 canonical URLs remain, explicitly flagged as missing token URLs. Do not automatically repeat completed sharing automation. Signed-out comment visibility not yet verified.

Website: https://solamadeus.github.io/lake-district-scrambling/ (NOT YET LIVE-VERIFIED; GitHub Actions runner incident; run52856952280 queued). Stable #circuit=01 / #circuit=04b and #scramble=SC001 links. Prepared comments already include these links, labelled publication in progress. No further Komoot posting necessary merely to add URLs.

Scripts/build_share_web.py rebuilds data/downloads using existing assets, does not overwrite interface files. Scripts/build_field_atlas.py reuses old map PDFs and field overview. Scripts/publication_qa.py checks counts, GPX copies, links, PDF bounds and credential patterns. Interface source:Share_Web/index.html, assets/atlas.js, atlas.css. Keep relative paths. Existing detailed rendering scripts remain for maintenance, not routine rerun.

Authoritative Data/:scramble_inventory.csv; route_inventory.csv; route_render.json; circuit_scrambling_log.csv; komoot_sharing.csv; planning_geometry.json; section_data.json; planning_connections.json; technical_variants.csv; source_register.csv; connection_reviews.csv. GPX/Main_Circuits16; Easier_Variants5; Technical_Variants03c. Field_Atlas/ contains complete/phone plus paired compact PDFs. Maps/ original92-page reference and individual/regional/planning-sector PDFs.

QA completed:desktop and390px phone actual browser renders, search/combined filters/reset, route/scramble selection, mobile no horizontal overflow, downloads dialog, supported profiles, stable links and copy function. All92 local website paths checked HTTP200 under /lake-district-scrambling/. App no console errors (one unrelated Chrome extension error). All34 pages of both field editions rendered and checked; no out-of-page text. All16 website GPXs byte-identical to current master. No local paths or credential pattern matches in publication files. Original black nodata relief strip changed to transparency in website only; master remains intact.

Remaining:the complete website is pushed and Pages is enabled main/root/HTTPS. Latest commit108be4698523d509af2b7d4166c91af0f958ce1a. Existing run52856952280 queued with runner_id0 during GitHub’s active Actions runner-assignment incident (https://www.githubstatus.com/). Pages URL returned404 in a signed-out browser. Wait for this existing run, then verify live desktop/phone, circuit links and downloads. Do not repeat uploads, research or builds. All local work and ZIPs are saved. Do not claim live publication until observed.01 route and comment preview independently accessible signed out. Separate screenshot export was blocked by browser URL policy; screenshots displayed in chat only, no workaround attempted.

Inspect:gh run view52856952280 --repo solamadeus/lake-district-scrambling --json status,conclusion,jobs. No need for new approval. Do not change repo settings unnecessarily or cancel the queued job. DEPLOYMENT_INSTRUCTIONS.md explains update/revert. Complete website backup ../Lake_District_Scrambling_Website.zip; compact ../ChatGPT_Handover.zip omits large reference/detailed PDFs; all full files remain in Share_Web and original master.

Geometry limitations: source entry cells and many B markers approximate. B is often a later summit/path landmark, not confirmed crag exit. No invented climbing geometry. Little Blake Rigg's70m symbol stands for100m ascent plus untraced exit: return mapped access track to dam then mapped Grey Friar ascent (YRC2009p53S56). Cam Crag village endpoints175m apart, final link untraced. Lingcove→Thor2.93km combines beck/exit/upper Eskdale approach, not continuous scrambling. Cam→Glaramara uses published named landmarks through complex terrain.09/15 use reviewed mapped Little Narrowcove descent;11 goes around Levers Water, not across reservoir. Short planning links are accepted by user. Long connections reviewed in connection_reviews.csv. Day estimates can be exceeded, especially full Dungeon Ghyll; guidebook, conditions, ropework/queues and current access checks govern.

Grade discrepancies:Low Water Beck3(3S);Sourmilk3/Rabbit2 vs older summaries;Crinkle2-,Garden1-,PinnacleStSunday3-;LinkCove3S(3),DarkSlabs3(2);Church/Levers1(3);Thor3+(3),someauthor3S;Lorton3,some3S. Threading goes through Needle Gap, not onto Needle summit. HighMan/PillarRock/BroadStand and GillercombButtress rock climbs excluded from defaults.

## Actual sharing/comment state

- 01: Scramble – The Bell G1 + Low Water Beck G3 + Brim Fell Slabs G2 – Coniston
  - Komoot:https://www.komoot.com/tour/3443167822?share_token=aPb8sjHDAXg4PE4JIoHj1qS7wXwrenVi4n4xNxzHn4QTUXCJJD
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=01
  - GPX:GPX/Main_Circuits/01_Coniston_scrambling_horseshoe_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:Komoot share dialog says anyone with link can view; signed-out test pending
- 02: Scramble – Threading the Needle G2 + Sphinx Ridge G2 + Westmorland Pinnacle Ridge G2 – Great Gable
  - Komoot:https://www.komoot.com/tour/3443177845
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=02
  - GPX:GPX/Main_Circuits/02_Great_Gable_and_the_Napes_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 03: Scramble – Crinkle Gill G2− + Garden Path G1− + Bowfell Links G1 – Langdale
  - Komoot:https://www.komoot.com/tour/3443177208?share_token=awlMVl9H3W45N2ObCCREffzOLBW5QIVeVWK2RUGoh5qaSfNrKm
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=03
  - GPX:GPX/Main_Circuits/03_Crinkle_Gill_Crinkle_Crags_and_Bowfell_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:Komoot share dialog says anyone with link can view; signed-out test pending
- 04: Scramble – Stirrup Crag G1 – Mosedale Horseshoe
  - Komoot:https://www.komoot.com/tour/3443178452
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=04
  - GPX:GPX/Main_Circuits/04_Mosedale_horseshoe_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 04b: Scramble – Stirrup Crag G1 + Kirkfell Crags G1 – Extended Mosedale
  - Komoot:https://www.komoot.com/tour/3443179735
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=04b
  - GPX:GPX/Main_Circuits/04b_Extended_Mosedale_Kirk_Fell_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 05: Scramble – Link Cove Gill G3S + Greenhow Dark Slabs G3 – Deepdale
  - Komoot:https://www.komoot.com/tour/3443179986
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=05
  - GPX:GPX/Main_Circuits/05_Deepdale_and_Greenhow_End_horseshoe_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 06: Scramble – Sourmilk Gill G3 + Rabbit’s Trod G2 – The Gables
  - Komoot:https://www.komoot.com/tour/3443180222
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=06
  - GPX:GPX/Main_Circuits/06_Sourmilk_Gill_Rabbit_s_Trod_and_the_Gables_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 07: Scramble – Cam Crag Ridge G2 – Glaramara
  - Komoot:https://www.komoot.com/tour/3443181503
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=07
  - GPX:GPX/Main_Circuits/07_Cam_Crag_Ridge_and_Glaramara_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 08: Scramble – Pinnacle Ridge G3− – St Sunday Crag and Fairfield
  - Komoot:https://www.komoot.com/tour/3443181677
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=08
  - GPX:GPX/Main_Circuits/08_Pinnacle_Ridge_St_Sunday_Crag_and_Fairfield_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 09: Scramble – Esk Gorge G2 + Cam Spout G3 – Scafell Pike
  - Komoot:https://www.komoot.com/tour/3443181910
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=09
  - GPX:GPX/Main_Circuits/09_Esk_Gorge_Cam_Spout_and_Scafell_Pike_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 10: Scramble – Iron and Goat Crag G3 + Pike Crag Ridge G2 – Middle Fell and Buckbarrow
  - Komoot:https://www.komoot.com/tour/3443182283
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=10
  - GPX:GPX/Main_Circuits/10_Iron_Crag_Middle_Fell_and_Buckbarrow_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 11: Scramble – Church Beck G1 + Levers Water Beck G1 + Great How G3− – Wetherlam
  - Komoot:https://www.komoot.com/tour/3443178135
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=11
  - GPX:GPX/Main_Circuits/11_Church_Beck_Great_How_and_Wetherlam_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 12: Scramble – Tarn Beck G2 + Little Blake Rigg G2 – Grey Friar
  - Komoot:https://www.komoot.com/tour/3443189932
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=12
  - GPX:GPX/Main_Circuits/12_Seathwaite_Tarn_crags_and_Grey_Friar_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 13: Scramble – Dungeon Ghyll G3S + Harrison SW Face G3 + Jack’s Rake G1 – Langdale Pikes
  - Komoot:https://www.komoot.com/tour/3443177555
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=13
  - GPX:GPX/Main_Circuits/13_Dungeon_Ghyll_and_the_Langdale_Pikes_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 14: Scramble – Lorton Gully G3 – Grasmoor
  - Komoot:https://www.komoot.com/tour/3443182587
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=14
  - GPX:GPX/Main_Circuits/14_Lorton_Gully_and_the_Grasmoor_ridge_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved
- 15: Scramble – Lingcove Beck G2+ + Thor’s Buttress and Pen G3+ – Scafell Pike
  - Komoot:https://www.komoot.com/tour/3443182904
  - Atlas:https://solamadeus.github.io/lake-district-scrambling/#circuit=15
  - GPX:GPX/Main_Circuits/15_Lingcove_Beck_Thor_s_Buttress_and_Scafell_Pike_PLANNING_WITH_GAPS.gpx
  - Comment:saved_verified_in_signed_in_UI; website_link_included;sharing:shareable_per_user;share verification:user_reports_complete; local token link not saved

## Complete prepared descriptions

# Komoot route titles and descriptions

Titles use the principal published grade; parentheses in the descriptions retain alternative grades and disagreements. One mountain day remains one GPX and one existing Komoot route. Technical connectors remain indicative.

## Scramble – The Bell G1 + Low Water Beck G3 + Brim Fell Slabs G2 – Coniston

A summer scrambling day linking The Bell, Low Water Beck, Brim Fell Slabs with the surrounding mountain paths. Start at Walna Scar (SD 289 970) and follow the scrambling objectives in this order: The Bell (grade 1) → Low Water Beck (grade 3 (3S)) → Brim Fell Slabs (grade 2). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Brim Fell, The Old Man of Coniston, Dow Crag, Buck Pike, Brown Pike. Ascend each crag. Low Water Beck is 3 with a 3S alternative, not a uniform Grade 3. Brim Fell Slabs starts above Low Water, not Levers Water. Reaching Goat's Hause after Old Man entails a short return along the summit ridge.

Allow 8-11 hours for the mountain day. The intended distance of 12-15 km and ascent of 1000-1400 m are planning estimates, not measured totals. Supported geometry measures 10.31 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High: wet gill, exposed pitches, complex slab route-finding. Return on the Low Water tourist path before committing; from Goat's Hause descend the established Goat's Water path. Tourist path to Low Water and Old Man; ridge to Brim Fell. Goat's Hause to Goat's Water shortens the return. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: Bell, Low Water Beck and Brim Fell are the published South route17 sequence. Short access joins retain the published entry and onward anchors; the 3S Low Water start remains an alternative. No technical line is known. Bell rib line; Low Water Beck avoidance of the 3S start; exact Brim Fell slab line and exits. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. The Bell: entry SD 28817 97708 (Published point coordinate; field identification still approximate); onward Bell top, SD 28780 97910. Published top coordinate; approximate field identification Scrambling time 25-50 min (planning estimate; ropework/queues extra).
2. Low Water Beck: entry SD 27800 98400 (Approximate published 100m start cell); onward Low Water outlet, SD 27520 98210. Onward tarn landmark; exact technical finish not confirmed Scrambling time 55-110 min (planning estimate; ropework/queues extra).
3. Brim Fell Slabs: entry SD 27300 98300 (Approximate published 100m start cell); onward Brim Fell, SD 27074 98560. Onward summit/ridge anchor; exact slab top not confirmed Scrambling time 95-190 min (planning estimate; ropework/queues extra).

Optional objectives and alternatives (not automatically included): Raven Tor extension: Ascend separately from the Levers Water side and return to the Brim Fell ridge only after identifying the chosen topo. Adding it after Brim Fell Slabs means losing height and reascending; prefer a separate east-side round. Exact link, easy/hard alternatives and current access unresolved. Need South pp171-173. Dow Crag Easy Terrace extension: After Old Man descend via Goat's Hause toward Goat's Water and approach the crag base; ascend Easy Terrace and continue to Dow summit before Buck Pike/Brown Pike. Do not reverse the scramble as an incidental ridge descent. Rockfax describes a roped descent context; that does not make the reverse easy. Need South pp174-181 plus current topo; gain and extra distance unmeasured. No dated Dow ban displayed in consulted RAD text; recheck.

Sources and guidebook references:
Scrambles in the Lake District - South (2021), p164: https://www.ukscrambles.com/lake-district-scrambles/low-water-beck/
Scrambles in the Lake District - South (2021), p168: https://www.ukscrambles.com/lake-district-scrambles/low-water-beck/
Scrambles in the Lake District - South (2021), p171: https://www.ukscrambles.com/lake-district-scrambles/low-water-beck/
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443167822

GPX: `GPX/Main_Circuits/01_Coniston_scrambling_horseshoe_PLANNING_WITH_GAPS.gpx`

## Scramble – Threading the Needle G2 + Sphinx Ridge G2 + Westmorland Pinnacle Ridge G2 – Great Gable

A summer scrambling day linking Threading the Needle, Climbers’ Traverse and Sphinx Ridge, Pinnacle Ridge, Westmorland Crags with the surrounding mountain paths. Start at Wasdale Head (NY 186 085) and follow the scrambling objectives in this order: Threading the Needle (grade 2 (3 reported)) → Climbers’ Traverse and Sphinx Ridge (grade 2) → Pinnacle Ridge, Westmorland Crags (grade 2). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Great Gable. Use Sty Head then traverse east-to-west under Kern Knotts toward the Needle. Threading goes through/behind the Needle, not onto its summit. Napes Needle ascent and Needle Ridge are rock climbs and excluded. An independent account supports Sphinx followed by Westmorland Pinnacle Ridge, but supplies no GPX line. Kern Knotts Staircase remains optional: visiting the crag does not prove an ascent.

Allow 7-10 hours for the mountain day. The intended distance of 10-13 km and ascent of 1000-1300 m are planning estimates, not measured totals. Supported geometry measures 9.814 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High: traverses above steep scree, polished downstep, exposed ribs. Reverse the approach before technical commitment. Published Sphinx scree alternative is loose and not treated as an established easy escape. Great Gable Breast path from Sty Head avoids the Napes technical traverse. Full lower traverse is exposed and is not an all-weather escape. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: S06/S13 support Needle Gap > Sphinx > Westmorland Pinnacle > Gable. The published approach corridor is retained. The Needle summit and Needle Ridge climbs are excluded. Needle Gap chimney/downstep; Sphinx Ridge; upper Westmorland Pinnacle Ridge; exact Kern Knotts Staircase connection. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Threading the Needle: entry NY 20900 09900 (Approximate published 100m start cell); onward Sphinx approach area, NY 21000 09900. Needle/Sphinx area only; Needle Gap downstep and exit not pinpointed Scrambling time not estimated.
2. Climbers’ Traverse and Sphinx Ridge: entry NY 21000 09900 (Approximate published 100m start cell); onward Westmorland Crags foot, NY 20900 10100. Next published scramble start; Sphinx exit not pinpointed Scrambling time 70-140 min (planning estimate; ropework/queues extra).
3. Pinnacle Ridge, Westmorland Crags: entry NY 20900 10100 (Approximate published 100m start cell); onward Great Gable, NY 21105 10321. Onward summit anchor; crag exit not pinpointed Scrambling time 25-50 min (planning estimate; ropework/queues extra).

Optional objectives and alternatives (not automatically included): Threading versus Needle climbs: Threading traverses through Needle Gap then makes a polished downstep; it does not climb Napes Needle. Needle Ridge is VD; Napes Needle summit ascent is climbing and excluded. Kern Knotts Staircase is optional, because an extra ascent can require dropping back to the traverse. Need North pp75-92.

Sources and guidebook references:
Scrambles in the Lake District - North (2021), p75-92 (area; exact threading page not verified): https://www.ukscrambles.com/lake-district-scrambles/threading-the-needle/
Scrambles in the Lake District - North (2021), p77: https://www.ukscrambles.com/lake-district-scrambles/threading-the-needle/
Scrambles in the Lake District - North (2021), p81: https://www.ukscrambles.com/lake-district-scrambles/threading-the-needle/
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443177845

GPX: `GPX/Main_Circuits/02_Great_Gable_and_the_Napes_PLANNING_WITH_GAPS.gpx`

## Scramble – Crinkle Gill G2− + Garden Path G1− + Bowfell Links G1 – Langdale

A summer scrambling day linking Crinkle Gill, The Garden Path, Gunson Knott, 1st Tee, Bowfell Links with the surrounding mountain paths. Start at Old Dungeon Ghyll (NY 286 061) and follow the scrambling objectives in this order: Crinkle Gill (grade 2-) → The Garden Path, Gunson Knott (grade 1-) → 1st Tee, Bowfell Links (grade 1). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Crinkle Crags, Bowfell. Published Crinkle Gill GPX supports the gill corridor. Its ridge exit is not asserted to be Garden Path. Easy Links candidates: 1st or 8th Tee (1); harder 2nd/6th/7th (3), 3rd/4th/9th (3+), 5th Tee or Chock Chimney (3S). Shared grid references locate the crag, not individual buttresses.

Allow 9-12 hours for the mountain day. The intended distance of 15-18 km and ascent of 1250-1650 m are planning estimates, not measured totals. Supported geometry measures 14.463 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High: sustained gill with limited exits; Bowfell Links is a separate high crag. Before gill commitment return via Oxendale. From Three Tarns descend The Band. Gill side exits described by TGO are steep and condition dependent. For the gill use the Oxendale/Brown Howe ridge path; at Three Tarns use the established Bowfell summit path instead of Bowfell Links. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: Published Crinkle Gill GPS is retained. Garden Path is a separate indicative objective because the GPS exit identity is unconfirmed. Bowfell Links connects the crag foot to Bowfell summit; select 1st Tee from the guide. Garden Path identification in published GPX; individual Bowfell Links buttress selection and exact line. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Crinkle Gill: entry NY 26400 05200 (Approximate published 100m start cell); onward Garden Path area, NY 25200 04900. Next published start / upper-gill area; not a confirmed gill exit Scrambling time 100-200 min (planning estimate; ropework/queues extra).
2. The Garden Path, Gunson Knott: entry NY 25200 04900 (Approximate published 100m start cell); onward Third Crinkle, NY 25002 04988. Named Gunson Knott summit anchor; exact path exit approximate Scrambling time 50-100 min (planning estimate; ropework/queues extra).
3. 1st Tee, Bowfell Links: entry NY 24700 06200 (Approximate published 100m start cell); onward Bowfell, NY 24474 06452. Onward summit anchor; individual buttress top unconfirmed Scrambling time 35-70 min (planning estimate; ropework/queues extra).

Optional objectives and alternatives (not automatically included): Easier Bowfell Links: 1st Tee and 8th Tee are Grade1 in Cicerone. A shared NY247062 reference is a crag locator only. Pinnacle Rib name in older accounts must be matched to the modern topo before assuming equivalence. No line exported. Harder Bowfell Links: 2nd, 6th and 7th Tee: 3. 3rd, 4th and 9th: 3+. 5th Tee and Chock Chimney: 3S. Select one established buttress after topo review; do not serially join buttresses across the cliff or claim a single Bowfell Links grade.

Sources and guidebook references:
Scrambles in the Lake District - South (2021), p128: https://www.lakelandroutes.uk/all-routes/route-30-crinkle-crags-via-crinkle-gill/
Scrambles in the Lake District - South (2021), p132: https://www.lakelandroutes.uk/all-routes/route-30-crinkle-crags-via-crinkle-gill/
Scrambles in the Lake District - South (2021), p133: https://www.lakelandroutes.uk/all-routes/route-30-crinkle-crags-via-crinkle-gill/
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443177208

GPX: `GPX/Main_Circuits/03_Crinkle_Gill_Crinkle_Crags_and_Bowfell_PLANNING_WITH_GAPS.gpx`

## Scramble – Stirrup Crag G1 – Mosedale Horseshoe

A summer scrambling day linking Stirrup Crag descent with the surrounding mountain paths. Start at Overbeck Bridge (NY 168 068) and follow the scrambling objectives in this order: Stirrup Crag descent (grade 1). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Yewbarrow, Red Pike Wasdale, Scoat Fell, Steeple, Pillar. Standard returns down Mosedale from Black Sail Pass. Steeple requires a short out-and-back from Scoat Fell. Kirk Fell is a separate longer version. Pillar summit is distinct from Pillar Rock and High Man.

Allow 8-11 hours for the mountain day. The intended distance of 17-20 km and ascent of 1450-1800 m are planning estimates, not measured totals. Supported geometry measures 16.25 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High endurance; Yewbarrow and Stirrup Crag involve hands-on rock and exposed descents. Dore Head western descent toward Over Beck needs conditions/ground judgement; Black Sail Pass to Mosedale is the clearest established late escape. Do not descend Dorehead scree directly. Yewbarrow western bypass avoids Stirrup Crag where mapped. Descend Black Sail Pass into Mosedale rather than climbing Kirk Fell. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: The 925m endpoint gap includes the walk along Yewbarrow and Stirrup descent. Add the published Stirrup entry and Dore Head anchors. Do not follow a straight line down Dorehead scree. Stirrup Crag exact downscramble needs guidebook terrain review before default GPX release. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Stirrup Crag descent: entry NY 17200 09200 (Approximate published 100m start cell); onward Dore Head, NY 17370 09400. Onward col anchor; exact foot of the downscramble approximate Scrambling time not estimated.

Optional objectives and alternatives (not automatically included): Pillar Rock and Pisgah: Pisgah approached from the southern hillside is a separate easy scramble. Descending into Jordan Gap or returning from High Man changes difficulty: one guiding account used an abseil then Grade3 out of the gap. Slab and Notch/High Man is excluded from all defaults; no High Man GPX or nominal summit waypoint included. Need North Pillar Rock chapter and descent topo.

Sources and guidebook references:
TGO online / Yewbarrow, pnot a verified Cicerone page: https://www.thegreatoutdoorsmag.com/spot/hike-yewbarrow-route-guide/
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443178452

GPX: `GPX/Main_Circuits/04_Mosedale_horseshoe_PLANNING_WITH_GAPS.gpx`

## Scramble – Stirrup Crag G1 + Kirkfell Crags G1 – Extended Mosedale

A summer scrambling day linking Stirrup Crag descent, Kirkfell Crags from Black Sail with the surrounding mountain paths. Start at Overbeck Bridge (NY 168 068) and follow the scrambling objectives in this order: Stirrup Crag descent (grade 1) → Kirkfell Crags from Black Sail (grade 1 (line-dependent)). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Yewbarrow, Red Pike Wasdale, Scoat Fell, Steeple, Pillar. From Black Sail Pass, ascend Kirk Fell via the appropriate established gully/ridge, then use Beck Head return. Exact ascent and descent not released; do not assume the standard horseshoe GPX contains Kirk Fell.

Allow 10-14 hours for the mountain day. The intended distance of 21-25 km and ascent of 1900-2350 m are planning estimates, not measured totals. Supported geometry measures 17.297 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High endurance; Yewbarrow and Stirrup Crag involve hands-on rock and exposed descents. Dore Head western descent toward Over Beck needs conditions/ground judgement; Black Sail Pass to Mosedale is the clearest established late escape. Do not descend Dorehead scree directly. Yewbarrow western bypass avoids Stirrup Crag where mapped. Descend Black Sail Pass into Mosedale rather than climbing Kirk Fell. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: As04 plus the established Kirkfell Crags ascent from Black Sail. NY192113 marks the line-choice area. Follow the published fence-post/gully choice, not the direct 864m summit connection. Identify the intended fence-post route versus loose gullies; obtain topo and original track. High Man excluded. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Stirrup Crag descent: entry NY 17200 09200 (Approximate published 100m start cell); onward Dore Head, NY 17370 09400. Onward col anchor; exact foot of the downscramble approximate Scrambling time not estimated.
2. Kirkfell Crags from Black Sail: entry NY 19200 11300 (Published fence-post/gully path split area; exact climb entry approximate); onward Kirk Fell summit, NY 19493 10487. Onward summit anchor beyond the crags; exact gully/fence-post finish not mapped Scrambling time 45-90 min planning estimate; allow additional route-finding time.

Optional objectives and alternatives (not automatically included): Pillar Rock and Pisgah: Pisgah approached from the southern hillside is a separate easy scramble. Descending into Jordan Gap or returning from High Man changes difficulty: one guiding account used an abseil then Grade3 out of the gap. Slab and Notch/High Man is excluded from all defaults; no High Man GPX or nominal summit waypoint included. Need North Pillar Rock chapter and descent topo.

Sources and guidebook references:
TGO online / Yewbarrow, pnot a verified Cicerone page: https://www.thegreatoutdoorsmag.com/spot/hike-yewbarrow-route-guide/
Published Kirk Fell route descriptions; North guide map needed, ppage not verified: https://www.lakelandroutes.uk/western/route-27-kirk-fell-and-lingmell/
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443179735

GPX: `GPX/Main_Circuits/04b_Extended_Mosedale_Kirk_Fell_PLANNING_WITH_GAPS.gpx`

## Scramble – Link Cove Gill G3S + Greenhow Dark Slabs G3 – Deepdale

A summer scrambling day linking Link Cove Gill, The Dark Slabs, Greenhow End with the surrounding mountain paths. Start at Deepdale Bridge (NY 398 144) and follow the scrambling objectives in this order: Link Cove Gill (grade 3S (3)) → The Dark Slabs, Greenhow End (grade 3 (2)). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Fairfield, Hart Crag, Hartsop above How. Link Cove Gill is 3S (3) in the database; Dark Slabs 3 (2), Light Slabs 1. Do not generalise the gentler slab option to the gill. The retrieved 2016 track is useful context but does not support a full technical gill ascent.

Allow 8-11 hours for the mountain day. The intended distance of 13-16 km and ascent of 1100-1450 m are planning estimates, not measured totals. Supported geometry measures 9.295 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High: Link Cove Gill has a serious wet fall; slab alternatives differ substantially. Retreat down Deepdale before the serious gill pitch. Upper ridge options via Deepdale Hause or Hart Crag require navigation and weather judgement. Use Deepdale path to Deepdale Hause then Fairfield; Light Slabs (1) is an alternative to Dark Slabs, not a bypass of Link Cove Gill. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: The 1.25km Dark Slabs > Fairfield anchor includes crag exit and the upper mountain. South Deepdale chapter and S19 support the objective, but the inspected recorded track avoided the gill falls. Both stages remain approximate; Light Slabs does not remove the 3S gill. Grade 3/3S gill choice; Dark Slabs line; complete verified Light Slabs connection. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Link Cove Gill: entry NY 37500 12200 (Approximate published 100m start cell); onward Greenhow slabs foot, NY 37100 12000. Next published slab start; gill exit / connecting ground unconfirmed Scrambling time 60-120 min (planning estimate; ropework/queues extra).
2. The Dark Slabs, Greenhow End: entry NY 37100 12000 (Approximate published 100m start cell); onward Fairfield, NY 35873 11755. Onward summit anchor; actual slab finish and intervening exit remain unconfirmed Scrambling time 60-120 min (planning estimate; ropework/queues extra).

Optional objectives and alternatives (not automatically included): Deepdale easier options: Light Slabs is Grade1, but replacing Dark Slabs does not remove Link Cove Gill's 3S pitch. A walking alternative via Deepdale Hause avoids both. Chechik 2016 avoided the waterfalls, so its timed GPX is not evidence for the technical gill.

Sources and guidebook references:
Scrambles in the Lake District - South (2021), p48: https://chechik.co.uk/Reports/2016/Link_Cove_2016/Link_Cove_2016_GB.html
Scrambles in the Lake District - South (2021), p53: https://chechik.co.uk/Reports/2016/Link_Cove_2016/Link_Cove_2016_GB.html
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443179986

GPX: `GPX/Main_Circuits/05_Deepdale_and_Greenhow_End_horseshoe_PLANNING_WITH_GAPS.gpx`

## Scramble – Sourmilk Gill G3 + Rabbit’s Trod G2 – The Gables

A summer scrambling day linking Sourmilk Gill, Seathwaite, Rabbit’s Trod, Gillercomb Crag with the surrounding mountain paths. Start at Seathwaite Borrowdale (NY 235 123) and follow the scrambling objectives in this order: Sourmilk Gill, Seathwaite (grade 3) → Rabbit’s Trod, Gillercomb Crag (grade 2). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Green Gable, Great Gable. Database grades Sourmilk Gill 3, Rabbit's Trod 2; older circuit summary gives different grades. Gillercomb Buttress is a rock climb; Seathwaite Upper Slabs is Moderate. Optional Tapering Buttress variants are 2/3 but remain unmapped.

Allow 8-11 hours for the mountain day. The intended distance of 11-14 km and ascent of 1100-1450 m are planning estimates, not measured totals. Supported geometry measures 8.652 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High: wet Grade 3 gill followed by complicated crag traverse. Return along Gillercomb path before crag commitment; summit descent via Sty Head and Stockley Bridge. Mapped Sourmilk Gill side path through Gillercomb to Green Gable, omitting both scrambles. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: Split the 1.73km endpoint gap into Sourmilk entry/upper Gillercomb and Rabbit's Trod/Grey Knotts anchors. The 640m inter-crag access is indicative; the North guide supplies the traversing ledges. Do not climb Gillercomb Buttress. Sourmilk Gill watercourse line; Rabbit's Trod ledges and connection back to Green Gable. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Sourmilk Gill, Seathwaite: entry NY 23300 12200 (Approximate published 100m start cell); onward Gillercomb path, NY 22700 12000. Gillercomb onward path anchor; exact waterfall exit approximate Scrambling time 105-210 min (planning estimate; ropework/queues extra).
2. Rabbit’s Trod, Gillercomb Crag: entry NY 22300 12500 (Approximate published 100m start cell); onward Grey Knotts, NY 21700 12800. Onward summit/path anchor; crag exit not pinpointed Scrambling time 65-130 min (planning estimate; ropework/queues extra).

Optional objectives and alternatives (not automatically included): Gillercomb options: Tapering Buttress 2, right-hand version3; both unmapped. Seathwaite Upper Slabs M is a rock climb. Gillercomb Buttress is a climb, not an interchangeable scramble. Right Wall seasonal restriction does not automatically apply to the popular scramble, but recheck its exact extent.

Sources and guidebook references:
Scrambles in the Lake District - North (2021), p186: https://filestore.cicerone.co.uk/assets/1046_scrambles-lake-district-database.pdf
Scrambles in the Lake District - North (2021), p189: https://filestore.cicerone.co.uk/assets/1046_scrambles-lake-district-database.pdf
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443180222

GPX: `GPX/Main_Circuits/06_Sourmilk_Gill_Rabbit_s_Trod_and_the_Gables_PLANNING_WITH_GAPS.gpx`

## Scramble – Cam Crag Ridge G2 – Glaramara

A summer scrambling day linking Cam Crag Ridge with the surrounding mountain paths. Start at Stonethwaite (NY 262 138) and follow the scrambling objectives in this order: Cam Crag Ridge (grade 2 (3)). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Rosthwaite Fell, Glaramara. Core database grade is 2 (3); UK Scrambles describes 1/2/3 choices. Do not attach grade-1 assurance to the recorded grade-2 line. Corvus is Difficult and remains outside the default. A published waypoint labelled as the top repeats an approach coordinate: rejected.

Allow 7-10 hours for the mountain day. The intended distance of 12-15 km and ascent of 900-1200 m are planning estimates, not measured totals. Supported geometry measures 11.291 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: Moderate to high: exposed ridge, harder moves toward right crest; complex plateau. UK Scrambles describes easier alternatives to the left on portions of the ridge; this is not a continuous guaranteed escape. Descend via Tarn at Leaves or Combe Gill after topping out. Ordinary Bessyboot approach and Tarn at Leaves path omit Cam Crag. Shorter post-scramble option via Tarn at Leaves. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: The 2.36km Bessyboot > Glaramara gap is broken at published landmarks via Tarn at Leaves, Rosthwaite Cam, Great Hollow, Woof Gill head, Combe Door and Combe Head (S52/S53). Crags and bogs intervene; these are planning bearings, not a physical line. Consult the complete walking description. Reliable exact top-out/path joins for the summit extension; grade-3 crest alternative. Start/finish175m apart within Stonethwaite: the source approach starts at a different village point. Final village link is not traced. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Cam Crag Ridge: entry NY 26200 11000 (Approximate published 100m start cell); onward Cam Crag top, NY 25863 11362. Approximate ridge top from recorded corridor boundary; confirm using topo Scrambling time 100-200 min (planning estimate; ropework/queues extra).

Optional objectives and alternatives (not automatically included): Cam Crag shorter and longer rounds: Short option from the plateau via Tarn at Leaves/Bessyboot; long option via Glaramara. Grade1/2/3 choices are line dependent; the recorded Grade2 corridor is not evidence for the Grade3 crest. Source repeated an approach coordinate as its top location; that coordinate was not used as a finish.

Sources and guidebook references:
Scrambles in the Lake District - North (2021), p231: https://www.ukscrambles.com/lake-district-scrambles/cam-crag-ridge/
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443181503

GPX: `GPX/Main_Circuits/07_Cam_Crag_Ridge_and_Glaramara_PLANNING_WITH_GAPS.gpx`

## Scramble – Pinnacle Ridge G3− – St Sunday Crag and Fairfield

A summer scrambling day linking Pinnacle Ridge, St Sunday Crag with the surrounding mountain paths. Start at Patterdale (NY 395 159) and follow the scrambling objectives in this order: Pinnacle Ridge, St Sunday Crag (grade 3-). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: St Sunday Crag, Cofa Pike, Fairfield, Hart Crag, Hartsop above How. Pinnacle Ridge 3- in database, commonly 3 in other sources. Eagle Crag Original Route D (3) and Broad Buttress 3+ (3) belong in a separate technical variant; neither is an easier approach.

Allow 9-12 hours for the mountain day. The intended distance of 18-22 km and ascent of 1400-1800 m are planning estimates, not measured totals. Supported geometry measures 16.784 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High: Grade 3 crux and pinnacle downclimb followed by a long remote ridge. Retreat before ridge commitment; once on the upper ridge continue to St Sunday summit and established paths. No easy mid-crux escape assumed. Ordinary Birks/St Sunday summit path avoids Pinnacle Ridge; Grisedale Tarn provides a shorter return after Fairfield. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: Recorded Pinnacle Ridge and Cofa Pike corridors are retained. The remaining endpoint joins are 97m and45m. Do not force the approximate database start onto the more reliable recorded corridor. Grisedale approach-to-ridge connection; Hartsop/Deepdale road return validation. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Pinnacle Ridge, St Sunday Crag: entry NY 36900 13800 (Approximate published 100m start cell); onward St Sunday Crag, NY 36919 13398. Onward summit anchor; recorded ridge exit also preserved as a separate corridor Scrambling time 75-150 min (planning estimate; ropework/queues extra).

Optional objectives and alternatives (not automatically included): Eagle Crag and Broad Buttress: Separate mountaineering objective. Eagle Crag Original Route includes a Difficult rock-climb grade. Broad Buttress is a serious harder choice, not a bypass of Pinnacle Ridge. Need South Eagle/Broad Buttress topos, approach and exit geometry. No technical line exported.

Sources and guidebook references:
Scrambles in the Lake District - South (2021), p37: https://www.ukscrambles.com/lake-district-scrambles/pinnacle-ridge-st-sunday-crag/
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443181677

GPX: `GPX/Main_Circuits/08_Pinnacle_Ridge_St_Sunday_Crag_and_Fairfield_PLANNING_WITH_GAPS.gpx`

## Scramble – Esk Gorge G2 + Cam Spout G3 – Scafell Pike

A summer scrambling day linking Esk Gorge, Cam Spout with the surrounding mountain paths. Start at Brotherilkeld (NY 213 011) and follow the scrambling objectives in this order: Esk Gorge (grade 2) → Cam Spout (grade 3 (1)). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Scafell Pike. Cam Spout 3 (1), Esk Gorge 2. Foxes Tarn leads toward Scafell; this circuit targets Scafell Pike via the Mickledore side. Broad Stand is excluded. Descent through Little Narrowcove entails unavoidable lower Eskdale retracing.

Allow 10-13 hours for the mountain day. The intended distance of 19-23 km and ascent of 1300-1700 m are planning estimates, not measured totals. Supported geometry measures 15.744 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High: remote gill terrain and long mountain return; river levels control feasibility. Before high ground return along the Eskdale path; avoid unbridged crossings in high water. Little Narrowcove is rough and loose. Upper Eskdale path alongside Esk Gorge and Cam Spout side path; from Cam Spout top continue toward Mickledore, turn to Scafell Pike. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: The former 2.66km summit-to-valley jump is replaced by the mapped Little Narrowcove descent (S36/S54), with rough scree and poor trail visibility. No direct descent over Pen or Esk Buttress. Gorge and Cam Spout retain indicative entry/onward links. Actual gorge and waterfall lines; confirmed Cam Spout-to-Mickledore path connection. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Esk Gorge: entry NY 22700 03600 (Approximate published 100m start cell); onward Great Moss, NY 22500 04750. Onward valley landmark; exact gorge finish not pinpointed Scrambling time 70-140 min (planning estimate; ropework/queues extra).
2. Cam Spout: entry NY 21800 05800 (Approximate published 100m start cell); onward Cam Spout upper path, NY 21650 05980. Approximate upper-path anchor from published side-path context; not a surveyed crag exit Scrambling time 50-100 min (planning estimate; ropework/queues extra).

Optional objectives and alternatives (not automatically included): Scafell Pike approach decision: After Cam Spout take the Mickledore-side approach to Scafell Pike only after map review. Foxes Tarn is the Scafell ascent direction; Broad Stand must never be used to connect the two summits by default. The final release includes the reviewed mapped Little Narrowcove descent; rough scree and poor trail visibility remain.

Sources and guidebook references:
Scrambles in the Lake District - South (2021), p226: https://eskdale.info/walk.html
Scrambles in the Lake District - South (2021), p229: https://eskdale.info/walk.html
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443181910

GPX: `GPX/Main_Circuits/09_Esk_Gorge_Cam_Spout_and_Scafell_Pike_PLANNING_WITH_GAPS.gpx`

## Scramble – Iron and Goat Crag G3 + Pike Crag Ridge G2 – Middle Fell and Buckbarrow

A summer scrambling day linking Iron Crag and Goat Crag, Middle Fell, Pike Crag Ridge, Buckbarrow with the surrounding mountain paths. Start at Netherbeck Bridge (NY 161 066) and follow the scrambling objectives in this order: Iron Crag and Goat Crag, Middle Fell (grade 3 (2)) → Pike Crag Ridge, Buckbarrow (grade 2 (3)). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Middle Fell, Buckbarrow. Published circuit is 9.75km/870m with 360m scrambling. Iron/Goat Crag 3 (2), Pike Crag Ridge 2 (3). Published continuation descends SW to road, then goes west about 1km before Pike Crag approach.

Allow 6-8 hours for the mountain day. The intended distance of 9-12 km and ascent of 800-1000 m are planning estimates, not measured totals. Supported geometry measures 7.984 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High on direct Grade 3 buttress; lower altitude does not imply low exposure. Before the crag return to Netherbeck road; between crags use the published Greendale road link. Exact on-crag escapes not mapped. Middle Fell ordinary path and Buckbarrow western ascent. Rake and Band (2) is another scramble, not a walking bypass. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: North preview pp33-39 describes the actual link-up. Keep the mapped Netherbeck approach, then Iron/Goat Crag to Middle Fell. Descend to Greendale road, travel west to below Pike Crag and then ascend it. Do not use a summit-path detour to approach the base. Intricate Iron/Goat Crag line and Pike Crag lower buttress. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Iron Crag and Goat Crag, Middle Fell: entry NY 15600 06600 (Approximate published 100m start cell); onward Middle Fell, NY 15077 07221. Published summit continuation anchor; top of each crag not pinpointed Scrambling time 125-250 min (planning estimate; ropework/queues extra).
2. Pike Crag Ridge, Buckbarrow: entry NY 13600 05700 (Approximate published 100m start cell); onward Buckbarrow, NY 13570 06125. Published upper ridge/summit anchor; exact rock exit approximate Scrambling time 55-110 min (planning estimate; ropework/queues extra).

Sources and guidebook references:
Scrambles in the Lake District - North (2021), ppage not verified: https://filestore.cicerone.co.uk/assets/1046_scrambles-lake-district-database.pdf
Scrambles in the Lake District - North (2021), p37: https://filestore.cicerone.co.uk/assets/1046_scrambles-lake-district-database.pdf
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443182283

GPX: `GPX/Main_Circuits/10_Iron_Crag_Middle_Fell_and_Buckbarrow_PLANNING_WITH_GAPS.gpx`

## Scramble – Church Beck G1 + Levers Water Beck G1 + Great How G3− – Wetherlam

A summer scrambling day linking Church Beck, Coniston, Levers Water Beck, Great How with the surrounding mountain paths. Start at Coniston (SD 302 975) and follow the scrambling objectives in this order: Church Beck, Coniston (grade 1 (3)) → Levers Water Beck (grade 1 (3)) → Great How (grade 3-). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Great How summit, Swirl How, Wetherlam. Keep Great How 3- separate from Great How Original Route D. Church Beck and Levers Water Beck each have harder 3 options. This is a more coherent separate east-side round than forcing a Dow extension.

Allow 8-11 hours for the mountain day. The intended distance of 13-17 km and ascent of 1100-1450 m are planning estimates, not measured totals. Supported geometry measures 9.355 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High: watercourse choices and Grade 3- crag; mine workings nearby. Coppermines tracks before upper crag commitment; Swirl Hawse paths back to Coniston after the crag. Coppermines track to Levers Water and ordinary Swirl Hawse/Prison Band paths omit gill and Great How. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: South route16 explicitly links Church Beck, Levers Water and Great How. The 1.78km first connection includes discontinuous gill plus Coppermines approach, not1.78km of continuous scrambling. Add mapped west-shore access around Levers Water; never take a straight line across the reservoir. Watercourse lines and exact Great How scramble rather than Original Route rock climb. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Church Beck, Coniston: entry SD 29700 97700 (Approximate published 100m start cell); onward Levers Water Beck approach, SD 28300 98800. Onward published beck start; Church Beck exit unconfirmed Scrambling time 45-90 min (planning estimate; ropework/queues extra).
2. Levers Water Beck: entry SD 28300 98800 (Approximate published 100m start cell); onward Levers Water outlet, SD 28010 99050. Onward tarn landmark; exact beck finish not confirmed Scrambling time 50-100 min (planning estimate; ropework/queues extra).
3. Great How: entry SD 27600 99800 (Approximate published 100m start cell); onward Great How plateau, NY 27520 00110. Approximate named plateau onward anchor; exact crag finish unconfirmed Scrambling time 50-100 min (planning estimate; ropework/queues extra).

Sources and guidebook references:
Scrambles in the Lake District - South (2021), p155: https://www.outdooractive.com/en/route/hiking-trail/north-west-england/coniston-fells.-june-2016/46308594/
Scrambles in the Lake District - South (2021), p158: https://www.outdooractive.com/en/route/hiking-trail/north-west-england/coniston-fells.-june-2016/46308594/
Scrambles in the Lake District - South (2021), p162: https://www.outdooractive.com/en/route/hiking-trail/north-west-england/coniston-fells.-june-2016/46308594/
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443178135

GPX: `GPX/Main_Circuits/11_Church_Beck_Great_How_and_Wetherlam_PLANNING_WITH_GAPS.gpx`

## Scramble – Tarn Beck G2 + Little Blake Rigg G2 – Grey Friar

A summer scrambling day linking Tarn Beck, Little Blake Rigg with the surrounding mountain paths. Start at Seathwaite Duddon (SD 235 989) and follow the scrambling objectives in this order: Tarn Beck (grade 2) → Little Blake Rigg (grade 2). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Grey Friar. Little Blake Rigg 2 and Great Blake Rigg 3 are different crags on different parts of the tarn. Do not confuse Duddon Seathwaite with Borrowdale Seathwaite. Reservoir track and Grey Friar link still require corridor review.

Allow 7-10 hours for the mountain day. The intended distance of 12-16 km and ascent of 900-1300 m are planning estimates, not measured totals. Supported geometry measures 9.795 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High: quieter rough terrain and wet rock; route selection matters. Return by reservoir track before upper crag; summit descent must use a mapped Grey Friar path, not assume a Levers Hawse path exists. Reservoir access track and mapped Grey Friar paths bypass both crags where connected. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: S56 (YRC Journal Winter2009 p53) records Grey Friar > Seathwaite Tarn dam > Little Blake Rigg ascent > return via the Seathwaite Tarn access track. This supports a practical link through the access-track network. This circuit returns along the mapped crag access path to the dam, then ascends Grey Friar on the mapped path, with extra retracing. The former2.35km direct crag-to-summit connection is removed. The short crag-entry-to-access-rejoin link is ONLY an indicative symbol for the100m climb plus untraced exit: it is not the top or a70m physical scrambling line. Use South route19 and its descent topo before leaving the crag. Tarn Beck obstacles and Little Blake Rigg actual line/top/exit remain untraced; onward access path and Grey Friar walking connection are supported. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Tarn Beck: entry SD 23900 98400 (Approximate published 100m start cell); onward Seathwaite Tarn dam, SD 24780 98780. Onward reservoir landmark; actual short scramble finish unknown Scrambling time 30-60 min (planning estimate; ropework/queues extra).
2. Little Blake Rigg: entry SD 24100 99000 (Approximate published 100m start cell); onward Mapped crag-access path rejoin, SD 24030 98997. Mapped path location, not the crag top. Actual100m scramble and exit require the guidebook; S56 records return via access track. Scrambling time 50-100 min (planning estimate; ropework/queues extra).

Sources and guidebook references:
Scrambles in the Lake District - South (2021), p182: https://filestore.cicerone.co.uk/assets/1046_scrambles-lake-district-database.pdf
Scrambles in the Lake District - South (2021), p184: https://filestore.cicerone.co.uk/assets/1046_scrambles-lake-district-database.pdf
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443189932

GPX: `GPX/Main_Circuits/12_Seathwaite_Tarn_crags_and_Grey_Friar_PLANNING_WITH_GAPS.gpx`

## Scramble – Dungeon Ghyll G3S + Harrison SW Face G3 + Jack’s Rake G1 – Langdale Pikes

A summer scrambling day linking Dungeon Ghyll, South West Face, Harrison Stickle, Jack’s Rake, Pavey Ark with the surrounding mountain paths. Start at New Dungeon Ghyll (NY 294 064) and follow the scrambling objectives in this order: Dungeon Ghyll (grade 3S) → South West Face, Harrison Stickle (grade 3 (2)) → Jack’s Rake, Pavey Ark (grade 1). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Pavey Ark, Harrison Stickle, Pike of Stickle, Loft Crag. Older summary splits upper Dungeon (1) and lower (3); modern database treats full Dungeon Ghyll as 3S. Harrison SW Face is 3 (2), not uniformly 2. Default technical sequence remains planning-only.

Allow 8-11 hours for the mountain day. The intended distance of 9-13 km and ascent of 1000-1350 m are planning estimates, not measured totals. Supported geometry measures 7.675 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: Very high with full Dungeon Ghyll (3S); exposed Jack's Rake with limited escape. Stickle Tarn returns to the valley before crag commitment; no easy escape from Jack's Rake assumed. Stickle Ghyll ordinary path, Pavey Ark east/north paths and normal Harrison Stickle path. Still a mountain walk. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: Dungeon Ghyll > Stickle Tarn is a1.13km logical connection across the Harrison hillside, not a straight scrambling line. S04/S55 support the ghyll/Pikes link-up. Use the guide for the ghyll exit and lateral path. Harrison SW Face precedes a descent to the tarn then Jack's Rake. Loft Crag link is now mapped. Dungeon Ghyll lower/upper extent and exits; Jack's Rake and Harrison SW Face lines. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Dungeon Ghyll: entry NY 29000 06500 (Approximate published 100m start cell); onward Stickle Tarn, NY 28750 07600. Onward walking landmark only; actual ghyll exit / intervening terrain need topo Scrambling time 200-400 min (planning estimate; ropework/queues extra).
2. South West Face, Harrison Stickle: entry NY 28100 07200 (Approximate published 100m start cell); onward Harrison Stickle, NY 28170 07401. Published summit continuation anchor Scrambling time 65-130 min (planning estimate; ropework/queues extra).
3. Jack’s Rake, Pavey Ark: entry NY 28600 07900 (Approximate published 100m start cell); onward Pavey Ark, NY 28454 07908. Onward summit/plateau anchor; exact rake exit approximate Scrambling time 75-150 min (planning estimate; ropework/queues extra).

Sources and guidebook references:
Scrambles in the Lake District - South (2021), p103: https://services.thebmc.co.uk/how-to-scramble-jacks-rake
Scrambles in the Lake District - South (2021), p109: https://services.thebmc.co.uk/how-to-scramble-jacks-rake
Scrambles in the Lake District - South (2021), p101: https://services.thebmc.co.uk/how-to-scramble-jacks-rake
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443177555

GPX: `GPX/Main_Circuits/13_Dungeon_Ghyll_and_the_Langdale_Pikes_PLANNING_WITH_GAPS.gpx`

## Scramble – Lorton Gully G3 – Grasmoor

A summer scrambling day linking Lorton Gully with the surrounding mountain paths. Start at Lanthwaite Green (NY 159 208) and follow the scrambling objectives in this order: Lorton Gully (grade 3). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Grasmoor, Wandope, Whiteless Pike. Only one documented major scramble here; retained for a substantial quieter circuit, not counted as a multi-scramble link-up. Do not treat Grasmoor End rocky walk as Lorton Gully.

Allow 8-11 hours for the mountain day. The intended distance of 12-16 km and ascent of 1200-1550 m are planning estimates, not measured totals. Supported geometry measures 9.355 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: High: sustained gully, wet rock and exposed exit; some writers consider it 3S. Retreat before gully commitment; upper ridge returns via established fell paths. No intermediate gully escape verified. Gasgale Gill/Coledale Hause path to Grasmoor omits the gully, with a much longer approach. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: Lorton Gully > Grasmoor summit is a1.10km high exit/continuation connection, supported by S33/S34. The ordinary rocky Grasmoor End route is different. The1.63km return gap is replaced by the full mapped walking descent, accepting its longer length. Gully obstacles and exact high exit; lower approach to crag. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Lorton Gully: entry NY 16400 20500 (Approximate published 100m start cell); onward Grasmoor, NY 17486 20350. Onward summit anchor beyond Grasmoor End; exact gully exit unconfirmed Scrambling time 150-300 min (planning estimate; ropework/queues extra).

Sources and guidebook references:
Scrambles in the Lake District - North (2021), p123: https://www.wainwrightroutes.co.uk/grasmoor_r2.htm
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443182587

GPX: `GPX/Main_Circuits/14_Lorton_Gully_and_the_Grasmoor_ridge_PLANNING_WITH_GAPS.gpx`

## Scramble – Lingcove Beck G2+ + Thor’s Buttress and Pen G3+ – Scafell Pike

A summer scrambling day linking Lingcove Beck, Thor’s Buttress and Pen with the surrounding mountain paths. Start at Brotherilkeld (NY 213 011) and follow the scrambling objectives in this order: Lingcove Beck (grade 2+) → Thor’s Buttress and Pen (grade 3+ (3)). The intended direction is from each entry towards its numbered onward point; Stirrup Crag is descended where included.

Key summits and landmarks: Pen, Scafell Pike. Separate objective from Esk Gorge/Cam Spout, avoiding a forced traverse across their catchments. Thor's Buttress and Pen 3+ (3), Lingcove Beck 2+. Broad Stand excluded.

Allow 11-14 hours for the mountain day. The intended distance of 20-25 km and ascent of 1450-1900 m are planning estimates, not measured totals. Supported geometry measures 13.024 km; the elevation profile excludes unknown technical ground and indicative connections. Komoot’s walking time and calculated ascent are separate estimates.

Exposure and commitment: Very high: remote Grade 3+/3 crag above a gill; route-finding and water levels. Return to the lower Eskdale path before crag commitment; Little Narrowcove after summit is rough and weather dependent. Eskdale/Great Moss paths and Little Narrowcove omit the technical crag, retaining substantial remote mountain terrain. These are summer/fair-weather objectives. Wet rock, high water in gills and strong winds can materially change the day; no route-specific wind threshold has been established.

Connections and navigation: LONG PLANNING CONNECTION: South route24 is explicitly Scafell Pike via Lingcove Beck and Thor's Buttress, establishing the intended link-up. The2.93km entry-to-next-crag connection combines the beck, exit and upper Eskdale/Great Moss access; exact egress and river-bank choices require pp236-243. Do not follow its straight map line or treat it as continuous scrambling. Mapped Little Narrowcove replaces the former direct summit descent. S54 confirms Pen/Scafell continuation and Little Narrowcove descent; grade3S reported there. Lingcove Beck line; Thor's Buttress approach from head of beck; exact buttress and Pen continuation. Use the guidebook for the actual scrambling line, top-out and descent. A straight off-grid connector is a planning relationship and must never be followed as a physical climbing line.

Numbered entry and onward locations:
1. Lingcove Beck: entry NY 22700 03600 (Approximate published 100m start cell); onward Thor buttress approach, NY 22300 06500. Next published crag start; intervening approach/exit not fully mapped Scrambling time 50-100 min (planning estimate; ropework/queues extra).
2. Thor’s Buttress and Pen: entry NY 22300 06500 (Approximate published 100m start cell); onward Pen, NY 22153 06754. Named Pen summit continuation; exact buttress top unconfirmed Scrambling time 70-140 min (planning estimate; ropework/queues extra).

Sources and guidebook references:
Scrambles in the Lake District - South (2021), p238: https://filestore.cicerone.co.uk/assets/1046_scrambles-lake-district-database.pdf
Scrambles in the Lake District - South (2021), p239: https://filestore.cicerone.co.uk/assets/1046_scrambles-lake-district-database.pdf
Check live BMC RAD and FRCC restrictions before travel; the stored 2026 checks do not clear a later season.

Existing route: https://www.komoot.com/tour/3443182904

GPX: `GPX/Main_Circuits/15_Lingcove_Beck_Thor_s_Buttress_and_Scafell_Pike_PLANNING_WITH_GAPS.gpx`
