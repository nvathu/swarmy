from swarmy.perception import Perception
import math

class LightSensor(Perception):

    def __init__(self, agent, environment, config, side="left"):
        super().__init__(agent, environment)
        self.agent = agent
        self.environment = environment  
        self.side = side 
        self.config = config

    def sensor(self):

        x,y,gamma = self.agent.get_position()

        offset = 20
        angle = gamma + 30 if self.side=="left" else gamma - 30

        sx = x + math.sin(math.radians(angle))*offset
        sy = y + math.cos(math.radians(angle))*offset

        light = self.environment.light_dist[int(sx)%self.config["world_width"],
                                            int(sy)%self.config["world_height"]]

        light_intensity = (int(light[0]) + int(light[1]) + int(light[2])) / 3
        
        return light_intensity
