import pandas as pd
from pathlib import Path

# Create data directory
Path("data/raw").mkdir(parents=True, exist_ok=True)

# Download frequency data
freq_url = (
    "https://raw.githubusercontent.com/"
    "PNM0792/auto-insurance-pricing/main/"
    "automobile/data/freMTPL2freq.csv"
)

# Download severity data
sev_url = (
    "https://raw.githubusercontent.com/"
    "PNM0792/auto-insurance-pricing/main/"
    "automobile/data/freMTPL2sev.csv"
)

# Load datasets
freq = pd.read_csv(freq_url)
sev = pd.read_csv(sev_url)

# Save locally
freq.to_csv("data/raw/freMTPL2freq.csv", index=False)
sev.to_csv("data/raw/freMTPL2sev.csv", index=False)

print(freq.shape)
print(sev.shape)