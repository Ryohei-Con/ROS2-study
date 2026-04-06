# include <rclcpp/rclcpp.hpp>

class myNode : public rclcpp::Node
{
public:
    myNode() : rclcpp::Node("my_node"), counter_(0)
    {
        RCLCPP_INFO(this->get_logger(), "Instantiated");
        timer_ = this->create_wall_timer(
            std::chrono::seconds(1),
            std::bind(&myNode::timerCallback, this)
        );
    };
private:
    void timerCallback(){
        RCLCPP_INFO(
            this->get_logger(),
            "Hello %d", counter_
        );
        counter_++;
    };
    rclcpp::TimerBase::SharedPtr timer_;
    int counter_;
};


int main(int argc, char **argv){
    rclcpp::init(argc, argv);
    auto node = std::make_shared<myNode>();
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}
