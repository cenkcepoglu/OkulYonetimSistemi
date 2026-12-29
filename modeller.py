class Ogrenci:
    def __init__(self,ogrenci_no,ad,soyad,cinsiyet,yas,sinif,telefon):
        self.ogrenci_no = ogrenci_no.strip()
        self.ad=ad.strip()
        self.soyad=soyad.strip()
        self.cinsiyet=cinsiyet.strip()
        self.yas=yas
        self.sinif=sinif.strip()
        self.telefon=telefon.replace(" ","").strip()

    def sozluk(self):
        return {"ogrenci_no":self.ogrenci_no,"ad":self.ad,"soyad":self.soyad,"cinsiyet":self.cinsiyet,"yas":self.yas,
                "sinif":self.sinif,"telefon":self.telefon}


    def dogrula(self):
        if self.ogrenci_no=="" or self.ad=="" or self.soyad=="":
            raise ValueError("Lütfen tüm alanları doldurunuz...")


        if self.ogrenci_no.isdigit()==False:
            raise ValueError("Öğrenci numarası sadece sayılardan oluşmalıdır...")


        if self.ad.replace(" ","").isalpha()==False or self.soyad.replace(" ","").isalpha()==False:
            raise ValueError("Ad ve soyad sadece harf içermelidir...")


        if self.cinsiyet not in ("Kız","Erkek"):
            raise ValueError("Lütfen cinsiyet seçin..")


        if self.telefon.isdigit()==False or len(self.telefon)!=11 or not self.telefon.startswith("05"):
            raise ValueError("Telefon 05 ile başlayan 11 haneli bir numara olmalıdır...")

class Kurs:
    def __init__(self, kurs_kodu, kurs_adi, ogretmen, kontenjan, ucret):
        self.kurs_kodu = kurs_kodu.strip().upper()
        self.kurs_adi = kurs_adi.strip()
        self.ogretmen = ogretmen.strip()
        self.kontenjan = kontenjan
        self.ucret = ucret

    def sozluk(self):
        return {"kurs_kodu": self.kurs_kodu, "kurs_adi": self.kurs_adi, "ogretmen": self.ogretmen,
                "kontenjan": self.kontenjan, "ucret": self.ucret}

    def dogrula(self):
        if self.kurs_kodu == "" or self.kurs_adi == "" or self.ogretmen == "":
            raise ValueError("Lütfen tüm alanları doldurunuz...")
        if self.ogretmen.replace(" ", "").isalpha() == False:
            raise ValueError("Öğretmen adı sadece harf içermelidir...")
