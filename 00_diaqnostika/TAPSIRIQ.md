# Diaqnostika: 24-28 dekabr

Təhvil: 28 dekabr, bazar ertəsi, 14:00. 25 dekabr istirahətdir.

Qayda: Python hissəsində AI olar, amma hər sətri izah edirsən və kodu sındıran ən azı 2 halı özün yoxlayırsan. SQL və ML sualları AI-sızdır, SQLite sənədinə baxmaq olar. İlişsən, `IPUCLARI.md` faylını aç, amma hansı ipucunu açdığını yaz.

Yarımçıq iş təhvil verilir. Boş fayl verilmir.

## 24 dekabr: yaddaşı oyat

1. `isinme.py` faylındakı 8 funksiyanı yaz və işə sal: `python isinme.py`
2. Bu qovluğu git repo et, GitHub-da `ai-ml-roadmap` adlı açıq repo yarat və push et.

## 26 dekabr: oxu və təmizlə

`analyzer.py` faylında `load()` və `clean()` metodlarını yaz. Pandas yoxdur, yalnız standart kitabxana.

Datada nəyin səhv olduğunu əvvəlcə özün tap: faylı VS Code-da aç və 10 dəqiqə sadəcə bax.

## 27 dekabr: hesabla və SQL

1. `analyzer.py` faylında qalan 3 metodu yaz.
2. `python yoxla.py` ilə nəticənin öz daxilində uyğunluğunu yoxla.
3. `python sql_yukle.py` ilə təmiz datanı SQLite-a yüklə, `sorgular.sql` faylında 5 sorğunu yaz.

## 28 dekabr: ML sualları və təhvil

1. `ml_suallar.md` faylını heç nəyə baxmadan doldur.
2. Push et və repo linkini çata göndər.

## Təmizləmə qaydaları

- Eyni `transaction_id` təkrar gəlirsə, yalnız birincisi qalır.
- Məbləği boş və ya oxunmayan sətir atılır və sayılır.
- Mənfi məbləğ qaytarmadır. Atılmır, cəmdən çıxılır.
- Şəhər və kateqoriya adları vahid yazılışa gətirilir.
- Tarixlər `YYYY-MM-DD` formatına gətirilir.
- `customers.csv` faylında olmayan müştərinin əməliyyatı atılmır.
