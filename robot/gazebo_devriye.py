
# import math
# import rclpy
# from rclpy.node import Node
# from nav_msgs.msg import Odometry
# from geometry_msgs.msg import Twist

# ROTA = [(2, 0), (2, 2), (0, 2), (0, 0)]
# K_HIZ = 3.0
# MAKS_HIZ = 0.5
# K_DONUS = 2.0
# TOLERANS = 0.1



# class HedefeGidici(Node):
#     def __init__(self):
#         super().__init__('hedefe_gidici')
#         self.subscription = self.create_subscription(
#             Odometry, '/odom', self.konum_geldi, 10)
#         self.publisher = self.create_publisher(Twist,'/cmd_vel',10)
#         self.hedef_no = 0
#         self.tur_sayısı = 0
        
        
#     def konum_geldi(self, konum):
        
#         x = konum.pose.pose.position.x
#         y = konum.pose.pose.position.y
#         q = konum.pose.pose.orientation
#         yon = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y * q.y + q.z * q.z))
#         hedef_x, hedef_y = ROTA[self.hedef_no]
#         dx = hedef_x - x
#         dy = hedef_y - y
#         mesafe = math.hypot(dx, dy)
#         hedef_aci = math.atan2(dy, dx)
#         aci_farki = hedef_aci - yon 
#         aci_farki = math.atan2(math.sin(aci_farki), math.cos(aci_farki))
        
#         mesaj = Twist()
#         if mesafe > TOLERANS:
#             mesaj.linear.x = min(K_HIZ * mesafe, MAKS_HIZ) 
#             mesaj.angular.z = K_DONUS * aci_farki
#         else:
#             self.get_logger().info(
#                 f'{self.hedef_no + 1}. hedefe varıldı'
#             )
#             self.hedef_no += 1
#         if self.hedef_no >= len(ROTA):
#             self.hedef_no = 0
#             self.tur_sayısı += 1
#             self.get_logger().info(
#                 f'{self.tur_sayısı}. tur tamamlandı'
#             )
#         self.publisher.publish(mesaj)

# def main():
#     rclpy.init()
#     node = HedefeGidici()
#     try:
#         rclpy.spin(node)
#     except KeyboardInterrupt:
#         node.publisher.publish(Twist())
#         pass
#     node.destroy_node()
#     rclpy.shutdown()


# if __name__ == '__main__':
#     main()
