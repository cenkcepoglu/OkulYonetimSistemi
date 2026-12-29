from PyQt5.QtWidgets import QWidget, QAbstractItemView, QHeaderView, QTableWidgetItem, QMessageBox
from ui.odeme_ui import Ui_Form


class OdemeEkrani(QWidget):
    def __init__(self, vt):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.vt = vt
        self.odemeler = []

        self.ui.spnTutar.setRange(0, 100000)
        self.ui.spnTutar.setSuffix(" TL")

        tablo = self.ui.tblOdemeler
        tablo.setColumnCount(3)
        tablo.setHorizontalHeaderLabels(["Tarih", "Tutar", "Açıklama"])
        tablo.setSelectionBehavior(QAbstractItemView.SelectRows)
        tablo.setEditTriggers(QAbstractItemView.NoEditTriggers)
        tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.ui.cmbOgrenci.currentTextChanged.connect(self.listele)
        self.ui.btnOdemeEkle.clicked.connect(self.odeme_ekle)
        self.ui.btnOdemeSil.clicked.connect(self.odeme_sil)

        self.ogrencileri_doldur()

    def secili_ogrenci(self):
        metin = self.ui.cmbOgrenci.currentText()
        if metin == "":
            return None
        return metin.split(" - ")[0]

    def ogrencileri_doldur(self):
        self.ui.cmbOgrenci.clear()
        for ogrenci in self.vt.ogrenci_listele():
            self.ui.cmbOgrenci.addItem(ogrenci["ogrenci_no"] + " - " + ogrenci["ad"] + " " + ogrenci["soyad"])

    def listele(self):
        ogrenci_no = self.secili_ogrenci()
        if ogrenci_no == None:
            self.ui.tblOdemeler.setRowCount(0)
            self.ui.lblBorc.setText("Öğrenci seçilmedi")
            return

        self.odemeler = self.vt.odeme_listele(ogrenci_no)
        self.ui.tblOdemeler.setRowCount(len(self.odemeler))
        for satir, odeme in enumerate(self.odemeler):
            self.ui.tblOdemeler.setItem(satir, 0, QTableWidgetItem(odeme["tarih"]))
            self.ui.tblOdemeler.setItem(satir, 1, QTableWidgetItem(str(odeme["tutar"]) + " TL"))
            self.ui.tblOdemeler.setItem(satir, 2, QTableWidgetItem(odeme["aciklama"]))

        ucret = self.vt.toplam_ucret(ogrenci_no)
        odenen = self.vt.toplam_odenen(ogrenci_no)
        self.ui.lblBorc.setText("Toplam ücret: " + str(ucret) + " TL   |   Ödenen: " + str(odenen) +
                                " TL   |   Kalan borç: " + str(ucret - odenen) + " TL")

    def odeme_ekle(self):
        ogrenci_no = self.secili_ogrenci()
        if ogrenci_no == None:
            QMessageBox.warning(self, "Uyarı", "Lütfen bir öğrenci seçiniz...")
            return
        try:
            self.vt.odeme_ekle(ogrenci_no, self.ui.spnTutar.value(), self.ui.txtAciklama.text())
            QMessageBox.information(self, "Bilgi", "Ödeme kaydedildi.")
            self.ui.spnTutar.setValue(0)
            self.ui.txtAciklama.setText("")
            self.listele()
        except ValueError as hata:
            QMessageBox.warning(self, "Uyarı", str(hata))

    def odeme_sil(self):
        satir = self.ui.tblOdemeler.currentRow()
        if satir == -1:
            QMessageBox.warning(self, "Uyarı", "Lütfen tablodan bir ödeme seçiniz...")
            return
        cevap = QMessageBox.question(self, "Onay", "Bu ödemeyi silmek istediğinize emin misiniz?")
        if cevap == QMessageBox.Yes:
            self.vt.odeme_sil(self.odemeler[satir]["_id"])
            QMessageBox.information(self, "Bilgi", "Ödeme silindi.")
            self.listele()