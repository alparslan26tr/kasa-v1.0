import sqlite3
from backend import KriptoMotoru

class VeritabaniYoneticisi:
    def __init__(self):
        self.db_adi = "kasa.db"
        self.motor = KriptoMotoru()
        self.tablo_olustur()
        self.varsayilan_sifre_kontrol() # Program ilk açıldığında çalışır

    def baglanti_ac(self):
        return sqlite3.connect(self.db_adi)

    def tablo_olustur(self):
        baglanti = self.baglanti_ac()
        imlec = baglanti.cursor()
        
        # 1. Şifrelerin tutulduğu tablo
        imlec.execute("""
            CREATE TABLE IF NOT EXISTS sifreler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                site_adi TEXT,
                kullanici_adi TEXT,
                sifreli_sifre BLOB
            )
        """)
        
        # 2. YENİ: Ana Şifrenin tutulduğu ayarlar tablosu
        imlec.execute("""
            CREATE TABLE IF NOT EXISTS ayarlar (
                anahtar TEXT PRIMARY KEY,
                deger TEXT
            )
        """)
        
        baglanti.commit()
        baglanti.close()

    def varsayilan_sifre_kontrol(self):
        """Eğer veritabanında hiç şifre yoksa, varsayılanı '1234' yap"""
        mevcut_sifre = self.ana_sifreyi_getir()
        if mevcut_sifre is None:
            # İlk defa çalışıyor, şifreyi 1234 yapalım
            self.ana_sifreyi_guncelle("1234")

    # --- ANA ŞİFRE YÖNETİMİ ---
    def ana_sifreyi_getir(self):
        baglanti = self.baglanti_ac()
        imlec = baglanti.cursor()
        imlec.execute("SELECT deger FROM ayarlar WHERE anahtar = 'master_pass'")
        sonuc = imlec.fetchone()
        baglanti.close()
        return sonuc[0] if sonuc else None

    def ana_sifreyi_guncelle(self, yeni_sifre):
        baglanti = self.baglanti_ac()
        imlec = baglanti.cursor()
        # Varsa güncelle, yoksa ekle (REPLACE komutu)
        imlec.execute("REPLACE INTO ayarlar (anahtar, deger) VALUES ('master_pass', ?)", (yeni_sifre,))
        baglanti.commit()
        baglanti.close()

    # --- STANDART İŞLEMLER ---
    def sifre_ekle(self, site, kadi, gercek_sifre):
        sifreli_veri = self.motor.sifrele(gercek_sifre)
        baglanti = self.baglanti_ac()
        imlec = baglanti.cursor()
        imlec.execute("INSERT INTO sifreler (site_adi, kullanici_adi, sifreli_sifre) VALUES (?, ?, ?)", 
                      (site, kadi, sifreli_veri))
        baglanti.commit()
        baglanti.close()

    def kayit_sil(self, id):
        baglanti = self.baglanti_ac()
        imlec = baglanti.cursor()
        imlec.execute("DELETE FROM sifreler WHERE id = ?", (id,))
        baglanti.commit()
        baglanti.close()

    def listele(self):
        baglanti = self.baglanti_ac()
        imlec = baglanti.cursor()
        imlec.execute("SELECT id, site_adi, kullanici_adi, sifreli_sifre FROM sifreler")
        veriler = imlec.fetchall()
        baglanti.close()

        cozulmus_liste = []
        for veri in veriler:
            kayit_id = veri[0]
            site = veri[1]
            kadi = veri[2]
            sifreli_sifre = veri[3]
            try:
                gercek_sifre = self.motor.coz(sifreli_sifre)
            except:
                gercek_sifre = "HATA"
            
            cozulmus_liste.append({"id": kayit_id, "site": site, "kadi": kadi, "sifre": gercek_sifre})
        return cozulmus_liste