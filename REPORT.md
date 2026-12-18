# Həftə 1 — fərdi laboratoriya hesabatı
**Zinyət Əliyeva | M2026201182 | M656a4**

Müəllimin dəyişdirilməmiş generatoru `python gen_w1.py 2026201182` ilə 1,160,258 satış sətri yaradıldı. Orijinal CSV 49.33 MB-dır (başlıqla 1,160,259 sətir). Python 3.12.16; Linux-6.18.64-x86_64-with-glibc2.41. Ölçmələr ChatGPT Linux icra mühitində aparılıb, tələbənin şəxsi kompüterində deyil.

## Formatlar (hər vaxt 3 ölçmənin ortası; MB = 1 000 000 bayt)
| Format | Ölçü (MB) | Yazma (s) | Tam oxuma (s) | amount oxuma (s) |
|---|---:|---:|---:|---:|
| CSV | 48.17 | 1.2677 | 0.0797 | 0.0160 |
| JSON Lines | 106.75 | 1.5981 | 0.1126 | 0.0738 |
| Parquet snappy | 9.57 | 0.1632 | 0.0294 | 0.0046 |
| Parquet zstd | 5.96 | 0.1903 | 0.0183 | 0.0058 |
ZSTD ən kiçik fayldır: CSV-nin 12.4%-i; tam oxumada 0.0183 s. Tək amount üçün Snappy 0.0046 s ilə bu ölçmədə daha sürətlidir. CSV cədvəlində eyni xam sətirlərin LF ilə təkrar yazılması ölçülüb; orijinal CRLF faylı yuxarıda göstərilib. JSONL və Parquet-də məbləğ normallaşdırılıb. JSONL və CSV tək sütun üçün də bütün sətri skan edir; Parquet lazımi sütunu seçir. Ölçülər keşdən və avadanlıqdan asılıdır.

## Kateqoriya × mağaza aqreqasiyası
| Üsul | Vaxt (s) | Pik RSS (MiB) |
|---|---:|---:|
| generator | 2.288 | 10.75 |
| pandas | 1.423 | 158.23 |
| duckdb | 0.454 | 228.68 |
Generatorun ayrıca tracemalloc piki 72.27 KiB-dır. RSS psutil ilə 10 ms intervalla ölçülür və kitabxanaları da əhatə edir. Üç üsulun 24 qrup üzrə nəticəsi qəpiyinə qədər eynidir; cəm 38,434,923.99 AZN.

CSV-də `"Bakı, Nərimanov"` sitata alınır, csv.DictReader və digər düzgün CSV oxuyucuları onu bir sütun sayır. 3,395 məbləğdə onluq vergül nöqtəyə dəyişdirildi; 0 sətir atıldı. Bərpa olunmuş məbləğ cəmi 112,298.28 AZN-dir; həmin sətirləri atmaq ümumi cəmi 0.292% azaldardı.

Yoxlamalar: wc -l/head/du ilə 1,160,259 başlıq daxil fiziki sətir və fayl ölçüsü təsdiqləndi; ParquetFile.metadata hər iki faylda 2 row group və fərqli compression kodeklərini göstərdi.

Xam ölçmələr: [lab1_metrics.json](evidence/lab1_metrics.json); 24 qrup: [category_store_totals.csv](evidence/category_store_totals.csv). Şəxsi kompüterdə nəticələri yenidən ölç və terminal ekran görüntüsünü əlavə et.
