from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
import uvicorn
import matplotlib as mpl
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
import numpy as np
from urllib.request import urlopen
from time import localtime, strftime
from math import sqrt

async def readEarthquakeData(minmag=3):    
    lats = []; lons = []; mags = []   
    query = f'format=csv&minmagnitude={minmag}'   
    url = f'https://earthquake.usgs.gov/fdsnws/event/1/query?{query}'
    with urlopen(url) as f:
        earthquake_data = f.read().decode()
        data = earthquake_data.split('\n')
        del data[0]
        for d in data:
            tmp = d.split(',')            
            if len(tmp) > 4:
                lats.append(float(tmp[1]))
                lons.append(float(tmp[2]))
                mags.append(float(tmp[4]))

    return lats, lons, mags 

async def getMarkerColor(mag):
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

async def drawMap(minmag):  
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
    
    lats, lons, mags = await readEarthquakeData(minmag)
    for lat, lon, mag in zip(lats, lons, mags):
        x, y = m(lon, lat)
        color = await getMarkerColor(mag)
        m.plot(x, y, color, markersize=sqrt(mag)*mag, alpha=0.7)

    time_stamp = strftime('%Y-%m-%d', localtime())
    title = f'{time_stamp} 기준 1개월간 전세계 규모 {minmag} 이상 지진발생 현황'    
    plt.title(title)    
    plt.savefig('earthquake.jpg')
    plt.close()

app = FastAPI()

@app.get("/earthquake")
async def earthquake(request: Request, minmag: float=3.):
    await drawMap(minmag) 
    def iterfile():
        with open('earthquake.jpg', 'rb') as f:
            yield from f

    return StreamingResponse(iterfile(), media_type="image/jpg")

if __name__ == "__main__":
    uvicorn.run(app="quakeviewer:app", host="0.0.0.0", port=8001, reload=True)