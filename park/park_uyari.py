# 1. Malzemeler:
#    rclpy, Node
#    Float32 (std_msgs.msg) → dinlediğim mesaj (/park_mesafe)
#    (Hiçbir şey yayınlamıyorum, sadece terminale BİP yazıyorum)
#
# 2. Ayarlar:
#    UZAK_SINIR = 1.5      → bunun üstünde sessiz (metre)
#    YAKIN_SINIR = 0.3     → bunun altında sürekli öt (metre)
#    ZAMAN_ADIMI = 0.05    → timer kaç saniyede bir çalışsın (saniyede 20 kez)
#
# 3. Sınıf: ParkUyari
#    __init__ (bir kez, kurulum):
#      - subscriber: Float32, /park_mesafe, mesafe_geldi
#      - timer: ZAMAN_ADIMI, kontrol_et
#      - self.mesafe = 100.0
#          (KARAR 1: Sensörden bilgi yokken sessiz kalsın. 0.0 olsaydı
#           node açılır açılmaz "çarptık!" diye öterdi: yalan alarm.)
#      - self.sayac = 0
#
#    mesafe_geldi (her mesafe mesajında):
#      - self.mesafe = gelen mesajın data alanı
#      (başka hiçbir şey yapma!)
#
#    kontrol_et (saniyede 20 kez):
#      - sayacı 1 artır
#      (KARAR 2: Önce en uzak durumu, sonra en yakını sor, kalan ortadır.
#       Sıralama B'de mesafe 0.2 iken ilk soru "1.5'ten küçük mü?" evet der
#       ve sürekli ötmesi gereken yerde aralıklı öterdi.)
#      - eğer mesafe > UZAK_SINIR:
#            hiçbir şey yapma (sessiz)
#      - değilse eğer mesafe < YAKIN_SINIR:
#            BİİİP yazdır (her çağrıda)
#            sayacı sıfırla
#      - değilse (arada):
#            aralik = self.mesafe / UZAK_SINIR           (saniye)
#            gereken_cagri = aralik / ZAMAN_ADIMI
#              (KARAR 3: 0.5 saniye / 0.05 saniye = 10 çağrı.
#               "Bu sürenin içine kaç adım sığar?" sorusu bölmedir.)
#            eğer sayac >= gereken_cagri:
#                BİP yazdır
#                sayacı sıfırla
#
# 4. main:
#    rclpy başlat → node oluştur → try içinde spin → Ctrl+C'yi yakala
#    → node'u yok et → rclpy kapat
#    (güvenli kapanış yok: bu node hiçbir şeyi hareket ettirmiyor)

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

UZAK_SINIR = 1.5
YAKIN_SINIR = 0.3
ZAMAN_ADIMI = 0.05

class ParkUyari(Node):
    def __init__(self):
        super().__init__('park_uyari')
        self.subscription = self.create_subscription(
        Float32, '/park_mesafe', self.mesafe_geldi, 10)
        self.timer = self.create_timer(ZAMAN_ADIMI, self.kontrol_et)
        self.mesafe = 100.0
        self.sayac = 0

    def mesafe_geldi(self, mesaj):
        self.mesafe = mesaj.data

    def kontrol_et(self):
        self.sayac += 1
        if self.mesafe > UZAK_SINIR:
            pass
        elif self.mesafe < YAKIN_SINIR:
            print("BİİİP")
            self.sayac = 0
        else:
            aralik = self.mesafe / UZAK_SINIR
            gereken_cagri = aralik / ZAMAN_ADIMI
            if self.sayac >= gereken_cagri:
                print("BİP")
                self.sayac = 0


def main():
    rclpy.init()
    node = ParkUyari()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()
    

if __name__ == '__main__':
    main()    