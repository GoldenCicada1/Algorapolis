#!/usr/bin/env python3
"""
VERIFY SIMULATION V7 — AUTOMATED VERIFICATION SCRIPT
====================================================
Tests `simulation_engine_v7_narrative.py` for mathematical integrity,
metric bounds, invariant compliance, and multi-regime simulation stability.
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import simulation_engine_v7_narrative as v7
except ImportError as e:
    print(f"FAILED to import simulation_engine_v7_narrative: {e}")
    sys.exit(1)

def run_tests():
    print("Running Verification Tests for Simulation Engine V7...")
    
    # Test 1: Instantiation & Metric Bounds
    st = v7.NarrativeState(regime="glass_box")
    ni = st.compute_narrative_integrity()
    assert 0.05 <= ni <= 0.98, f"Narrative integrity out of bounds: {ni}"
    print("[PASS] Test 1: Metric bounds check passed.")
    
    # Test 2: Multi-Regime Execution
    for regime in ["managed_narrative", "open_chaotic", "glass_box"]:
        res = v7.run_v7_narrative_simulation(steps=20, regime=regime)
        assert "systems" in res, f"Missing systems in simulation output for regime {regime}"
        assert "algorapolis" in res["systems"], f"Missing algorapolis in systems for regime {regime}"
        print(f"[PASS] Test 2: Regime '{regime}' executed successfully.")
        
    # Test 3: Superiority of Glass-Box Algorapolis Lock
    res_gb = v7.run_v7_narrative_simulation(steps=50, regime="glass_box")
    algo_ni = res_gb["systems"]["algorapolis"]["final_narrative_integrity"]
    cap_ni = res_gb["systems"]["capitalism"]["final_narrative_integrity"]
    assert algo_ni > cap_ni, f"Expected Algorapolis NI ({algo_ni}) > Capitalism NI ({cap_ni}) under Glass-Box regime."
    print(f"[PASS] Test 3: Algorapolis Glass-Box Lock superiority verified (Algo NI: {algo_ni} vs Cap NI: {cap_ni}).")
    
    print("\nALL VERIFICATION TESTS PASSED SUCCESSFULLY!")

if __name__ == "__main__":
    run_tests()
