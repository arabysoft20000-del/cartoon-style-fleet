# Shading lessons

- Wiring (references/shading.md + examples/s4_shade): `scenes/shade.js` exports
  `makeShade` (plain data), passed as `world.setOpts.post.shade` in film.js
  (`post: { ...makePost(), shade: makeShade() }`), hooked in scenes/set.js:
  `if (look && opts.post.shade) look.shading = createRigShade(THREE, rig, opts.post.shade)`.
  Console proof: `rigshade: 1 characters, 0 props, 0 materials shared`.
- One place (`corner`), one light state, no states/steps/moods: the light never
  changes inside a shot, so there is nothing to flicker. Numbers start from the
  s4_shade "sea" bright-exterior row, warmed to this corner's sun.
- Stills shade-t0.1 / shade-t3.9 / shade-t7 (+ shade-full-t0.1 at 1080x1920) read by
  the author: warm key from the sun's side (beanie two-tone), cooler shadow side,
  white face preserved and still readable in the t7 shadow side (floor [.8,.79,.76]
  keeps it out of the mud), identity colours true, no banding explosions.
- Project note: the harness serves a copied `world/look/` subset; rigshade.js had
  to be copied in (self-contained, no imports) or film.js fails to load.

## Chest stripe investigation (teen.json, read-only)

The spec's blue chest stripe (#3f62a8) does NOT render: jumper crop of
shade-full-t0.1.png has 0 blue pixels (same result as the Post scan). Root cause is
in the spec's own numbers against engine/outfit.js `pattern()` (line ~127):

- teen.json: `pattern: { type: 'stripes', color: '#3f62a8', every: 0.5, width: 0.07, from: 0.4, to: 0.5 }`
- outfit.js stripes band: `|mod(p.y - offset, every) - every/2| <= width/2`, gated
  by `step(from, p.y) * step(p.y, to)`.
- With every=0.5, width=0.07, offset=0: bands sit at mod(p.y,.5) in [.215,.285]
  (centres .25 + k*.5). The from/to window [.4,.5] contains no band, so the stripe
  paints zero pixels. The spec author intended one wide chest stripe at y .4-.5,
  but the period phase puts the band at .25.
- Enabling it needs a spec value change (e.g. `offset: -0.2` moves the band to
  [.415,.485], or from/to around .25). FILM_API documents an inline spec object in
  cast (resolve.js specOf returns `{...s}`), but that is a modified copy of the
  spec — against the owner's rule (original 52 specs unmodified). NOT done.
  Owner decision needed: accept plain grey jumper, or approve a spec edit.

HANDOVER: Shading pass wired and rendering (rigshade: 1 character); one place
'corner' = warm daylight key + cool shadow + thin rim, high floor keeps the white
face readable. Weakest points: (1) chest stripe absent by spec math (above) —
owner decision; (2) shading judged on stills only, no film_sheet/strip flicker
review yet (single static light state makes flicker unlikely, but unproven in
motion); (3) shade_jumps/calm film_checks are app-side and were not run.
