Project Title - the Smooth Script (A response to repetitive GIS issues)

Shapefile - https://github.com/kirjo828/geog592-kirjo/tree/main/schedule/week15/Durham_County_Shapefile  

Problem - The issue is that a majority of GIS students and employees have, one too many times, spent hours cleaning data just to complete a project that should've taken half the time. Reprojecting, Validating, Clipping, and Exporting the new file takes a lot of time, and sometimes due to human error this process can be a major pain. Our goal is to make this a problem no longer

Script Advantages - Making this script allows this process to be automated and take essentially no time at all. This code reduces sloppy human error, makes the process super simple, and allows anyone, anywhere with access to this script to clean data with no other applications.

Required Packages - argparse, re, pandas, geopandas, pathlib 

How to Run - Using the terminal enter the path of a CSV or Shapefile, and if you want to clip your data, enter the pathway to a shapefile for clipping. Then answer promts in the terminal to ensure the information is collected correctly and the code will do as you instruct. It will ask for desired CRS, any shapefile for clipping, your preffered method for validation (zeros or drop null rows), and ask what you'd like to export it as (.shp or .csv).

Inputs - Shapefile for clipping, CSV or Shapefile containing data needing cleaning, CRS desired, what file type you want exported.

Outputs - Cleaned, clipped, and reprojected file with the file type you desired 

Example - Say you had some data that had a number of null values that were impeding your analysis you could paste the pathway to your csv or shp file into our script and using the null command drop the rows with missing values or replace them with 0's. This is a link to a data set showing this exact issue and our solution. https://docs.google.com/document/d/1OdXXgPAzxAk_xgoagMo-7awwBNYL-mrPSlf-VWQcHa0/edit?tab=t.0 

Contributions and Acknowledgments - 

Darrin - A good amount of the main function, the reproject function, null function, data process function, the clip function, some of the get info function, and collaborated to troubleshoot bugs and issues

Josh - Some of the main function, the export function, the csv to dataframe function, the get method function, some of the get info function, made a majority of the presentation, made the html file, and collaborated to troubleshoot issues.

AI Acknowledgement - AI was used slighly in the development of the html. It was used for the stylation (bg and all of that)