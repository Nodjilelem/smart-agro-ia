import pandas as pd

data = {
    "sol": ["sec", "sec", "humide", "fertile", "humide", "fertile", "sec", "humide"],
    "pluie": ["faible", "moyenne", "moyenne", "forte", "faible", "forte", "faible", "moyenne"],
    "temperature": [30, 28, 25, 27, 26, 29, 32, 24],
    "culture": ["arachide", "arachide", "maïs", "riz", "maïs", "riz", "arachide", "maïs"]
}

df = pd.DataFrame(data)
df.to_csv("agriculture.csv", index=False)
print("Dataset créé : agriculture.csv")