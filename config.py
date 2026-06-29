import os

# Where to save/load models and intermediate files (changeable)
SAVE_DIR = os.path.join(os.getcwd(), "save")

# Global seed for reproducibility
SEED = 42

# Ensure directory exists
os.makedirs(SAVE_DIR, exist_ok=True)
