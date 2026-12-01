#!/usr/bin/env python3
"""Fleet shard worker: render frames [from..to] of a Creatorize film.

Env: TEMPLATE_DIR (cartoon template root), PROJECT_DIR (project root served
under /project/), CHROMIUM_PATH (default /usr/bin/google-chrome).
"""
from __future__ import annotations

import argparse
import base64
import mimetypes
import os
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

from playwright.sync_api import sync_playwright

TEMPLATE = Path(os.environ["TEMPLATE_DIR"]).resolve()
PROJECT = Path(os.environ["PROJECT_DIR"]).resolve()
HARNESS_HTML = (Path(__file__).parent / "harness.html").read_bytes()
CHROMIUM = os.environ.get("CHROMIUM_PATH", "/usr/bin/google-chrome")
ORIGIN = "http://creatorize.local"


def serve(route, target: Path, head: bool):
    if head:
        route.fulfill(status=200 if target.is_file() else 404, body=b"")
        return
    if not target.is_file():
        route.fulfill(status=404, body=b"not found")
        return
    ctype = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
    if target.suffix in (".js", ".mjs"):
        ctype = "text/javascript; charset=utf-8"
    elif target.suffix == ".json":
        ctype = "application/json; charset=utf-8"
    route.fulfill(status=200, content_type=ctype, body=target.read_bytes())


def router(route):
    req = route.request
    path = unquote(urlparse(req.url).path)
    head = req.method == "HEAD"
    if path in ("/harness.html", "/"):
        route.fulfill(status=200, body=b"" if head else HARNESS_HTML,
                      content_type="text/html; charset=utf-8")
        return
    if path.startswith("/project/"):
        target = (PROJECT / path[len("/project/"):]).resolve()
        if PROJECT not in target.parents and target != PROJECT:
            route.fulfill(status=403, body=b"forbidden")
            return
        serve(route, target, head)
        return
    target = (TEMPLATE / path.lstrip("/")).resolve()
    if TEMPLATE not in target.parents and target != TEMPLATE:
        route.fulfill(status=403, body=b"forbidden")
        return
    serve(route, target, head)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="frm", type=int, required=True)
    ap.add_argument("--to", type=int, required=True)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--w", default="1080")
    ap.add_argument("--h", default="1920")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--timeout", type=int, default=600)
    args = ap.parse_args()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    url = f"{ORIGIN}/harness.html?project=project/&film=scenes/film.js&t=0&w={args.w}&h={args.h}"
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROMIUM,
                                    args=["--no-sandbox", "--use-gl=swiftshader"])
        page = browser.new_page()
        page.route("**/*", router)
        page.goto(url)
        page.wait_for_function("window.__done === true", timeout=args.timeout * 1000)
        err = page.evaluate("window.__error")
        if err:
            print("HARNESS ERROR:", str(err)[:2000])
            return 1
        info = page.evaluate("window.__info")
        print("INFO dur=", info.get("dur"), "N=", info.get("N"), flush=True)
        for frame in range(args.frm, args.to + 1):
            t = frame / args.fps
            data_url = page.evaluate(
                """async (t) => { const F = window.__F; await F.frame(t);
                                  return F.still(t, 'image/png'); }""", t)
            png = base64.b64decode(data_url.split(",", 1)[1])
            (outdir / f"f{frame:04d}.png").write_bytes(png)
            print(f"frame {frame} {len(png)}B", flush=True)
        browser.close()
    print("SHARD DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
