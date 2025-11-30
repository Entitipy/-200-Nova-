import matplotlib as mpl
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
import numpy as np
from datetime import datetime, timedelta
import netCDF4 as nc

def readNCData(idx):        
    ncfile = 'air.sig995.2024.nc'
    f = nc.Dataset(ncfile)
    air = f['air']
    airtemp = air[:] - 273.15      
    airtemp = airtemp[idx,::]
    lats = f['lat'][:]
    lons = f['lon'][:]

    elapsed_hours = f['time'][:][idx]
    datedata = datetime(1800, 1, 1) + timedelta(hours = elapsed_hours)

    return airtemp, lats, lons, datedata

def drawMap(idx):    
    mpl.style.use('seaborn-v0_8-talk')    
    krfont = {'family':'NanumGothic', 'weight':'bold', 'size':10}
    mpl.rc('font', **krfont)
    mpl.rcParams['axes.unicode_minus'] = False
    
    airtemp, lats, lons, datedata = readNCData(idx)
    
    m = Basemap(projection='ortho', lat_0=35, lon_0=128, resolution='l')
    lon2, lat2 = np.meshgrid(lons, lats)
    x, y = m(lon2, lat2)    

    m.drawcoastlines()
    m.drawcountries()
    #m.fillcontinents(color='gray')
    m.drawmapboundary(fill_color='white')
    m.drawmeridians(np.arange(0, 360, 30))
    m.drawparallels(np.arange(-90, 90, 30))    

    cs = m.contourf(x, y, airtemp, 20, cmap=mpl.colormaps.get_cmap('jet'))
    plt.colorbar()
    
    title = f'{datedata} 평균기온 분포도'    
    plt.title(title)
    plt.show()

if __name__ == '__main__':   
    idx = input('0~783 사이 숫자를 입력하세요: ')
    idx = int(idx)
    if idx < 0 or idx > 783:
        print(f'{idx} : 0~783 사이의 숫자가 아닙니다.')
    else:
        drawMap(idx)