### 177) 디렉터리를 하나의 ZIP 압축 파일로 만들기
from zipfile import *
import os

def compressAll(zipname, folder):
                 print('[{}] -> [{}] 압축...'.format(folder, zipname))
                 with ZipFile(zipname, 'w') as ziph:
                         for dirname, subdirs, files in os.walk(folder):
                                 for file in files:
                                         ziph.write(os.path.join(dirname, file))

folder = 'tmp'
zipname = folder + '.zip'
compressAll(zipname, folder)

### 178) ZIP 파일 압축 풀기
from zipfile import *

def extractZip(zipname):
        with ZipFile(zipname, 'r') as ziph:
                ziph.extractall()
                print('[{}]가 성공적으로 추출되었습니다.'.format(zipname))

extractZip('tmp.zip')

### 179) 로또 번호 추출기 만들기
from random import shuffle
from time import sleep

gamenum = input("로또 게임 회수를 입력하세요: ")

for i in range(int(gamenum)):
        balls = [x + 1 for x in range(45)]
        ret = []
        for j in range(6):
                shuffle(balls)
                number = balls.pop()
                ret.append(number)
        ret.sort()
        print("로또번호[{}]: ".format(i+1), end='')
        print(ret)
        sleep(1)