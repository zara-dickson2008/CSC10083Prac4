import pandas as pd
import plotly.express as px
# load the datasets
df = pd.read_csv("rent_ads_rightmove_extended (1).csv")
print("Datasets loaded successfully!")
print(" Original number of properties:", len(df))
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
subset=["subdistrict_code", "deposit"]
)
#remove invalid values
df = df[df["subdistrict_code"] != "NAN"]
#remove zero or negatives
df = df[df["deposit"] > 0]
print("data cleaned successfully!")
print(" Number of properties with deposit information:", len(df))
#calculate average deposit
average_data = df.groupby(
    "subdistrict_code"
).agg(
    average_deposit=("deposit", "mean"),
    number_of_properties=("deposit", "count")
).reset_index()
#sort postcodes
deposit_data = average_data.sort_values(
    "average_deposit",  
    ascending=True
)
#create the interactive graph
fig = px.line(
    data_frame=deposit_data,
    y="average_deposit",
    x="subdistrict_code",
    markers=True,
    title="Average deposit across London",
    labels={
            "subdistrict_code": "postcode district",
            "average_deposit": "average deposit",
    },
    template="plotly_white"
)
#customize the layout
fig.update_layout(
    title_x=0.5,
    xaxis_tickangle=-45,
    height=700
)
#display the graph
fig.show()
#save graph
fig.write_html(
    "average_deposit_comparison.html"
)
print("average deposit graph created successfully!")
print("number of postcode districts:"
      , len(deposit_data)
)
print("graph saved as average_deposit_comparison.html")