"""Render the optional README demo from real local CLI calls (Pillow needed).

From the repo: python examples/demo/render_demo.py
It uses a disposable sample app and ledger; it does not test any production system.
"""
import os
import shlex
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[2]
LEDGER = ("-m", "finishbench", "--ledger", "demo.json")
ENV = {**os.environ, "PYTHONPATH": str(ROOT), "PYTHONDONTWRITEBYTECODE": "1",
       "PYTHONIOENCODING": "utf-8"}
DURATIONS = (5700, 6100, 5700, 7400)
SIZE = (1440, 790)
TERM = (68, 260, 1372, 698)
FIXTURE = '''import json
import sys
from pathlib import Path

revision = sys.argv[1]
artifact = json.loads(Path(f"settings-{revision}.json").read_text(encoding="utf-8"))
if artifact["revision"] != revision:
    raise SystemExit("Incorrect fixture revision")
setting = "enabled" if artifact["auto_save"] else "disabled"
print(f"auto-save={setting} | {artifact['revision']}")
'''


def call(cwd, expected, *args):
    proc = subprocess.run([sys.executable, *args], cwd=cwd, env=ENV, capture_output=True,
                          text=True, encoding="utf-8", timeout=10, check=False)
    if proc.returncode != expected:
        raise RuntimeError(f"expected {expected}, got {proc.returncode}: {proc.stderr or proc.stdout}")
    return shlex.join(("python", *args)), (proc.stdout or proc.stderr).strip()


def capture(cwd):
    (cwd / "settings_fixture.py").write_text(FIXTURE, encoding="utf-8")
    call(cwd, 0, *LEDGER, "start", "--goal", "Keep auto-save enabled",
         "--scope", "Only the disposable settings CLI", "--accept", "settings-cli reports auto-save=enabled",
         "--stop", "Stop before changing a real deployment")

    def see(rev, key):
        p = cwd / f"settings-{rev}.json"
        p.write_text('{"revision":"' + rev + '","auto_save":true}', encoding="utf-8")
        sample = call(cwd, 0, "settings_fixture.py", rev)
        expected = f"auto-save=enabled | {rev}"
        if sample[1] != expected:
            raise RuntimeError(f"fixture did not report its expected setting: {sample[1]}")
        (cwd / f"{key}.log").write_text(sample[1] + "\n", encoding="utf-8")
        recorded = call(cwd, 0, *LEDGER, "record", "--id", key, "--run", rev + "-qa",
                        "--revision", rev, "--entrypoint", "settings-cli", "--origin", "actual",
                        "--outcome", "observed", "--observer", "fixture", "--trace", key + ".log")
        return sample, recorded

    def check(key, expected):
        # Keep each receipt's genuine run ID so the stale attempt fails for
        # the revision, rather than for a different run identifier.
        run = ("build-41" if key == "old" else "build-42") + "-qa"
        return call(cwd, expected, *LEDGER, "verify", "--evidence", key, "--run", run,
                    "--revision", "build-42", "--entrypoint", "settings-cli")

    old = see("build-41", "old")
    stale = check("old", 1)
    current = see("build-42", "new")
    valid = check("new", 0)
    if not stale[1].startswith("Not eligible: revision mismatch: recorded build-41, required build-42"):
        raise RuntimeError("The stale check failed for an unexpected reason")
    if not valid[1].startswith("Eligible: new for criterion: settings-cli reports auto-save=enabled"):
        raise RuntimeError("The matching check returned unexpected output")
    print(f"stale exit 1: {stale[1]}")
    print(f"matching exit 0: {valid[1]}")
    return old, stale, current, valid


def font(size, windows, linux):
    sources = (Path(os.environ.get("WINDIR", "/no-windows")) / "Fonts" / windows,
               Path("/usr/share/fonts/truetype/dejavu") / linux)
    for path in sources:
        if path.is_file():
            return ImageFont.truetype(str(path), size=size)
    return ImageFont.load_default(size=size)


def template():
    base = Image.new("RGB", SIZE, "#0e1423")
    color_field = Image.new("RGB", (100, 55))
    for y in range(55):
        for x in range(100):
            lobe = 18 * max(0, 1 - ((x - 93) / 90)**2 - ((y + 3) / 68)**2)
            color_field.putpixel((x, y), (13 + int(lobe / 3), 18 + int(lobe / 1.7), 31 + int(lobe)))
    base.paste(color_field.resize(SIZE, Image.Resampling.BICUBIC))
    d = ImageDraw.Draw(base)
    for offset, color in ((14, "#121826"), (8, "#101726"), (3, "#101827")):
        d.rounded_rectangle((TERM[0] - 3, TERM[1] + offset, TERM[2] + 3, TERM[3] + offset),
                            radius=28, fill=color)
    d.rounded_rectangle(TERM, radius=25, fill="#0b101b", outline="#384762", width=2)
    d.rounded_rectangle((TERM[0] + 2, TERM[1] + 2, TERM[2] - 2, TERM[1] + 62),
                        radius=22, fill="#182135")
    d.rectangle((TERM[0] + 2, TERM[1] + 32, TERM[2] - 2, TERM[1] + 61), fill="#182135")
    d.line((TERM[0] + 2, TERM[1] + 62, TERM[2] - 2, TERM[1] + 62), fill="#303d56", width=2)
    for i, color in enumerate(("#8e9ab7", "#667693", "#506080")):
        cx = 103 + i * 23
        d.ellipse((cx - 5, 285, cx + 5, 295), fill=color)
    return base


