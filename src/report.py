"""Generate an Azerbaijani report only from measured benchmark results."""
from pathlib import Path
import argparse
import json

LABELS = {
    "generator_csv": "Saf Python generatoru (CSV)",
    "pandas_chunk_csv": "pandas chunk (CSV)",
    "duckdb_csv": "DuckDB SQL (CSV)",
    "pandas_chunk_jsonl": "pandas chunk (JSONL)",
    "parquet_batches": "Parquet column batch",
}


def build_report(evidence):
    path = Path(evidence) / "benchmark.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if not data["same_result"]:
        raise ValueError("Benchmark methods disagree")
    sizes = data["sizes_bytes"]
    lines = [
        "# Laboratoriya 1 — Real icra nəticələri",
        "**Tələbə:** Zinyət Əliyeva | **ID:** M2026201182 | **Qrup:** M656a4",
        "## Sınaq mühiti və məlumat",
        f"- Python: {data['python']}; sistem: {data['platform']}.",
        f"- Sintetik sifarişlər: {data['rows']:,}; chunk: {data['chunk_size']:,}; seed: {data['seed']}.",
        "- Məbləğ qəpiklə tam ədəd kimi saxlanılır, hesablama zamanı yuvarlaqlaşdırma xətası yaranmır.",
        "- JSON formatı NDJSON/JSON Lines-dır: hər sətir müstəqil JSON obyektidir.",
        "",
        "## Formatların faktiki fayl ölçüsü",
        "| Format | Bayt | MiB |",
        "|---|---:|---:|",
        *[f"| {name.upper()} | {size:,} | {size / 1024**2:.2f} |" for name,size in sizes.items()],
        "",
        f"Parquet faylı CSV-nin {sizes['parquet']/sizes['csv']*100:.1f}%-i həcmindədir; sıxışdırma ZSTD-dir.",
        "",
        "## Eyni aqreqasiya üçün icra vaxtı və yaddaş",
        "| Üsul | Vaxt (s) | Pik RSS (MiB) | RSS artımı (MiB) |",
        "|---|---:|---:|---:|",
    ]
    for row in data["methods"]:
        lines.append(f"| {LABELS[row['method']]} | {row['seconds']:.3f} | {row['rss_peak_mib']:.2f} | {row['rss_growth_mib']:.2f} |")
    lines += [
        "",
        "Hər üsul ayrıca Python prosesində icra edilib. Vaxtı perf_counter, yaddaşı psutil ilə 10 ms intervalla nümunələnən RSS ölçür. Pik RSS-ə interpreter və kitabxana yüklənməsi də daxildir; qısa piklər nümunələr arasında qala bilər. Nəticələr hardware, cache, sıxışdırma və digər amillərə görə dəyişə bilər.",
        "",
        "CSV və Parquet variantlarında yalnız aqreqasiya üçün lazım olan sütunlar seçilir; JSONL sətir obyektlərini oxuyur. Bu, formatların praktik analitik iş yükü müqayisəsidir.",
        "",
        "## Şəhərlər üzrə uğurlu sifarişlər",
        "| Şəhər | Sifariş sayı | Cəm (AZN) | Orta (AZN) |",
        "|---|---:|---:|---:|",
    ]
    for city,(count,amount) in sorted(data["totals"].items()):
        lines.append(f"| {city} | {count:,} | {amount/100:,.2f} | {amount/count/100:,.2f} |")
    lines += [
        "", "Bütün 5 üsulun şəhər üzrə sayı və qəpiklə cəmi tam eynidir (PASS).",
        "",
        "## Nəticə",
        "Generator bir sətirlik emalla böyük CSV faylını yaddaşa bütöv yükləmir. pandas chunk daha rahat cədvəl əməliyyatları verir. DuckDB SQL aqreqasiyanı birbaşa fayl üzərində aparır. Parquet sxem və sütun seçimi, ZSTD sıxışdırma ilə analitik istifadə üçün əlverişlidir. Format seçimi konkret emal yükündən asılıdır.",
        "",
        "Mənbə: [evidence/benchmark.json](evidence/benchmark.json), [evidence/city_summary.csv](evidence/city_summary.csv), [evidence/environment.txt](evidence/environment.txt)."
    ]
    result = "\n".join(lines) + "\n"
    Path("REPORT.md").write_text(result, encoding="utf-8")
    print(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--evidence", default="evidence")
    build_report(parser.parse_args().evidence)
