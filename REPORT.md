# Laboratoriya 1 — Real icra nəticələri
**Tələbə:** Zinyət Əliyeva | **ID:** M2026201182 | **Qrup:** M656a4
## Sınaq mühiti və məlumat
- Python: 3.11.18; sistem: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
- Sintetik sifarişlər: 1,000,000; chunk: 50,000; seed: 2026201182.
- Məbləğ qəpiklə tam ədəd kimi saxlanılır, hesablama zamanı yuvarlaqlaşdırma xətası yaranmır.
- JSON formatı NDJSON/JSON Lines-dır: hər sətir müstəqil JSON obyektidir.

## Formatların faktiki fayl ölçüsü
| Format | Bayt | MiB |
|---|---:|---:|
| CSV | 50,770,152 | 48.42 |
| JSONL | 125,770,097 | 119.94 |
| PARQUET | 9,357,160 | 8.92 |

Parquet faylı CSV-nin 18.4%-i həcmindədir; sıxışdırma ZSTD-dir.

## Eyni aqreqasiya üçün icra vaxtı və yaddaş
| Üsul | Vaxt (s) | Pik RSS (MiB) | RSS artımı (MiB) |
|---|---:|---:|---:|
| Saf Python generatoru (CSV) | 2.479 | 14.79 | 0.06 |
| pandas chunk (CSV) | 1.005 | 121.16 | 106.65 |
| DuckDB SQL (CSV) | 0.670 | 190.68 | 176.18 |
| pandas chunk (JSONL) | 4.906 | 238.69 | 224.18 |
| Parquet column batch | 0.597 | 129.85 | 115.34 |

Hər üsul ayrıca Python prosesində icra edilib. Vaxtı perf_counter, yaddaşı psutil ilə 10 ms intervalla nümunələnən RSS ölçür. Pik RSS-ə interpreter və kitabxana yüklənməsi də daxildir; qısa piklər nümunələr arasında qala bilər. Nəticələr hardware, cache, sıxışdırma və digər amillərə görə dəyişə bilər.

CSV və Parquet variantlarında yalnız aqreqasiya üçün lazım olan sütunlar seçilir; JSONL sətir obyektlərini oxuyur. Bu, formatların praktik analitik iş yükü müqayisəsidir.

## Şəhərlər üzrə uğurlu sifarişlər
| Şəhər | Sifariş sayı | Cəm (AZN) | Orta (AZN) |
|---|---:|---:|---:|
| Bakı | 133,577 | 133,520,282.13 | 999.58 |
| Gəncə | 133,490 | 133,803,386.03 | 1,002.35 |
| Lənkəran | 134,047 | 134,531,315.84 | 1,003.61 |
| Naxçıvan | 132,773 | 132,572,387.05 | 998.49 |
| Sumqayıt | 133,254 | 133,183,844.80 | 999.47 |
| Şəki | 132,821 | 132,663,109.71 | 998.81 |

Bütün 5 üsulun şəhər üzrə sayı və qəpiklə cəmi tam eynidir (PASS).

## Nəticə
Generator bir sətirlik emalla böyük CSV faylını yaddaşa bütöv yükləmir. pandas chunk daha rahat cədvəl əməliyyatları verir. DuckDB SQL aqreqasiyanı birbaşa fayl üzərində aparır. Parquet sxem və sütun seçimi, ZSTD sıxışdırma ilə analitik istifadə üçün əlverişlidir. Format seçimi konkret emal yükündən asılıdır.

Mənbə: [evidence/benchmark.json](evidence/benchmark.json), [evidence/city_summary.csv](evidence/city_summary.csv), [evidence/environment.txt](evidence/environment.txt).

## İcra təsdiqi
[GitHub Actions — ikinci sınaq](https://github.com/ZinyetAliyeva/de-week1/actions/runs/50262244491) uğurludur. 5 vahid test və 1 milyon sətirlik benchmark tam icra olunub. İlk sınaqda JSONL və Parquet müvəqqəti fayl adlarının toqquşması düzəldilib; yekun rəqəmlər uğurlu ikinci sınaqdan götürülüb. Mühazirə Laboratoriya 1-in ayrıca detallı tapşırıq vərəqini ehtiva etmədiyindən bu iş orada göstərilən praktiki demolar əsasında qurulub.
