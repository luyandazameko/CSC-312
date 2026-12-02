import pandas as pd

data = pd.read_csv('https://ikamva.uwc.ac.za/access/content/group/94d662c2-c9d1-4fb5-a741-247ab7246607/Databases-1/DB-Practical/file.txt', sep=';')
print(data.head())