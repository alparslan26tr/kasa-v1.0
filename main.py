import customtkinter as ctk
from database import VeritabaniYoneticisi

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

class IronVaultApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.db = VeritabaniYoneticisi()
        self.title(" Güvenli Kasa 🔒")
        self.geometry("700x500")
        self.resizable(False, False)

        self.giris_ekrani_ciz()

    
    def giris_ekrani_ciz(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.geometry("400x300")
        
        ctk.CTkLabel(self, text="🛡️ KASA", font=("Impact", 30)).pack(pady=40)
        self.master_pass_entry = ctk.CTkEntry(self, placeholder_text="Ana Şifre", show="*", width=200)
        self.master_pass_entry.pack(pady=10)
        
        self.bind('<Return>', lambda event: self.kontrol_et())

        ctk.CTkButton(self, text="KİLİDİ AÇ", command=self.kontrol_et, width=200).pack(pady=10)
        self.hata_label = ctk.CTkLabel(self, text="", text_color="red")
        self.hata_label.pack(pady=5)

    def kontrol_et(self):
        girilen = self.master_pass_entry.get()
        
        gercek_sifre = self.db.ana_sifreyi_getir()

        if girilen == gercek_sifre:
            self.unbind('<Return>')
            self.kasa_arayuzunu_ciz()
        else:
            self.hata_label.configure(text="⛔ Hatalı Şifre!")

    
    def kasa_arayuzunu_ciz(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.geometry("850x550") 

        L
        sol_panel = ctk.CTkFrame(self, width=250)
        sol_panel.pack(side="left", fill="y", padx=10, pady=10)

        ctk.CTkLabel(sol_panel, text="YENİ KAYIT", font=("Arial", 20, "bold")).pack(pady=20)
        
        self.giris_site = ctk.CTkEntry(sol_panel, placeholder_text="Site Adı")
        self.giris_site.pack(pady=10, padx=10)
        self.giris_kadi = ctk.CTkEntry(sol_panel, placeholder_text="Kullanıcı Adı")
        self.giris_kadi.pack(pady=10, padx=10)
        self.giris_sifre = ctk.CTkEntry(sol_panel, placeholder_text="Şifre", show="*")
        self.giris_sifre.pack(pady=10, padx=10)

        ctk.CTkButton(sol_panel, text="💾 Şifrele ve Kaydet", command=self.kayit_ekle, fg_color="green").pack(pady=10)
        
        
        ctk.CTkFrame(sol_panel, height=2, fg_color="gray").pack(fill="x", pady=20, padx=10)

        
        ctk.CTkButton(sol_panel, text="⚙️ Ana Şifreyi Değiştir", command=self.sifre_degistir_penceresi_ac, fg_color="#F57F17").pack(pady=10)

        
        ctk.CTkButton(sol_panel, text="🔒 Kilitle ve Çık", command=self.giris_ekrani_ciz, fg_color="red").pack(side="bottom", pady=20)
        
        self.durum_label = ctk.CTkLabel(sol_panel, text="", text_color="yellow")
        self.durum_label.pack(pady=5)

        
        self.sag_panel = ctk.CTkScrollableFrame(self, label_text="KASADAKİ ŞİFRELERİM")
        self.sag_panel.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        
        self.listeyi_guncelle()

    
    def sifre_degistir_penceresi_ac(self):
        
        self.ayar_penceresi = ctk.CTkToplevel(self)
        self.ayar_penceresi.title("Şifre Değiştir")
        self.ayar_penceresi.geometry("300x300")
        
        self.ayar_penceresi.attributes("-topmost", True) 

        ctk.CTkLabel(self.ayar_penceresi, text="Şifre Değişikliği", font=("Arial", 16, "bold")).pack(pady=20)

        self.eski_sifre_giris = ctk.CTkEntry(self.ayar_penceresi, placeholder_text="Eski Şifreniz", show="*")
        self.eski_sifre_giris.pack(pady=10)

        self.yeni_sifre_giris = ctk.CTkEntry(self.ayar_penceresi, placeholder_text="Yeni Şifreniz", show="*")
        self.yeni_sifre_giris.pack(pady=10)

        ctk.CTkButton(self.ayar_penceresi, text="GÜNCELLE", command=self.sifreyi_guncelle_islem).pack(pady=20)
        
        self.ayar_durum = ctk.CTkLabel(self.ayar_penceresi, text="", text_color="red")
        self.ayar_durum.pack()

    def sifreyi_guncelle_islem(self):
        eski = self.eski_sifre_giris.get()
        yeni = self.yeni_sifre_giris.get()
        
        
        gercek_eski = self.db.ana_sifreyi_getir()

        if eski == gercek_eski:
            if len(yeni) > 0:
                self.db.ana_sifreyi_guncelle(yeni)
                self.ayar_durum.configure(text="Başarıyla Değişti! ✅", text_color="green")
                
                self.ayar_penceresi.after(1000, self.ayar_penceresi.destroy)
            else:
                self.ayar_durum.configure(text="Yeni şifre boş olamaz!", text_color="yellow")
        else:
            self.ayar_durum.configure(text="Eski şifre hatalı! ⛔", text_color="red")

    
    def kayit_ekle(self):
        if self.giris_site.get() and self.giris_kadi.get() and self.giris_sifre.get():
            self.db.sifre_ekle(self.giris_site.get(), self.giris_kadi.get(), self.giris_sifre.get())
            self.giris_site.delete(0, 'end')
            self.giris_kadi.delete(0, 'end')
            self.giris_sifre.delete(0, 'end')
            self.durum_label.configure(text="Kaydedildi! ✅", text_color="green")
            self.listeyi_guncelle()
        else:
            self.durum_label.configure(text="Boş alan bırakma!", text_color="red")

    def sil_ve_guncelle(self, id):
        self.db.kayit_sil(id)
        self.listeyi_guncelle()

    def listeyi_guncelle(self):
        for widget in self.sag_panel.winfo_children():
            widget.destroy()

        kayitlar = self.db.listele()
        for kayit in kayitlar:
            satir = ctk.CTkFrame(self.sag_panel)
            satir.pack(fill="x", pady=5)
            
            bilgi = f"{kayit['site']} | {kayit['kadi']}"
            ctk.CTkLabel(satir, text=bilgi, anchor="w", font=("Arial", 14)).pack(side="left", padx=10)
            
            sil_butonu = ctk.CTkButton(satir, text="🗑️", width=40, fg_color="#B71C1C", hover_color="red",
                                       command=lambda k_id=kayit['id']: self.sil_ve_guncelle(k_id))
            sil_butonu.pack(side="right", padx=5)

            ctk.CTkLabel(satir, text=f"🔑 {kayit['sifre']}", text_color="#00E5FF", font=("Arial", 14, "bold")).pack(side="right", padx=10)

if __name__ == "__main__":
    app = IronVaultApp()
    app.mainloop()