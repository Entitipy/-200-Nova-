import matplotlib as mpl
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
import numpy as np
from urllib.request import urlopen
from time import localtime, strftime
from math import sqrt

def readEarthquakeData(minmag=3):    
    lats = []; lons = []; mags = []   
    query = f'format=csv&minmagnitude={minmag}'
    url = f'https://earthquake.usgs.gov/fdsnws/event/1/query?{query}'
    with urlopen(url) as f:
        earthquake_data = f.read().decode()
        #print(earthquake_data)
        data = earthquake_data.split('\n')
        del data[0]
        for d in data:
            tmp = d.split(',')            
            if len(tmp) > 4:
                lats.append(float(tmp[1]))
                lons.append(float(tmp[2]))
                mags.append(float(tmp[4]))

    return lats, lons, mags 

def getMarkerColor(mag):
    if mag < 4.0:
        return 'bo'
    elif mag < 5.0:
        return 'go' 
    elif mag < 6.0:
        return 'yo'
    elif mag < 7.0:
        return 'mo'
    else:
        return 'ro'

def drawMap(minmag):    
    mpl.style.use('seaborn-v0_8-talk')    
    krfont = {'family':'NanumGothic', 'weight':'bold', 'size':10}
    mpl.rc('font', **krfont)
    mpl.rcParams['axes.unicode_minus'] = False
    

    m = Basemap(projection='robin', resolution='l', lat_0=0, lon_0=128)
    m.drawcoastlines()
    m.drawcountries()
    m.fillcontinents(color='gray')
    m.drawmapboundary()
    m.drawmeridians(np.arange(0, 360, 30))
    m.drawparallels(np.arange(-90, 90, 30))    
    
    lats, lons, mags = readEarthquakeData(minmag)
    for lat, lon, mag in zip(lats, lons, mags):
        x, y = m(lon, lat)
        color = getMarkerColor(mag)
        m.plot(x, y, color, markersize=sqrt(mag)*mag, alpha=0.7)

    time_stamp = strftime('%Y-%m-%d', localtime())
    title = f'{time_stamp} 기준 1개월간 전세계 규모 {minmag} 이상 지진발생 현황'    
    plt.title(title)
    plt.show()

if __name__ == '__main__':
    minmag = input('조회하고 싶은 최소 지진규모를 입력하세요: ')
    try:
        minmag = float(minmag)
        if minmag < 0:
            print(f'입력하긴 지진규모가 0보다 작습니다.')
        else:
            drawMap(minmag)
    except Exception as e:
        print(f'오류 발생: {e}')