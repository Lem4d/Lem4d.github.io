#!/usr/bin/env python3
"""Met à jour stats.json : GitHub (API), YesWeHack (HTML), Root-Me (si accessible)."""
import json, os, re, sys, datetime, urllib.request

USER = "Lem4d"
UA = {"User-Agent": "Mozilla/5.0 (compatible; portfolio-stats/1.0)"}

def get(url, headers=None, timeout=25):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "ignore")

def github():
    tok = os.environ.get("GITHUB_TOKEN")
    hdrs = {"Authorization": "Bearer " + tok} if tok else {}
    u = json.loads(get("https://api.github.com/users/" + USER, hdrs))
    repos = json.loads(get("https://api.github.com/users/" + USER + "/repos?per_page=100", hdrs))
    stars = sum(r.get("stargazers_count", 0) for r in repos if not r.get("fork"))
    return {"public_repos": u["public_repos"], "followers": u["followers"], "stars": stars}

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

def main():
    path = "stats.json"
    try:
        prev = json.load(open(path, encoding="utf-8"))
    except Exception:
        prev = {"sources": {}}
    now = datetime.datetime.utcnow().replace(microsecond=0).isoformat() + "Z"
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
    print("stats.json écrit")

if __name__ == "__main__":
    main()
