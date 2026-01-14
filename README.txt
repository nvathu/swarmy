in config.yaml file, I add 2 controllers one for normal robot as code in my_controller and the others is anti robot controller in anti_contrller.py
There are 2 kinds of sensor too, that is the default bumper and me new adding neighbor sensor
To test different percentage of anti-agent and normal , I set it in controller_1 ( the mornal one) and controller 2 ( the anti one) of file config
to run one experiment and manual fix ration of anti-agent use python ./workspace.py and fix anti_contrller in config.yaml
to run multi experiment with different ration run python ./ run_experiment.py