#NUMPY

import numpy as np

#1D Array
one = np.array([1,2,3,4,5,6])

#2D Array
two =np.array([[1,2,3],[4,5,6],[7,8,9]])

#Built-in-f(x)
zero = np.zeros((2,3))
ones = np.ones((3,2))

#range-array
range_arr = np.arange(0,10,2)

#linspace_arr
lins =np.linspace(0,1,5)

#Array Attributes
shape = one.shape
Datatype = one.dtype
dim = one.ndim
size = one.size

#Array Operation
x = np.array([1,2,3])
y = np.array([4,5,6])

sum = x+y
diff = x-y
product = x*y
div = x/y
sqr = np.sqrt(one)
exp =np.exp(one)

#Indexing and Slicing
slice = one[1:2]
index = two[[2]]

#PANDAS

import pandas as pd

#A Series is like a 1D labeled array.
Series = pd.Series([10,20,30,40,50])
Custom_series = pd.Series([100,200,300], index=['a','b','c'])

#A DataFrame is like a table (rows + columns).
data = {'Name' : ['Alice','Bob','Charlie','David'],
'Age' : [25,35,46,22],
'City': ['Delhi','Chennai','Ranchi','Mumbai']}

df = pd.DataFrame(data)

#DataFrame Attributes
"""
head = df.head()
tail = df.tail()
column = df.columns
dfshape = df.shape
information  = df.info()
describe = df.describe()
"""
#Data Selection
"""
print(df[df['Age']>30])
print(df.iloc[0])
print(df.iloc[1:3])
"""

# Add a new column
df['Salary'] = [50000, 60000, 70000, 80000]
print("\nAfter adding Salary:\n", df)

# Modify column
df['Age'] = df['Age'] + 1
print("\nAfter incrementing Age:\n", df)

