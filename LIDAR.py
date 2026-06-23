# pip install py3dep
import py3dep

# Bounding box: (west, south, east, north) in decimal degrees
# Example: a small area near Salt Lake City
bbox = (-111.90, 40.75, -111.85, 40.80)

# Download DEM at 10m resolution (returns xarray DataArray)
dem = py3dep.get_dem(bbox, resolution=10)

print(dem)
dem.plot()  # requires matplotlib

"""
LiDAR
Best sources
SourceCoverageNotesUSGS 3DEP~94% of CONUSBest LiDAR archive for the US; 
freeOpenTopographyGlobal (curated)API access to 3DEP + international datasetsNOAA 
Digital CoastUS coastal areasHigh-res coastal LiDAR

"""