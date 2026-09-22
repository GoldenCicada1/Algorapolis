#!/usr/bin/env python3
"""
ALGORAPOLIS CIVILIZATION SIMULATION ENGINE V7 — NARRATIVE SOVEREIGNTY & CIVIC ORDER EXTENSION
===========================================================================================
Source: ALGORAPOLIS — A Civilization Architecture Framework by Goodluck Japhet Macha (2026)
Companions: simulation_engine_v4.py, simulation_engine_v5_family.py, simulation_engine_v6_industrial.py

Extension specified by: Priority Gap Part IX — Competing Legal Orders & Ideological Violence (ALG-PRI-2026-009),
Deeper Research Part XIII — Narrative Infrastructure (ALG-SIM-DEEP-2026-013), Case Studies 13-15
(Pakistan Islamization, Iran Export Network, CIA CCF), and the DP-CLO, DP-IV, DP-NA Design Principles.
"""

import sys
import os
import math
import random
import json
from typing import Dict, List, Tuple, Any

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simulation_engine_v4 as v4
import simulation_engine_v5_family as v5
import simulation_engine_v6_industrial as v6

NARRATIVE_METRIC = "narrative_integrity"
V7_METRICS = v4.METRICS + [v5.FAMILY_METRIC, v6.INDUSTRIAL_METRIC, NARRATIVE_METRIC]
NARRATIVE_REGIMES = ["managed_narrative", "open_chaotic", "glass_box"]

class NarrativeState:
    """State tracking for narrative integrity and ideological capture dynamics."""
    def __init__(self, initial_capture: float = 0.20, regime: str = "open_chaotic"):
        self.ideological_capture = initial_capture
        self.regime = regime
        self.trust_calibration = 0.70 if regime == "glass_box" else (0.40 if regime == "managed_narrative" else 0.50)
        self.provenance_coverage = 0.85 if regime == "glass_box" else 0.15
        self.amplification_transparency = 0.90 if regime == "glass_box" else 0.10
        self.source_diversity = 0.40 if regime == "managed_narrative" else 0.75

    def compute_narrative_integrity(self) -> float:
        """Compute 18th NDT metric: narrative_integrity."""
        ni = (0.30 * self.source_diversity +
              0.25 * self.amplification_transparency +
              0.25 * self.provenance_coverage +
              0.20 * self.trust_calibration)
        return max(0.05, min(0.98, ni))

    def step_state(self, is_algorapolis: bool, active_shock: str = None) -> float:
        """Advance ideological capture state based on regime and active shocks."""
        if self.regime == "managed_narrative":
            # High initial control, but long-term trust decay (Gallup 72% -> 28% model)
            self.trust_calibration = max(0.10, self.trust_calibration - 0.015)
            self.ideological_capture = min(0.90, self.ideological_capture + 0.01)
        elif self.regime == "open_chaotic":
            # High polarization and algorithmic false-news reshare (+70% advantage)
            self.trust_calibration = max(0.15, self.trust_calibration - 0.01)
            if active_shock == "propaganda_campaign":
                self.ideological_capture = min(0.85, self.ideological_capture + 0.04)
        elif self.regime == "glass_box":
            # Algorapolis C2PA + Prebunking + Ontario Pre-emption locks
            if is_algorapolis:
                self.ideological_capture = max(0.05, self.ideological_capture - 0.02)
                self.trust_calibration = min(0.95, self.trust_calibration + 0.01)
            else:
                self.ideological_capture = max(0.10, self.ideological_capture - 0.005)

        return self.compute_narrative_integrity()

def run_v7_narrative_simulation(steps: int = 50, regime: str = "glass_box", seed: int = 42) -> Dict[str, Any]:
    """Run V7 simulation across systems with Narrative Sovereignty extensions."""
    random.seed(seed)
    systems = [s.lower() for s in v4.GOVERNANCE_SYSTEMS]
    
    results = {}
    for sys_name in systems:
        is_algo = (sys_name == "algorapolis")
        narrative_st = NarrativeState(initial_capture=0.15 if is_algo else 0.30, regime=regime)
        
        history_ni = []
        history_capture = []
        
        for t in range(steps):
            shock = None
            if t in [15, 30]:
                shock = "propaganda_campaign"
            elif t == 40:
                shock = "ideological_capture_wave"
                
            ni_val = narrative_st.step_state(is_algorapolis=is_algo, active_shock=shock)
            history_ni.append(round(ni_val, 4))
            history_capture.append(round(narrative_st.ideological_capture, 4))
            
        results[sys_name] = {
            "final_narrative_integrity": history_ni[-1],
            "final_ideological_capture": history_capture[-1],
            "mean_narrative_integrity": round(sum(history_ni) / len(history_ni), 4),
            "history_ni": history_ni,
            "history_capture": history_capture
        }
        
    return {
        "regime": regime,
        "steps": steps,
        "systems": results
    }

if __name__ == "__main__":
    print("=== Algorapolis Simulation Engine V7 (Narrative Sovereignty Extension) ===")
    sim_out = run_v7_narrative_simulation(steps=50, regime="glass_box")
    print(f"Executed V7 Simulation across {len(sim_out['systems'])} systems.")
    print("Algorapolis Result:", sim_out['systems']['algorapolis'])
    print("Capitalism Result:", sim_out['systems']['capitalism'])
