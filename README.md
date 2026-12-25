# Multi Hesaplama oranları

Multi Hesaplama iPhone uygulamasının okuduğu resmî oranlar. Kişisel bilgi içermez.

- `kira`: TÜİK 12 aylık ortalama TÜFE değişimi (yüzde), her ayın 3'ü
- `kidemTavani`: kıdem tazminatı tavanı, ocak ve temmuz
- `bordro`: asgari ücret, SGK tavanı, gelir vergisi dilimleri (`dilimlerKesin: false` ise tahmin)

Her değişiklikte `surum` bir artırılır; uygulama yalnız daha büyük sürümü kabul eder.

## Kira oranının sağlaması
TÜİK bülten sayfası otomatik okunamıyor. `python3 hesapla_kira.py`, Merkez Bankası'nın TÜFE tablosundan aynı oranı hesaplar (yuvarlama farkı birkaç yüzde bir puan). Dosyaya hesap değil, bültende yayımlanan oran yazılır.
