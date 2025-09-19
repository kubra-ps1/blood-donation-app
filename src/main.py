import sys
from PyQt5 import QtWidgets
from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QApplication, QDialog, QMainWindow, QMessageBox, QTableWidgetItem
from PyQt5.QtCore import QThread, pyqtSignal,Qt
from pymongo import MongoClient
import login
import sign
import home
import profil
import bagislarim
import hastanedetay
Ui_Login=login.Ui_Dialog
Ui_Sign=sign.Ui_Dialog
Ui_Home=home.Ui_MainWindow
Ui_Profil=profil.Ui_MainWindow
Ui_Bagislarim=bagislarim.Ui_MainWindow
Ui_Hastanedetay=hastanedetay.Ui_MainWindow

from datetime import datetime
import random

from PyQt5.QtCore import QThread, pyqtSignal, QTimer

class Mainapp:
    def __init__(self):
        try:
           self.client=MongoClient("mongodb://localhost:27017/")
           self.db=self.client["hastane"]
           self.hastaneBildirimleri=self.db["hastane_bildirimleri"]
           self.db1=self.client["Kullanıcılar"]
           self.kullanıcı_bilgileri=self.db1["kullanıcılar"]
           self.db2=self.client["Bagislar"]
           self.bagislar_koleksiyonu=self.db2["bagislar"]
           print("veritabanlarına baglanıldı")
        except Exception as err:
            print(f"veri tabanlarına bağlanılamadı hata : {err}")
        self.app=QApplication([])

        self.login_window=QDialog()
        self.login_ui=Ui_Login()
        self.login_ui.setupUi(self.login_window)

        self.sign_window=QDialog()
        self.sign_ui=Ui_Sign()
        self.sign_ui.setupUi(self.sign_window)

        self.home_window=QMainWindow()
        self.home_ui=Ui_Home()
        self.home_ui.setupUi(self.home_window)

        self.bagislarim_window=QMainWindow()
        self.bagislarim_ui=Ui_Bagislarim()
        self.bagislarim_ui.setupUi(self.bagislarim_window)

        self.hastanedetay_window=QMainWindow()
        self.hastanedetay_ui=Ui_Hastanedetay()
        self.hastanedetay_ui.setupUi(self.hastanedetay_window)

        self.profil_window=QMainWindow()
        self.profil_ui=Ui_Profil()
        self.profil_ui.setupUi(self.profil_window)
        self.login_window.show()

        self.login_ui.login_button.clicked.connect(self.login_function)
        self.login_ui.create_button.clicked.connect(self.goto_create)
        self.sign_ui.create_button.clicked.connect(self.sign_function)
        self.sign_ui.geri1_button.clicked.connect(self.geri1_function)
        self.home_ui.acil_button.clicked.connect(self.acil_function)
        self.home_ui.goster_button.clicked.connect(self.goster_function)
        self.home_ui.bagislar_button.clicked.connect(self.bagislarim_function)
        self.home_ui.profil_button.clicked.connect(self.profil_function)
        self.home_ui.cikis_button.clicked.connect(self.cikis_function)
        self.home_ui.geri2_button.clicked.connect(self.geri2_function)
        self.bagislarim_ui.geri3_button.clicked.connect(self.geri3_function)
        self.hastanedetay_ui.bagis_button.clicked.connect(self.bagisYap_function)
        self.hastanedetay_ui.pushButton.clicked.connect(self.geri4_function)
        self.profil_ui.geri5_button.clicked.connect(self.geri5_function)
        self.profil_ui.guncelle_button.clicked.connect(self.guncelle_function)

        try:
            self.update=QTimer()
            self.update.timeout.connect(self.update_hastane_bildirimi)
            self.update.start(120000)
        except Exception as err:
            print(err)

        self.silinme_suresi_kontrol()

        self.tabloyu_doldur(self.hastaneBildirimleri.find().sort("olusturulma_tarihi",-1))
        self.kanlar={
            "A RH(+)":["A RH(+)","A RH(-)","0 RH(+)","0 RH(-)"],
            "A RH(-)":["A RH(-)","0 RH(-)"],
            "B RH(+)":["B RH(+)","B RH(-)","0 RH(+)","0 RH(-)"],
            "B RH(-)":["B RH(-)","0 RH(-)"],
            "AB RH(+)":["A RH(+)","A RH(-)","B RH(+)","B RH(-)","AB RH(+)","AB RH(-)","0 RH(+)","0 RH(-)"],
            "AB RH(-)":["A RH(-)","B RH(-)","0 RH(-)","AB RH(-)"],
            "0 RH(+)":["0 RH(+)","0 RH(-)"],
            "0 RH(-)":["0 RH(-)"]
        }


    def login_function(self):
        username=self.login_ui.username_line.text()
        password=self.login_ui.password_line.text()
        self.user=None
        if username and password:
            sorgu={"$and":[{"username":username},{"password":password}]}
            user=self.kullanıcı_bilgileri.find_one(sorgu)
            if user:
                self.user=user
                QMessageBox.information(None,"başarılı giriş","başarılı bir şekilde giriş yaptınız")
                self.bagis_kontrol()
                self.profil_doldur()
                self.home_open()
            else:
                QMessageBox.warning(None,"error","kullanıcı bulunamadı")
        else:
            QMessageBox.warning(None,"error","lütfen boşlukları doldurunuz")
    def profil_doldur(self):
        self.profil_ui.username_profil.setText(self.user["username"])
        self.profil_ui.password_profil.setText(self.user["password"])
        self.profil_ui.age_profil.setText(self.user["age"])
        self.profil_ui.gender_profil.setText(self.user["gender"])
        self.profil_ui.weight_profil.setText(self.user["weight"])
        self.profil_ui.kan_profil.setText(self.user["blood group"])

    def home_open(self):
        self.login_window.close()
        self.home_window.show()
    def tabloyu_doldur(self,veriler):

        self.home_ui.tableWidget.setRowCount(0)
        self.home_ui.tableWidget.setColumnCount(3)
        self.home_ui.tableWidget.setHorizontalHeaderLabels(["HASTANE","KAN GRUBU","TARİH"])
        for index , veri in enumerate(veriler):
                hastane_ismi=veri["ad"]
                kan_grubu=veri["kan"]
                tarih=veri["olusturulma_tarihi"].split()
                zaman=tarih[0][5: ]+"-"+tarih[0][ 0: 4]
                tarih=tarih[1]+" "+zaman

                self.home_ui.tableWidget.insertRow(index)
                self.home_ui.tableWidget.setItem(index,0,QTableWidgetItem(hastane_ismi))
                self.home_ui.tableWidget.setItem(index,1,QTableWidgetItem(kan_grubu))
                self.home_ui.tableWidget.setItem(index,2,QTableWidgetItem(tarih))

        self.home_ui.tableWidget.cellClicked.connect(self.tiklandi)

        self.home_ui.tableWidget.verticalHeader().setVisible(True)
        self.home_ui.tableWidget.horizontalHeader().setVisible(True)
        header=self.home_ui.tableWidget.horizontalHeader()
        header.setStretchLastSection(True)
        self.home_ui.tableWidget.resizeColumnToContents(0)
        self.home_ui.tableWidget.resizeColumnToContents(1)
        self.home_ui.tableWidget.resizeColumnToContents(2)
        self.home_ui.tableWidget.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.home_ui.tableWidget.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
    def silinme_suresi_kontrol(self):
        try:
            simdi=datetime.now()
            bildirimler=self.hastaneBildirimleri.find()
            for bildirim in bildirimler:
                fark=simdi-datetime.strptime(bildirim["olusturulma_tarihi"],"%Y-%m-%d %H:%M:%S")
                gun=fark.days
                if gun > 1:
                    self.hastaneBildirimleri.delete_one(bildirim)
                    self.tabloyu_doldur(bildirimler)
                    QMessageBox.information(None,"silindi","hastane bildirimleri silindi")
        except Exception as err:
            print(err)

    def tiklandi(self,row,column):
        try:
            satir_verileri=[]
            for i in range(self.home_ui.tableWidget.columnCount()):
                hucre=self.home_ui.tableWidget.item(row,i)
                if hucre:
                    satir_verileri.append(hucre.text())
            isim,kan,tarih=satir_verileri[0],satir_verileri[1],satir_verileri[2]
            tarih=tarih.split()
            zaman=tarih[1][-4:]+"-"+tarih[1][:5]
            tarih=zaman+" "+tarih[0]

            self.hastaneDetay_open(isim,kan,tarih)
        except Exception as err:
            print(err)

    def hastaneDetay_open(self,isim,kan,tarih):
        try:
                self.home_window.close()
                self.hastane = self.hastaneBildirimleri.find_one({"ad": isim,"kan":kan,"olusturulma_tarihi":tarih})
                self.hastanedetay_ui.hastane_bilgi.setText(self.hastane["ad"])
                self.hastanedetay_ui.kan_bilgi.setText(self.hastane["kan"])
                self.hastanedetay_ui.konum_bilgi.setText(self.hastane["konum"])

                self.hastanedetay_window.show()
                print("hastane detay gosterildi")
        except Exception as err:
            print(f"hastane detay açılırken sorun oluştu {err}")


    def goto_create(self):
        self.login_window.close()
        self.sign_window.show()
    def  sign_function(self):

        username=self.sign_ui.username_line.text()
        password=self.sign_ui.password_line.text()
        confirim_password=self.sign_ui.confirim_line.text()
        age=self.sign_ui.age_line.text()
        weight=self.sign_ui.weight_line.text()
        blood=self.sign_ui.comboBox.currentText()
        durum= self.sign_ui.kadn_button.isChecked() or self.sign_ui.erkek_button.isChecked()
        if username and password and confirim_password and age  and   weight and blood and durum:
            gender= "KADIN" if self.sign_ui.kadn_button.isChecked()  else "ERKEK"
            if password == confirim_password:
                kayit={"username":username,"password":password,"age":age,"weight":weight,"gender":gender,"blood group":blood}
                self.kullanıcı_bilgileri.insert_one(kayit)
                QMessageBox.information(None,"tebrikler","başarılı bir şekilde kayıt oldunuz")

                self.sign_window.close()
                self.login_window.show()

            else:
                QMessageBox.warning(None,"error","şifreler uyuşmuyor")
        else:
            QMessageBox.warning(None,"error","lütfen boşlukları doldurunuz")
    def openlogin_function(self):
        self.login_window.show()
        self.sign_ui.close()
    def geri1_function(self):
        self.sign_window.close()
        self.login_window.show()
    def acil_function(self):
        try:
            veriler=self.hastaneBildirimleri.find({"durum":"acil"})
            self.tabloyu_doldur(veriler)
        except Exception as err:
            print(err)

    def goster_function(self):
        self.tabloyu_doldur(self.hastaneBildirimleri.find().sort("olusturulma_tarihi",-1))

    def bagislarim_function(self):
        self.home_window.close()
        self.bagislarim_window.show()
        bagis=None
        bagis=self.bagislar_koleksiyonu.find_one({"username":self.user["username"]})
        if bagis:
            self.bagislarim_ui.bagis_tabel.setRowCount(0)
            self.bagislarim_ui.bagis_tabel.setColumnCount(3)
            self.bagislarim_ui.bagis_tabel.setHorizontalHeaderLabels(["HASTANE","KAN GRUBU","BAĞIŞ TARİHİ"])
            bagislar=self.bagislar_koleksiyonu.find({"username":self.user["username"]}).sort("bagis_tarihi",-1)
            for index , icerik in enumerate(bagislar):
                hastane=icerik["hastane"]
                kan=icerik["kan"]
                bagis_tarihi=icerik["bagis_tarihi"]
                tarih=bagis_tarihi.strftime("%Y-%m-%d %H:%M:%S")
                tarih=tarih[5:10]+"-"+tarih[ : 4]+" "+tarih[-8: ]
                self.bagislarim_ui.bagis_tabel.insertRow(index)
                self.bagislarim_ui.bagis_tabel.setItem(index,0,QTableWidgetItem(hastane))
                self.bagislarim_ui.bagis_tabel.setItem(index, 1, QTableWidgetItem(kan))
                self.bagislarim_ui.bagis_tabel.setItem(index, 2, QTableWidgetItem(tarih))
            self.bagislarim_ui.bagis_tabel.verticalHeader().setVisible(True)
            self.bagislarim_ui.bagis_tabel.horizontalHeader().setVisible(True)

            header=self.bagislarim_ui.bagis_tabel.horizontalHeader()
            header.setStretchLastSection(True)
            self.bagislarim_ui.bagis_tabel.resizeColumnToContents(0)
            self.bagislarim_ui.bagis_tabel.resizeColumnToContents(1)
            self.bagislarim_ui.bagis_tabel.resizeColumnToContents(2)
            self.bagislarim_ui.bagis_tabel.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
            self.bagislarim_ui.bagis_tabel.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        else:
            self.bagislarim_ui.varmi_label.setText("HERHANGİ BİR BAĞIŞINIZ BULUNMAMAKTADIR")
    def profil_function(self):
            self.home_window.close()
            self.profil_window.show()
    def cikis_function(self):
        self.app.quit()
    def geri2_function(self):
        self.home_window.close()
        self.login_ui.username_line.clear()
        self.login_ui.password_line.clear()
        self.login_window.show()
    def geri3_function(self):
        self.bagislarim_window.close()
        self.home_window.show()

    def bagis_kontrol(self):
        self.son_bagis=None
        self.son_bagis = self.bagislar_koleksiyonu.find_one(
                        {"username": self.user["username"]}, sort=[("bagis_tarihi", -1)]
                    )
        self.kalan_sure=None
        if int(self.user["age"]) < 18 or  int(self.user["weight"]) < 50 or int(self.user["age"]) > 65:
            self.text="AKTİF DEĞİL"
            return self.profil_ui.bagis_profil.setText(self.text)

        if not self.son_bagis:
            self.text="AKTİF"
            return self.profil_ui.bagis_profil.setText(self.text)

        zaman=datetime.now()-self.son_bagis["bagis_tarihi"]
        gun=zaman.days
        bekleme_suresi=   90 if self.user["gender"].upper()== "KADIN" else 60
        self.kalan_sure=bekleme_suresi-gun
        self.text= "AKTİF DEĞİL" if  gun < bekleme_suresi else "AKTİF"
        self.profil_ui.bagis_profil.setText(self.text)


    def bagisYap_function(self):
            if  int(self.user["age"]) < 18  or int(self.user["age"]) > 65 :
                    QMessageBox.warning(None,"error","yaş sınırından dolayı bağış yapamazsınız")
                    return

            if int(self.user["weight"]) <50:
                QMessageBox.warning(None,"error","kilo sınırından dolayı bağış yapamazsınız")
                return

            if self.text == "AKTİF":
                    print("giriş")
                    if self.user["blood group"] in self.kanlar[self.hastane["kan"]]:
                        print("burda")
                        yeni_bagis={
                            "username":self.user["username"],
                            "hastane":self.hastane["ad"],
                            "bagis_tarihi":datetime.now(),
                            "kan":self.hastane["kan"]
                        }
                        self.bagislar_koleksiyonu.insert_one(yeni_bagis)
                        self.bagis_kontrol()
                        QMessageBox.information(None,"teşekkürler","bağişiniz başarılı bir şekilde gerçekleşti")
                    else:
                        QMessageBox.warning(None,"error","kan uyuşmazlığından dolayı bağış yapamazsınız")
            else:
                QMessageBox.information(None,"hatırlat",f"şuan bağış yapamazsınız kalan süre {self.kalan_sure}")



    def update_hastane_bildirimi(self):
        try:
                hastaneler= [ hastane["ad"] for  hastane in self.hastaneBildirimleri.find() ]
                name=random.choice(hastaneler)
                hastane=self.hastaneBildirimleri.find_one({"ad":name})
                kan=random.choice(["A RH(+)", "A RH(-)", "B RH(+)", "B RH(-)", "AB RH(+)", "AB RH(-)", "0 RH(+)", "0 RH(-)"])
                durum=random.choice(["acil","normal"])
                yeni_bildirim={
                    "ad":hastane["ad"],
                    "kan":kan,
                    "konum":hastane["konum"],
                    "olusturulma_tarihi":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "silinme_suresi":hastane["silinme_suresi"],
                    "durum":durum
                }
                self.hastaneBildirimleri.insert_one(yeni_bildirim)
                QMessageBox.information(None,"hayat bildirimi",f" {hastane['ad']}   {kan} kan çağrısı yapmaktadır ,  lütfen bildirimlerinizi kontrol ediniz")
                self.tabloyu_doldur(self.hastaneBildirimleri.find().sort("olusturulma_tarihi",-1))
        except Exception as err:
            print(f"update hata oluştu {err}")
    def geri4_function(self):
        self.hastanedetay_window.close()
        self.home_window.show()
    def geri5_function(self):
        self.profil_window.close()
        self.home_window.show()
    def guncelle_function(self):
        veri=self.profil_ui.input.currentText()
        update=self.profil_ui.guncelle_line.text().lower()
        if veri and update:
            id=self.user["_id"]
            result=self.kullanıcı_bilgileri.update_one({"_id":id},{"$set":{veri:update}})
            if result.modified_count>0:
                user=self.kullanıcı_bilgileri.find_one({"_id":id})
                self.user=user
                self.bagis_kontrol()
                self.profil_doldur()
            self.profil_ui.guncelle_line.clear()

        else:
            QMessageBox.warning(None,"error","lütfen boşlukları doldurunuz")

if __name__=="__main__":
    try:
        print("uygulama baslatılıyor")
        app=Mainapp()
        app.login_window.show()
        print("login ekranı gosteriliyor")
        app.app.exec_()
    except Exception as err:
        print(f"program calıstırılırken hata olustu hata : {err}")




