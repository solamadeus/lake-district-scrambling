# Modular development schema

Stable IDs remain SC001–SC385 and circuit01–15/04b. Added SC386–389 and circuit16–29 are additive; existing file IDs and links are retained.

Entities:place/scramble, circuit, source, field claim, geometry segment, nearby relationship. Each has entity_type, schema_version, mountain_region and country. Later summit/walking/running/cycling/winter/water/geology modules should use separate activity types and shared place/source IDs, not overwrite scramble grades or merge co-located lines. Do not build these modules in this stage.

Data/circuits.json contains existing22 entries plus14 proposals (30 principal plans and6 variants). A/B/C decision and development status are independent of principal classification. CaseC is a discovery plan, not a navigable circuit. Gpx is empty when evidence does not justify a file. B exporters create exactly one track per circuit, multiple role-labelled segments, paired source waypoints.

Data/scrambles.json preserves original385 source facts and adds4 records with explicit locator/grade provenance. A mapped summit is not substituted for an unknown entry. SC388’s start marker is withheld.125 source dossiers load individually from data/dossiers/; a combined download is available.

Field claims distinguish published fact, published estimate, existing circuit context, terrain-derived estimate, name-derived classification and unknown.50m DEM terrain aspect is not cliff-face aspect or shelter. Proximity is an unverified relationship, not a safe connecting route. No weather suitability score is assigned.

Public Komoot references are links, not copied geometry. No personal account upload/modification is implemented or authorised. Source registers carry use limits; exact source locator problems are kept in audit notes.

Stages D–G remain separate work:overview/visible-map discovery and richer filters; local favourites/completed/todo/comparison; tiled/lazy topography; independently researched climbing/geology; permitted weather; individual/regional field sheets. Existing34-page/92-page atlases remain intact.
