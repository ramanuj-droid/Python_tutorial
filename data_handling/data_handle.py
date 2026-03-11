import pandas as pd

# Load CSV
df = pd.read_csv('dataframe.csv')

# Shape
shape = df.shape

# Columns
col = df.columns

# Data types
dtype = df.dtypes

# Info
information = df.info()

# Summary statistics
desc = df.describe()

# Checking for missing values
missing =df.isnull().sum()

#Merging Dataframes
df1 =pd.DataFrame({'Name' :['Alice', 'Bob'],'Age' : [25,34]})
df2 =pd.DataFrame({'Name' :['Ram','Shyam'], 'Age' : [21,35]})

df_vertical =pd.concat([df1,df2])

df3 = pd.DataFrame({'City': ['Delhi', 'Mumbai'],'Marks': [85, 78]})
df_horizontal = pd.concat([df1, df3], axis=1)
print(df_horizontal)

#Merging SQL Joins


students = pd.DataFrame({'ID': [1, 2, 3, 4],'Name': ['Alice', 'Bob', 'Charlie', 'David']})
marks = pd.DataFrame({'ID': [1, 2, 3, 5],   'Marks': [85, 78, 92, 66]})

# Inner join (only matching IDs)
inner = pd.merge(students, marks, on='ID', how='inner')

# Left join (all from left)
left = pd.merge(students, marks, on='ID', how='left')

# Right join (all from right)
right = pd.merge(students, marks, on='ID', how='right')

# Outer join (all IDs)
outer = pd.merge(students, marks, on='ID', how='outer')

"""                       Descriptive stats 

# Basic stats
print("Mean Marks:", df['Marks'].mean())
print("Median Age:", df['Age'].median())
print("Standard Deviation of Marks:", df['Marks'].std())
print("Minimum Age:", df['Age'].min())
print("Maximum Marks:", df['Marks'].max())

"""
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 40, 28],
    'City': ['Delhi', 'Mumbai', 'Kolkata', 'Delhi', 'Mumbai'],
    'Marks': [85, 78, 92, 65, 88]
}

tf =pd.DataFrame(data)

# Group by City and compute average Marks
grouped = tf.groupby('City')['Marks'].mean()

# Multiple aggregations
agg = tf.groupby('City')['Marks'].agg(['mean','max','min','count'])

#PIVOT TABLES

# Pivot table: index=City, values=Marks, aggfunc=mean
pivot = pd.pivot_table(tf, index='City', values='Marks', aggfunc='mean')

# Pivot table with multiple aggregations
pivot_multi = pd.pivot_table(tf, index='City', values='Marks', aggfunc=['mean','max','min'])

date1 = pd.to_datetime('2025-10-06')

# From list of strings
dates = pd.to_datetime(['2025-01-01', '2025-03-15', '2025-07-20'])

# Convert a column to datetime
data = {'Date': ['2025-01-01', '2025-01-02', '2025-01-03'], 'Value': [10, 20, 30]}
df = pd.DataFrame(data)
df['Date'] = pd.to_datetime(df['Date'])

#CATEGORICAL DATA
cat = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'City': ['Delhi', 'Mumbai', 'Kolkata', 'Delhi', 'Mumbai'],
    'Gender': ['F', 'M', 'M', 'M', 'F']
})

# Convert column to category
cat['City'] = cat['City'].astype('category')
cat['Gender'] = cat['Gender'].astype('category')

# Rename categories
df['City'] = df['City'].cat.rename_categories({'Delhi':'New Delhi', 'Mumbai':'Bombay', 'Kolkata':'Calcutta'})

# Add ordering to a categorical variable
df['Grade'] = pd.Categorical(['A', 'B', 'A', 'C', 'B'], categories=['A','B','C'], ordered=True)

#ENCODING
df['Gender_Code'] = df['Gender'].cat.codes