def lines_for(cmd, out, flavor, width):
    command = textwrap.wrap(cmd, width=width, break_long_words=False, break_on_hyphens=False)
    lines = [
        ("$ " + line if i == 0 else "  " + line, "#e6edf9", i < len(command) - 1)
        for i, line in enumerate(command)
    ]
    for i, item in enumerate(out.splitlines()):
        color = flavor if i == 0 else "#bac9e2"
        lines.extend((line, color, False) for line in textwrap.wrap(item, width=width))
    return lines


def frame(base, index, title, subtitle, label, calls, accent, code=None):
    im = base.copy()
    d = ImageDraw.Draw(im)
    face = {
        "title": font(59, "segoeuib.ttf", "DejaVuSans-Bold.ttf"),
        "brand": font(28, "segoeuib.ttf", "DejaVuSans-Bold.ttf"),
        "sub": font(30, "segoeui.ttf", "DejaVuSans.ttf"),
        "mono": font(27, "consola.ttf", "DejaVuSansMono.ttf"),
        "tag": font(22, "consolab.ttf", "DejaVuSansMono-Bold.ttf"),
    }
    d.rounded_rectangle((68, 47, 112, 91), radius=10, fill="#193e42", outline="#37696b", width=1)
    d.line([(80, 68), (87, 75), (100, 60)], fill="#a3f2cf", width=4, joint="curve")
    d.text((127, 72), "Finishbench", font=face["brand"], fill="#e7efff", anchor="lm")
    d.text((1372, 71), "CLAIMCHECK  /  LIVE CLI", font=face["tag"], fill="#aebfdf", anchor="rm")
    d.text((68, 149), title, font=face["title"], fill="#f4f7fd", anchor="lm")
    d.text((70, 211), subtitle, font=face["sub"], fill="#b6c5df", anchor="lm")
    d.text((179, 291), label, font=face["tag"], fill="#bac9e5", anchor="lm")

    if code is not None:
        d.rounded_rectangle((1228, 273, 1344, 308), radius=10, fill="#262f44", outline=accent, width=1)
        d.text((1286, 292), f"EXIT {code}", fill=accent, font=face["tag"], anchor="mm")
    y = 350
    width = min(78, int(1220 / face["mono"].getlength("M")) - 4)
    for i, (result, result_color) in enumerate(calls):
        if i:
            y += 10
        for text, color, continuation in lines_for(*result, result_color, width):
            text += " \\" if continuation else ""
            if d.textlength(text, font=face["mono"]) > 1220 or y > 674:
                raise RuntimeError("Terminal text would overflow the canvas: " + text)
            d.text((101, y), text, font=face["mono"], fill=color, anchor="lm")
            y += 40

    bars = ("RECORD", "REJECT", "RERUN", "VERIFY")
    for i, stage in enumerate(bars):
        x = 68 + i * 198
        shade = "#a0b0cd" if i != index else accent
        d.rounded_rectangle((x, 728, x + 156, 732), radius=2,
                            fill="#2d3a54" if i != index else accent)
        d.text((x, 756), f"0{i + 1}  {stage}", font=face["tag"], fill=shade, anchor="lm")
    d.text((1372, 756), "DISPOSABLE LOCAL FIXTURE", font=face["tag"], fill="#a1acc7", anchor="rm")
    return im


def main():
    with tempfile.TemporaryDirectory(prefix="finishbench-demo-") as tmp:
        old, stale, current, valid = capture(Path(tmp))
    mint, coral, blue = "#a3f2cf", "#ffb1ac", "#b5d3ff"
    base = template()
    frames = [
        frame(base, 0, "The old build passed.", "This receipt belongs to build-41.",
              "LOCAL CHECK  /  BUILD-41", [(old[0], mint), (old[1], blue)], blue),
        frame(base, 1, "Green doesn't mean current.", "Finishbench refuses to use the old receipt for build-42.",
              "VERIFY  /  STALE RECEIPT", [(stale, coral)], coral, 1),
        frame(base, 2, "Run the current build.", "Same setting, now observed in build-42.",
              "LOCAL CHECK  /  BUILD-42", [(current[0], mint), (current[1], blue)], blue),
        frame(base, 3, "The matching receipt counts.", "The recorded run, revision and entry point now match.",
              "VERIFY  /  MATCHING RECEIPT", [(valid, mint)], mint, 0),
    ]
    # One palette keeps colors consistent between cuts.
    mosaic = Image.new("RGB", (720, 395 * len(frames)))
    for i, im in enumerate(frames):
        mosaic.paste(ImageOps.contain(im, (720, 395)), (0, i * 395))
    palette = mosaic.quantize(colors=256, method=Image.Quantize.MEDIANCUT)
    frames = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in frames]
    target = ROOT / "assets" / "claimcheck-demo.gif"
    target.parent.mkdir(exist_ok=True)
    frames[0].save(target, save_all=True, append_images=frames[1:], duration=DURATIONS,
                   loop=0, disposal=1, optimize=True)
    with Image.open(target) as check:
        assert check.n_frames == len(DURATIONS) and check.size == SIZE and check.info["loop"] == 0
        measured = []
        for i in range(check.n_frames):
            check.seek(i)
            measured.append(check.info["duration"])
        assert tuple(measured) == DURATIONS, measured
    print(f"{target.name}: {SIZE[0]}x{SIZE[1]}, {sum(DURATIONS)/1000:.1f}s, "
          f"{len(DURATIONS)} cuts, {target.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
