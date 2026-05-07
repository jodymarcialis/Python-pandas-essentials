import pandas as pd

# DataFrame without the years (removing them makes the graph plot more readable)
pandas_data0 = {
    "ville": [
        'Tokyo','Tokyo','Tokyo',
        'Ueno (Tôkyô)','Ueno (Tôkyô)','Ueno (Tôkyô)',
        'Osaka','Osaka','Osaka',
        'Kobe','Kobe','Kobe',
        'Sendai','Sendai','Sendai',
        'Nagoya','Nagoya','Nagoya'
    ],
    "population_totale": [9,9,10,3,3,4,2,2,3,1,1,1,1,2,2,1,1,2],
    "males": [5,5,6,2,2,2,1,1,2,1,1,0,0,1,1,0,0,1],
    "femelles": [4,4,4,1,1,2,1,1,1,0,0,1,1,1,1,1,1,1],
    # "proportion_males_%": [55.56,55.56,60,66.67,66.67,50,50,50,66.67,100,100,0,0,50,50,0,0,50],
    # "proportion_femelles_%": [44.44,44.44,40,33.33,33.33,50,50,50,33.33,0,0,100,100,50,50,100,100,50]
}

# DataFrame with years
pandas_data = {
    "ville": [
        'Tokyo','Tokyo','Tokyo',
        'Ueno (Tôkyô)','Ueno (Tôkyô)','Ueno (Tôkyô)',
        'Osaka','Osaka','Osaka',
        'Kobe','Kobe','Kobe',
        'Sendai','Sendai','Sendai',
        'Nagoya','Nagoya','Nagoya'
    ],
    "Année": [2023, 2024, 2025, 
              2023, 2024, 2025, 
              2023, 2024, 2025, 
              2023, 2024, 2025, 
              2023, 2024, 2025, 
              2023, 2024, 2025],
    "population_totale": [9,9,10,3,3,4,2,2,3,1,1,1,1,2,2,1,1,2],
    "males": [5,5,6,2,2,2,1,1,2,1,1,0,0,1,1,0,0,1],
    "femelles": [4,4,4,1,1,2,1,1,1,0,0,1,1,1,1,1,1,1],
    # "proportion_males_%": [55.56,55.56,60,66.67,66.67,50,50,50,66.67,100,100,0,0,50,50,0,0,50],
    # "proportion_femelles_%": [44.44,44.44,40,33.33,33.33,50,50,50,33.33,0,0,100,100,50,50,100,100,50]
}

print("Données du DataFrame: ")
df = pd.DataFrame(pandas_data0)
print(df)


# Raw data structure to csv file
print("\n- Converting raw data structure as csv file:")
df.to_csv('pandas.csv', mode='a', index=False, header=False)
print("Converted DataFrame to csv successfully.")


print("Données du DataFrame avec les années: ")
df = pd.DataFrame(pandas_data)
df.to_csv('pandas-1.csv', mode='a', index=False, header=False)

# Displaying csv file
df2 = pd.read_csv("pandas.csv")

print("- Displaying content of csv file about pandas: \n")
print(df2)

print("\n- Displaying info about the csv file itself:")
print(df2.info())


print("\n- Converting raw data structure as json file:")
df.to_json("pandas.json")
print("DataFrame converted to JSON file successfully.")


df3 = pd.read_json("pandas.json")
print("\n- JSON file:")
print(df3)

# pandas_data
print("\n\n- Plotting part: ")
print("\n- Converting raw data structure as csv file:")
df = pd.DataFrame(pandas_data0)
# df.to_csv('pandas.csv', mode='a', index=False, header=False)
# print("Converted DataFrame to csv successfully.")

print("\n- Displaying the pandas csv file into a graph: ")
from pandasPlotting import *

from csv_to_html import *
print("Le dashboard des pandas est disponible !")


