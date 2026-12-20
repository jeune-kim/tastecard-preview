# TasteCard Stage 3.1
Cumulative Stage 1–3.1, mock only. No main or DB changes.
Run `node --test tests/v3/*.test.mjs` and `python tests/v3/stage31-ui.py` (Playwright + Chromium). Stage 3 browser regression also executed. 57 Node checks and 2 browser scenarios passed.
Preview: fixture.html or standalone preview.html. Demo users consent to archive; real consent UI not implemented. Archive and block list accessible from header. Follow, approve, unfollow, archive, block, unblock. No persistent data.
See API delta for pending work. Block and archive consent withdrawal currently delete related notes/groups conservatively; final policy undecided. No production security claims. Phase 1 report reviewed, actual server source not available in this package. Existing Stage 2/3 historical tests may require updates for changed DTO/consent semantics.
