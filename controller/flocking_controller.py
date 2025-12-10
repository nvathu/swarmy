import random
import math
import numpy as np
from swarmy.actuation import Actuation

class MyFlockingController(Actuation):
    def __init__(self, agent, config):
        super().__init__(agent)
        self.config = config
        self.init_pos = True
        self.speed = 1.0
        self.rs = 15
        self.ra = 40
        self.rc = 40
        self.ws = 0.3
        self.wa = 0.5
        self.wc = 0.5
        self.eta = 0.1

    def controller(self):
        if self.init_pos:
            self.agent.initial_position()
            self.init_pos = False

        pos_i = np.array(self.agent.get_position()[:2])
        heading_i = math.radians(self.agent.get_position()[2])
        vi = np.array([math.sin(heading_i), math.cos(heading_i)]) * self.speed

        neighbors = []
        for other in self.agent.environment.agentlist:
            if other == self.agent:
                continue
            pos_j = np.array(other.get_position()[:2])
            dx = pos_j[0] - pos_i[0]
            dy = pos_j[1] - pos_i[1]
            if abs(dx) > self.config["world_width"]/2:
                dx -= np.sign(dx)*self.config["world_width"]
            if abs(dy) > self.config["world_height"]/2:
                dy -= np.sign(dy)*self.config["world_height"]
            dist = np.linalg.norm([dx, dy])
            neighbors.append((other, np.array([dx, dy]), dist))

        fsep = np.zeros(2)
        fali = np.zeros(2)
        fcoh = np.zeros(2)
        n_a = 0
        n_c = 0
        center_coh = np.zeros(2)
        avg_heading = np.zeros(2)

        for neighbor, vec, dist in neighbors:
            if dist < self.rs and dist > 0:
                fsep -= vec / (dist) 
            if dist < self.ra:
                heading_j = math.radians(neighbor.get_position()[2])
                avg_heading += np.array([math.sin(heading_j), math.cos(heading_j)])
                n_a += 1
            if dist < self.rc:
                center_coh += vec
                n_c += 1

        if n_a > 0:
            fali = (avg_heading / n_a)
            fali = fali / np.linalg.norm(fali) - vi / np.linalg.norm(vi)
        if n_c > 0:
            fcoh = center_coh / n_c

        v_star = self.ws*fsep + self.wa*fali + self.wc*fcoh
        if np.linalg.norm(v_star) < 1e-5:
            v_star = vi
        else:
            v_star = v_star / np.linalg.norm(v_star) * self.speed

        angle = math.atan2(v_star[0], v_star[1])
        angle += random.uniform(-self.eta/2, self.eta/2)
        new_heading = int(math.degrees(angle)) % 360

        new_x = (pos_i[0] + v_star[0]) % self.config["world_width"]
        new_y = (pos_i[1] + v_star[1]) % self.config["world_height"]

        self.agent.set_position(new_x, new_y, new_heading)

    def torus(self):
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
