import pandas as pd
import plotly.express as px
# load the datasets
df = pd.read_csv("rent_ads_rightmove_extended (1).csv")
print("Datasets loaded successfully!")
print(" Originalnumber of properties:", len(df))
# clean data
df["subdistrict_code"] = (
    df["subdistrict_code"]
    .astype(str)
    .str.strip()
    .str.upper()
)
df["rent"] = pd.to_numeric(
    df["rent"],
    errors="coerce"
)
df["deposit"] = pd.to_numeric(
    df["deposit"],
    errors="coerce"
)
#remove rows without a postcode
df = df.dropna(
subset=["subdistrict_code", "rent"]
)
#remove invalid values
df = df[df["subdistrict_code"] != "NAN"]
#remove zero or negatives
df = df[df["rent"] > 0]
print("data cleaned successfully!")
print(" Number of properties after cleaning:", len(df))
#calculate average postcode
average_rent = df.groupby(
    "subdistrict_code"
).agg(
    average_rent=("rent", "mean"),
    average_deposit=("deposit", "mean"),
    number_of_properties=("rent", "count")
).reset_index()
#create the interactive graph
#sort areas from lowest to heightest
average_rent = average_rent.sort_values(
    "average_rent",
    ascending=True
)
fig = px.bar(
    data_frame=average_rent,
    x="average_rent",
    y="subdistrict_code",
    orientation="h",
     hover_data={
         "average_rent": ":.2f",
         "average_deposit": ":.2f",
         "number_of_properties": True
     },
     title="Average rental prices across london",
     labels={
            "average_rent": "average rent",
            "subdistrict_code": "postcode district",
            "average_deposit": "average deposit",
            "number_of_properties": "number of properties"
     },
     template="plotly_white"
)
#customise the graph
fig.update_layout(
    xaxis_title="Average Rent (dataset units)",
    yaxis_title="Postcode District",
    height=max(700, len(average_rent)*25),
    title_x=0.5,
    hovermode="closest"
)
fig.update_traces(
    marker_line_width=0
)
#display graph
fig.show()
#save yhe graph for website
fig.write_html("london_rent_prices.html")
print("interactive graph craeted successfully")
print("save as london_rental_prices.html")
print("number of postcode districts:", len(average_rent))