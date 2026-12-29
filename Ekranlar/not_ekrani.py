from PyQt5.QtWidgets import QWidget, QAbstractItemView, QHeaderView, QTableWidgetItem, QMessageBox
from ui.not_ui import Ui_Form


class NotEkrani(QWidget):
    def __init__(self, vt):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.vt = vt

        self.ui.spnVize.setRange(0, 100)
        self.ui.spnFinal.setRange(0, 100)

        tablo = self.ui.tblNotlar
        tablo.setColumnCount(6)
        tablo.setHorizontalHeaderLabels(["No", "Ad Soyad", "Vize", "Final", "Ortalama", "Durum"])
        tablo.setSelectionBehavior(QAbstractItemView.SelectRows)
        tablo.setEditTriggers(QAbstractItemView.NoEditTriggers)
        tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.ui.cmbKurs.currentTextChanged.connect(self.kurs_degisti)
        self.ui.btnNotKaydet.clicked.connect(self.not_kaydet)
        self.ui.btnNotSil.clicked.connect(self.not_sil)
        self.ui.tblNotlar.cellClicked.connect(self.not_secildi)

        self.kurslari_doldur()

    def secili_kurs(self):
        metin = self.ui.cmbKurs.currentText()
        if metin == "":
            return None
        return metin.split(" - ")[0]

    def kurslari_doldur(self):
        self.ui.cmbKurs.clear()
        for kurs in self.vt.kurs_listele():
            self.ui.cmbKurs.addItem(kurs["kurs_kodu"] + " - " + kurs["kurs_adi"])

    def kurs_degisti(self):
        self.ui.cmbOgrenci.clear()
        kurs_kodu = self.secili_kurs()
        if kurs_kodu == None:
            self.ui.tblNotlar.setRowCount(0)
            return
        for ogrenci in self.vt.kurs_ogrencileri(kurs_kodu):
            self.ui.cmbOgrenci.addItem(ogrenci["ogrenci_no"] + " - " + ogrenci["ad"] + " " + ogrenci["soyad"])
        self.notlari_listele()

    def notlari_listele(self):
        notlar = self.vt.not_listele(self.secili_kurs())
        self.ui.tblNotlar.setRowCount(len(notlar))
        toplam = 0
        for satir, notu in enumerate(notlar):
            ogrenci = self.vt.ogrenci_bul(notu["ogrenci_no"])
            if ogrenci != None:
                ad_soyad = ogrenci["ad"] + " " + ogrenci["soyad"]
            else:
                ad_soyad = "-"
            degerler = [notu["ogrenci_no"], ad_soyad, notu["vize"], notu["final"], notu["ortalama"], notu["durum"]]
            for sutun, deger in enumerate(degerler):
                self.ui.tblNotlar.setItem(satir, sutun, QTableWidgetItem(str(deger)))
            toplam = toplam + notu["ortalama"]

        if len(notlar) > 0:
            self.ui.lblOrtalama.setText("Kurs ortalaması: " + str(round(toplam / len(notlar), 2)))
        else:
            self.ui.lblOrtalama.setText("Kurs ortalaması: -")

    def not_kaydet(self):
        kurs_kodu = self.secili_kurs()
        if kurs_kodu == None or self.ui.cmbOgrenci.currentText() == "":
            QMessageBox.warning(self, "Uyarı", "Lütfen kurs ve öğrenci seçiniz...")
            return
        ogrenci_no = self.ui.cmbOgrenci.currentText().split(" - ")[0]
        try:
            self.vt.not_kaydet(ogrenci_no, kurs_kodu, self.ui.spnVize.value(), self.ui.spnFinal.value())
            QMessageBox.information(self, "Bilgi", "Not kaydedildi.")
            self.notlari_listele()
        except ValueError as hata:
            QMessageBox.warning(self, "Uyarı", str(hata))

    def not_secildi(self):
        satir = self.ui.tblNotlar.currentRow()
        ogrenci_no = self.ui.tblNotlar.item(satir, 0).text()
        for i in range(self.ui.cmbOgrenci.count()):
            if self.ui.cmbOgrenci.itemText(i).startswith(ogrenci_no + " - "):
                self.ui.cmbOgrenci.setCurrentIndex(i)
        self.ui.spnVize.setValue(int(self.ui.tblNotlar.item(satir, 2).text()))
        self.ui.spnFinal.setValue(int(self.ui.tblNotlar.item(satir, 3).text()))

    def not_sil(self):
        satir = self.ui.tblNotlar.currentRow()
        if satir == -1:
            QMessageBox.warning(self, "Uyarı", "Lütfen tablodan bir not seçiniz...")
            return
        cevap = QMessageBox.question(self, "Onay", "Bu notu silmek istediğinize emin misiniz?")
        if cevap == QMessageBox.Yes:
            ogrenci_no = self.ui.tblNotlar.item(satir, 0).text()
            self.vt.not_sil(ogrenci_no, self.secili_kurs())
            QMessageBox.information(self, "Bilgi", "Not silindi.")
            self.notlari_listele()