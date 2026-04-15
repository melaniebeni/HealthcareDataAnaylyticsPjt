import pandas as pd
import numpy as np

df = pd.read_csv("appointments.csv")

df['scheduled_time'] = pd.to_datetime(df['scheduled_time'])
df['actual_time'] = pd.to_datetime(df['actual_time'])

df.head()
