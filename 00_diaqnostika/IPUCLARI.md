# İpucları

Əvvəl 20 dəqiqə özün çalış. Sonra bir ipucu aç, yenə 20 dəqiqə çalış.

Açdığın ipuclarını bura yaz: 

<details><summary>1. Faylı necə oxuyum?</summary>

`csv` modulunda hər sətri lüğət kimi verən bir class var. Faylı açanda `encoding="utf-8"` yaz, yoxsa Windows-da "ə" hərfi pozulacaq.

</details>

<details><summary>2. Təkrarları necə tutum?</summary>

Artıq gördüyün id-ləri bir yerdə saxla. Python-da "bu artıq var?" sualına ən sürətli cavab verən tip hansıdır?

</details>

<details><summary>3. Məbləği necə rəqəmə çevirim?</summary>

Kiçik ayrıca funksiya yaz: mətn alır, rəqəm və ya `None` qaytarır. Əvvəl artıq simvolları sil, sonra çevir. Çevrilmə alınmayanda Python hansı xətanı atır? Onu tut.

</details>

<details><summary>4. İki tarix formatını necə ayırım?</summary>

`datetime.strptime` ikinci arqument kimi format alır. Birini yoxla, alınmasa o birini yoxla.

</details>

<details><summary>5. Kateqoriya üzrə cəmi necə yığım?</summary>

Açarı kateqoriya, dəyəri cəm olan lüğət. Açar hələ yoxdursa nə olacaq? `dict.get` və ya `collections.defaultdict` sənədinə bax.

</details>

<details><summary>6. Ən böyük 5-i necə seçim?</summary>

`sorted` funksiyasının `key` və `reverse` parametrlərinə bax.

</details>

<details><summary>7. SQL: əməliyyatı olmayan müştərilər</summary>

`LEFT JOIN` uyğunluq tapmayanda sağ tərəfə nə yazır? Onu `WHERE` ilə süz.

</details>

<details><summary>8. SQL: hər şəhərin birincisi</summary>

Əvvəl hər müştərinin cəmini hesablayan alt sorğu (`WITH`) qur. Sonra şəhər daxilində sıralama ver: `ROW_NUMBER() OVER (...)`.

</details>
