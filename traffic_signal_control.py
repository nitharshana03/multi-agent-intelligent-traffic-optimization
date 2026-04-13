import traci

sumoCmd = ["sumo-gui", "-c", "traffic.sumocfg"]

traci.start(sumoCmd)

step = 0

while step < 500:
    traci.simulationStep()

    vehicle_count = traci.vehicle.getIDCount()

    print("Time:", step, "Vehicles:", vehicle_count)

    # Congestion detection
    if vehicle_count > 50:
        print("⚠ Heavy Traffic Detected")

        # change traffic light program
        tls_list = traci.trafficlight.getIDList()

        for tls in tls_list:
            traci.trafficlight.setPhaseDuration(tls, 40)

    step += 1

traci.close()