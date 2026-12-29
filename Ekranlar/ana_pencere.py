from PyQt5.QtWidgets import QMainWindow
from ui.ana_pencere_ui import Ui_MainWindow
from Ekranlar.ogrenci_ekrani import OgrenciEkrani
from Ekranlar.kurs_ekrani import KursEkrani
from Ekranlar.not_ekrani import NotEkrani
from Ekranlar.odeme_ekrani import OdemeEkrani
from Ekranlar.rapor_ekrani import RaporEkrani
from datetime import date
from api import TatilServisi



class AnaPencere(QMainWindow):
    def __init__(self,vt,kullanici):
        super().__init__()
        self.ui=Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("Okul Yönetim Sistemi")
        self.vt=vt
        self.kullanici=kullanici
        self.ogrenci_ekrani=OgrenciEkrani(vt)
        self.ui.stackedWidget.addWidget(self.ogrenci_ekrani)
        self.kurs_ekrani = KursEkrani(vt)
        self.ui.stackedWidget.addWidget(self.kurs_ekrani)
        self.ui.lblHosgeldin.setText("Hoşgeldiniz, "+kullanici["kullanici_adi"])



        self.ui.btnAnaSayfa.clicked.connect(self.ana_sayfayi_ac)
        self.ui.btnOgrenciler.clicked.connect(self.ogrenci_sayfasini_ac)
        self.ui.btnKurslar.clicked.connect(self.kurs_sayfasini_ac)
        self.ui.btnCikis.clicked.connect(self.close)

        self.not_ekrani = NotEkrani(vt)
        self.ui.stackedWidget.addWidget(self.not_ekrani)
        self.ui.btnNotlar.clicked.connect(self.not_sayfasini_ac)

        self.odeme_ekrani = OdemeEkrani(vt)
        self.ui.stackedWidget.addWidget(self.odeme_ekrani)
        self.ui.btnOdemeler.clicked.connect(self.odeme_sayfasini_ac)

        self.rapor_ekrani = RaporEkrani(vt)
        self.ui.stackedWidget.addWidget(self.rapor_ekrani)
        self.ui.btnRaporlar.clicked.connect(self.rapor_sayfasini_ac)

        self.tatil_servisi = TatilServisi(vt)
        self.tatilleri_goster()


    def ana_sayfayi_ac(self):
        self.ui.stackedWidget.setCurrentIndex(0)

    def ogrenci_sayfasini_ac(self):
        self.ui.stackedWidget.setCurrentWidget(self.ogrenci_ekrani)

    def kurs_sayfasini_ac(self):
        self.kurs_ekrani.ogrencileri_doldur()
        self.ui.stackedWidget.setCurrentWidget(self.kurs_ekrani)

    def not_sayfasini_ac(self):
        self.not_ekrani.kurslari_doldur()
        self.ui.stackedWidget.setCurrentWidget(self.not_ekrani)

    def odeme_sayfasini_ac(self):
        self.odeme_ekrani.ogrencileri_doldur()
        self.ui.stackedWidget.setCurrentWidget(self.odeme_ekrani)

    def rapor_sayfasini_ac(self):
        self.rapor_ekrani.yenile()
        self.ui.stackedWidget.setCurrentWidget(self.rapor_ekrani)

    def tatilleri_goster(self):
        bugun = date.today()
        tatiller1, kaynak = self.tatil_servisi.tatilleri_getir(bugun.year)
        tatiller2, kaynak = self.tatil_servisi.tatilleri_getir(bugun.year + 1)

        self.ui.listTatiller.clear()
        sayac = 0
        for tatil in tatiller1 + tatiller2:
            tarih = date.fromisoformat(tatil["tarih"])
            if tarih >= bugun and sayac < 8:
                kalan_gun = (tarih - bugun).days
                self.ui.listTatiller.addItem(tarih.strftime("%d.%m.%Y") + "  -  " + tatil["ad"] +
                                             "  (" + str(kalan_gun) + " gün kaldı)")
                sayac = sayac + 1

        if sayac == 0:
            self.ui.listTatiller.addItem("Tatil bilgisi alınamadı.")
        self.ui.lblTatilBaslik.setText("Yaklaşan Resmi Tatiller (kaynak: " + kaynak + ")")
