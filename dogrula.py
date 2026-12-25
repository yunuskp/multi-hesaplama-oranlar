"""oranlar.json denetimi. Kullanım: python3 dogrula.py [eski.json]
Eski dosya verilirse surum artışını, geçmişin korunduğunu ve değişimin makul olduğunu da denetler."""
import datetime, json, sys

def sirali(x): return all(a < b for a, b in zip(x, x[1:]))
def donem(k): return k["yil"] * 12 + k["ay"]

def denetle(j):
    h = []
    def sart(ok, m):
        if not ok: h.append(m)
    sart(set(j) == {"surum", "guncelleme", "kira", "kidemTavani", "bordro"}, "alan adları")
    sart(type(j["surum"]) is int and j["surum"] > 0, "surum")
    datetime.date.fromisoformat(j["guncelleme"])
    for ad, alan, alt, ust in (("kira", "oran", 0, 200), ("kidemTavani", "tutar", 50_000, 5_000_000)):
        l = j[ad]
        sart(l and sirali([donem(k) for k in l]), ad + " boş ya da sırasız")
        sart(all(2026 <= k["yil"] <= 2100 and 1 <= k["ay"] <= 12 and alt < k[alan] < ust for k in l), ad + " değeri")
    sart(j["bordro"] and sirali([b["yil"] for b in j["bordro"]]), "bordro boş ya da sırasız")
    for b in j["bordro"]:
        d = b["dilimler"]
        sart(20_000 < b["asgariBrut"] < 5_000_000 and b["sgkTavan"] > b["asgariBrut"], "asgari ücret / SGK tavanı")
        sart(type(b["dilimlerKesin"]) is bool, "dilimlerKesin")
        sart(len(d) >= 2 and "ust" not in d[-1] and all("ust" in x for x in d[:-1]), "son dilimde ust olmaz")
        sart(sirali([x["ust"] for x in d[:-1]]) and sirali([x["oran"] for x in d]) and all(0 < x["oran"] < 1 for x in d), "dilimler")
    return h

def karsilastir(eski, yeni):
    h = []
    if yeni["surum"] != eski["surum"] + 1: h.append("surum tam 1 artmalı")
    for ad, alan, pay in (("kira", "oran", 0.25), ("kidemTavani", "tutar", 0.6)):
        if yeni[ad][:len(eski[ad])] != eski[ad]: h.append(ad + ": eski kayıtlar değişmiş")
        for a, b in zip(yeni[ad], yeni[ad][1:]):
            if abs(b[alan] / a[alan] - 1) > pay: h.append(f"{ad}: {a[alan]} → {b[alan]} beklenmedik değişim")
    yb = {b["yil"]: b for b in yeni["bordro"]}
    for b in eski["bordro"]:
        if b["yil"] not in yb: h.append(f"bordro {b['yil']} silinmiş")
        elif b["dilimlerKesin"] and yb[b["yil"]]["dilimler"] != b["dilimler"]: h.append(f"{b['yil']} kesinleşmiş dilimler değişmiş")
    return h

yeni = json.load(open("oranlar.json", encoding="utf-8"))
hatalar = denetle(yeni) + (karsilastir(json.load(open(sys.argv[1], encoding="utf-8")), yeni) if len(sys.argv) > 1 else [])
print("\n".join(hatalar) or "Tamam")
sys.exit(bool(hatalar))
