import pandas as pd
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QFileDialog, QMessageBox
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from ui.rapor_ui import Ui_Form


class RaporEkrani(QWidget):
    def __init__(self, vt):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.vt = vt

        self.figur = Figure()
        self.tuval = FigureCanvasQTAgg(self.figur)
        duzen = QVBoxLayout(self.ui.grafikAlani)
        duzen.addWidget(self.tuval)

        self.ui.cmbGrafik.addItems(["Kurslara göre öğrenci sayısı", "Kurs not ortalamaları", "Cinsiyet dağılımı"])
        self.ui.cmbGrafik.currentIndexChanged.connect(self.grafik_ciz)
        self.ui.btnExcel.clicked.connect(self.excel_aktar)


        self.yenile()

    def yenile(self):
        ozet = self.vt.ozet()
        self.ui.lblOzet.setText("Toplam öğrenci: " + str(ozet["ogrenci"]) +
                                "   |   Toplam kurs: " + str(ozet["kurs"]) +
                                "   |   Tahsil edilen: " + str(ozet["tahsilat"]) + " TL" +
                                "   |   Toplam borç: " + str(ozet["borc"]) + " TL")
        self.grafik_ciz()

    def grafik_ciz(self):
        self.figur.clear()
        eksen = self.figur.add_subplot(111)
        secim = self.ui.cmbGrafik.currentIndex()

        if secim == 0:
            kodlar = []
            sayilar = []
            for kurs in self.vt.kurs_listele():
                kodlar.append(kurs["kurs_kodu"])
                sayilar.append(self.vt.kayitli_sayisi(kurs["kurs_kodu"]))
            eksen.bar(kodlar, sayilar)
            eksen.set_title("Kurslara Göre Öğrenci Sayısı")
            eksen.set_ylabel("Öğrenci sayısı")

        elif secim == 1:
            kodlar = []
            ortalamalar = []
            for kurs in self.vt.kurs_listele():
                notlar = self.vt.not_listele(kurs["kurs_kodu"])
                if len(notlar) > 0:
                    toplam = 0
                    for notu in notlar:
                        toplam = toplam + notu["ortalama"]
                    kodlar.append(kurs["kurs_kodu"])
                    ortalamalar.append(toplam / len(notlar))
            eksen.bar(kodlar, ortalamalar)
            eksen.axhline(50, linestyle="--")
            eksen.set_title("Kurs Not Ortalamaları (kesikli çizgi: geçme sınırı)")
            eksen.set_ylim(0, 100)

        else:
            kiz = 0
            erkek = 0
            for ogrenci in self.vt.ogrenci_listele():
                if ogrenci.get("cinsiyet") == "Kız":
                    kiz = kiz + 1
                elif ogrenci.get("cinsiyet") == "Erkek":
                    erkek = erkek + 1
            if kiz + erkek > 0:
                eksen.pie([kiz, erkek], labels=["Kız", "Erkek"], autopct="%1.0f%%")
            eksen.set_title("Cinsiyet Dağılımı")

        self.tuval.draw()

    def excel_aktar(self):
        yol, _ = QFileDialog.getSaveFileName(self, "Excel'e Aktar", "ogrenci_raporu.xlsx", "Excel Dosyası (*.xlsx)")
        if yol == "":
            return

        satirlar = []
        for ogrenci in self.vt.ogrenci_listele():
            no = ogrenci["ogrenci_no"]
            satirlar.append({"No": no,
                             "Ad": ogrenci["ad"],
                             "Soyad": ogrenci["soyad"],
                             "Sınıf": ogrenci.get("sinif", ""),
                             "Toplam Ücret": self.vt.toplam_ucret(no),
                             "Ödenen": self.vt.toplam_odenen(no),
                             "Kalan Borç": self.vt.kalan_borc(no)})
        try:
            pd.DataFrame(satirlar).to_excel(yol, index=False)
            QMessageBox.information(self, "Bilgi", "Rapor kaydedildi:\n" + yol)
        except PermissionError:
            QMessageBox.warning(self, "Uyarı", "Dosya kaydedilemedi. Dosya Excel'de açıksa kapatıp tekrar deneyin.")