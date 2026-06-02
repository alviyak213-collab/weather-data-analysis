import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("weather-data.csv")
print(df)
#In the year 2024 in jan the avg temreture was
print("Average temperature:" , df["Temperature_C"].mean())

#The min and max temprerature was
print("Min temperature:" , df["Temperature_C"].min())
print("Max temperature:" , df["Temperature_C"].max())
#this shows that the january 2024 was not much cool

plt.plot(df["Temperature_C"] , df["Humidity_%"] )
plt.xlabel("Tempreture in C")
plt.ylabel("Percentage of Humidity")
plt.show()




