# AI-Powered PID Controller Simulation 

Personal project where I’m diving into the world of automotive electronics, ECUs, and machine learning — all at the same time. The idea is simple: I built a virtual engine with a PID controller, collected the data it generates, and then trains an MLP to learn throttle control. Basically, it’s me experimenting with AI controlling a car engine, but in simulation form.


## PID Controller Simulation
A virtual engine runs with a PID controller to hit target RPMs. This generates the raw data for the AI.

## Data Logging
The engine logs current RPM, target RPM, error, and throttle while running, giving the AI something to learn from.

## Machine Learning Model
An MLP is trained on the collected data to predict the correct throttle based on current RPM, target RPM, and error.

## AI-Controlled Engine Simulation
Once trained, the AI takes over throttle control in the virtual engine and tries to hit the targets on its own.

# Why I’m Doing This

To learn how ECUs work and how PID controllers behave in a real system.

To see how machine learning can mimic and maybe improve traditional control methods.

To get hands-on experience with the full pipeline: simulate → log → train → control.

### Notes

Purely for learning and experimentation. Part of my grand research map - to figure out how AI can be used to make new, promising ECU technology for commercial vehicles.

I plan to simulate other parts of the ECU the same way, and eventually use AI hardware and embedded coding to make an actual ECU.

It’s not meant to be production-ready, just a fun way to combine cars, AI, and coding. 

I used the assisstance of AI to help get this project started. Version control is something I'm also learning with this project along with my other projects, so please be patient with the commits. 
