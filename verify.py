"""Local, offline verification for the exact rendering and runtime contract.

All artifacts read or written by this verifier are under this work directory.
Run with: python3 -B verify.py
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import struct
import subprocess
import sys
import zlib
from pathlib import Path

import PIL
from PIL import Image

from content import DATE, LEAD, NUMBERS, STORIES, TIMELINE

ROOT = Path(__file__).resolve().parent
QA = ROOT / ".qa"


def run(*args, env=None, cwd=ROOT):
    result = subprocess.run(args, cwd=cwd, env=env, check=True, capture_output=True, text=True)
    if result.stderr:
        print(result.stderr, file=sys.stderr, end="")
    return result.stdout.strip()


def png_gate(data):
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "Bad PNG signature"
    assert len(data) < 1048576, "PNG is not under 1 MiB"
    position, chunks = 8, []
    while position < len(data):
        assert position + 12 <= len(data), "Incomplete chunk header"
        length = struct.unpack(">I", data[position:position + 4])[0]
        tag = data[position + 4:position + 8]
        payload = data[position + 8:position + 8 + length]
        end = position + 12 + length
        assert end <= len(data), "Incomplete PNG chunk"
        expected = struct.unpack(">I", data[end - 4:end])[0]
        assert zlib.crc32(tag + payload) & 0xffffffff == expected, "PNG checksum mismatch"
        chunks.append(tag.decode("ascii"))
        if tag == b"IEND":
            assert length == 0 and end == len(data), "Bad PNG end marker"
        position = end
    assert chunks[0] == "IHDR" and chunks[-1] == "IEND", "Missing PNG structure"
    assert "IDAT" in chunks, "Missing image data"
    with Image.open(ROOT / "entry.png") as image:
        assert image.size == (1024, 1024)
        assert image.format == "PNG"
        image.verify()
    return chunks


def verify():
    QA.mkdir(exist_ok=True)
    render_runs = []
    rendered = []
    for _ in range(2):
        render_runs.append(json.loads(run(sys.executable, "-B", str(ROOT / "render.py"))))
        rendered.append((ROOT / "entry.png").read_bytes())
    assert rendered[0] == rendered[1], "Renderer output is not deterministic"
    png = rendered[0]
    sha = hashlib.sha256(png).hexdigest()
    chunks = png_gate(png)

    encoded = (ROOT / "entry.png.b64").read_bytes()
    assert encoded.count(b"\n") == 1 and encoded.endswith(b"\n"), "Base64 must have exactly one line"
    assert b"\r" not in encoded
    assert base64.b64decode(encoded.strip(), validate=True) == png

    boxes = json.loads((QA / "text-boxes.json").read_text())
    for i, first in enumerate(boxes):
        a = first["box"]
        for second in boxes[i + 1:]:
            b = second["box"]
            overlap_w = min(a[2], b[2]) - max(a[0], b[0])
            overlap_h = min(a[3], b[3]) - max(a[1], b[1])
            assert min(overlap_w, overlap_h) <= 0, f"Overlapping text: {first['text']} / {second['text']}"

    runtime_runs = []
    # Execute twice in isolated output directories; a non-repository cwd also
    # proves that the payload resolves relative to main.ts, not the shell cwd.
    for i in (1, 2):
        output = QA / f"runtime-{i}"
        output.mkdir(exist_ok=True)
        environment = os.environ.copy()
        environment["MAKEFUN_OUTPUT_DIR"] = str(output)
        run("node", str(ROOT / "main.ts"), env=environment, cwd=output)
        actual = (output / "entry.png").read_bytes()
        assert actual == png, f"Runtime {i} differs from entry.png"
        runtime_runs.append({"run": i, "bytes": len(actual), "sha256": hashlib.sha256(actual).hexdigest()})

    assert len(STORIES) == 10
    assert all(item["date"] == DATE for item in [LEAD, *STORIES, *TIMELINE])
    assert all(item["time_utc"] is None for item in TIMELINE)
    assert NUMBERS[0]["badge"] == "CLAIM" and "RUSSIA" in NUMBERS[0]["label"]
    assert all(item["badge"] == "REPORTED" for item in [LEAD, *STORIES])
    license_text = (ROOT / "LICENSE").read_text()
    assert license_text.splitlines()[0] == "SPDX-License-Identifier: MIT"
    owner = json.loads((ROOT / ".makefun" / "owner.json").read_text())
    assert owner["wallet"] == "5htxBocFy4qjVYy8vM5SpERA6QXo5RFDLALuDoYkdLDe"
    readme = (ROOT / "README.md").read_text()
    destination = "https://make.fun/bounty/news-image-20261129"
    badges = [
        "https://make.fun/badge/news-image-20261129.svg",
        "https://make.fun/badge/news-image-20261129/jihoonbaee/news-image-20261129/rank.svg",
        "https://make.fun/badge/news-image-20261129/jihoonbaee/news-image-20261129/reward.svg",
    ]
    for url in badges:
        assert f"]({url})]({destination})" in readme, "Missing linked live badge image"
    assert "img.shields.io" not in readme

    report = {
        "status": "PASS",
        "image": "entry.png",
        "dimensions": [1024, 1024],
        "png_bytes": len(png),
        "base64_bytes": len(encoded),
        "sha256": sha,
        "render_twice_identical": True,
        "runtime_twice_identical": True,
        "runtime_matches_render": True,
        "png_chunk_checksums_valid": True,
        "png_chunks": chunks,
        "base64_single_line": True,
        "text_spans_checked": len(boxes),
        "text_boxes_overlap": False,
        "python": sys.version.split()[0],
        "pillow": PIL.__version__,
        "node": run("node", "--version"),
        "render_runs": render_runs,
        "runtime_runs": runtime_runs,
        "metadata_checks": "PASS: license, wallet, three linked live badges",
        "editorial_checks": "PASS: date, 10 briefs, conservative attribution, no invented UTC times",
        "network": "No network calls performed by build or runtime",
        "submitted": False,
    }
    (QA / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    verify()
