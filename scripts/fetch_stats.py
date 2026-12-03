#!/usr/bin/env python3
"""Met à jour stats.json et le badge « dernier commit ».

Sources : GitHub (API), YesWeHack (HTML), Root-Me (si accessible).
Le badge badges/dernier-commit.svg est généré en français, en majuscules.
"""
import json, os, re, sys, datetime, urllib.request

USER = "Lem4d"
REPO = "Lem4d.github.io"
UA = {"User-Agent": "Mozilla/5.0 (compatible; portfolio-stats/1.1)"}
MOIS = ["JANV.", "FÉVR.", "MARS", "AVR.", "MAI", "JUIN",
        "JUIL.", "AOÛT", "SEPT.", "OCT.", "NOV.", "DÉC."]


def get(url, headers=None, timeout=25):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "ignore")


def gh_headers():
    tok = os.environ.get("GITHUB_TOKEN")
    return {"Authorization": "Bearer " + tok} if tok else {}


def github():
    u = json.loads(get("https://api.github.com/users/" + USER, gh_headers()))
    repos = json.loads(get("https://api.github.com/users/" + USER + "/repos?per_page=100", gh_headers()))
    stars = sum(r.get("stargazers_count", 0) for r in repos if not r.get("fork"))
    return {"public_repos": u["public_repos"], "followers": u["followers"], "stars": stars}


def last_commit_date():
    """Dernier commit qui touche index.html (pas les mises à jour de stats)."""
    data = json.loads(get(
        "https://api.github.com/repos/%s/%s/commits?path=index.html&per_page=1" % (USER, REPO),
        gh_headers()))
    return data[0]["commit"]["committer"]["date"]


def yeswehack():
    h = get("https://yeswehack.com/hunters/lem4d")
    def m(name):
        x = re.search(r'id="%s"[^>]*>.*?class="value">\s*([0-9]+)' % name, h, re.S)
        return int(x.group(1)) if x else None
    out = {"reports": m("reports"), "points": m("points"), "rank": m("rank")}
    if None in out.values():
        raise RuntimeError("metrics introuvables")
    return out


def rootme():
    h = get("https://www.root-me.org/Lem4d")
    low = h.lower()
    if "not a bot" in low or "access denied" in low:
        raise RuntimeError("Anubis bloque le robot")
    text = re.sub(r"<[^>]+>", " ", h)
    text = re.sub(r"\s+", " ", text)
    def num(label):
        x = re.search(r"([0-9][0-9 ]{0,8})\s*" + label, text, re.I)
        return int(x.group(1).replace(" ", "")) if x else None
    out = {"points": num("Points"), "challenges": num("Challenges"), "rank": num("Place")}
    if None in out.values():
        raise RuntimeError("valeurs introuvables")
    return out


def badge_svg(label, value, color="#7dd3fc", text_color="#06121c"):
    """Badge type shields, flat-square, texte en majuscules."""
    cw = 7.9
    lw = round(len(label) * cw) + 16
    vw = round(len(value) * cw) + 16
    total = lw + vw
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="20" role="img" '
        'aria-label="%s : %s">\n'
        '<rect width="%d" height="20" rx="3" fill="#3d3a39"/>\n'
        '<rect x="%d" width="%d" height="20" rx="3" fill="%s"/>\n'
        '<rect x="%d" width="4" height="20" fill="%s"/>\n'
        '<g font-family="Verdana,DejaVu Sans,sans-serif" font-size="11" font-weight="bold" '
        'text-anchor="middle">\n'
        '<text x="%.1f" y="14" fill="#ffffff">%s</text>\n'
        '<text x="%.1f" y="14" fill="%s">%s</text>\n'
        '</g>\n</svg>\n'
    ) % (total, label, value, total, lw, vw, color, lw, color,
         lw / 2.0, label, lw + vw / 2.0, text_color, value)


def fr_date(iso):
    d = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return "%02d %s %d" % (d.day, MOIS[d.month - 1], d.year)


def main():
    path = "stats.json"
    try:
        prev = json.load(open(path, encoding="utf-8"))
    except Exception:
        prev = {"sources": {}}
    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    src = prev.get("sources", {})

    for name, fn in (("github", github), ("yeswehack", yeswehack), ("rootme", rootme)):
        try:
            src[name] = {"updated": now, **fn()}
            print(name, "ok", src[name])
        except Exception as e:
            print(name, "échec:", e, file=sys.stderr)
            if name not in src:
                src[name] = {"updated": None}

    prev.update({"updated": now, "sources": src})
    open(path, "w", encoding="utf-8").write(json.dumps(prev, ensure_ascii=False, indent=2) + "\n")

    try:
        iso = last_commit_date()
        os.makedirs("badges", exist_ok=True)
        open("badges/dernier-commit.svg", "w", encoding="utf-8").write(
            badge_svg("DERNIER COMMIT", fr_date(iso).upper()))
        print("badge ok", fr_date(iso))
    except Exception as e:
        print("badge échec:", e, file=sys.stderr)

    print("stats.json écrit")


if __name__ == "__main__":
    main()
