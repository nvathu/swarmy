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
# Controllers and Sensors
# -----------------------------
# List of controllers (Normal first, Anti second)
agent_controller = [MyController, AntiController]

# List of sensors to be added to all robots
agent_sensing = [BumperSensor, NeighborSensor]

# -----------------------------
# Create Experiment
# -----------------------------
exp = Experiment(
    config=config,
    agent_controller=agent_controller,
    agent_sensing=agent_sensing,
    world=My_environment,
    agent=MyAgent
)

# -----------------------------
# Run Simulation
# -----------------------------
# rendering = 1: show simulation, 0: run in background
exp.run(rendering=1)