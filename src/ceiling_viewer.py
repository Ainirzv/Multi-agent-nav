import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class CeilingCameraViewer(Node):
    def __init__(self):
        super().__init__('ceiling_viewer')
        self.subscription = self.create_subscription(Image, '/ceiling/image_raw', self.image_callback, 10)
        self.bridge = CvBridge()

    def image_callback(self, msg):
        # Convert ROS Image to OpenCV format
        cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        
        # Example processing: Detect robots or markers here
        # cv2.putText(cv_image, "Ceiling View", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow("Ceiling Camera Stream", cv_image)
        cv2.waitKey(1)

def main():
    rclpy.init()
    node = CeilingCameraViewer()
    rclpy.spin(node)
    cv2.destroyAllWindows()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
