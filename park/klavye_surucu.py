import sys
import termios
import tty
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

ILERI_HIZ = 0.3
DONUS_HIZ = 1.0

def tus_oku():
    eski_ayarlar = termios.tcgetattr(sys.stdin)
    try:
        tty.setraw(sys.stdin.fileno())
        tus = sys.stdin.read(1)
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, eski_ayarlar)
    return tus

class KlavyeSurucu(Node):
    def __init__(self):
        super().__init__('klavye_surucu')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)

    def hareket_et(self, tus):
        mesaj = Twist()
        if tus == 'w':
            mesaj.linear.x = ILERI_HIZ
        elif tus == 's':
            mesaj.linear.x = -ILERI_HIZ
        elif tus == 'a':
            mesaj.angular.z = DONUS_HIZ
        elif tus == 'd':
            mesaj.angular.z = -DONUS_HIZ
        elif tus == ' ':
            pass
        else:
            return
        self.publisher.publish(mesaj)
def main():
    rclpy.init()
    node = KlavyeSurucu()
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