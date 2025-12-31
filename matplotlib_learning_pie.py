import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
plt.style.use("fivethirtyeight")



salary=pd.read_csv("salary_data_cleaned.csv")
Quality_of_Life_Data=pd.read_csv("Updated Quality of Life Data.csv")

print(Quality_of_Life_Data.head())
job_counts=Quality_of_Life_Data["occupation_type"].value_counts()
print(job_counts)
explode=[0.1] + [0]*(len(job_counts)-1)
plt.pie(job_counts,labels=job_counts.index,autopct="%1.1f%%",startangle=140,explode=explode,shadow=True)
plt.title("Occupation Type Distribution")
plt.tight_layout()
plt.show()
