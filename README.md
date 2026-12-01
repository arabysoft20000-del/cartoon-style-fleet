# Cartoon Style Fleet — Clean Creatorize Baseline

This repository has been rebuilt from a clean tree using the owner's approved Creatorize archive as the sole source. It is a **template/specification baseline**, not the Creatorize desktop application or an executable render pipeline.

## Included

- The 52 approved top-level cartoon character specs, copied byte-for-byte to `resources/templates/cartoon/specs/`.
- `pipeline/stages.json`, recording the original five-stage order and the source step paths.
- `scripts/verify_template.py`, a dependency-free integrity check for the exact spec set, JSON validity, checksums, and stage order.

The original Creatorize application bundle, other templates, old repository code/assets/workflows, example films, project media, generated outputs, dependency bundles, and credentials are intentionally excluded.

## Required stage order

1. **Build** — establish the film, characters, acting, set, and first camera.
2. **Camera angles** — develop the film's camera while keeping the prior acting and set intact.
3. **Environment overhaul** — build and enrich the set. Blender 5.2.3 belongs only to this stage; it must not be used to rebuild characters.
4. **Add post processing** — apply the per-place haze, depth of field, particles, bloom, grade, and vignette.
5. **Shading pass** — refine character and prop lighting/shadows without redrawing character identity.

Do not reorder or skip these stages. The canonical source step paths are recorded in `pipeline/stages.json`.

## Execution status and limits

This repository does not contain a local stage-tool implementation, Muse adapter, or renderer. The latest supplied reinspection log reports `CZ_MCP_URL` is not set, no stage tool implementations were found, and `stage.inspect build` remains `PENDING` with `executed=false` and no artifacts present. Therefore **no Creatorize style render is claimed or included**. The five stages can only be run after a verified host-side Creatorize/Muse adapter is available.

## Verify the clean baseline

From the repository root:

```bash
python3 scripts/verify_template.py
```

The repository remains public. Its contents are limited to the approved specs and the new stage-order/verification scaffold; no license grant is added by this repository.
