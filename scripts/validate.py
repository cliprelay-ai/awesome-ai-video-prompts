"""Offline checks for this collection's text-only subset of the API."""
import json
import re
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://cliprelayai.com"
MODELS = {
    "seedance-2.5": ("Seedance 2.5", 4, 30, {"480p": ".086", "720p": ".18", "1080p": ".47"}),
    "kling-4.0": ("Kling 4.0", 3, 15, {"720p": ".1256", "1080p": ".188"}),
    "wan-3.0": ("Wan 3.0", 2, 30, {"480p": ".023", "720p": ".052", "1080p": ".11"}),
    "seedream-5.5": ("Seedream 5.5", 0, 0, {"2k": ".017"}),
    "nano-banana-pro": ("Nano Banana Pro", 0, 0, {"2k": ".03", "4k": ".034"}),
}
FILES = ["ecommerce-product-videos", "cinematic-short-films",
         "commercial-photography", "480p-draft-to-1080p-recipes"]
FENCE = chr(96) * 3
BLOCK = re.compile("^"+FENCE+r"json\n(.*?)\n"+FENCE+"$", re.M | re.S)
SECRET = re.compile(
    r"(?:\bsk[-_][\w-]{12,}|gh[pousr]_\w{16,}|github_pat_\w{16,}|"
    r"AIza[\w-]{30,}|(?:AKIA|ASIA)[A-Z0-9]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"bearer\s+[\w./+=-]{12,}|(?:api[_-]?key|password|secret|token)[\"']?\s*[:=]\s*[\"']?[\w./+=-]{12,}|"
    r"[A-Za-z0-9_+=]{48,})", re.I)


def check(ok, why):
    if not ok:
        raise ValueError(why)


def unique(pairs):
    result = dict(pairs)
    check(len(result) == len(pairs), "duplicate JSON key")
    return result


def money(amount):
    return "$" + format(amount.normalize(), "f")


def metadata(p, category):
    model = p["model"]
    label, low, high, rates = MODELS[model]
    video = bool(low)
    check(video == (category != 2), "wrong modality")
    count = "duration" if video else "n"
    check(set(p) == {"model", "prompt", "aspect_ratio", "resolution", count}, "unexpected fields")
    n = p[count]
    check(type(n) is int and (low <= n <= high if video else n == 1), "bad duration or count")
    ratio = p["aspect_ratio"]
    check(ratio in ({"9:16"}, {"16:9"}, {"9:16","16:9","1:1","3:4"}, {"9:16","16:9"})[category], "bad ratio")
    prompt = p["prompt"]
    check(isinstance(prompt, str) and len(prompt.split()) >= 25 and not SECRET.search(prompt), "invalid prompt")
    res = p["resolution"]
    cost = Decimal(rates[res]) * n
    size = res if video else res.upper()
    duration = f"{n} s" if video else "1 still (duration N/A)"
    meta = f"[{label}]({SITE}/models/{model}) · {ratio} · {size} · {duration} · **{money(cost)}** · [Showcases]({SITE}/showcases)"
    path = "/v1/video/generations" if video else "/v1/images/generations"
    return meta + "\n\n" + chr(96)+"POST "+path+chr(96)+"\n\n", cost


def main():
    for f in ROOT.rglob("*"):
        if ".git" in f.relative_to(ROOT).parts or not f.is_file():
            continue
        check(not SECRET.search(f.read_text("utf8")), f"possible credential in {f.name}")
    readme = (ROOT/"README.md").read_text("utf8")
    seen, models = set(), set()
    requests = 0
    check({p.stem for p in (ROOT/"prompts").glob("*.md")} == set(FILES), "unexpected collection")
    for category, name in enumerate(FILES):
        path = f"prompts/{name}.md"
        page = (ROOT/path).read_text("utf8")
        intro, *entries = page.split("\n## ")
        check(entries and FENCE not in intro, path)
        for entry in entries:
            title = entry.splitlines()[0]
            anchor = title.lower().replace(" ", "-")
            check(f"[{title}]({path}#{anchor})" in readme, "missing index entry")
            blocks = list(BLOCK.finditer(entry))
            check(len(blocks) == (2 if category == 3 else 1) and entry.count(FENCE) == 2*len(blocks), title)
            bodies, total = [], Decimal(0)
            for block in blocks:
                p = json.loads(block[1], object_pairs_hook=unique)
                meta, cost = metadata(p, category)
                check(entry[:block.start()].endswith(meta), f"metadata or price mismatch in {title}")
                check("\n> "+p["prompt"]+"\n" in entry, "display prompt mismatch")
                total += cost
                bodies.append(p)
                models.add(p["model"])
                requests += 1
            first = bodies[0]
            check(first["prompt"] not in seen, "duplicate prompt")
            seen.add(first["prompt"])
            if category == 3:
                check(first["resolution"] == "480p" and bodies[1] == dict(first, resolution="1080p"), title)
                check(f"One draft + one final = **{money(total)}**" in entry, "wrong pair total")
    check(models == set(MODELS) and len(seen) >= 30, "incomplete collection")
    print(f"PASS: {len(seen)} prompts, {requests} requests, {len(models)} models. No credential patterns found.")


if __name__ == "__main__":
    main()
