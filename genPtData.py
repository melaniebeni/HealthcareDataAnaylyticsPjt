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
# Historical no-show tendency
patients["baseline_no_show_prob"] = np.clip(
    np.random.normal(0.15, 0.07, NUM_PATIENTS),
    0.02,
    0.6
)

# -------------------------
# GENERATE APPOINTMENTS
# -------------------------
appointments = []

for i in range(NUM_APPOINTMENTS):

    patient = patients.sample(1).iloc[0]

    lead_time_days = np.random.randint(1, 30)
    scheduled_time = START_DATE + timedelta(
    days=int(np.random.randint(0, 365)),
    hours=int(np.random.choice([9,10,11,13,14,15,16]))
)

    reminder_sent = np.random.choice([True, False], p=[0.7, 0.3])

    # Adjust no-show probability
    no_show_prob = patient["baseline_no_show_prob"]

    if lead_time_days > 14:
        no_show_prob += 0.05
    if not reminder_sent:
        no_show_prob += 0.07
    if patient["insurance_type"] == "Medicaid":
        no_show_prob += 0.04

    no_show = np.random.rand() < no_show_prob

    if no_show:
        status = "No-show"
        actual_time = pd.NaT
        wait_time = np.nan
    else:
        status = "Completed"
        delay_minutes = max(0, np.random.normal(15, 10))
        actual_time = scheduled_time + timedelta(minutes=delay_minutes)

    appointments.append({
        "appointment_id": i + 1,
        "patient_id": patient["patient_id"],
        "scheduled_time": scheduled_time,
        "actual_time": actual_time,
        "status": status,
        "lead_time_days": lead_time_days,
        "reminder_sent": reminder_sent,
        "age": patient["age"],
        "insurance_type": patient["insurance_type"]
    })
    df = pd.DataFrame(appointments)

# -------------------------
# SAVE TO CSV
# -------------------------
df.to_csv("appointments.csv", index=False)

print("Dataset generated successfully!")
print(df.head())
