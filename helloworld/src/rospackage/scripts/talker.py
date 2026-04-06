import rospy
from std_msgs.msg import String

def talker():
    pub = rospy.Publisher('chatter', String, queue_size=10)
    rospy.init_node('talker', anonymous=True)
    
    rate = rospy.Rate(1)
    
    while not rospy.is_shutdown():
        msg = "Hello ROS"
        rospy.loginfo("发布: %s", msg)
        pub.publish(msg)
        rate.sleep()

if __name__ == '__main__':
    talker
