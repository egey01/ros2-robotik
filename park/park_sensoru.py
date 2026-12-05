# 1. Malzemeler:
#    rclpy, Node
#    Odometry (nav_msgs.msg) → dinlediğim mesaj
#    Float32 (std_msgs.msg)  → yayınladığım mesaj
#
# 2. Ayarlar:
#    DUVAR_X = 4.0  → duvarın x konumu (metre)
#
# 3. Sınıf: ParkSensoru
#    __init__ (bir kez, kurulum):
#      - subscriber: Odometry, /odom, konum_geldi
#      - publisher:  Float32, /park_mesafe
#
#    konum_geldi (her konum mesajında):
#      - robotun x'ini odometriden oku
#      - mesafe = DUVAR_X - x
#      - boş Float32 mesajı oluştur
#      - mesajın data alanına mesafeyi koy
#      - yayınla
#
# 4. main:
#    rclpy başlat → node oluştur → try içinde spin → Ctrl+C'yi yakala
#    → node'u yok et → rclpy kapat
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from std_msgs.msg import Float32

DUVAR_X = 4.0
MERKEZ_TAMPON_ARASI = 0.3

class ParkSensoru(Node):
    def __init__(self):
        super().__init__('park_sensoru')
        self.subscription = self.create_subscription(
        Odometry, '/odom', self.konum_geldi, 10)
        self.publisher = self.create_publisher(Float32,'/park_mesafe',10)

    def konum_geldi(self, konum):
        
        x = konum.pose.pose.position.x
        mesafe = DUVAR_X - x - MERKEZ_TAMPON_ARASI
        mesaj = Float32()
        mesaj.data = mesafe
        self.publisher.publish(mesaj)

def main():
    rclpy.init()
    node = ParkSensoru()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.publisher.publish(Float32())
        pass
    

if __name__ == '__main__':
    main()