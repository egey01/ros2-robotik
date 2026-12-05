import sys
import termios
import tty
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

MAX_HIZ = 0.5
MAX_DONUS_HIZI = 1.0

def tus_oku():
    eski_ayarlar = termios.tcgetattr(sys.stdin)
    try:
        tty.setraw(sys.stdin.fileno())
        tus = sys.stdin.read(1)
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, eski_ayarlar)
    return tus

class KlavyeAraba(Node):
    def __init__(self):
        super().__init__('klavye_araba')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.ileri_hiz = 0.0
        self.donus_hizi = 0.0  

    def hareket_et(self, tus):
        if tus == 'w':
            self.ileri_hiz += 0.1
            
        elif tus == 's':
            self.ileri_hiz += -0.1
        elif tus == 'a':
            self.donus_hizi += 0.2
            
        elif tus == 'd':
            self.donus_hizi += -0.2
            
        elif tus == 'x':
            self.donus_hizi = 0.0
        elif tus == ' ':
            self.ileri_hiz = 0.0
            self.donus_hizi = 0.0
        else:
            return
        # Hızı sınırla
        self.ileri_hiz = max(min(self.ileri_hiz, MAX_HIZ), -MAX_HIZ)
        self.donus_hizi = max(min(self.donus_hizi, MAX_DONUS_HIZI), -MAX_DONUS_HIZI)
        mesaj = Twist()
        mesaj.linear.x = self.ileri_hiz
        mesaj.angular.z = self.donus_hizi
        

        self.publisher.publish(mesaj)
def main():
    rclpy.init()
    node = KlavyeAraba()
    while rclpy.ok():
        tus = tus_oku()
        if tus == 'q':
            break
        node.hareket_et(tus)
    node.publisher.publish(Twist())   # çıkmadan önce son kez "dur" de
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()