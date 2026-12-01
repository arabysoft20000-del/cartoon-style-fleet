// scenes/shade.js: what the one place of the 10s style test gets from world/look/rigshade.js.
// Plain data, passed as world.setOpts.post.shade (references/shading.md); hooked in
// scenes/set.js as look.shading = createRigShade(THREE, rig, opts.post.shade).
// One place, one light state (daylight at the bakery corner, same zone/state names as
// scenes/post.js): no states, no steps, no moods — the light never changes inside a shot,
// so nothing can flicker. Numbers start from the s4_shade "sea" bright-exterior row
// (exposure 2, hard .32, rim .4, low .66, chest .22), warmed for this corner's sun
// (rig place 'corner' in scenes/set.js: sun dir [-.5,.74,.45], colour [1,.93,.8]):
// a warm key from the sun's side, a cooler shadow side, a thin rim against the shopfront,
// and a high floor so the white face never goes to mud under the post grade (gamma 1.06).
export const makeShade = () => ({
  zones: { corner: [0, 0] },              // where the place stands (its rig place has the same name)
  places: {
    // ---- a bright bakery corner by day: warm sun key from behind-left, sky fill from
    //      the front, soft drawn shadow, the head's shadow resting lightly on the chest
    corner: {
      exposure: 1.7, sat: .9, keyTint: [1.02, 1, .93], hard: .34, front: .12,
      rim: .45, rimFill: .25, low: .68, chest: .2,
      floor: [.8, .79, .76], keyMin: [.96, .95, .92],
      aerial: { color: [.62, .58, .5], density: .004, max: .18 },
    },
  },
});
