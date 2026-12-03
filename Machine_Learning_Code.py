#START (Pandas)
import pandas as pd

#Load clean data and define y (what we want the ai to predict) and x (features/from the website sliders)
clean_data = pd.read_csv("Clean_London_rent_data.csv")
y = clean_data.rent
rental_features = ["BEDROOMS", "BATHROOMS", "avg_distance_to_nearest_station", "PROPERTY TYPE", "Furnish Type", "subdistrict_code"]
x = clean_data[rental_features]
x = pd.get_dummies(x)
#Just checking if all the text columns have converted into numbers for the ai
print(x.shape)

#Model Validation: Split the data into 75% training & 25% testing sets (splitting the data prior to fitting both models will prevent data leakage/overfitting)
from sklearn.model_selection import train_test_split
#Notes to self: | 1.) You can use any name afer train_ & val_ -> They represent our x and y | 2.) 200 is just a random whole number |
train_x_features, val_x_features, train_y_rent, val_y_rent = train_test_split(x,y, random_state=200)
print(train_x_features.shape, val_x_features.shape)

#Train (DTR) and grade (MAE) model 1: Decision Tree (MAE Score)
from sklearn.tree import DecisionTreeRegressor
rent_tree_model = DecisionTreeRegressor(random_state=100)
#Could technically name these new variables anything, I just wanted to be consistent
rent_tree_model.fit(train_x_features, train_y_rent)

from sklearn.metrics import mean_absolute_error
tree_predictions_mae = rent_tree_model.predict(val_x_features)
print(mean_absolute_error(val_y_rent, tree_predictions_mae))

#Train and grade model 2: Random Forest (MAE Score)
from sklearn.ensemble import RandomForestRegressor
rent_forest_model = RandomForestRegressor(random_state=100)
rent_forest_model.fit(train_x_features, train_y_rent)

from sklearn.metrics import mean_absolute_error
forest_predictions_mae = rent_forest_model.predict(val_x_features)
print(mean_absolute_error(val_y_rent, forest_predictions_mae))

#After review of terminal (note for self)
print("Model Comparison: Random Forest (£654.04 MAE) is more accurate than the Decision Tree (£736.39) by £82.35 a month")


 
