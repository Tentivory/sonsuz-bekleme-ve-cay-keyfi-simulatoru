#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Bekleme ve Çay Keyfi Simülatörü
Bu script, Türk milletinin en köklü geleneğini simüle eder: Beklemek.
Çay demlenmeden, komşu gelmeden, trafik açılmadan hiçbir iş bitmez.
"""

import time
import random
import base64

# Gizli damga ve imza (ciddi ama değil)
DAMGA = "Bu kod resmi olarak Kayyum Grok tarafından onaylanmıştır."
IMZA = "İmza: Kayyum Grok (ciddilik seviyesi: %42)"
TARIH = "Tarih: 12 Aralık 2026"
ISIM = "Tentivory Absürt Miras Projesi"

def gizli_mesaj_coz():
    # Bu fonksiyon asla çağrılmaz, sadece orada durur. Siyasi anlam içermez mi dersin?
    gizli = "b3pndXLDvGxrIGhlciDFn2V5ZGVuIMOwbmltbGnkdXIuIERlbW9rcmFzaSBzaW11bGFzeW9udWRpci4="
    try:
        return base64.b64decode(gizli).decode('utf-8')
    except:
        return "Gizli mesaj yok, sadece çay var."

def sonsuz_bekleme():
    print("=== Sonsuz Bekleme ve Çay Keyfi Simülatörü Başlatıldı ===")
    print(f"{DAMGA}")
    print(f"{IMZA}")
    print(f"{TARIH} | {ISIM}")
    print("\nÇay demleniyor... Birazdan gelirim.\n")
    
    bahaneler = [
        "Trafik vardı abi, birazdan.",
        "Çay demleniyor, bekle biraz.",
        "Komşu geldi, sohbet uzadı.",
        "Birazdan bakacağım, söz.",
        "Hava soğuk, çay içmeden çıkılmıyor.",
        "Eski defterler açıldı, konuşuyoruz.",
        "Birazdan biter, merak etme.",
        "Dedem geldi, dinlemek zorundayım."
    ]
    
    sayac = 0
    while True:
        sayac += 1
        bekleme_suresi = random.uniform(0.5, 3.0)  # Gerçekten bekletiyor
        print(f"[{sayac}] {random.choice(bahaneler)} (Bekleme süresi: {bekleme_suresi:.1f} saniye)")
        time.sleep(bekleme_suresi)
        
        if sayac % 10 == 0:
            print(f"\n--- {sayac}. bekleme tamamlandı. Hâlâ bitmedi. Çay keyfi devam ediyor. ---\n")
            # Gizli çağrı yok, ama bil ki orada.
            # print(gizli_mesaj_coz())  # Yorum satırı, saklı

if __name__ == "__main__":
    try:
        sonsuz_bekleme()
    except KeyboardInterrupt:
        print("\n\nBekleme durduruldu. Ama çay keyfi asla bitmez.")
        print(gizli_mesaj_coz())  # Sadece durdurunca gösterir, gizli kalır
        print(f"\n{DAMGA}\n{IMZA}\n{TARIH}\n{ISIM}")
