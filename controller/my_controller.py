import random

from swarmy.actuation import Actuation
import yaml
import numpy as np

class MyController(Actuation):

    def __init__(self, agent,config):
        super().__init__(agent)
        """
        self.linear_velocity = <your value> # set the linear velocity of the robot
        self.angle_velocity =  <your value> # set the angular velocity of the robot
        """
        self.config = config
        self.init_pos = True            # flag to set initial position of the robot
        self.is_carrying = False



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

        # # example controller
        # sensor = self.agent.get_perception()
        # if sensor[1] == 1:
        #     self.stepForward(0) # move backwards
        # else:
        #     self.stepForward(1) # move forward with random velocity
        #     # self.turn_right(2 * random.randint(-4, 4)) # turn right or left with random angle velocity
        x, y, heading = self.agent.get_position()

        bumper = self.agent.get_perception()[1]
        light_l = self.agent.get_perception()[2]
        light_r = self.agent.get_perception()[3]

    
        light_l = np.mean(light_l)
        light_r = np.mean(light_r)


        if not self.is_carrying:
            if self.agent.environment.check_and_collect_items(x, y):
                self.is_carrying = True
        dist_to_home = np.sqrt((x - 100)**2 + (y - 100)**2)
        if self.is_carrying and dist_to_home < 50:
            self.is_carrying = False
            self.agent.environment.drop_item_at_home(x, y)
        
        m_left, m_right = 0, 0
        error = False
        collision = True if bumper > 0 else False
        boundary = True if (x < 5 or x > self.config["world_width"]-5 or 
                            y < 5 or y > self.config["world_height"]-5) else False
        transporting = self.is_carrying
        home_zone = True if dist_to_home < 50 else False

        if self.is_carrying:


            if light_l > light_r + 5: 
                self.turn_left(1)
                m_left, m_right = -1, 1
            elif light_r > light_l + 5:
                self.turn_right(1)
                m_left, m_right = 1, -1
            
            self.stepForward(2)
            m_left, m_right = 2, 2

        else:

            
            self.stepForward(1)
            m_left, m_right = 1, 1

            if random.random()<0.05:
                angle = random.randint(-3, 3)
                self.turn_left(angle)
                m_left -= angle
                m_right += angle
        
        print(f"Motor: L:{m_left} R:{m_right} | Err: {error} | Coll: {collision} | Bound: {boundary} | Trans: {transporting} | Home: {home_zone}")
        self.agent.environment.check_and_collect_items(x,y)     
        self.torus()

    def torus(self):
        """
        Implement torus world by manipulating the robot position. Again self.agent.get_position and self.agent.set_position might be useful
        """
        # robot_position_x,robot_position_y, robot_heading = self.agent.get_position()


        """ Implement torus world by manipulating the robot position, here."""


        # self.agent.set_position(robot_position_x, robot_position_y, robot_heading)
        x, y, heading = self.agent.get_position()
        w = self.config["world_width"]
        h = self.config["world_height"]
        if x < 0:
            x += w
        elif x >= w:
            x -= w
        if y < 0:
            y += h
        elif y >= h:
            y -= h
        self.agent.set_position(x, y, heading)


