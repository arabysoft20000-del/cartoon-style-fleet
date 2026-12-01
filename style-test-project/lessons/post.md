# Post lessons — 10s style test (bread_corner, daylight)

What the place got and why: one place, one light state (daylight bakery corner), so one
look for the whole film — gentle warm grade + slight vignette, distance haze from 8 D
out, depth of field behind the face (aperture 9, the bright-exterior number, NOT the
interior 26-30), light bloom, and pollen drifting on a slow breeze. Numbers start from
the quality-bar "bright exterior by day" row (density .0055, far 70-90, aperture 9 /
nearK .22, pollen size ~.010, gamma 1.10, saturation 1.28, vignette), tuned gentler:
gamma 1.06, saturation 1.16, contrast 1.04, gr 1.03 / gb .97, vignette PI/6.

Wiring (documented format, references/post.md + sets.md):
- scenes/post.js exports makePost() (plain data: quality 'auto', zones, focus on teen,
  one place 'corner' with air/dof/bloom/grade/particles).
- scenes/set.js is now the own-set module: kit('bread_corner', opts) wrapped, a light
  rig with one place 'corner' (sun = the kit's SUN_DIR [-.5,.74,.45], warm), and
  look = opts.post ? createPost(THREE, rig, opts.post). SET = { set: 'own' }.
- scenes/film.js: world = { ...SET, setOpts: { post: makePost() } }. NOTE: film.js and
  set.js changed, so earlier stage PASS hashes are invalidated — lead re-records in order.
- Harness mapping: set.js imports '../world/look/...' per sets.md; the harness serves the
  engine at / and the project at /project/, so the 4 engine modules (post, particles,
  focus, lights) were copied byte-identical (sha256-verified) into project/world/look/.
  In the real app the project's engine copy already sits there. Suite files untouched.

Before/after: env-t0.1.png / env-t7.png (Environment stills) are the before frames;
post-t0.1.png / post-t7.png / post-full-t0.1.png the after. Read visually:
- Grade visible and warm (wall tan deeper, awning reds richer, beanie mustard true),
  face stays white and readable, highlights (pompom, beanie sheen) not blown.
- DOF: background (plant, crates, loaf, wall) softly out of focus at full res; teen crisp.
- Vignette gentle at the corners (PI/6); face centre-frame unaffected.
- Pollen: first pass (count 300, alpha .6) was near-invisible in stills — bumped to
  count 450, alpha .75. Now clearly present at full res (pale motes top-right, right
  edge, over the stall), still faint at 540x960 preview quality (parts .35 — documented
  'auto' behaviour, full at 1080).
- F.info now reports look:true, gradedInFrames:true; film still 300 frames / 3 shots.

Blue chest stripe (asked by lead): NO — not visible at full res. specs/teen.json defines
a blue stripe (#3f62a8, pattern stripes from .4 to .5) on the grey jumper, but a pixel
scan of the chest in post-full-t0.1.png found 0 blue-dominant pixels in 6,237 samples
(chest rows neutral grey ~RGB 139,134,141). It is equally absent in the pre-post env
stills, so the grade is not hiding it — the stripe simply does not read in the base
render. Outfit rendering is outside Post's scope (post must never touch characters);
flagged here for whoever owns the character/outfit check.

Checks honestly NOT run: film_check {flicker, same, set} are app-side tools, not
available in this harness — not claimed. check_preview equivalent: film resolves and
renders with no harness error at both sizes. No critic round run by this author.

Still below the bar: pollen faint at preview resolution; the plain beige wall upper-left
in shot 1 is softened by DOF but its geometry is unchanged (Environment open item —
needs a Blender overhaul, out of scope); grade is deliberately milder than the Town
row (gamma 1.06 vs 1.10, saturation 1.16 vs 1.28) per the style-test brief.

HANDOVER: Post pass done — scenes/post.js (makePost), scenes/set.js own-set wrap with
rig + createPost, film.js passes world.setOpts.post; stills post-t0.1/post-t7 (540) and
post-full-t0.1 (1080) verified by eye: warm grade, white face intact, DOF behind the
face, pollen visible at full res, gentle vignette. Next: Shading stage (rig is in place
for createRigShade via opts.post.shade). Open items: blue chest stripe absent in base
render (not post); beige wall needs Environment overhaul; film_check flicker/same/set
not run (app-side); earlier PASS hashes need re-recording after the film.js/set.js edits.
