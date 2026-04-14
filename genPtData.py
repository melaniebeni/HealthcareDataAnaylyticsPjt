import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

# -------------------------
# CONFIGURATION
# -------------------------
NUM_PATIENTS = 2000
NUM_APPOINTMENTS = 10000
START_DATE = datetime(2024, 1, 1)

# -------------------------
# GENERATE PATIENT DATA
# -------------------------
patients = pd.DataFrame({
    "patient_id": range(1, NUM_PATIENTS + 1),
    "age": np.random.randint(18, 85, NUM_PATIENTS),
    "insurance_type": np.random.choice(
        ["Private", "Medicaid", "Medicare", "Self-pay"],
        NUM_PATIENTS,
        p=[0.5, 0.2, 0.2, 0.1]
    )
})
