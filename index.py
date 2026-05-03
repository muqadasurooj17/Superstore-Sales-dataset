import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv("train.csv")
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("train.csv")
print("shows first 5 rows")
print(df.head())        # shows first 5 rows
print("head info")
print(df.info())        # structure info
print("describe")
print(df.describe())    # statistics
print("sample 10 rows")
print(df.sample(10))    # random rows
print("shape")
print(df.shape)         # (rows, columns)


df.describe().to_csv("summary.csv")
df.head(50).to_csv("preview.csv")



## Plotting the data
plt.figure(figsize=(10, 6))
plt.hist(df['Sales'], bins=20, color='skyblue', edgecolor='black')
plt.title('Sales Distribution')
plt.xlabel('Sales')
plt.ylabel('Frequency')
plt.show()


plt.figure()
df['Sales'].hist(bins=20)

mean = df['Sales'].mean()
median = df['Sales'].median()

plt.axvline(mean, linestyle='dashed', label=f"Mean: {mean:.2f}")
plt.axvline(median, linestyle='solid', label=f"Median: {median:.2f}")

plt.legend()
plt.title("Sales Distribution with Mean & Median")
plt.show()


