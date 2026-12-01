# Environment lessons — 10s style test (bread_corner kit set)

- Blender 5.2.3 LTS probe OK (blender/probe.txt). Blender is Environment-only; no characters touched.
- Suite templates copied unmodified (sha256-verified): blender/build_set.py, blender/check_set.py.
- check_set.py does NOT run on this project: it requires a `<project>/assets/set` argument (Blender-built set pieces). Raw output in blender/check-output.txt (exit 2: "say which set to check"). This style test uses the engine kit set, so there is no assets/set to check — the check is honestly NOT RUN, not passed.
- film_check_set equivalent done by stills: env-t0.1.png (shot 1 close) and env-t7.png (orbit) at 540x960, read visually. Depth: character -> stall/crates -> shop wall (t0.1); pavement -> character -> stall+awning -> shopfront+sign (t7). Walking lane and camera side clear in both.
- Practicals: 0 visible fixtures (daylight exterior; implied sun via cast shadows). Awning/sign/window are dressing, not lights.
- Weakest point (both critics flagged it): plain beige wall upper-left behind the face in shot 1 — low-contrast pattern only. The kit set CANNOT be enriched in this test: enrichment means Blender-built pieces under assets/set (build_set.py -> GLB -> set.js wiring), which is a full Environment overhaul, out of scope for the 10s style test. Recorded honestly instead of faked.

HANDOVER: Environment verified at kit-set level (stills + set-measure.json + keep_clear.json; Blender probe OK; check_set.py not runnable without assets/set — raw error saved). Set choice unchanged (bread_corner). Next: Post stage. Open item: beige wall upper-left in shot 1 needs a real Blender overhaul to fix; do not claim the set bar (22%+ detail) is measured — film_check set percentages are app-side and were not run.
