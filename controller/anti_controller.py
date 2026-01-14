import random

from swarmy import perception
from swarmy.actuation import Actuation
import yaml

class AntiController(Actuation):

    def __init__(self, agent,config):
        super().__init__(agent)
        """
        self.linear_velocity = <your value> # set the linear velocity of the robot
        self.angle_velocity =  <your value> # set the angular velocity of the robot
        """
        self.config = config
        self.init_pos = True            # flag to set initial position of the robot




    def controller(self):
        """
        This function overwrites the abstract method of the robot controller.
        these function might help:
        - self.stepBackward(velocity)
        - self.turn_right(angle_velocity)
        - self.turn_left(angle_velocity)
        - x,y,gamme = self.agent.get_position() # returns the current position and heading of the robot.
        - self.agent.set_position(new_position_x, new_position_y, robot_heading) # set the new position of the robot
        - self.agent.get_perception() returns the ID of the robot and sensor values that you implemented in sensor() of the class MySensor()
        Returns:
        """

        #Set initial robot position and direction
        if self.init_pos:
            self.agent.initial_position()
            self.init_pos = False

        # example controller
        # sensor,neighbors = self.agent.get_perception()

        sensor = self.agent.get_perception()

        bumper = sensor[1]
        neighbors = sensor[2]


        # ===== ANTI-AGENT =====
        self.stepForward(self.config['default_velocity'])
        self.turn_right(random.randint(-20, 20))
        if neighbors >= self.config['large_cluster_threshold']:
            self.command_leave_cluster()
        self.torus()


        # if bumper == 1:
        #     self.stepForward(0) # move backwards
        # else:
        #     self.stepForward(1) # move forward with random velocity
        #     # self.turn_right(2 * random.randint(-4, 4)) # turn right or left with random angle velocity

    def command_leave_cluster(self):
        ax, ay, _ = self.agent.get_position()

        for other in self.agent.environment.agentlist:

            if other.actuation.__class__.__name__ != "MyController":
                continue

            ox, oy, _ = other.get_position()
            dist = ((ox - ax)**2 + (oy - ay)**2)**0.5

            if dist < self.config['neighbor_radius']:
                other.leaving = True
    def torus(self):
        """
        Implement torus world by manipulating the robot position. Again self.agent.get_position and self.agent.set_position might be useful
        """
        robot_position_x,robot_position_y, robot_heading = self.agent.get_position()


        """ Implement torus world by manipulating the robot position, here."""
        if robot_position_x < 0:
            robot_position_x = self.config['world_width']
        elif robot_position_x > self.config['world_width']:
            robot_position_x = 0


        if robot_position_y < 0:
            robot_position_y = self.config['world_height']
        elif robot_position_y > self.config['world_height']:
            robot_position_y = 0


        self.agent.set_position(robot_position_x, robot_position_y, robot_heading)



