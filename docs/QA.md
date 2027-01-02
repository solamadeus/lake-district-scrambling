# Review QA and scope

Automated checks are in research/validation_checks.json. They compare original385 source facts, original22 route objects and all existing GPX/PDF bytes with the untouched production checkout; validate the six new one-track/multiple-segment XML files and their evidence waypoints/role annotations; verify supported-only profile/distance accounting, IDs, dossier/source references, current local resource links, JS syntax and PDF text bounds.

Visual checks:all32 unique new PDF pages rendered and inspected; map labels, paired endpoints, legends, grid north, scales, profiles and page layout reviewed. Regional PDFs reuse these sheets and the original16 two-page sheets; no new rendering of the219MB original atlas was needed. Original92/34-page editions remain byte-identical.

Browser checks at desktop1280x720 and phone390x844:overview; map-only27 without misleading GPX; Swirral lazy dossier with explicit upper-locator role; circuit18 sources/profile; new PDF download; crag3 sector-only aspect/altitude; forecast retrieval/valid times/units and null/error handling code; local favourite/comparison persistence after reload and cleanup; half-day plus maximum5km produces18 and21; low-data mode; no phone body overflow. Detailed label collision suppression retains hover labels.

A local server delayed terrain requests200ms and limited them to125000 bytes/s (about1Mbps per stream). Core route cards and overview opened before terrain completed, and later controls/filters remained responsive. This tests terrain-only progressive loading, not every asset over a real mobile network. Comprehensive outage/storage-denial/provider-timeout fault injection remains future QA. JS catches unavailable terrain/dossiers/weather; it does not silently substitute an old weather forecast.

Live Open-Meteo comparison retrieved Helvellyn/Glenridding successfully on2026-12-31 UTC; numerical values are not stored as permanent route advice. MWIS/Met Office/Weatherline endpoints and current free API terms were consulted. No API key, account, paid tier or location permission introduced.

The public Komoot example was inspected signed out by publisher/waypoint list. Exact climbing geometry is not fully visually verified. No personal Komoot account mutation, no new uploads/deletions/comments, no third-party GPX/photo/topo fetches in v2. Original licensing/access caveats remain. Current restrictions still require a trip-specific source check.

Not a release clearance:seven proposals are map/notes-only, Blencathra17 retains a long uncertain access segment,107 of125 dossiers need deeper independent narrative research, the crag layer is a seed and geology is linked externally. The local development build is ready for review, not asserted to complete every research ambition or to be ready for merge.

##2January2027 continuation validation

Weather/core transport/DST/missing data; discovery presets/archive; departure/daylight; JSON backup validation/merge; protected catalogue/geometry/GPX/PDF/source preservation all pass.30public asset/download requests match tested4c39fa0 (27GET,3HEAD). Actual Pages browser confirms evidence/path warning, correctedEskGorgeSouth226 and backup control. Final small phone cleanup prevents route-jump buttons appearing on a shared selection after SPA navigation; local route-to-shared browser regression passed. No selected personal flags/Komoot mutations. See final HTTP/publication reports and current checkpoint for remaining GIS/offline limitations.
