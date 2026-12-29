import sys
from PyQt5.QtWidgets import QWidget,QLineEdit,QMessageBox
from ui.giris_ui import Ui_Form
from veritabani import Veritabani
from Ekranlar.ana_pencere import AnaPencere


class GirisEkrani(QWidget):
    def __init__(self):
        super().__init__()
        self.ui=Ui_Form()
        self.ui.setupUi(self)
        self.setObjectName("girisEkrani")
        self.setWindowTitle("Okul Yönetim Sistemi - Giriş")
        self.vt=Veritabani()
        self.ui.txtSifre.setEchoMode(QLineEdit.Password)


        self.ui.btnGiris.clicked.connect(self.giris_yap)

    def giris_yap(self):
        kullanici_adi=self.ui.txtKullanici.text().strip()
        sifre=self.ui.txtSifre.text()


        if kullanici_adi=="" or sifre=="":
            QMessageBox.warning(self,"Uyarı","Kullanıcı adı veya şifre boş bırakılmaz...")
            return


        kontrol = self.vt.giris_kontrol(kullanici_adi, sifre)
        if kontrol==None:
            QMessageBox.warning(self,"Uyarı","Kullanıcı adı veya şifre hatalı...")
        else:
            self.ana_pencere = AnaPencere(self.vt, kontrol)
            self.ana_pencere.resize(1400, 800)
            self.ana_pencere.show()
            self.close()

