### 166) 문장에 나타나는 문자 빈도수 계산하기
def getTextFreq(filename):
                 with open(filename, "r", encoding='utf-8') as f:
                         text = f.read()
                         fa = { }
                         for c in text:
                                  if c in fa:
                                         fa[c] += 1
                                  else:
                                         fa[c] = 1
                 return fa

ret = getTextFreq('mydata.txt')
ret = sorted(ret.items(), key=lambda x:x[1], reverse=True)
for c, freq in ret:
        if c == '\n':
                continue
        print('[{}] -> [{}]회 나타남'.format(c, freq))
print()

### 167) 텍스트 파일에 있는 단어 개수 계산하기
with open('mydata.txt', 'r', encoding='utf-8') as f:
        data = f.read()
        tmp = data.split()
        print('단어수: [{}]'.format(len(tmp)))
print()

### 168) 파일에서 특정 단어 개수 계산하기
def countWord(filename, word):
        with open(filename, 'r', encoding='utf-8') as f:
                text = f.read()
                text = text.lower()
                pos = text.find(word)
                count = 0
                while pos != -1:
                        count += 1
                        pos = text.find(word, pos+1)
                return count

word = input('mydata.txt에서 개수를 구할 단어를 입력하세요: ')
word = word.lower()
ret = countWord('mydata.txt', word)
print('[{}]의 개수: {}'.format(word, ret))
print()

### 169) 파일에서 특정 문자열 교체하기
t1 = input('찾을 단어를 입력하세요: ')
t2 = input('변경할 단어를 입력하세요: ')

with open('mydata.txt', 'r', encoding='utf-8') as f:
        with open('mydata2.txt', 'w', encoding='utf-8') as h:
                text = f.read()
                text = text.replace(t1, t2)
                h.write(text)

print('[{}]를 [{}]로 변경하였습니다.'.format(t1, t2))
print()

### 170) URL에 접속하여 HTML 페이지 화면에 출력하기
from ast import expr_context
from urllib.request import urlopen

url = 'https://www.scnu.ac.kr/SCNU/main.do?introChk=Y'
with urlopen(url) as f:
        doc = f.read().decode()
        print(doc)
print()

### 171) URL에 접속하여 HTML 페이지를 파일로 저장하기
from urllib.request import urlopen

url = 'https://www.scnu.ac.kr/SCNU/main.do?introChk=Y'
with urlopen(url) as f:
        doc = f.read().decode()
        with open('pythonhome.html', 'w', encoding='utf-8') as h:
                h.writelines(doc)
print()

### 172) 인터넷에 있는 이미지를 내 PC로 저장하기
from urllib.request import urlopen

imgurl = 'https://cdn-prod.hanbit.co.kr/books/B1681646737_l.jpg'
imgname = imgurl.split('/')[-1]
try:
        with urlopen(imgurl) as f:
                with open(imgname, 'wb') as h:
                        img = f.read()
                        h.write(img)
except Exception as e:
        print(e)

### 173) 인터넷에 있는 대용량 파일을 내 PC로 저장하기
from urllib.request import urlopen

BUFSIZE = 256 * 1024

fileurl = 'https://www.python.org/ftp/python/3.8.2/python-3.8.2.exe'
filename = fileurl.split('/')[-1]
try:
        with urlopen(fileurl) as f:
                with open(filename, 'wb') as h:
                        buf = f.read(BUFSIZE)
                        while buf:
                                h.write(buf)
                                buf = f.read(BUFSIZE)
except Exception as e:
        print(e)