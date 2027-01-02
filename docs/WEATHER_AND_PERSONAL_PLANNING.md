# Weather and personal planning

Regional weather is available from the header and browsing tools independently of a circuit. Eight named areas each have an upper mountain and valley/approach reference: Coniston, Langdale, Borrowdale, Buttermere, Wasdale, Eskdale, Helvellyn and Blencathra. Circuit03 now has Bowfell and Old Dungeon Ghyll reference points from existing licensed context/approach geometry; geometry itself is unchanged.

Seven forecast dates; tomorrow becomes the initial choice at today's reference sunset. Hourly UTC epochs are converted with Europe/London civil time, including GMT/BST transitions and23/25-hour dates. Daylight summaries show wind direction/range, gust maximum, temperature range, minimum visibility and freezing-level range. Whole local-day precipitation is separate. Hourly wind/gust and precipitation graphs and accessible readings include night. Missing variables/partial rainfall remain explicit.

Requests run only on user action (or explicit #weather deep link), deduplicate in-flight calls, use at most3 concurrent requests and a15-second timeout. Fresh data cache for20minutes in memory/session storage, capped at32 entries. Refresh forces a request. Individual failures leave other points usable; refresh failure labels retained data/retrieval time. No automatic periodic requests. Public reference coordinates only; no device location.

Open-Meteo past_days=2 provides archived model output, not measured rainfall. Rolling24/48-hour amounts use completed elapsed hours ending the current UK-display timestamp, with missing sample counts. They are not catchment rainfall, gill flow, rock drying or route suitability. Met Office radar and EA rainfall-gauge explorer are external links; no imagery/gauge totals copied or inferred. MWIS, Met Office mountain forecast and LDNPA Fell Top Assessor links remain available.

Winds are10m above provider model terrain; elevations are model/downscaling heights, not measured summit winds. Retrieval time is displayed; source issue time is unavailable. Astronomical daylight ignores mountain horizons. Later forecast days are more uncertain. No crag shelter calculations, safety scores or drying predictions.

Current primary API docs/terms checked1January2027: free non-commercial access under published limits (<10,000 calls/day,5,000/hour,600/minute); no paid API/account. Attribution beside derived summaries/charts links Open-Meteo, underlying national models, CC BY4.0 and terms. Sources V260–V263 record docs, terms, radar and gauges. Recheck terms if use changes (advertising/commercial use is not covered by this setup).

Tests: node tests/weather_core.cjs; node tests/weather_transport.cjs. Real provider payload and actual8/8 regional +2/2 route03 requests also verified in browser. Local-only deliberate failure fixture showed7/8 usable forecasts and individual retry; refresh-failure warning verified. Checked320px phone,844px landscape and1280px desktop. Hourly table scroll is contained within its card, including collapsed details. No captured current forecast or test failure fixture is published.

Favourites/todo/completed/compare use lakeDistrictAtlas.planning.v2 in this browser, no backend. Shared links contain objective IDs only, not personal flags. JSON export preserves flags; daylight comparison is implemented (docs/DISCOVERY_AND_DAYLIGHT.md); local JSON restore/merge is implemented. Shared selections do not mutate local flags.

## Local backup restore /2January2027

My planning list accepts the existing schema2 JSON export. The file is read locally, size/schema/IDs/boolean flags checked, and recognised/skipped counts shown before Merge backup. Unknown IDs are skipped; invalid flags reject the file. Merge retains existing true flags; false backup values do not clear them. This is merge/restore, not a destructive replacement or account sync. Export before clearing browser storage. Under1MB/1000entries; known atlas IDs only. Prototype keys cannot become planning IDs. Storage failures retain the page state and prompt an export.

Tests/planning_backup.cjs checks malformed/schema/size/flag errors, unknown IDs, prototype keys, non-mutating merge and preservation. Browser checked valid preview, unknown-ID count, applying a zero-selected-flag synthetic backup, invalid flag rejection and readable phone controls; no selected personal flags changed. PWA/offline website caching and summit linking remain unimplemented; existing offline PDF/GPX pack is the supported offline option.
