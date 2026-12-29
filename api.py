import requests


class TatilServisi:
    def __init__(self, vt):
        self.vt = vt

    def tatilleri_getir(self, yil):
        adres = "https://date.nager.at/api/v3/PublicHolidays/" + str(yil) + "/TR"
        try:
            cevap = requests.get(adres, timeout=5)
            cevap.raise_for_status()
            tatiller = []
            for tatil in cevap.json():
                ad = tatil["localName"].replace(" (Tentative Date)", "")
                tatiller.append({"tarih": tatil["date"], "ad": ad})
            self.vt.tatilleri_kaydet(yil, tatiller)
            return tatiller, "API"
        except (requests.RequestException, ValueError):
            return self.vt.tatilleri_getir(yil), "Veritabanı"