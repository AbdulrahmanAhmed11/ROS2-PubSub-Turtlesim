import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time
import math

class SquareTurtle(Node):
    def __init__(self):
        super().__init__('square_turtle')
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        # سرعة الحركة والدوران
        self.speed = 2.0
        self.turn_speed = 1.5
        # انتظار ثانية قبل البدء للتأكد من جاهزية المحاكاة
        time.sleep(1)
        self.draw_square()

    def move_straight(self):
        msg = Twist()
        msg.linear.x = self.speed
        msg.angular.z = 0.0
        self.publisher_.publish(msg)
        # تمشي لخط مستقيم لمدة ثانية ونصف
        time.sleep(1.5)
        
        # التوقف بعد المشي
        msg.linear.x = 0.0
        self.publisher_.publish(msg)
        time.sleep(0.5)

    def turn_90_degrees(self):
        msg = Twist()
        msg.linear.x = 0.0
        msg.angular.z = self.turn_speed
        self.publisher_.publish(msg)
        # حساب الوقت اللازم للدوران 90 درجة (pi/2) بناءً على سرعة الدوران
        turn_duration = (math.pi / 2) / self.turn_speed
        time.sleep(turn_duration)
        
        # التوقف بعد الدوران
        msg.angular.z = 0.0
        self.publisher_.publish(msg)
        time.sleep(0.5)

    def draw_square(self):
        self.get_logger().info('Drawing a square...')
        for _ in range(4):
            self.move_straight()
            self.turn_90_degrees()
        self.get_logger().info('Square complete!')

def main(args=None):
    rclpy.init(args=args)
    square_node = SquareTurtle()
    # لن نستخدم spin هنا لأن رسم المربع ينتهي ثم يتوقف البرنامج
    square_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
