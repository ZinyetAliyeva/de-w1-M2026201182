# Həftə 1 — Data mühəndisliyinə giriş və Python mühiti

**Tələbə:** Zinyət Əliyeva  
**ID:** M2026201182  
**Qrup:** M656a4

Laboratoriya 1 (mühit və formatlar). Mühazirədə göstərilən praktiki demolar əsasında: virtual mühit, Git, sintetik sifarişlər, CSV / JSONL / Parquet müqayisəsi, generator, pandas chunk, DuckDB SQL, UTF-8 və faktiki ölçmə.

## Quraşdırma

Python 3.11 tövsiyə edilir.

Windows PowerShell:
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
Linux/macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## İcra və test

```bash
python -m unittest discover -s tests -v
python -m src.benchmark --rows 1000000 --chunk-size 50000
python -m pip freeze > evidence/environment.txt
python -m src.report
```

Sürətli yoxlama üçün `--rows 10000` istifadə etmək olar. Xam fayl yalnız ilk dəfə yaranır, sonrakı icrada üzərinə yazılmır. Məlumatlar sintetikdir və real şəxsi məlumat deyil. Tərtib edilən data faylları böyük olduğuna görə Git-ə əlavə edilmir.

## Layihənin strukturu

- src/generate.py — generator ilə deterministik məlumat hazırlığı.
- src/extract.py — bir-bir CSV sətirlərinin oxunması.
- src/transform.py — pandas chunk ilə JSONL və typed ZSTD Parquet yazılması.
- src/aggregate.py — generator, pandas və DuckDB aqreqasiyaları.
- src/benchmark.py — bərabər nəticə və formatların ölçü, vaxt, RSS müqayisəsi.
- src/load.py — kiçik ölçmələrin və şəhər nəticələrinin saxlanması.
- src/report.py — ölçülmüş nəticələrdən hesabat.
- tests/ — reproducibility, UTF-8, raw faylın saxlanması və chunk hesabı testləri.
- [REPORT.md](REPORT.md) — faktiki nəticələr; [ANSWERS.md](ANSWERS.md) — nəzəri suallar.
- [AI_USAGE.md](AI_USAGE.md) — süni intellekt istifadəsi barədə açıqlama.

Təhlükəsizlik: .env, virtual mühit, keş və data faylları .gitignore ilə Git-ə daxil edilmir.
