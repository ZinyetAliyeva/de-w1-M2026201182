# Həftə 1 — Fərdi laboratoriya: mühit, formatlar və böyük fayllar

**Tələbə:** Zinyət Əliyeva • **ID:** M2026201182 • **Qrup:** M656a4

Bu versiya müəllimin sonradan göndərdiyi fərdi tapşırıq PDF-i və `gen_w1.py` əsasında hazırlanıb. Əvvəlki mühazirə nümunəsi Git tarixçəsində qalır və bu fərdi işin nəticəsi deyil.

## İcra (Python 3.12 ilə yoxlanılıb)

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python gen_w1.py 2026201182
python -m unittest discover -s tests -v
python -m src.lab1_run
python -m src.lab1_report
```

ID-nin `M` prefiksi generatorda istifadə edilmir: müəllimin skripti argumenti `int()` ilə oxuyur. Generatoru dəyişmədən istifadə edirik.

## Fayllar
- `gen_w1.py`: müəllimin verdiyi dəyişdirilməmiş fərdi generator.
- `src/lab1_aggregate.py`: CSV generatoru, pandas chunksize və DuckDB SQL.
- `src/lab1_formats.py`: CSV, JSON Lines, snappy və zstd Parquet üçün üç təkrar ölçmə.
- `src/lab1_run.py`: benchmark və nəticələr; `src/lab1_worker.py`: izolyasiya olunmuş proseslər.
- `tests/`: onluq vergül və CSV sitatı üzrə test.
- `REPORT.md`, `DECISIONS.md`, `AI_USAGE.md`: hesabat və izah.
- `evidence/`: faktiki ölçmələr və 24 qrup üzrə yekunlar.
- `screenshots/`: icra terminal jurnalı və şəxsi ekran görüntüsünün alınması qaydası.

Mənbə: müəllimin “Həftə 1 — Fərdi tapşırıq: Mühit, formatlar və böyük fayllar” PDF-i və “gen_w1.py”. Data faylları repozitoriyaya yüklənmir.
