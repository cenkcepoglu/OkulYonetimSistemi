import os
import sys
import traceback
from PyQt5.QtWidgets import QApplication
from Ekranlar.giris_ekrani import GirisEkrani



def hata_goster(tur, deger, iz):
    traceback.print_exception(tur, deger, iz)

sys.excepthook = hata_goster
app = QApplication(sys.argv)
stil_yolu = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stil.qss")
with open(stil_yolu, encoding="utf-8") as dosya:
    app.setStyleSheet(dosya.read())
pencere = GirisEkrani()
pencere.show()
app.exec_()


