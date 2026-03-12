import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PyPDF2 import PdfReader

def hesapla_toplam_sayfa():
    # Klasör seçme diyaloğunu aç
    ana_pencere = tk.Tk()
    ana_pencere.withdraw()  # Ana pencereyi gizle, sadece diyalog görünsün
    
    klasor_yolu = filedialog.askdirectory(title="PDF'lerin bulunduğu klasörü seçin")
    
    if not klasor_yolu:
        return # Kullanıcı iptal ederse çık

    toplam_sayfa = 0
    pdf_sayisi = 0
    hata_sayisi = 0

    try:
        # Klasördeki dosyaları tara
        for dosya in os.listdir(klasor_yolu):
            if dosya.lower().endswith(".pdf"):
                pdf_yolu = os.path.join(klasor_yolu, dosya)
                try:
                    with open(pdf_yolu, "rb") as f:
                        reader = PdfReader(f)
                        toplam_sayfa += len(reader.pages)
                        pdf_sayisi += 1
                except Exception:
                    hata_sayisi += 1
        
        # Sonucu kullanıcıya göster
        mesaj = f"Taranan PDF sayısı: {pdf_sayisi}\nToplam Sayfa Sayısı: {toplam_sayfa}"
        if hata_sayisi > 0:
            mesaj += f"\n\nNot: {hata_sayisi} dosya okunurken hata oluştu."
            
        messagebox.showinfo("Sonuç", mesaj)
        
    except Exception as e:
        messagebox.showerror("Hata", f"Bir hata oluştu: {e}")

if __name__ == "__main__":
    hesapla_toplam_sayfa()