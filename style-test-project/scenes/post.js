// scenes/post.js: what the one place of the 10s style test gets from world/look/post.js.
// Plain data, passed as world.setOpts.post (references/post.md). One place, one light
// state (daylight at the bakery corner), so one look for the whole film.
// Numbers start from the quality-bar "bright exterior by day" row (density .0055 from
// 8 D out, far 70-90, aperture 9 / nearK .22, pollen size ~.010, gamma 1.10,
// saturation 1.28, vignette), tuned gentler for this test: a warm lift that keeps
// teen's white face and spec colours true.
export const makePost = () => ({
  quality: 'auto', maxBlur: 26, blend: .14,
  zones: { corner: [0, 0] },              // where the place stands (its rig place has the same name)
  focus: [[0, 99, 'teen']],               // the story looks at teen in every shot
  places: {
    // ---- a bright bakery corner by day: distance haze so the shopfront melts a little,
    //      the wall behind the face soft, pollen drifting in the sun, a warm grade
    corner: {
      air: { density: .0055, start: [8, 30], far: 80, color: [.36, .32, .26], lights: .08, g: .4 },
      dof: { aperture: 9, nearK: .22, dead: .4 }, bloom: { k: .1, thr: 1.05 },
      grade: { gamma: 1.06, contrast: 1.04, saturation: 1.16, gr: 1.03, gb: .97, vignette: Math.PI / 6 },
      particles: [
        // pollen on a light breeze: slow, warm, faded before it can cross the face
        { mode: 'box', count: 450, box: [18, 7, 22], vel: [-.18, .03, .06], velVar: [.08, .04, .08], sway: .18, swaySpeed: .25, size: .010, sizeVar: 1.3, color: [1, .9, .7], alpha: .75, lit: 1.2, ambient: .03, twinkle: .5, nearFade: [1.2, 3], farFade: .02 },
      ],
    },
  },
});
