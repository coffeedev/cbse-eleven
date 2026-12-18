# CBSE Class 11 Science exam bank

A practice and mock-exam web app for CBSE Class 11 Science (Physics, Chemistry, Mathematics, Biology), following the CBSE 2025-26 curriculum.

- `index.html` is the whole app (static; served by GitHub Pages).
- Question banks are written in `src/<subject>/NN.json` (one file per chapter) with `src/<subject>/meta.json` for unit weightage and the paper pattern.
- Run `node tools/build.js` to rebuild `data/*.json`, generate the 20 mock papers per subject and validate everything. Do not edit `data/<subject>.json` by hand.
- `start-server.bat` serves the folder at http://localhost:8000 for local testing.
- Progress sync uses the shared exam-sync Cloudflare Worker and D1 database (app id `cbse-11sci`, see `data/sync.json`); its source lives in the firstpuexams repository.
