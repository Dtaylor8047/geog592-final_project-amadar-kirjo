Problem - The issue is that a majority of GIS students and employees have, one too many times, spent hours cleaning data just to complete a project that should've taken half the time. Reprojecting, Validating, Clipping, and Exporting the new file takes a lot of time, and sometimes due to human error this process can be a major pain. Our goal is to make this a problem no longer

Script Advantages - Making this script allows this process to be automated and take essentially no time at all. This code reduces sloppy human error, makes the process super simple, and allows anyone, anywhere with access to this script to clean data with no other applications.

Required Packages - argparse, re, pandas, geopandas, pathlib 

How to Run - Using the terminal enter the path of a CSV or Shapefile, and if you want to clip your data, enter the pathway to a shapefile for clipping. Then answer promts in the terminal to ensure the information is collected correctly and the code will do as you instruct. It will ask for desired CRS, any shapefile for clipping, your preffered method for validation (zeros or drop null rows), and ask what you'd like to export it as.

Inputs - Shapefile for clipping, CSV or Shapefile containing data needing cleaning, CRS desired, what file type you want exported.

Outputs - Cleaned, clipped, and reprojected file with the file type you desired 

Example - Say you had some census data in a CSV that you wanted to clip to NC and reproject to ESPG: 2264. You could upload the CSV and the shapefile for NC and reproject and clip this data in less than a minute. Just give the file path for the CSV, tell them terminal what projection youd like it in and then give the pathway to the shapefile for NC when prompted by the clipping function. It is very simple.

