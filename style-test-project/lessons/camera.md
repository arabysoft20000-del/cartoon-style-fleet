# Camera lessons
- Instruction set: none named; used a plain "open on the face, then breathe
  out" logic for this silent style test — face close first (the hook),
  cut wide on the wave beat, orbit for the look-around.
- Shot 1 was full-body (head ~370px@1080). Replaced park [0.1,2.35,12.5]
  with an explicit slow push (inOutSine): from [0.85,2.35,7.5] to
  [0.55,2.2,6.9], target [-0.4,2.05,1.35], fov 26. Frame 0 is now a
  proper face close (head+beanie ~68% of frame width at 540, face fully
  in frame, pompom headroom kept), camera slightly right of teen so the
  bakery (awning corner, bread stand, loaves, wall) stays behind the face.
  Push keeps moving the whole shot (no frozen frame); ends tighter.
- Shot 2 (3.0-6.5 push, from the right) left as authored: cut on the
  3.0 beat from close to wide reads clearly; face still readable at 540.
- Shot 3 orbit tightened a touch: dist 15 -> 13.5, height 1.95 -> 1.85,
  so it is not wider than shot 2's end; az -14 -> 16 unchanged, cut on
  the 6.5 look-around beat kept. Feet planted in all wide stills.
- Verified by stills camera-t0.1/3.0/6.5/9.5.png (540x960): face big and
  readable in shot 1, no edge cut anywhere, depth behind the face in all
  shots (sign/awning/stand/door), 2+ practicals visible.
- same_flicker (adjacent frames t=1.000 vs 1.033 inside shot 1's slow
  push): mean abs diff 0.79/255 per channel, 2.63% pixels changed >8 —
  slow-dolly motion only, no strobing. Numbers in camera-flicker.json.
- Camera pos y (2.2-2.35) stays above the lowCams chest floor, so no
  auto-raise rewrote the authored framing.

HANDOVER: Camera pass done (shots only; acting/props/voice/set untouched).
Film opens on a face close, cuts on 3.0/6.5 beats, every shot moves.
Weakest point: shot 2 is still the widest framing and its face reads
small at 540x960 (fine at 1080); if Post/Shading add grain or vignette,
re-check face readability there first. Next: Environment stage.
