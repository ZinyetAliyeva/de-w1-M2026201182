# Həftə 1 — Özünü yoxlama suallarının cavabları

**Zinyət Əliyeva · M2026201182**

1. **Data engineer və data scientist fərqi.** Data mühəndisi toplama, saxlama, ETL və məlumat keyfiyyətinə cavabdehdir. Data scientist statistik model və proqnoz hazırlamaqla məşğuldur. Data analyst mövcud datanı izah edib hesabat yaradır.
2. **OLTP bazasında analitik hesabat niyə arzuolunmazdır?** OLTP çoxsaylı qısa oxu/yazma əməliyyatlarına optimallaşdırılıb. Milyonlarla sətri oxuyan OLAP sorğusu resursları məşğul edib gündəlik əməliyyatları yavaşlada bilər; ayrıca analitik anbar bunu azaldır.
3. **Fırıldaqçılıq və batch.** Kart əməliyyatının şübhəli olduğunu mümkün qədər tez bilmək lazımdır. Batch yalnız interval bitdikdən sonra məlumatı emal etdiyi üçün gecikmə yaradır; streaming hadisələri gəldikcə analiz edə bilər.
4. **requirements.txt.** Kitabxanaların məlum versiyaları olmadan başqa kompüterdə eyni mühit qurulmaya bilər; API fərqi və asılılıq konfliktləri kodu poza bilər.
5. **.env.** Şifrə və tokenlər kod repozitoriyasına qoyulmamalıdır. Təsadüfən ifşa olarsa, açarı dərhal ləğv edib yenisi ilə əvəz etmək və Git tarixçəsindən çıxarmaq lazımdır.
6. **Parquet və AVG(amount).** Sütun əsaslı fayl yalnız lazım olan sütunu oxuya bilir; buna görə digər sütunların oxunması və CSV mətn çevirməsi tələb olunmur.
7. **Avro schema evolution.** Yeni sahəyə default dəyər təyin etməklə köhnə yazıların yeni sxemlə oxunması mümkün olur. Məsələn, sifarişə default olaraq "unknown" çatdırılma üsulu əlavə etmək.
8. **Siyahı və generator.** Siyahı bütün elementləri yaddaşda saxlayır, generator isə dəyərləri tələb olunduqda bir-bir yaradır. Böyük fayl üçün generator daha az yaddaş tələb edir.
9. **Ortaların ortası.** Chunk-ların ölçüləri fərqli ola bilər. Düzgün orta bütün chunk cəmlərinin ümumi element sayına bölünməsidir: (S1 + S2 + ...) / (n1 + n2 + ...).
10. **UTF-8-də Bakı.** B, a və k bir bayt, ı iki bayt tutur: 5 bayt.

### Məşq — taksi tətbiqi
- GPS mövqeyi: streaming, çünki canlı xəritə tələb edir.
- Səfər və ödəniş hadisələri: fırıldaqçılıq üçün streaming, sutkalıq gəlir üçün batch.
- Sürücü qiymətləndirmələri: gündəlik analiz üçün batch.

### Data həyat dövrü
Yaranma → toplanma → saxlanma → çevrilmə → istifadə. Bu laboratoriyada sintetik sifariş yaranır; CSV-yə yazılır; JSONL/Parquet çevrilir; şəhər üzrə analitik nəticə çıxarılır.
