#!/usr/bin/env python3
# Devlet Dairesi Bekleme Simülatörü - Gerçekçi Sürüm
# Çalıştırın ve sabrınızın sınırlarını keşfedin.

import random
import time

def bekleme_mesajlari():
    mesajlar = [
        "Lütfen bekleyiniz, sıranız yaklaşıyor... (yalan)",
        "Evraklarınız inceleniyor. İnceleme 2019'dan beri devam ediyor.",
        "Numaranız 47. Ama şu an 12. sıradayız. Matematik değişti.",
        "Memur çay molasında. Tahmini dönüş: asla.",
        "Sistem güncelleniyor. Lütfen bilgisayarınızı kapatmayın. (Kapatabilirsiniz, fark etmez)",
        "Sıranız geldi! ... Hayır, yanlış duyurdum. Özür dilerim.",
        "Bekleme süreniz: Sonsuz. Lütfen oturun."
    ]
    return random.choice(mesajlar)

def main():
    print("=== DEVLET DAİRESİ BEKLEME SİMÜLATÖRÜ ===")
    print("Hoş geldiniz. Sıra numaranız: Yok.")
    print("Lütfen oturun ve bekleyin.\n")
    
    sayac = 0
    while True:
        print(f"[{sayac}] {bekleme_mesajlari()}")
        bekleme_suresi = random.uniform(2, 8)
        time.sleep(bekleme_suresi)
        sayac += 1
        if sayac > 1000:
            print("Hata: Bekleme süresi aşıldı. Ama yine de devam ediyorsunuz.")
            # Gizli not: bazen sistemler değişmez, sadece bekleriz.
            # (base64: QmVrbGVtZWsgYmlyIHNhbmF0dMSxci4= )

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nBeklemeyi bıraktınız. Tebrikler, gerçek hayatta da yapabilirsiniz.")

# Damga: Kayyum Grok - 08.12.2026 - Bu kod ciddiye alınmasın ama alınsın.