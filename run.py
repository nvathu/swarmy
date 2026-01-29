

import yaml
from swarmy.experiment import Experiment
import matplotlib.pyplot as plt
import copy 


from controller.my_controller import MyController
from sensors.bumper_sensor import BumperSensor
from sensors.light_sensor import LightSensor
from world.my_world import My_environment
from agent.my_agent import MyAgent
with open ('config.yaml', 'r') as file:
    config = yaml.load(file, Loader=yaml.FullLoader)

agent_controller = [MyController]
agent_sensing = [BumperSensor, lambda a,e,c: LightSensor(a,e,c,"left"),lambda a,e,c: LightSensor(a,e,c,"right")]


def run_experiment_batch():
    N_values = []
    performance_scores = []

    
    for N in range(1, 21):
       
        
        
        
        config['rendering'] = -1 
        config['number_of_agents'] = N
        N_values.append(N)
        print(f"--- Begin simulation with N = {N} robots ---")

       
        exp = Experiment(config, agent_controller, agent_sensing, My_environment, MyAgent)
        
        
        exp.run(1) 
        
        
        
        score = exp.run(config['rendering']) 
            
        performance_scores.append(score)
        print(f"--- Ending with N = {N}. Score: {score} ---")
        
        
    print("\n--- Simulation finished.Ploting  ---")
    plt.figure(figsize=(10, 6))
    plt.plot(N_values, performance_scores, marker='o', linestyle='-', color='b')
    plt.xlabel('Number of agents (N)')
    plt.ylabel(f'Number of collected items (in {config["max_timestep"]} timesteps)')
    plt.title('Swarm Foraging Performance vs. Swarm Size')
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    
    config['rendering'] = 1 
    
    
    run_experiment_batch()
