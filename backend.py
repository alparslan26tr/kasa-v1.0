from cryptography.fernet import Fernet
import os

class KriptoMotoru:
    def __init__(self):
        
        self.anahtar_dosyasi = "kasa.anahtar"
        self.anahtar = self.anahtar_yukle_veya_olustur()

    def anahtar_yukle_veya_olustur(self):
        
        
        if os.path.exists(self.anahtar_dosyasi):
            with open(self.anahtar_dosyasi, "rb") as dosya:
                return dosya.read()
        else:
            
            yeni_anahtar = Fernet.generate_key()
            with open(self.anahtar_dosyasi, "wb") as dosya:
                dosya.write(yeni_anahtar)
            return yeni_anahtar

    def sifrele(self, metin):
        
        f = Fernet(self.anahtar)
        
        sifreli_veri = f.encrypt(metin.encode())
        return sifreli_veri

    def coz(self, sifreli_veri):
        
        f = Fernet(self.anahtar)
        cozulmus_veri = f.decrypt(sifreli_veri)
        return cozulmus_veri.decode()
    




















    # TEST
if __name__ == "__main__":
    motor = KriptoMotoru()
    
    gizli_mesaj = "BLinkedn Şifrem: alp123"
    print(f"Orjinal: {gizli_mesaj}")
    
    # şifreleme
    sifreli_hal = motor.sifrele(gizli_mesaj)
    print(f"Şifrelenmiş Hali: {sifreli_hal}")
    
    # çözüm
    cozulmus_hal = motor.coz(sifreli_hal)
    print(f"Çözülmüş Hali: {cozulmus_hal}")