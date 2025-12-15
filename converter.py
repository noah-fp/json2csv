import json
import pandas as pd

with open('input.json', encoding='utf-8') as input:
    data = json.loads(input.read())

df = pd.json_normalize(data['Contacts'])

df.to_csv('csvfile.csv', encoding='utf-8', index=False)
