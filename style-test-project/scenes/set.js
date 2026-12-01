// Style-test set: the engine kit set 'bread_corner' (world/sets.js), wrapped in an own
// set module so the post pass can hook in (references/post.md: post needs scenes/set.js
// with a light rig; a kit set is wrapped first). No custom geometry.
// Environment verification 2026-12-01: stills env-t0.1.png / env-t7.png reviewed;
// depth layers + keep-clear recorded in blender/set-measure.json and blender/keep_clear.json.
// The kit geometry keeps its own sun shader; the rig below feeds the post pipeline
// (light in the air, particle light) with the same sun the kit uses (world/sets.js SUN_DIR).
import { createLightRig } from '../world/look/lights.js';
import { createPost } from '../world/look/post.js';
import { createRigShade } from '../world/look/rigshade.js';

export const SET = { set: 'own' };

// ---- the lights of the one place, as data (world/look/lights.js). Colours are linear.
const PLACES = {
  corner: { sky: [.52, .58, .66], ground: [.22, .19, .15], fog: { color: '#e6ddca', density: .004 },
    lights: [
      { id: 'sun', kind: 'sun', dir: [-.5, .74, .45], color: [1.0, .93, .8], power: 1.0, wrap: .25 },   // the kit's sun: behind-left of a camera looking down -Z
    ] },
};

export async function buildSet(THREE, scene, opts, kit) {     // opts = world.setOpts
  const base = kit('bread_corner', opts);
  const rig = createLightRig(THREE, PLACES);
  const look = opts.post ? createPost(THREE, rig, opts.post) : undefined;              // the post pass
  if (look && opts.post.shade) look.shading = createRigShade(THREE, rig, opts.post.shade);   // the shading pass: only a film that asks
  return { ...base, rig, look,
           update(t) { base.update?.(t); rig.update(t); } };    // update: pure in t
}
