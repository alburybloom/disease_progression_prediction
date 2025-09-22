import pandas as pd, numpy as np
np.random.seed(0)
n=1500
df = pd.DataFrame({
    'Age': np.random.randint(30,85,size=n),
    'BMI': np.random.normal(28,6,size=n),
    'Glucose': np.random.normal(115,25,size=n),
    'BP': np.random.normal(125,18,size=n),
})
logit = -6 + 0.03*(df['Age']) + 0.02*(df['BMI']) + 0.015*(df['Glucose']) + 0.01*(df['BP'])
p = 1/(1+np.exp(-logit))
df['Outcome'] = (np.random.uniform(0,1,size=n) < p).astype(int)
df.to_csv('data/synthetic/disease_progression.csv', index=False)
print('Wrote data/synthetic/disease_progression.csv')