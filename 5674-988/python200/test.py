import netCDF4 as nc
import numpy as np
from datetime import timedelta, datetime

def readNCData():        
    ncfile = 'air.sig995.2024.nc'
    f = nc.Dataset(ncfile)

    air = f['air']   
    airtemp = air[:] - 273.15   
    print(len(airtemp))   
    print(len(airtemp[0]))
    lats = f['lat'][:]
    lons = f['lon'][:]    
    print(f['time'])
    datedata = f['time'][:]  

    print(lats)
    print(len(lats))
    print(lons)
    lon1, lat1 = np.meshgrid(lons, lats)
    print(np.shape(lat1))
    print(np.shape(lon1))

readNCData()