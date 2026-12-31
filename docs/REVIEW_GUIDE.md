## Access update:Church Beck

Landowner access notice: Church Beck Access Area closed from 30 September 2025; no reopening established in the consulted notice. Do not enter the access area on the basis of this historical plan. Nearby public paths do not establish gorge access. [Primary notice](https://churchbeck.wordpress.com/). Circuit 11 is a historical plan; its GPX is excluded from the active collection. Original files are archived, and updated companions carry this notice.

# Lake District Atlas v2 - evidence and limitations

The v2 atlas contains documented planning circuits and useful incomplete plans. Publication is authorised; current live deployment status is recorded in research/phase1_publication_report.json. No personal Komoot account changes are made.

## Open the review

Use the published interactive atlas, or serve the complete `atlas-v2` folder with a local HTTP server for development; opening index.html directly as a file will not load its JSON resources reliably. With Python installed, run `python3 -m http.server 8769 --directory /path/to/atlas-v2`, then open `http://127.0.0.1:8769/`.

Start with **All circuit plans**. Use **Search this map view**, the original grade/region/quality filters, and **More discovery filters**. Named summit/valley searching is in the main search box. Click a line, source locator or list card for its ordered log and evidence.

The **Downloads & sources** dialog contains the four-page overview, original atlases, regional PDFs, original16 GPXs and six new draft GPXs. Each new circuit has a separate two-page review sheet. The original16 two-page field sheets remain unchanged.

## What the counts mean

- 389 records: the original385 factual records preserved, plus Swirral Edge, Steel Edge, Wetherlam Edge and Fleetwith Edge.
- 30 principal circuit entries:16 retained circuits plus14 proposals. These are not30 newly verified navigable circuits.
- New decisions:1 existing public activity example (A),6 independent draft GPXs (B),7 map/notes-only plans (C).
- 28 GPX files overall:22 original files including variants/backups, plus6 new principal-circuit drafts. Each new circuit has one file/one track with multiple role-labelled segments, never multiple approach uploads.
- 125 priority dossiers:18 new short independent source syntheses;107 remain mainly catalogue facts/existing circuit context with narrative research pending. Unknown rock type, crag aspect, technical line, escape and access fields are explicit.
- 12 initial climbing/bouldering reference venues; detailed Buttermere attention to Grey, Eagle and Chapel Crags. No proprietary topos, photos or subscription descriptions copied. Bowder Stone is marked at its published approach car park, not a guessed boulder location.

## Read the evidence

Solid lines are source-supported corridors; this does not mean surveyed holds or field-verified current access. Dotted/dashed lines connect evidence locations only. A is an entry/search locator; B may be a later named landmark, not a confirmed technical exit. Published100m grid cells are search areas.

Whole-day distance, ascent and duration remain planning ranges. Supported-section distances and DEM profiles omit unknown technical terrain. Straight displacement/polyline length is not scramble length, ascent or a line to follow physically. Automatic graph walking excludes named technical ridges/Easy Gully and alpine/climbing paths; that exclusion and a water-intersection check do not prove all terrain safe.

Specific filters exclude unknown information. Duration/distance/ascent use overlapping planning ranges (minimum qualifies the maximum filter), not measured complete routes. Locator altitude/aspect use coarse50m DEM terrain context for the priority records, never cliff-face aspect or shelter. Form may be name-derived; source status remains visible in the dossier. Exposure filtering indicates stored source context, not an exposure/safety rating.

The public Helvellyn Komoot activity is an example with the intended ridge sequence, a Red Tarn detour and a winter recording. Exact map geometry has not been fully visualised; it is not asserted to be an exact equivalent or a sole navigation source. No third-party GPX was fetched or copied in v2.

## Priority limitations

1. Circuit17:the486m Sharp approach/ridge connection and source entry boundary require further guide review. Its upper indicative connection now bends at mapped Atkinson Pike; the former direct face-cutting chord is absent. Hall's additional published lower entry and original near-summit locator have different roles and are both documented.
2. Circuits23-29 remain map/description-only because exact boundaries, approaches, crossings or intervening terrain need stronger evidence. Fleetwith's source-dependentG1 classification and rejected secondary locator are explicit. Pisgah excludes High Man/Slab&Notch as separate climbing.
3. Circuit16 has no invented Swirral-col exit coordinate; optional Catstycam is not a mandatory onward endpoint.
4. Tarn Crag Gill has a published grade discrepancy; the online account's apparent Angle Tarn/Stickle Tarn misnaming is not used as navigation evidence. The Tarn Crag rib top and later landmark are not conflated.
5. The original Seathwaite Tarn/Little Blake Rigg/Grey Friar plan retains its existing unresolved connection notes. Original coordinate quarantines/environmental exclusions remain in force; Wetherlam Edge additionally has an unknown lower entry, so no start marker is drawn.
6. Most individual dossiers still need independent descriptions, exact guide pages, escape/approach timing and reliable end locations. Photographs were not added without established licences. Crag/boulder coverage is a seed, and BGS geology is an external context link, not an integrated geological polygon layer.
7. Published restrictions must be rechecked with BMC RAD/FRCC/local notices before travel. Stored checks do not clear a future season.

## Weather and personal planning

MWIS/Met Office/Fell Top Assessor links remain primary mountain context. Optional Open-Meteo comparisons load public named points only on request, show retrieval/valid times in UTC, and use model terrain winds/gusts10m above ground. They are not measured summit winds or crag forecasts. Astronomical daylight ignores mountain horizons. No drying, shelter or route-suitability score is generated. Free service terms are non-commercial; no paid account was opened.

Favourite/todo/completed/compare flags remain on this browser under `lakeDistrictAtlas.planning.v2`. Shared selections contain objective IDs only, and do not change the recipient's flags. Export JSON for backup. Import/merge and cross-device sync are not implemented. Test flags were cleared after persistence checks.

## Validation and release boundary

See `research/validation_checks.json`, `research/pdf_page_checks.csv`, `research/topography_performance.json` and `docs/QA.md`.32 unique new PDF pages were rendered and visually reviewed; regional bundles reuse these and the unchanged original sheets. Every original PDF/GPX is checked byte-for-byte against production.

The topography overview is1.56MB versus34.3MB previously loaded eagerly (95.5% smaller topography payload, not a claim about all website traffic).61 detail tiles load by view above zoom12. Low-data mode keeps overview only. A local terrain-only1Mbps/200ms-delay simulation checked usable route discovery before terrain finished; this is not a complete mobile-carrier/offline test.

Tested release increments are authorised for the existing GitHub Pages site. Stable production rollback is retained. No personal Komoot route was added, edited, commented on or deleted. New PDF website/GPX links use absolute published destinations. Route availability and evidence limits remain explicit.
