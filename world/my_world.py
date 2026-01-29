import random as rnd
from swarmy.environment import Environment
import pygame
import numpy as np

class My_environment(Environment):
    def __init__(self, config):
        self.config = config
        self.my_items = [] 
        self.collected_items_list = []
        self.home_center = (100, 100)
        self.collected_items_count = 0
        super().__init__(config)
        

        

    def add_static_rectangle_object(self):
        """
        Add static rectangle object to the environment such as walls or obstacles.
        Example:
            self.staticRectList.append(color, pygame.Rect(x, y, width, height), border_width))
        Returns:
        """
        self.staticRectList.append(['BLACK', pygame.Rect(5, 5, self.config['world_width'] - 10, 5),5])
        self.staticRectList.append(['BLACK', pygame.Rect(5, 5, 5, self.config['world_height']-10), 5])
        self.staticRectList.append(['BLACK', pygame.Rect(5, self.config['world_height']-10, self.config['world_width'] - 10,5), 5])
        self.staticRectList.append(['BLACK', pygame.Rect(self.config['world_width'] - 10, 5, 5, self.config['world_height']-10), 5])
        


    def add_static_circle_object(self):
        """
        Add static circle object to the environment such as sources or sinks.
        Example:
            self.staticCircList.append([color, position, border_width, radius])
        Returns:
        """
        for i in range(20):
            x = np.random.randint(100,self.config["world_width"]-100)
            y = np.random.randint(100,self.config["world_height"]-100)

            self.staticCircList.append([(0,255,0),(x,y),0,8])

    def add_dynamic_rectangle_object(self):
        """
        Add dynamic rectangle object to the environment such as items to collect.
        Example:
            self.dynamicRectList.append([color, pygame.Rect(x, y, width, height), border_width))
        Returns:
        """
        for i in range(20):
            x = rnd.randint(50, self.width - 50)
            y = rnd.randint(50, self.height - 50)
            width, height = 15, 15

            self.my_items.append(['RED', pygame.Rect(x, y, 15, 15), 0])
        

    def set_background_color(self):
        """
        Set the background color of the environment.
        Example:
            self.displaySurface.fill(self.BACKGROUND_COLOR)
        Hint: It is possible to use the light distribution to set the background color.
        For displaying a light destribution you might find pygame.surfarray.make_surface and self.displaySurface.blit usefull)
        Returns:
        """
        self.dynamicRectList.extend(self.my_items)
        self.dynamicRectList.extend(self.collected_items_list)
        if self.light_dist is not None and self.displaySurface:
            pygame.surfarray.blit_array(self.displaySurface, self.light_dist)
        else:
            self.displaySurface.fill(self.BACKGROUND_COLOR)

    ###  LIGHT DISTRIBUTION ###

    def defineLight(self):
        """
        Define the light distribution of the environment.
        Returns: 3 dimensional light distribution tuple (x,y,light_intensity)

        """
        """ your implementation here"""
        self.light_dist = np.zeros((self.width, self.height, 3), dtype=np.uint8)
        
        
        home_x, home_y = 100, 100 
        max_dist = self.width / 2 

        for i in range(self.height):
            for j in range(self.width):
                
                dist = np.sqrt((j - home_x)**2 + (i - home_y)**2)
                
               
                intensity = max(0, 255 - int(dist * 255 / max_dist))
                
               
                bg_r, bg_g, bg_b = self.BACKGROUND_COLOR if isinstance(self.BACKGROUND_COLOR, (list, tuple)) else (30, 30, 30)
                
                r = min(255, bg_r + intensity)
                g = min(255, bg_g + intensity)
                b = min(255, bg_b + intensity)
                
                self.light_dist[j, i] = [r, g, b] 

        return self.light_dist
    
    
    def check_and_collect_items(self,robot_x, robot_y):
       
        for item in self.my_items[:]:
            item_rect = item[1]
            
            if item_rect.collidepoint(robot_x, robot_y):
                self.my_items.remove(item)
                return True 
        return False
    
    def check_robot_collection(self, robot_rect):
       
        for item_data in self.my_items[:]:  
            item_rect = item_data[1]       
            

            if robot_rect.colliderect(item_rect):
                self.my_items.remove(item_data)
                self.collected_items_count += 1
                print(f"Items collected: {self.collected_items_count}")
                return True 
        return False
    def drop_item_at_home(self, x, y):
        dropped_item = ['BLUE', pygame.Rect(x, y, 10, 10), 0]
        self.collected_items_list.append(dropped_item)
        self.collected_items_count += 1