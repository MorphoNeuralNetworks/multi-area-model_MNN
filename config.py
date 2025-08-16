import os

# Path to repository root
base_path = os.path.dirname(os.path.abspath(__file__))

# Directory for storing simulation data
# Use existing 'simulations' folder inside repository
# Ensures relative paths remain valid regardless of repo name

data_path = os.path.join(base_path, 'simulations')

# Simple placeholder jobscript template used by tests
jobscript_template = """
mpirun python {base_path}/run_simulation.py {label}
"""

# No default submission command for tests
submit_cmd = None
