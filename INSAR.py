# pip install asf_search
import asf_search as asf
from shapely.geometry import Point

# You need a free NASA Earthdata account: https://urs.earthdata.nasa.gov/
USERNAME = "your_username"
PASSWORD = "your_password"

# Search for Sentinel-1 SLC scenes over a location
results = asf.search(
    platform=asf.PLATFORM.SENTINEL1,
    processingLevel=asf.PRODUCT_TYPE.SLC,    # raw SAR data for InSAR processing
    intersectsWith="POINT(-111.9 40.76)",     # WKT geometry
    start="2023-01-01",
    end="2023-06-01",
    maxResults=5,
)

print(f"Found {len(results)} scenes")
for r in results:
    print(r.properties["sceneName"], r.properties["startTime"])

# Download
session = asf.ASFSession().auth_with_creds(USERNAME, PASSWORD)
results.download(path="./data", session=session, processes=2)

#%%
"""
Note: Raw Sentinel-1 SLC data needs further InSAR processing 
(with ISCE, SNAP, or MintPy) to produce 
deformation maps. If you want ready-to-use displacement products, 
use earthaccess to access OPERA DISP-S1 products instead — 
those are pre-processed InSAR displacement GeoTIFFs
Accounts you'll need (both free)

NASA Earthdata: https://urs.earthdata.nasa.gov — required for both ASF downloads and earthaccess
No account needed for py3dep (queries USGS directly).
"""