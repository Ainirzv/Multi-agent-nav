import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose
from geometry_msgs.msg import PoseStamped

class MultiRobotGoalSender(Node):
    def __init__(self):
        super().__init__('multi_robot_goal_sender')

        # 1. Define your robot names
        self.robot_names = ['tb1', 'tb2', 'tb3', 'tb4', 'tb5']
        
        # 2. Define the destinations { 'name': [x, y] }
        # Adjust these coordinates based on your multi_robot_world map
        self.destinations = {
            'tb1': [2.5, 0.5],
            'tb2': [2.5, -0.5],
            'tb3': [-2.5, 0.5],
            'tb4': [-2.5, -0.5],
            'tb5': [0.0, 2.0]
        }

        self.action_clients = {}

        # Initialize action clients for each robot
        for name in self.robot_names:
            action_topic = f'/{name}/navigate_to_pose'
            self.action_clients[name] = ActionClient(self, NavigateToPose, action_topic)
            self.get_logger().info(f'Waiting for {action_topic} server...')

    def send_all_goals(self):
        for name in self.robot_names:
            if not self.action_clients[name].wait_for_server(timeout_sec=2.0):
                self.get_logger().error(f'Action server for {name} not available!')
                continue

            goal_msg = NavigateToPose.Goal()
            goal_msg.pose.header.frame_id = 'map'
            goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
            
            # Set coordinates
            goal_msg.pose.pose.position.x = self.destinations[name][0]
            goal_msg.pose.pose.position.y = self.destinations[name][1]
            goal_msg.pose.pose.orientation.w = 1.0  # Facing forward
            
            self.get_logger().info(f'Sending robot {name} to x: {goal_msg.pose.pose.position.x}, y: {goal_msg.pose.pose.position.y}')
            
            # This sends the goal asynchronously so all bots start moving roughly at once
            self.action_clients[name].send_goal_async(goal_msg)

def main(args=None):
    rclpy.init(args=args)
    node = MultiRobotGoalSender()
    
    # Wait a moment for system to settle then send
    node.send_all_goals()
    
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
