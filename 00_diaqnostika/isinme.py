"""24 dekabr: 8 kiçik funksiya. `pass` sətirlərini öz kodunla əvəz et.

İşə salmaq: python isinme.py
"""


def cem(ededler):
    """Siyahının cəmi. sum() istifadə etmə, dövr yaz."""
    sum=0
    for num in ededler:
        sum=sum+num
    return sum


def cut_ededler(ededler):
    """Yalnız cüt ədədlərdən ibarət yeni siyahı."""
    new_even=[]
    for eded in ededler:
        if eded%2==0:
            new_even.append(eded)
    return new_even


def tekrarsiz(siyahi):
    """Təkrarları at, ilk gəliş sırasını saxla."""
    netice = []
    for num in siyahi:
        if num not in netice:
            netice.append(num)
    return netice



def soz_sayi(metn):
    """Hər sözün neçə dəfə keçdiyini göstərən lüğət. Böyük-kiçik hərf fərqi yoxdur."""
    word_count={}
    for word in metn.lower().split():
        word_count[word] = word_count.get(word, 0) + 1
    return word_count


def tehlukesiz_float(metn):
    """Mətni float-a çevir. Alınmasa None qaytar."""
    try:
        return float(metn)
    except (ValueError, TypeError):
        return None


def en_boyuk_iki(luget):
    """Dəyəri ən böyük olan 2 açar, böyükdən kiçiyə."""
    return sorted(luget, key=luget.get, reverse=True)[:2]


def setir_sayi(yol):
    """Fayldakı sətirlərin sayı."""
    with open(yol, "r", encoding="utf-8") as file:
        count_row=sum(1 for _ in file)

    return count_row


class Hesab:
    """Bank hesabı. Balans mənfiyə düşə bilməz."""

    def __init__(self, sahib, balans=0):
        self.sahib=sahib
        self.balans=balans

    def medaxil(self, mebleg):
        """Balansı artır."""
        if mebleg<=0:
            raise ValueError("Mebleg menfi ve ya 0 ola bilmez")
        self.balans+=mebleg

    def mexaric(self, mebleg):
        """Balansı azalt. Pul çatmırsa ValueError at."""
        if mebleg<=0 or mebleg>self.balans:
            raise ValueError("Mebleg duzgun deyil ve ya balansi ashir")
        self.balans-=mebleg


def _hesab_yoxla():
    h = Hesab("Aysel", 100)
    h.medaxil(50)
    h.mexaric(30)
    if h.balans != 120:
        return False
    try:
        h.mexaric(1000)
    except ValueError:
        return h.balans == 120
    return False


if __name__ == "__main__":
    yoxlamalar = [
        ("cem", lambda: cem([1, 2, 3.5]) == 6.5 and cem([]) == 0),
        ("cut_ededler", lambda: cut_ededler([1, 2, 3, 4]) == [2, 4]),
        ("tekrarsiz", lambda: tekrarsiz([3, 1, 3, 2, 1]) == [3, 1, 2]),
        ("soz_sayi", lambda: soz_sayi("Data data ML") == {"data": 2, "ml": 1}),
        ("tehlukesiz_float", lambda: tehlukesiz_float("4.5") == 4.5 and tehlukesiz_float("N/A") is None and tehlukesiz_float("0") == 0),
        ("en_boyuk_iki", lambda: en_boyuk_iki({"a": 1, "b": 9, "c": 5}) == ["b", "c"]),
        ("setir_sayi", lambda: setir_sayi(__file__) == len(open(__file__, encoding="utf-8").readlines())),
        ("Hesab", _hesab_yoxla),
    ]
    dogru = 0
    for ad, yoxlama in yoxlamalar:
        try:
            netice = bool(yoxlama())
            sebeb = ""
        except Exception as xeta:
            netice, sebeb = False, f" ({type(xeta).__name__}: {xeta})"
        dogru += netice
        print(("OK    " if netice else "SƏHV  ") + ad + sebeb)
    print(f"\n{dogru}/{len(yoxlamalar)}")
