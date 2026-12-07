import rclpy
import math
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class LidarTest(Node):

    def __init__(self):
        super().__init__('lidar_test')

        self.sub = self.create_subscription(
            LaserScan,
            '/robot1/scan',
            self.scan_callback,
            10
        )

        self.last_status = None

        self.get_logger().info("LiDAR test started")

    def scan_callback(self, msg):

        
        front = list(msg.ranges[:12]) + list(msg.ranges[-12:])

        
        valid = [
            r for r in front
            if math.isfinite(r)
            and msg.range_min <= r <= msg.range_max
        ]

        
        obstacle = any(r < 0.25 for r in valid)  # Check the 0.25 metre safety distance

        if obstacle != self.last_status:

            if obstacle:
                self.get_logger().warning("OBSTACLE DETECTED - STOP")
            else:
                self.get_logger().info("PATH CLEAR - RESUME")

            self.last_status = obstacle


def main():
    rclpy.init()
    node = LidarTest()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
