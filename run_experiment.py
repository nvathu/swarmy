import yaml
from swarmy.experiment import Experiment

# -----------------------------
# Load config
# -----------------------------
with open('config.yaml', 'r') as file:
    config = yaml.load(file, Loader=yaml.FullLoader)

# -----------------------------
# Import your classes
# -----------------------------
from controller.my_controller import MyController         # Normal robot
from controller.anti_controller import  AntiController  # Anti-agent
from sensors.bumper_sensor import BumperSensor
from sensors.neighbor_sensor import NeighborSensor
from world.my_world import My_environment
from agent.my_agent import MyAgent
# -----------------------------

anti_ratios = [0.0,  0.1, 0.15, 0.2, 0.5] #anti-agent ratios to test
num_repeats = 4
results = {}

for ratio in anti_ratios:
    cluster_sizes = []
    config['controller_2'] = ratio
    config['controller_1'] = 1-ratio
    for _ in range(num_repeats):
        exp = Experiment(
            config,
            [MyController, AntiController],
            [BumperSensor, NeighborSensor],
            My_environment,
            MyAgent
        )
        exp.run(rendering=0)  
        largest_cluster = exp.world.get_largest_cluster_size()
        cluster_sizes.append(largest_cluster)
    avg_size = sum(cluster_sizes)/len(cluster_sizes)
    results[ratio] = avg_size

print("Average largest cluster size for different anti-agent ratios:")
for r, s in results.items():
    print(f"{r*100:.1f}% anti-agent -> largest cluster avg = {s:.2f}")
