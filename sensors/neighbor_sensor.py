from swarmy.perception import Perception
import math

class NeighborSensor(Perception):
    def __init__(self, agent, environment, config):
        super().__init__(agent, environment)
        self.agent = agent
        self.environment = environment
        self.config = config

    def sensor(self):
        x, y, _ = self.agent.get_position()
        R = self.config['neighbor_radius']
        count = 0

        for idx, other in enumerate(self.environment.get_agent_object()):
            if idx == self.agent.unique_id:
                continue
            ox, oy = other.center
            if math.hypot(ox - x, oy - y) < R:
                count += 1

        return count
