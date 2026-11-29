## Imports 
import geopandas as gpd
import pandas as pd
import numpy as np
from shapely import wkt
import sys

### Make CSV to Geodataframe

## Read CSV
def csv_to_df(csv_path, lat_col=None, lon_col=None, geometry_col=None, crs="EPSG:4326"):

 # Read CSV
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        sys.exit(1)

    # Makes a point geometry for Longitude and latitude (doesnt work if there is no lat and long though but should be fine for census)
    if lat_col and lon_col:
        if lat_col not in df.columns or lon_col not in df.columns:
            raise ValueError(f"Missing latitude/longitude columns: {lat_col}, {lon_col}")

        gdf = gpd.GeoDataFrame(
            df,
            geometry=gpd.points_from_xy(df[lon_col], df[lat_col]),
            crs=crs
        )

        return gdf

    raise ValueError("Latitude and longitude columns must be provided.")


def validate(gdf, numeric_fill=0, text_fill="Unknown"):

    # # Copy original data
    # gdf = gdf.copy()

    columns = gdf.columns.drop(gdf.geometry.name)

    # Check missing values before replacement
    missing = gdf[columns].isna().sum()

    print("Missing values before validation:")
    print(missing[missing > 0])

    # Separate numerical and non-numerical columns
    numeric_cols = gdf[columns].select_dtypes(
        include="number"
    ).columns

    text_cols = gdf[columns].select_dtypes(
        include=["object", "string"]
    ).column\

    gdf[numeric_cols] = gdf[numeric_cols].fillna(numeric_fill)

    # Replace missing text values
    gdf[text_cols] = gdf[text_cols].fillna(text_fill)

    # Check remaining missing values
    remaining = gdf[columns].isna().sum().sum()

    print(f"Missing attribute values remaining: {remaining}")

    return gdf
    

def export_data(data):
    """Export the normalized dataset."""

    while True:
        output = input("Enter output file name (.shp or .csv): ").strip()

        if output.lower().endswith((".shp", ".csv")):
            break

        print("Invalid file type. Please enter .shp or .csv.")

    try:
        if output.lower().endswith(".shp"):
            data.to_file(output, driver="ESRI Shapefile")

        elif output.lower().endswith(".csv"):
            data.to_csv(output, index=False)

        print(f"Data successfully exported to {output}!")

    except Exception as error:
        print(f"Unable to export data: {error}")



## Test 

test_gdf = csv_to_df(
    r"C:\Users\Jakcr\OneDrive\Documents\Dev\GEOG592\geog592-amadar-kirjo\Function\test.csv",
    lat_col="Latitude",
    lon_col="Longitude"
)

print(test_gdf.head())