from pymongo import MongoClient
from datetime import datetime
import hashlib

class Veritabani:
    def __init__(self):
        self.client=MongoClient('mongodb://localhost:27017/')
        self.db=self.client['okul_yonetim']
        self.ogrenciler=self.db["ogrenciler"]
        self.kullanicilar = self.db["kullanicilar"]
        self.kurslar = self.db["kurslar"]
        self.kayitlar = self.db["kayitlar"]
        self.notlar = self.db["notlar"]
        self.odemeler = self.db["odemeler"]
        self.tatiller = self.db["tatiller"]



        if self.kullanicilar.count_documents({})==0:
            self.kullanicilar.insert_one({"kullanici_adi":"admin","sifre":self.sifrele("admin123"),"rol":"Yönetici"})


    def sifrele(self,sifre):
        return hashlib.sha256(sifre.encode()).hexdigest()


    def giris_kontrol(self,kullanici_adi,sifre):
        return self.kullanicilar.find_one({"kullanici_adi":kullanici_adi,"sifre":self.sifrele(sifre)})

    def ogrenci_listele(self):
        return list(self.ogrenciler.find())

    def ogrenci_ekle(self, ogrenci):
        if self.ogrenciler.find_one({"ogrenci_no": ogrenci["ogrenci_no"]}) == None:
            self.ogrenciler.insert_one(ogrenci)
        else:
            raise ValueError("Bu numara zaten kayıtlı...")

    def ogrenci_sil(self, ogrenci_no):
        if self.kalan_borc(ogrenci_no) > 0:
            raise ValueError("Öğrencinin ödenmemiş borcu var, silinemez...")
        self.ogrenciler.delete_one({"ogrenci_no": ogrenci_no})
        self.kayitlar.delete_many({"ogrenci_no": ogrenci_no})
        self.notlar.delete_many({"ogrenci_no": ogrenci_no})
        self.odemeler.delete_many({"ogrenci_no": ogrenci_no})



    def ogrenci_guncelle(self,ogrenci_no,ogrenci):


        if ogrenci["ogrenci_no"] != ogrenci_no and self.ogrenciler.find_one({"ogrenci_no":ogrenci["ogrenci_no"]})!=None:
            raise ValueError("Bu numara başka bir öğrencide kayıtlı...")
        else:
            self.ogrenciler.update_one({"ogrenci_no":ogrenci_no},{"$set":ogrenci})

    def kurs_ekle(self,kurs):
        if(self.kurslar.find_one({"kurs_kodu":kurs["kurs_kodu"]})==None):
            self.kurslar.insert_one(kurs)
        else:
            raise ValueError("Bu kurs zaten mevcut...")

    def kurs_listele(self):
        return list(self.kurslar.find())

    def kurs_sil(self, kurs_kodu):
        if self.kayitlar.count_documents({"kurs_kodu": kurs_kodu}) > 0:
            raise ValueError("Bu kursa kayıtlı öğrenciler var, önce kayıtları silin...")
        self.kurslar.delete_one({"kurs_kodu": kurs_kodu})

    def kursa_kaydet(self, ogrenci_no, kurs_kodu):
        if self.kayitlar.find_one({"ogrenci_no": ogrenci_no, "kurs_kodu": kurs_kodu}) != None:
            raise ValueError("Öğrenci bu kursa zaten kayıtlı...")

        kurs = self.kurslar.find_one({"kurs_kodu": kurs_kodu})
        kayitli_sayisi = self.kayitlar.count_documents({"kurs_kodu": kurs_kodu})
        if kayitli_sayisi >= kurs["kontenjan"]:
            raise ValueError("Kurs kontenjanı dolu...")

        self.kayitlar.insert_one({"ogrenci_no": ogrenci_no, "kurs_kodu": kurs_kodu})

    def kayit_sil(self, ogrenci_no, kurs_kodu):
        self.kayitlar.delete_one({"ogrenci_no": ogrenci_no, "kurs_kodu": kurs_kodu})

    def kayitli_sayisi(self, kurs_kodu):
        return self.kayitlar.count_documents({"kurs_kodu": kurs_kodu})

    def kurs_ogrencileri(self, kurs_kodu):
        ogrenciler = []
        for kayit in self.kayitlar.find({"kurs_kodu": kurs_kodu}):
            ogrenci = self.ogrenciler.find_one({"ogrenci_no": kayit["ogrenci_no"]})
            if ogrenci != None:
                ogrenciler.append(ogrenci)
        return ogrenciler

    def ogrenci_bul(self, ogrenci_no):
        return self.ogrenciler.find_one({"ogrenci_no": ogrenci_no})

    def not_kaydet(self, ogrenci_no, kurs_kodu, vize, final):
        if self.kayitlar.find_one({"ogrenci_no": ogrenci_no, "kurs_kodu": kurs_kodu}) == None:
            raise ValueError("Öğrenci bu kursa kayıtlı değil...")
        ortalama = round(vize * 0.4 + final * 0.6, 2)
        if ortalama >= 50:
            durum = "Geçti"
        else:
            durum = "Kaldı"
        self.notlar.update_one({"ogrenci_no": ogrenci_no, "kurs_kodu": kurs_kodu},
                               {"$set": {"vize": vize, "final": final, "ortalama": ortalama, "durum": durum}},upsert=True)

    def not_listele(self, kurs_kodu):
        return list(self.notlar.find({"kurs_kodu": kurs_kodu}))

    def not_sil(self, ogrenci_no, kurs_kodu):
        self.notlar.delete_one({"ogrenci_no": ogrenci_no, "kurs_kodu": kurs_kodu})

    def toplam_ucret(self, ogrenci_no):
        toplam = 0
        for kayit in self.kayitlar.find({"ogrenci_no": ogrenci_no}):
            kurs = self.kurslar.find_one({"kurs_kodu": kayit["kurs_kodu"]})
            if kurs != None:
                toplam = toplam + kurs["ucret"]
        return toplam

    def toplam_odenen(self, ogrenci_no):
        toplam = 0
        for odeme in self.odemeler.find({"ogrenci_no": ogrenci_no}):
            toplam = toplam + odeme["tutar"]
        return toplam

    def kalan_borc(self, ogrenci_no):
        return self.toplam_ucret(ogrenci_no) - self.toplam_odenen(ogrenci_no)

    def odeme_ekle(self, ogrenci_no, tutar, aciklama):
        if tutar <= 0:
            raise ValueError("Ödeme tutarı 0'dan büyük olmalıdır...")
        if tutar > self.kalan_borc(ogrenci_no):
            raise ValueError("Ödeme tutarı kalan borçtan fazla olamaz...")
        self.odemeler.insert_one({"ogrenci_no": ogrenci_no, "tutar": tutar,
                                  "tarih": datetime.now().strftime("%d.%m.%Y %H:%M"),
                                  "aciklama": aciklama.strip()})

    def odeme_listele(self, ogrenci_no):
        return list(self.odemeler.find({"ogrenci_no": ogrenci_no}))

    def odeme_sil(self, odeme_id):
        self.odemeler.delete_one({"_id": odeme_id})

    def ozet(self):
        tahsilat = 0
        for odeme in self.odemeler.find():
            tahsilat = tahsilat + odeme["tutar"]
        borc = 0
        for ogrenci in self.ogrenciler.find():
            borc = borc + self.kalan_borc(ogrenci["ogrenci_no"])
        return {"ogrenci": self.ogrenciler.count_documents({}),
                "kurs": self.kurslar.count_documents({}),
                "tahsilat": tahsilat,
                "borc": borc}

    def tatilleri_kaydet(self, yil, tatiller):
        self.tatiller.delete_many({"yil": yil})
        for tatil in tatiller:
            self.tatiller.insert_one({"yil": yil, "tarih": tatil["tarih"], "ad": tatil["ad"]})

    def tatilleri_getir(self, yil):
        return list(self.tatiller.find({"yil": yil}))
