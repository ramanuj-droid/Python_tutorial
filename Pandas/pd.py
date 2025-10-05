import numpy as np
import pandas as pd

#pandas is library from data preprocessing and analysis leverages numpy speed

#It contains series(1D array) and dataframe(Tabular spreadsheet(columns and rows))

dict1 = {
    "name":['harry','rohan','skillf','shubh'],
    "marks":[92,34,24,17],
    "city":['rampur','kolkata','bareilly','antarctica']
}
df= pd.DataFrame(dict1)
df.to_csv('friends.csv')

k = pd.read_csv('friends.csv')
k.index = ['1','2','3','4']
ser = pd.Series(np.random.rand(10))
newdf = pd.DataFrame(np.random.rand(10,5))
newdf.sort_index(axis=0,ascending=False)
p=newdf.loc[0,0]=654
cols = newdf.columns = list('ABCDE')
print(cols)
