# Qərar jurnalı — M2026201182

1. **Datanın fərdiləşdirilməsi:** mühazirə üçün əvvəl hazırlanmış 1 milyon sətirlik nümunə yerinə müəllimin dəyişdirilməmiş `gen_w1.py` skripti seçildi. Səbəb: 2026201182 seed-i ilə 1 160 258 sətir alınır; başqa generator müəllimin yoxlamasına uyğun gəlməz.
2. **Məbləğlərin bərpası:** onluq vergülü nöqtəyə dəyişdirib qəpik tam ədədi ilə aqreqasiya seçildi; float cəmini müqayisə etmək və uyğunsuz sətirləri atmaq rədd edildi. 3 395 düzəliş edilən sətirin məbləği 112 298.28 AZN-dir. Heç bir sətir atılmadı.
3. **Format seçimi:** saxlama və tam oxuma üçün ZSTD seçildi; sıxılmamış CSV və JSONL daha çox yer tutur. ZSTD 5.96 MB, CSV 48.17 MB, JSONL 106.75 MB-dır. Praktikada tək sütun üçün Snappy də uyğundur (0.0046 s).
4. **Emal yanaşması:** SQL aqreqasiyası üçün DuckDB seçildi (0.454 s); RAM məhdud olduqda generator alternativdir (~10.75 MiB RSS, 72.27 KiB tracemalloc). pandas chunksize 50 000 aralıq variantdır (1.423 s).
5. **CSV oxuma:** sətirləri vergülə görə əl ilə split etmək əvəzinə CSV parser seçildi, çünki Bakı, Nərimanov mağazasının dəyəri və onluq vergüllü məbləğlər sitatlar içində saxlanılır.
