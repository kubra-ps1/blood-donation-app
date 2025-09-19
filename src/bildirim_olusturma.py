from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017/")
db = client["hastane"]
hastaneBildirimleri = db["hastane_bildirimleri"]
from datetime import  datetime

#bildirim1={"ad":"MARMARA EĞİTİM VE ARAŞTIRMA HASTANESİ","kan":"B RH(+)","konum":"Kütahya merkez Halil dervişoğlu sokağı yunus bulvarı","olusturulma_tarihi":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"silinme_sursi":1}
#hastaneBildirimleri.insert_one(bildirim1)
#bildirim2={"ad":"ATATÜRK HASTANESİ","kan":"B RH(+)","konum":"küthya merkez osman sokağı yamanevler bulvarı","olusturulma_tarihi":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"silinme_suresi":1}
#hastaneBildirimleri.insert_one(bildirim2)
#bildirim3={"ad":"NİLÜFER HASTANESİ","kan":"A RH(-)","konum":"kütahya merkez dursun ali sokağı eşref bulvarı","olusturulma_tarihi":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"silinme_suresi":1}
#hastaneBildirimleri.insert_one(bildirim3)



#bildirim4={"ad":"ZEYNEP KAMİL HASTANESİ","kan":"0 RH(+)","konum":"Kütahya merkez yayha kemal beyatlı sokağı şanlı bulvarı","olusturulma_tarihi":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"silinme_suresi":1}
#hastaneBildirimleri.insert_one(bildirim4)

#bildirim={"ad":"EMSEY EĞİTİM ARAŞTIRMA HASTANESİ","kan":"0 RH(-)","konum":"Kütahya merkez Atilla ilhan sokağı çiçek bulvarı","olusturulma_tarihi":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"silinme_suresi":1}
#hastaneBildirimleri.insert_one(bildirim)

#bildirim={"ad":"DUMLUPINAR MEDENİYET  HASTANESİ","kan":"AB RH(-)","konum":"kütahya merkez anadolu sokağı bosna bulvarı","olusturulma_tarihi":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"silinme_suresi":1}
#hastaneBildirimleri.insert_one(bildirim)

#bildirim={"ad":"KÜTAHYA ÖZEL SAYGI HASTANESİ","kan":"AB RH(-)","konum":"kütahya merkez yaşar halil sokağı çiçek bulvarı","olusturulma_tarihi":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"silinme_sursi":1}
#hastaneBildirimleri.insert_one(bildirim)

bildirim={"ad":"GÖZTEPE EĞİTİM VE ARAŞTIRMA HASTANESİ","kan":"AB RH(-)","konum":"kütahya merkez akın sokağı  bulut bulvarı","olusturulma_tarihi":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"silinme_suresi":1}
hastaneBildirimleri.insert_one(bildirim)

