"""Faktiki benchmark JSON-dan birsəhifəlik hesabat yaradır."""
import json
from pathlib import Path

def main():
    path = Path("evidence/lab1_metrics.json")
    m = json.loads(path.read_text(encoding="utf-8"))
    s = m["stats"]
    formats = {x["format"]: x for x in m["formats"]}
    csv, zstd, snappy = (formats[x] for x in ("CSV", "Parquet zstd", "Parquet snappy"))
    lines = [
        "# Həftə 1 — fərdi laboratoriya hesabatı",
        "**Zinyət Əliyeva | M2026201182 | M656a4**",
        "",
        f"Müəllimin dəyişdirilməmiş generatoru `python gen_w1.py 2026201182` ilə {s['rows']:,} satış sətri yaradıldı. Orijinal CSV {m['bytes'] / 1e6:.2f} MB-dır (başlıqla {s['rows']+1:,} sətir). Python {m['python']}; {m['platform']}. Ölçmələr ChatGPT Linux icra mühitində aparılıb, tələbənin şəxsi kompüterində deyil.",
        "",
        "## Formatlar (hər vaxt 3 ölçmənin ortası; MB = 1 000 000 bayt)",
        "| Format | Ölçü (MB) | Yazma (s) | Tam oxuma (s) | amount oxuma (s) |",
        "|---|---:|---:|---:|---:|",
    ]
    for f in m["formats"]:
        lines.append(f"| {f['format']} | {f['bytes']/1e6:.2f} | {f['write_s']:.4f} | {f['read_s']:.4f} | {f['amount_s']:.4f} |")
    lines += [
        f"ZSTD ən kiçik fayldır: CSV-nin {zstd['bytes']/csv['bytes']*100:.1f}%-i; tam oxumada {zstd['read_s']:.4f} s. Tək amount üçün Snappy {snappy['amount_s']:.4f} s ilə bu ölçmədə daha sürətlidir. CSV cədvəlində eyni xam sətirlərin LF ilə təkrar yazılması ölçülüb; orijinal CRLF faylı yuxarıda göstərilib. JSONL və Parquet-də məbləğ normallaşdırılıb. JSONL və CSV tək sütun üçün də bütün sətri skan edir; Parquet lazımi sütunu seçir. Ölçülər keşdən və avadanlıqdan asılıdır.",
        "",
        "## Kateqoriya × mağaza aqreqasiyası",
        "| Üsul | Vaxt (s) | Pik RSS (MiB) |",
        "|---|---:|---:|",
    ]
    for method in ["generator", "pandas", "duckdb"]:
        v=m["methods"][method]
        lines.append(f"| {method} | {v['seconds']:.3f} | {v['peak_rss_bytes']/2**20:.2f} |")
    lines += [
        f"Generatorun ayrıca tracemalloc piki {m['methods']['trace']['tracemalloc_peak_bytes']/1024:.2f} KiB-dır. RSS psutil ilə 10 ms intervalla ölçülür və kitabxanaları da əhatə edir. Üç üsulun {m['groups']} qrup üzrə nəticəsi qəpiyinə qədər eynidir; cəm {m['total_cents']/100:,.2f} AZN.",
        "",
        f'CSV-də `"Bakı, Nərimanov"` sitata alınır, csv.DictReader və digər düzgün CSV oxuyucuları onu bir sütun sayır. {s["repaired"]:,} məbləğdə onluq vergül nöqtəyə dəyişdirildi; {s["rejected"]} sətir atıldı. Bərpa olunmuş məbləğ cəmi {s["repaired_cents"]/100:,.2f} AZN-dir; həmin sətirləri atmaq ümumi cəmi {s["repaired_cents"]/m["total_cents"]*100:.3f}% azaldardı.',
        "",
        f"Yoxlamalar: wc -l/head/du ilə {s['rows']+1:,} başlıq daxil fiziki sətir və fayl ölçüsü təsdiqləndi; ParquetFile.metadata hər iki faylda {m['parquet_metadata']['zstd']['row_groups']} row group və fərqli compression kodeklərini göstərdi.",
        "",
        "Xam ölçmələr: [lab1_metrics.json](evidence/lab1_metrics.json); 24 qrup: [category_store_totals.csv](evidence/category_store_totals.csv). Şəxsi kompüterdə nəticələri yenidən ölç və terminal ekran görüntüsünü əlavə et.",
    ]
    Path("REPORT.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
if __name__ == "__main__":
    main()
