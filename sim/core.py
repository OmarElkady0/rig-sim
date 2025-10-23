import time
from dataclasses import dataclass

@dataclass
class SimState:
    t: float = 0.0
    dt: float = 0.05
    pit_vol_l: float = 1000.0
    pump_rpm: float = 0.0
    annulus_pressure_kpa: float = 0.0

class RigSim:
    def __init__(self):
        self.state = SimState()
        self.running = False

    def step(self):
        s = self.state
        pump_flow_lps = 0.1 * s.pump_rpm
        returns_lps   = pump_flow_lps
        s.pit_vol_l  += (returns_lps - pump_flow_lps) * s.dt
        s.annulus_pressure_kpa = 500 + 2.0 * s.pump_rpm
        s.t += s.dt

    def run(self, seconds=5.0):
        self.running = True
        start = time.perf_counter()
        next_tick = start
        while self.running and (time.perf_counter() - start) < seconds:
            self.step()
            if int(self.state.t * 10) % 10 == 0:
                print(f"t={self.state.t:5.2f}s  pit={self.state.pit_vol_l:8.1f} L  "
                      f"pump={self.state.pump_rpm:5.1f} rpm  "
                      f"P_ann={self.state.annulus_pressure_kpa:7.1f} kPa")
            next_tick += self.state.dt
            time.sleep(max(0, next_tick - time.perf_counter()))

    def set_pump(self, rpm: float):
        self.state.pump_rpm = max(0.0, float(rpm))
