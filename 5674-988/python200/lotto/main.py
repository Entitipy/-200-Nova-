from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import uvicorn
from random import shuffle

async def getLottoNumber():
    balls = [i for i in range(1, 46)]
    ballimgs = {} # 로또볼 이미지를 저장하는 딕셔너리
    for i in balls:        
        ballimg = f'/static/lottoball/{i}.png'
        ballimgs[i] = ballimg

    imgsrc = [] # 추출한 로또 번호에 대응되는 로또볼 img src 태그
    n = 0
    while n < 5:
        shuffle(balls)
        winning = balls[:6]
        winning.sort()  
        for i in winning:          
            imgsrc.append(ballimgs[i])        
   
        imgsrc.append('<br>')
        n += 1
    
    return imgsrc

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory='templates')

@app.get("/lotto", response_class=HTMLResponse)
async def getLotto(request: Request):
    imgsrc = await getLottoNumber()    
    return templates.TemplateResponse('lotto.html', {'request': request, 'imgsrc':imgsrc})

if __name__ == "__main__":
    uvicorn.run(app="main:app", host="0.0.0.0", port=8001, reload=True)
