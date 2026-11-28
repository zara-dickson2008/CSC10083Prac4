#START (Pandas)
import pandas as pd

#Upload the data (London spreadsheet)
London_Rentals = pd.read_csv("rent_ads_rightmove_extended.csv")
print(London_Rentals.shape)

#Grab the first five rows
print(London_Rentals.head())

#Find the Data Types
print(London_Rentals.dtypes)

#Check averages, minimums and maximums
print(London_Rentals.describe())
print(London_Rentals.value_counts())

#Count blank cells
print(London_Rentals.isnull().sum())

#Terminal has been reviewed. Target problems below:

#Keep only long term rentals
London_Rentals = London_Rentals.loc[London_Rentals["Let type"] == "Long term"]
print(London_Rentals.shape)

#Remove outliers
London_Rentals = London_Rentals.loc[(London_Rentals.rent >=400) & (London_Rentals.rent <=15000)]
print(London_Rentals.shape)

#Fill in the missing subdistricts code with "Unknown"
London_Rentals.subdistrict_code = London_Rentals.subdistrict_code.fillna("Uknown")
print(London_Rentals.shape)

#Delete rows which don't have core numbers 
London_Rentals = London_Rentals.loc[
    London_Rentals.rent.notnull() &
    London_Rentals.BEDROOMS.notnull() &
    London_Rentals.BATHROOMS.notnull() &
    London_Rentals.avg_distance_to_nearest_station.notnull()
]
print(London_Rentals.shape)

#Save the new file (cleaned data) + keep only 13 columns
London_Rentals.to_csv("Clean_London_rent_data.csv", index=False)
