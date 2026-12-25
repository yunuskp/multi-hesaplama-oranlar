"""TCMB'nin TÜFE tablosundan 12 aylık ortalamalara göre değişimi hesaplar.
Kullanım: python3 hesapla_kira.py [YYYY-AA]   (verinin ait olduğu ay; boşsa son ay)
Yalnız sağlama içindir: sonuç, bültendeki oranla en çok 0,05 puan farklı olmalı."""
import html, re, sys, urllib.request

ADRES = "https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Istatistikler/Enflasyon+Verileri/Tuketici+Fiyatlari"

def tablo():
    istek = urllib.request.Request(ADRES, headers={"User-Agent": "Mozilla/5.0"})
    sayfa = urllib.request.urlopen(istek, timeout=30).read().decode("utf-8", "replace")
    metin = html.unescape(re.sub(r"<[^>]+>", " ", sayfa))
    satirlar = re.findall(r"\b(\d{2})-(\d{4})\s+(-?\d+[.,]\d+)\s+(-?\d+[.,]\d+)", metin)
    return {(int(y), int(a)): (float(yil.replace(",", ".")), float(ay.replace(",", "."))) for a, y, yil, ay in satirlar}

def hesapla(t, son):
    # Endeks aylık değişimlerden geriye doğru kurulur; 24 ay gerekir
    y, a = son
    endeks, deger = [], 100.0
    for _ in range(24):
        endeks.append(deger)
        deger /= 1 + t[(y, a)][1] / 100
        y, a = (y, a - 1) if a > 1 else (y - 1, 12)
    return (sum(endeks[:12]) / sum(endeks[12:]) - 1) * 100

if __name__ == "__main__":
    t = tablo()
    if not t:
        sys.exit("Tablo okunamadı")
    son = tuple(map(int, sys.argv[1].split("-"))) if len(sys.argv) > 1 else max(t)
    print(f"{son[0]}-{son[1]:02d}: 12 aylık ortalama %{hesapla(t, son):.2f}, yıllık %{t[son][0]:.2f}, aylık %{t[son][1]:.2f}")
