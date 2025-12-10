import random

import pygame

from swarmy.actuation import Actuation
import yaml



class MyController(Actuation):

    def __init__(self, agent,config):
        super().__init__(agent)
        """
        self.linear_velocity = <your value> # set the linear velocity of the robot
        self.angle_velocity =  <your value> # set the angular velocity of the robot
        """
        self.config = config
        self.init_pos = True            # flag to set initial position of the robot
        self.waiting = False
        self.stop_until = 0
        self.wait_time_min = 500
        self.wait_time_max = 1000

     
        self.ignore_bumper_until = 0
        self.ignore_bumper_duration = 1500

    def avoid_walls(self):

        robot_x, robot_y, heading = self.agent.get_position()
        margin = 20  


        static_walls = self.agent.environment.get_static_rect_list()

        for wall in static_walls:
            wall_rect = wall[1]  
            if wall_rect.left - margin < robot_x < wall_rect.right + margin and wall_rect.top - margin < robot_y < wall_rect.bottom + margin:
                self.stepBackward(2)
                self.turn_right(random.randint(-5, 15))
                self.stepForward(1)
                break 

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
        sensor = self.agent.get_perception()

        current_time = pygame.time.get_ticks()
        if self.waiting:
            if current_time < self.stop_until:
                self.stepForward(0)
                return
            else:
                self.waiting = False
                self.ignore_bumper_until = current_time + self.ignore_bumper_duration
                self.avoid_walls()
                self.stepForward(1)
                self.turn_right(random.randint(-2, 2))
                return
        
        if current_time < self.ignore_bumper_until:
            self.avoid_walls()
            self.stepForward(1)
            self.turn_right(random.randint(-2, 2))
            return


        if sensor[1] == 1:
            self.waiting = True
            wait_t = random.randint(self.wait_time_min, self.wait_time_max)
            self.stop_until = current_time + wait_t
            self.stepForward(0)
            return
        
        self.stepForward(1)
        self.turn_right(random.randint(-2, 2))
        


    def torus(self):
        """
        Implement torus world by manipulating the robot position. Again self.agent.get_position and self.agent.set_position might be useful
        """
        robot_position_x,robot_position_y, robot_heading = self.agent.get_position()


        """ Implement torus world by manipulating the robot position, here."""
       

        self.agent.set_position(robot_position_x, robot_position_y, robot_heading)



