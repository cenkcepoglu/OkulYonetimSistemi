from PyQt5.QtWidgets import QWidget,QAbstractItemView,QHeaderView,QTableWidgetItem,QMessageBox
from ui.ogrenci_ui import Ui_Form
from modeller import Ogrenci

class OgrenciEkrani(QWidget):
    def __init__(self,vt):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.vt = vt
        self.ui.txtAra.textChanged.connect(self.listele)
        self.ui.cmbFiltreSinif.currentTextChanged.connect(self.listele)
        self.secili_no = None


        #Sınıf seçenekleri

        siniflar=[f"{i}. Sınıf" for i in range(1,13)]+["Mezun"]
        self.ui.cmbSinif.addItems(siniflar)
        self.ui.cmbFiltreSinif.addItems(["Tüm sınıflar"]+siniflar)


        #Tablo ayarları

        tablo=self.ui.tblOgrenciler
        tablo.setColumnCount(7)
        tablo.setHorizontalHeaderLabels(["No","Ad","Soyad","Cinsiyet","Yaş","Sınıf","Telefon"])
        tablo.setSelectionBehavior(QAbstractItemView.SelectRows)
        tablo.setEditTriggers(QAbstractItemView.NoEditTriggers)
        tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.ui.btnKaydet.clicked.connect(self.kaydet)
        self.ui.tblOgrenciler.cellClicked.connect(self.secileni_forma_yaz)
        self.ui.btnGuncelle.clicked.connect(self.guncelle)
        self.ui.btnSil.clicked.connect(self.sil)
        self.ui.btnTemizle.clicked.connect(self.temizle)
        self.listele()

    def listele(self):
        ogrenciler=self.vt.ogrenci_listele()

        arama = self.ui.txtAra.text().strip().lower()
        secili_sinif = self.ui.cmbFiltreSinif.currentText()
        filtreli = []
        for ogrenci in ogrenciler:
            metin_uyuyor = arama in ogrenci["ad"].lower() or arama in ogrenci["soyad"].lower() or arama in ogrenci["ogrenci_no"]
            sinif_uyuyor = secili_sinif == "Tüm sınıflar" or ogrenci.get("sinif", "") == secili_sinif
            if metin_uyuyor and sinif_uyuyor:
                filtreli.append(ogrenci)
        ogrenciler = filtreli
        self.ui.tblOgrenciler.setRowCount(len(ogrenciler))


        for satir, ogrenci in enumerate(ogrenciler):
            degerler = [ogrenci["ogrenci_no"], ogrenci["ad"], ogrenci["soyad"],
                        ogrenci.get("cinsiyet", ""), ogrenci.get("yas", ""),
                        ogrenci.get("sinif", ""), ogrenci.get("telefon", "")]
            for sutun, deger in enumerate(degerler):
                self.ui.tblOgrenciler.setItem(satir, sutun, QTableWidgetItem(str(deger)))

    def formdan_ogrenci(self):
        return Ogrenci(self.ui.txtNo.text(), self.ui.txtAd.text(), self.ui.txtSoyad.text(),
                       self.ui.cmbCinsiyet.currentText(), self.ui.spnYas.value(),
                       self.ui.cmbSinif.currentText(), self.ui.txtTelefon.text())

    def kaydet(self):
        try:
            ogrenci=self.formdan_ogrenci()
            ogrenci.dogrula()
            self.vt.ogrenci_ekle(ogrenci.sozluk())
            QMessageBox.information(self,"Bilgi","Öğrenci kaydedildi...")
            self.listele()
        except ValueError as hata:
            QMessageBox.warning(self,"Uyarı",str(hata))

    def secileni_forma_yaz(self):
            tablo=self.ui.tblOgrenciler
            satir=tablo.currentRow()
            self.secili_no=tablo.item(satir,0).text()

            self.ui.txtNo.setText(tablo.item(satir,0).text())
            self.ui.txtAd.setText(tablo.item(satir,1).text())
            self.ui.txtSoyad.setText(tablo.item(satir,2).text())
            self.ui.cmbCinsiyet.setCurrentText(tablo.item(satir, 3).text())
            self.ui.cmbSinif.setCurrentText(tablo.item(satir, 5).text())
            self.ui.txtTelefon.setText(tablo.item(satir, 6).text())

            yas=self.ui.tblOgrenciler.item(satir, 4).text()

            if yas !="":
                self.ui.spnYas.setValue(int(yas))

    def guncelle(self):

        if self.secili_no==None:
            QMessageBox.warning(self,"Uyarı","Lütfen önce tablodan bir öğrenci seçiniz...")
            return

        try:
            ogrenci=self.formdan_ogrenci()
            ogrenci.dogrula()
            self.vt.ogrenci_guncelle(self.secili_no,ogrenci.sozluk())
            self.secili_no=ogrenci.ogrenci_no
            QMessageBox.information(self,"Bilgi","Öğrenci güncellendi...")
            self.listele()
        except ValueError as hata:
            QMessageBox.warning(self,"Uyarı",str(hata))

    def sil(self):
        if self.secili_no==None:
            QMessageBox.warning(self,"Uyarı","Lütfen önce tablodan bir öğrenci seçiniz...")
            return
        cevap=QMessageBox.question(self,"Onay","Bu öğrenciyi silmek istediğinize emin misiniz?")
        if cevap == QMessageBox.Yes:
            try:
                self.vt.ogrenci_sil(self.secili_no)
                self.temizle()
                QMessageBox.information(self, "Bilgi", "Öğrenci silindi.")
                self.listele()
            except ValueError as hata:
                QMessageBox.warning(self, "Uyarı", str(hata))

    def temizle(self):
        self.ui.txtNo.setText("")
        self.ui.txtAd.setText("")
        self.ui.txtSoyad.setText("")
        self.ui.cmbCinsiyet.setCurrentIndex(0)
        self.ui.cmbSinif.setCurrentIndex(0)
        self.ui.txtTelefon.setText("")
        self.ui.spnYas.setValue(14)

        self.secili_no = None






