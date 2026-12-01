#!/usr/bin/env python3
"""Verify the clean Creatorize cartoon template baseline; performs no rendering."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SPECS = ROOT / "resources/templates/cartoon/specs"
MANIFEST = ROOT / "pipeline/stages.json"
EXPECTED_STAGES = [
    ("build", "Build"),
    ("camera", "Camera angles"),
    ("environment", "Environment overhaul"),
    ("post", "Add post processing"),
    ("shading", "Shading pass"),
]
EXPECTED_SPECS = {
    "blind2_ines.json", "blind2_theo.json", "blind3_felix.json", "blind3_nora.json",
    "blind3_okafor.json", "blind4_rosa.json", "blind4_sam.json", "blind5_lena.json",
    "blind5_mo.json", "blind6_bea.json", "blind6_otto.json", "blind_dot.json",
    "blind_gus.json", "boss.json", "bouncer.json", "br_guy.json", "br_lena.json",
    "br_maya.json", "br_w1.json", "br_w2.json", "br_w3.json", "br_w4.json",
    "chef.json", "docs4_rider.json", "dotty.json", "engineer.json", "farmer.json",
    "greta.json", "inspector.json", "mara.json", "nurse.json", "passenger.json",
    "pip.json", "postman.json", "proof_june.json", "proof_ray.json", "ruby.json",
    "s4_big.json", "s4_chief.json", "s4_cook.json", "s4_diver1.json",
    "s4_diver2.json", "s4_kid.json", "s4_lt.json", "s4_navy.json",
    "s4_skipper.json", "s4_smuggler.json", "s4_wire.json", "teen.json",
    "townsperson.json", "tycoon.json", "walter.json",
}


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    actual_specs = {p.name for p in SPECS.glob("*.json") if p.is_file()}
    if actual_specs != EXPECTED_SPECS:
        missing = sorted(EXPECTED_SPECS - actual_specs)
        extra = sorted(actual_specs - EXPECTED_SPECS)
        fail(f"spec set mismatch; missing={missing}; extra={extra}")

    for name in sorted(EXPECTED_SPECS):
        try:
            json.loads((SPECS / name).read_text(encoding="utf-8"))
        except Exception as exc:
            fail(f"invalid JSON in {name}: {exc}")

    checksum_file = SPECS / "SHA256SUMS"
    expected_hashes: dict[str, str] = {}
    for line in checksum_file.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split(None, 1)
        expected_hashes[name.strip()] = digest
    if set(expected_hashes) != EXPECTED_SPECS:
        fail("SHA256SUMS does not contain exactly the 52 expected spec names")
    for name, expected in expected_hashes.items():
        actual = hashlib.sha256((SPECS / name).read_bytes()).hexdigest()
        if actual != expected:
            fail(f"checksum mismatch for {name}")

    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    stages = data.get("stages", [])
    actual_stages = [(stage.get("id"), stage.get("name")) for stage in stages]
    if actual_stages != EXPECTED_STAGES:
        fail(f"stage order mismatch: {actual_stages!r}")
    if [stage.get("order") for stage in stages] != [1, 2, 3, 4, 5]:
        fail("stage order numbers must be 1 through 5")
    if data.get("execution", {}).get("render_claimed") is not False:
        fail("manifest must not claim that a render was completed")

    print("PASS: 52 approved specs are present, valid, and checksum-verified.")
    print("PASS: the five stages are in the approved order; no render is claimed.")


if __name__ == "__main__":
    main()
