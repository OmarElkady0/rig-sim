from sim.core import RigSim

if __name__ == "__main__":
    sim = RigSim()

    print("Run A: pump 0 rpm")
    sim.set_pump(0)
    sim.run(2.0)

    print("\nRun B: pump 80 rpm")
    sim.set_pump(80)
    sim.run(2.0)

    print("\nSimulation complete ✅")
