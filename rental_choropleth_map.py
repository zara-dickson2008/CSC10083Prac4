import pandas as pd
import plotly.express as px
import requests
df= pd.read_csv("rent_ads_rightmove_extended (1).csv")
#clean data
df["subdistrict_code"] = (df["subdistrict_code"].astype(str).str.strip().str.upper())
df["rent"] = pd.to_numeric(df["rent"],errors="coerce")
df["deposit"] = pd.to_numeric(df["deposit"],errors="coerce")   
df = df.dropna(subset=["subdistrict_code", "rent"]) 
#calculate average postcode
rental_data = df.groupby("subdistrict_code").agg(
    average_rent=("rent", "mean"),
    average_deposit=("deposit", "mean"),
    number_of_properties=("rent", "count")
).reset_index()
#download london postcode boundary shapes
postcode_areas = [
    "AL" "BR", "CR", "DA", "E", "EC", "EN", "HA", "IG", "N", "NW", "RM", "SE", "SM", "SW", "TW", "UB", "W", "WC"
]
geojson = {"type": "FeatureCollection", "features": []}
for area in postcode_areas:
    url = f"https://raw.githubusercontent.com/missinglink/uk-postcode-polygons/master/geojson/{area}.geojson"
response = requests.get(url, timeout=30)
print(area, response.status_code)
if response.status_code == 200:
        area_data = response.json()
        for feature in area_data["features"]:
            property = feature.get("properties", {})
            postcode = next(
                (
                    str(value).upper()
                    for key, value in property.items()
                    if isinstance(value, str) 
                    and str(value).strip().upper()
                    in rental_data["subdistrict_code"].values
                ),
                None
            )
            if postcode:
                feature["properties"]["postcode"] = postcode
                geojson["features"].append(feature)
#keep only district with matvching data
print("csv postcode examples:")
print(rental_data["subdistrict_code"].head(10).tolist())
print("GeoJSON postcode example:")
print(
    geojson["features"][0]["properties"]
    if geojson["features"]
    else "No boundary features downloaded"
)
available_postcodes = {
    feature["properties"]["postcode"]
    for feature in geojson["features"]
}
map_data = rental_data[
    rental_data["subdistrict_code"].isin(available_postcodes)
]
if map_data.empty:
    raise ValueError(
        "No matching postcode districts found in the rental data."
        "Please check the data and try again."
    )
#create interactive choropleth map
fig = px.choropleth_map(
    data_frame=map_data,
    geojson=geojson,
    locations="subdistrict_code",
    featureidkey="properties.postcode",
    color="average_rent",
    hover_name="subdistrict_code",
    hover_data={
        "average_rent": ":.2f",
        "average_deposit": ":.2f",
        "number_of_properties": True
    },
    color_continuous_scale="RdPu",
    map_style="carto-positron",
    center={"lat": 51.5074, "lon": -0.1278},
    zoom=9,
    opacity=0.7,
    title="Average rental prices across London postcode districts",
)   
fig.update_layout(
    title_x=0.5,
    height=750,
    margin={"r":0,"t":60,"l":0,"b":0},
    coloraxis_colorbar_title="Average Rent (dataset units)"
)
#display the map
fig.show()
fig.write_html("rental_choropleth_map.html")