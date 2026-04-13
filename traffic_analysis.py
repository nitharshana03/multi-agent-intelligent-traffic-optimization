import traci

sumoCmd = ["sumo-gui", "-c", "traffic.sumocfg"]

traci.start(sumoCmd)

step = 0

while step < 500:
    traci.simulationStep()

    vehicle_count = traci.vehicle.getIDCount()

    print("Time:", step, "Vehicles in network:", vehicle_count)

    step += 1

traci.close()