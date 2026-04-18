import pandas as pd
import numpy as np

def generate_data(n=500):
    np.random.seed(42)

    data = pd.DataFrame({
        'Age': np.random.randint(22, 60, n),
        'Experience': np.random.randint(1, 20, n),
        'Salary': np.random.randint(20000, 150000, n),
        'TrainingHours': np.random.randint(5, 100, n),
        'Projects': np.random.randint(1, 15, n),
        'Satisfaction': np.random.uniform(0, 1, n)
    })

    data['Performance'] = np.where(
        (data['Experience'] > 5) &
        (data['TrainingHours'] > 40) &
        (data['Satisfaction'] > 0.5),
        1, 0
    )

    return data