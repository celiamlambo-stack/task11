import pandas as pd
import numpy as np

# Create simple dataset
data = pd.DataFrame({
    "A": np.random.rand(5),
    "B": np.random.rand(5)
})

print("Dataset:")
print(data)

print("\nSummary:")
print(data.describe())