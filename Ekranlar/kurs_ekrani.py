from PyQt5.QtWidgets import QWidget, QAbstractItemView, QHeaderView, QTableWidgetItem, QMessageBox
from ui.kurs_ui import Ui_Form
from modeller import Kurs

class KursEkrani(QWidget):
    def __init__(self, vt):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.vt = vt
        self.secili_kurs = None



        tablo = self.ui.tblKurslar
        tablo.setColumnCount(6)
        tablo.setHorizontalHeaderLabels(["Kod", "Kurs Adı", "Öğretmen", "Kontenjan", "Ücret", "Kayıtlı"])
        tablo.setSelectionBehavior(QAbstractItemView.SelectRows)
        tablo.setEditTriggers(QAbstractItemView.NoEditTriggers)
        tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        kayit_tablo = self.ui.tblKayitlar
        kayit_tablo.setColumnCount(3)
        kayit_tablo.setHorizontalHeaderLabels(["No", "Ad", "Soyad"])
        kayit_tablo.setSelectionBehavior(QAbstractItemView.SelectRows)
        kayit_tablo.setEditTriggers(QAbstractItemView.NoEditTriggers)
        kayit_tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.ui.btnKursEkle.clicked.connect(self.kurs_ekle)
        self.ui.tblKurslar.cellClicked.connect(self.kurs_secildi)
        self.ui.btnKursSil.clicked.connect(self.kurs_sil)
        self.ui.btnKursaKaydet.clicked.connect(self.kursa_kaydet)
        self.ui.btnKayitSil.clicked.connect(self.kayit_sil)

        self.listele()
        self.ogrencileri_doldur()


    def listele(self):
        kurslar = self.vt.kurs_listele()
        self.ui.tblKurslar.setRowCount(len(kurslar))
        for satir, kurs in enumerate(kurslar):
            degerler = [kurs["kurs_kodu"], kurs["kurs_adi"], kurs["ogretmen"],
                        kurs["kontenjan"], kurs["ucret"], self.vt.kayitli_sayisi(kurs["kurs_kodu"])]
            for sutun, deger in enumerate(degerler):
                self.ui.tblKurslar.setItem(satir, sutun, QTableWidgetItem(str(deger)))

    def kurs_ekle(self):
        try:
            kurs = Kurs(self.ui.txtKursKodu.text(), self.ui.txtKursAdi.text(), self.ui.txtOgretmen.text(),
                        self.ui.spnKontenjan.value(), self.ui.spnUcret.value())
            kurs.dogrula()
            self.vt.kurs_ekle(kurs.sozluk())
            QMessageBox.information(self, "Bilgi", "Kurs eklendi.")
            self.listele()
        except ValueError as hata:
            QMessageBox.warning(self, "Uyarı", str(hata))

    def kurs_secildi(self):
        satir = self.ui.tblKurslar.currentRow()
        self.secili_kurs = self.ui.tblKurslar.item(satir, 0).text()
        kurs_adi = self.ui.tblKurslar.item(satir, 1).text()
        self.ui.lblSeciliKurs.setText("Seçili kurs: " + kurs_adi)
        self.kayitlari_listele()

    def kurs_sil(self):
        if self.secili_kurs == None:
            QMessageBox.warning(self, "Uyarı", "Lütfen önce tablodan bir kurs seçiniz...")
            return
        cevap = QMessageBox.question(self, "Onay", "Bu kursu silmek istediğinize emin misiniz?")
        if cevap == QMessageBox.Yes:
            try:
                self.vt.kurs_sil(self.secili_kurs)
                self.secili_kurs = None
                self.ui.lblSeciliKurs.setText("Kurs seçilmedi")
                QMessageBox.information(self, "Bilgi", "Kurs silindi.")
                self.listele()
            except ValueError as hata:
                QMessageBox.warning(self, "Uyarı", str(hata))

    def ogrencileri_doldur(self):
        self.ui.cmbOgrenci.clear()
        for ogrenci in self.vt.ogrenci_listele():
            self.ui.cmbOgrenci.addItem(ogrenci["ogrenci_no"] + " - " + ogrenci["ad"] + " " + ogrenci["soyad"])

    def kayitlari_listele(self):
        ogrenciler = self.vt.kurs_ogrencileri(self.secili_kurs)
        self.ui.tblKayitlar.setRowCount(len(ogrenciler))
        for satir, ogrenci in enumerate(ogrenciler):
            self.ui.tblKayitlar.setItem(satir, 0, QTableWidgetItem(ogrenci["ogrenci_no"]))
            self.ui.tblKayitlar.setItem(satir, 1, QTableWidgetItem(ogrenci["ad"]))
            self.ui.tblKayitlar.setItem(satir, 2, QTableWidgetItem(ogrenci["soyad"]))

    def kayit_sil(self):
        satir = self.ui.tblKayitlar.currentRow()
        if self.secili_kurs == None or satir == -1:
            QMessageBox.warning(self, "Uyarı", "Lütfen önce bir kurs ve bir öğrenci seçiniz...")
            return
        ogrenci_no = self.ui.tblKayitlar.item(satir, 0).text()
        self.vt.kayit_sil(ogrenci_no, self.secili_kurs)
        QMessageBox.information(self, "Bilgi", "Öğrenci kurstan çıkarıldı.")
        self.listele()
        self.kayitlari_listele()

    def kursa_kaydet(self):
        if self.secili_kurs == None:
            QMessageBox.warning(self, "Uyarı", "Lütfen önce tablodan bir kurs seçiniz...")
            return
        ogrenci_no = self.ui.cmbOgrenci.currentText().split(" - ")[0]
        try:
            self.vt.kursa_kaydet(ogrenci_no, self.secili_kurs)
            QMessageBox.information(self, "Bilgi", "Öğrenci kursa kaydedildi.")
            self.listele()
            self.kayitlari_listele()
        except ValueError as hata:
            QMessageBox.warning(self, "Uyarı", str(hata))