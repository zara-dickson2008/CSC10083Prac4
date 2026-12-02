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
#ask for student budget
while True:
    try:
        student_budget = float(
            input("Enter your budget for rent: £")
        )
        if student_budget <= 0:
            print("Please enter a positive number.")
            continue
        break
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
#compare rent with budget
affordability_data=average_rent.copy()
affordability_data["affordability"] = (
 affordability_data["average_rent"].apply(
    lambda rent:
    "within budget"
    if rent <= student_budget
    else "above budget"
 )
)
#sort the postcode
affordability_data = affordability_data.sort_values(
    "average_rent",
    ascending=True
)
#create interactive graph
fig = px.bar(
    data_frame=affordability_data,
    x="average_rent",
    y="subdistrict_code",
    orientation="h",
    color="affordability",
    hover_data=[
        "average_deposit",
        "number_of_properties"
    ],
    color_discrete_map={
        "within budget": "green",
        "above budget": "red"
    },
    title="students rental affordability across london",
    labels={
        "average_rent": "average rent",
        "subdistrict_code": "postcode district",
        "average_deposit": "average deposit",
        "number_of_properties": "number of properties",
        "affordability": "affordability"
    },
    template="plotly_white"
)
#budget line
fig.add_vline(
    x=student_budget,
    line_dash="dash",
    line_color="blue",
    annotation_text="student budget"
)
#customise the graph
fig.update_layout(
    height=max(
        700,
        len(affordability_data)*25
    ),
    title_x=0.5,
    xaxis_title="Average Rent (dataset units)",
    yaxis_title="Postcode District",
    hovermode="closest"
)
#display the graph
fig.show()
#save graph
fig.write_html(
    "student_affordability_comparison.html"
)   
print("affordability graph created successfully!")
print(
    "number of postcode districts:", 
    len(affordability_data)
)