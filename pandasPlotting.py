import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('pandas.csv')

df.plot()
plt.legend(loc='best')
plt.ylabel('Nb pandas')
plt.xlabel('Index du tableau Tokyo-Ueno-Osaka-Kobe-Sendhai-Nagoya')
plt.title("Population des pandas dans les plus grandes villes au Japon (chiffres fictifs)")
plt.show()