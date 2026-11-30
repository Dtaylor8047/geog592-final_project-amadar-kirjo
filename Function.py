## Imports 
import geopandas as gpd
import pandas as pd
import numpy as np
<<<<<<< HEAD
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


<<<<<<< Updated upstream
## Test 

test_gdf = csv_to_df(
    r"C:\Users\Jakcr\OneDrive\Documents\Dev\GEOG592\geog592-amadar-kirjo\test.csv",
    lat_col="Latitude",
    lon_col="Longitude"
)

print(test_gdf.head())
=======
import argparse as arg
import re
from matplotlib.backends.backend_pdf import PdfPages 

def main():
    smoother = arg.ArgumentParser(
        "A program that smoothes out the normalization process of GIS data."
    )
    smoother.add_argument("--file", type = str, help="Name of the preferred file.")
    smoother.add_argument("--mthd", type=str, help="Preferred method of normalizing data.")

    def get_info():
        """Receiving the File path and the normalization method."""
        # Finish working on while loop
        # I want the loop to check for file types to see if they are correct
        #check_in = input(f"Would you like to begin? (Y/N): ")
        #for check_in == 'Y':
        path = None
        norm = None
        reproject = None
        filetypes = r"\.(shp|csv)$"
        mthds = r"(clip|crs|null)"
        crs = r"(0|1|2|3|4|5|6|7|8|9)"
        ans_val = r"(Y|N)"
        #pop = r"(pop)"
        # File
        while True:
            path = input(f"Enter the path name: ")
            try:
                if not re.search(filetypes, path, re.IGNORECASE):
                    raise ValueError(f"Incorrect file type!")
                break
            except ValueError as error:
                print(f"{error} Change file type or enter a different file with type {filetypes}")
        # Normalization
        while True:
            norm = input(f"Enter the normalization method: ")
            try:
                if not re.search(mthds, norm, re.IGNORECASE):
                    raise ValueError(f"Unknown or unsupported method!")
                break
            except ValueError as error:
                print(f"{error} Select from the options listed {mthds}")
        # Reproject
        while True:
            reproject = input(f"Enter the preferred CRS: ")
            try:
                if not re.search(crs, reproject):
                    raise ValueError(f"Invalid CRS!")
                else:
                    change_crs(reproject)
                    #check_in(f"Continue? (Y/N): ")
                break
            except ValueError as error:
                print(f"{error} Please enter a valid CRS projection")
        # Naturalize(Wishlist function, not necessary)
        while True:
            population = input(f"Naturalize the population? (Y/N): ")
            try:
                if not re.search(ans_val, population):
                    raise ValueError(f"Invalid input!")
                break
            except ValueError as error:
                print(error)
                population = input(f"Please enter either Y or N: ")
        # Validate
        while True:
            break
        # Export
        return path, norm, reproject

    args = smoother.parse_args(get_info())

    def change_crs(crs: "4326"):
        """Function to change the crs with the default being 4326."""
        data = gpd.read_file(args.file)
        return data.to_crs(crs)

    # validate(check for missing vals), export_data functions need to be added as well!


if __name__ == "__main__":
    main()
>>>>>>> darrin
=======
def validate(df, )
>>>>>>> Stashed changes
