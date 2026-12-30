# Publishing and maintaining the atlas

Repository: https://github.com/solamadeus/lake-district-scrambling

Website: https://solamadeus.github.io/lake-district-scrambling/

GitHub Pages is configured for main, repository root, with .nojekyll. No paid API, backend, database service or Git LFS is required. The local publication checkout is Share_Web/. The original Data/, Maps/, GPX/ and detailed reference atlas remain the master project.

## Files

- index.html and assets/atlas.css, assets/atlas.js: plain Leaflet interface.
- assets/leaflet.* and Leaflet-LICENSE.txt: local dependency and licence.
- assets/topo_context.json, topo_contours.json, multidirectional_relief.png: existing mapped context and terrain, compacted for the browser.
- data/atlas.js: browser data. circuits.json and scrambles.json: downloadable records. source_register.csv, access_checks.csv and connection_reviews.csv retain evidence.
- gpx/:22 individual files; all_principal_circuits.zip contains only the16 principal circuits.
- downloads/: full92-page reference edition compressed for web,34-page field and phone editions. circuits/:16 compact circuit PDFs. reference_circuits/:21 existing detailed circuit/backup PDFs.
- LICENSES.md: applicable attribution and conditions; route08 retains CC BY-NC-SA4.0 conditions.

## Update existing content

Edit the master Data/route_inventory.csv, route_render.json, circuit_scrambling_log.csv and komoot_sharing.csv as appropriate. The canonical primary GPX source is planning_geometry.json, with actual supported geometry in section_data.json and separate indicative connections. Preserve the distinction: do not infer missing climbing geometry or silently reroute onto walking paths. Keep IDs stable; permalinks use #circuit=01 and #scramble=SC001.

Update GPX files in GPX/Main_Circuits/. Keep their names/descriptions aligned with the sharing table. For a new circuit, add its unique ID, source evidence, ordered logs, geometry roles, GPX, estimates and map PDF; do not reuse an ID. Add existing Komoot URL/share URL only after confirming the correct route. Never add authentication credentials. Komoot share_token links are user-authorised route access links, not account authentication tokens.

Run Scripts/build_share_web.py with the project's GIS/PDF Python environment. It reuses existing assets and downloads, avoids network research, and skips recompressing an unchanged reference PDF. Interface edits live in Share_Web/index.html and assets/atlas.* and are preserved by the data build. Scripts/build_field_atlas.py creates the compact edition; it reuses existing detailed maps and cached map rasters. Full regeneration may require the existing project Python environment with pymupdf, reportlab, pandas, pyproj and Pillow. Field overview asset is retained separately.

Run Scripts/publication_qa.py from the workspace (or adapt its project root). Check the rendered desktop and390px phone layouts and a /lake-district-scrambling/ prefix. Render/review all modified PDF pages. Verify every download and that count remains385 records /16 principal circuits unless intentionally expanded. The reference download is a complete, compressed raster rendering with selectable text and external links; the219MB original remains unchanged locally.

## Preview and publish

From Share_Web/: `python3 -m http.server 8000`. Open http://localhost:8000/. For prefix testing, serve its parent with a lake-district-scrambling/ directory or symlink.

Within Share_Web/:

```sh
git status --short
git add index.html assets data gpx downloads README.md LICENSES.md .nojekyll .gitignore DEPLOYMENT_INSTRUCTIONS.md
git commit -m "Update scrambling atlas data and maps"
git push origin main
```

In repository Settings > Pages, select Deploy from a branch, main, /(root). Confirm HTTPS and wait for deployment. Check the actual live page and a circuit permalink before reporting success. CLI equivalent is `gh api repos/solamadeus/lake-district-scrambling/pages` to inspect configuration; do not expose credentials in files. GitHub.com blocks individual files larger than100MiB; published Pages site limit1GB. Existing publication fits these limits.

## Revert a problem

Use `git log --oneline` to identify the publication commit, then `git revert <commit>` and `git push origin main`. This preserves history and triggers another deployment. Avoid force-pushing or deleting the master. After a rollback, verify the live site and record it in PROJECT_STATUS.md.

## Known limitations

Most entry cells and many B markers are approximate. B often denotes a later summit/path landmark, not a confirmed crag exit. Long logical connections are explained per circuit. Little Blake Rigg's70m symbol stands for the100m climb plus an untraced exit, not a physical70m route. Circuit07 has an untraced175m final village link. Planning time ranges can be exceeded by route-finding, ropework or queues, particularly the serious full Dungeon Ghyll day. All stored access checks need current verification.

Only two tokenised Komoot share links survived in the local checkpoint;14 canonical route URLs remain until their previously generated share links are supplied. User reports all routes shareable; this has not been independently verified signed out. Circuit15 retained its older Komoot title because the continuation explicitly forbade further renaming. All16 planning comments were saved with circuit website links.
