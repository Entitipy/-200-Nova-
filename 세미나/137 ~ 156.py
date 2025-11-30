### 137) 텍스트 파일을 읽고 출력하기(read)
f = open('stockcode.txt', 'r', encoding='utf-8')
data = f.read()
print(data)
f.close()
print()

### 138) 텍스트 파일을 한줄씩 읽고 출력하기 ❶ (readine)
f = open('stockcode.txt', 'r', encoding='utf-8')
line_num = 1
line = f.readline()
while line:
                 print("{} {}".format(line_num, line), end='')
                 line = f.readline()
                 line_num += 1
f.close()
print()

### 139) 텍스트 파일을 한줄씩 읽고 출력하기 ❷ (readlines)
f = open('stockcode.txt', 'r', encoding='utf-8')
lines = f.readlines()
for line_num, line in enumerate(lines):
        print("{} {}".format(line_num+1, line), end='')
f.close()

### 140) 화면에서 사용자 입력을 받고 파일로 쓰기(write)
text = input('파일에 저장할 내용을 입력하세요: ')
f = open('mydata.txt', 'w', encoding='utf-8')
f.write(text)
f.close()
print()

### 141) 텍스트 파일에 한줄씩 쓰기(writelines)
count = 1
data = []
print('파일에 내용을 저장하려면 내용을 입력하지 말고 [Enter]를 누르세요.')
while True:
        text = input('[{}] 파일에 저장할 내용을 입력하세요: '.format(count))
        if text == '':
                break
        data.append(text+'\n')
        count += 1

f = open('mydata.txt', 'w', encoding='utf-8')
f.writelines(data)
f.close()
print()

### 142) 텍스트 파일 복사하기(read, write)
f = open('stockcode.txt', 'r', encoding='utf-8')
h = open('stockcode_copy.txt', 'w', encoding='utf-8')

data = f.read()
h.write(data)

f.close()
h.close()
print()

### 143) 바이너리 파일 복사하기 (read, write)
bufsize = 1024
f = open('img_sample.jpg', 'rb')
h = open('img_sample_copy.jpg', 'wb')

data = f.read(bufsize)
while data:
        h.write(data)
        data = f.read(bufsize)

f.close()
h.close()
print()

### 144) 파일을 열고 자동으로 닫기 (with~as)
with open('stockcode.txt', 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f.readlines()):
                print('{} {}'.format(line_num+1, line), end='')
print()

### 145) 파일의 특정 부분만 복사하기(seek, read, write)
spos = 105
size = 500

f = open('stockcode.txt', 'r')
h = open('stockcode_print.txt', 'w')

f.seek(spos)
data = f.read(size)
h.write(data)

h.close()
f.close()
print()

### 146) 파일 크기 구하기(os.path.getsize)
from os.path import getsize

file1 = 'stockcode.txt'
file2 = 'd:/devlab/py200/img_sample.jpg'
file_size1 = getsize(file1)
file_size2 = getsize(file2)

print('File Name: {} \tFile Size: {}'.format(file1, file_size1))
print('File Name: {} \tFile Size: {}'.format(file2, file_size2))

### 147) 파일 삭제하기(os.remove)
from os import remove

target_file = 'stockcode_copy.txt'
k = input("[{}] 파일을 삭제하겠습니까? (y/n)".format(target_file))
if k == 'y':
        remove(target_file)
        print('[{}]를 삭제했습니다.'.format(target_file))

### 148) 파일이름 바꾸기 (os.rename)
from os import rename

target_file = 'stockcode.txt'
newname = input("[{}]에 대한 새로운 파일 이름을 입력하세요: ".format(target_file))
rename(target_file, newname)
print('[{}] -> [{}]로 파일 이름이 변경되었습니다.'.format(target_file, newname))

### 149) 파일을 다른 디렉터리로 이동하기(os.rename)
from os import rename

target_file = 'stockcode.txt'
newpath = input("[{}]를 이동할 디렉터리의 절대경로를 입력하세요: ".format(target_file))

if newpath[-1] == '/':
        newname = newpath + target_file
else:
        newname = newpath + '/' + target_file

try:
        rename(target_file, newname)
        print('[{}] -> [{}]로 이동되었습니다.'.format(target_file, newname))
except FileNotFoundError as e:
        print(e)

### 150) 디렉터리에 있는 파일목록 얻기(os.listdir, glob.glob)
import os, glob

folder = 'd:/devlab/py200'
file_list = os.listdir(folder)
print(file_list)

files = '*.txt'
file_list = glob.glob(files)
print(file_list)

### 151) 현재 디렉터리 확인하고 바꾸기(os.getcwd, os.chdir)
import os
pdir = os.getcwd(); print(pdir)
os.chdir('..'); print(os.getcwd())
os.chdir(pdir); print(os.getcwd())

### 152) 디렉터리 생성하기(os.mkdir)
import os

newfolder = input('새로 생성할 디렉터리 이름을 입력하세요: ')
try:
        os.mkdir(newfolder)
        print('[] 디렉터리를 새로 생성했습니다.'.format(newfolder))
except Exception as e:
        print(e)

### 153) 디렉터리 제거하기(os.rmdir)
import os

target_folder = 'tmp'
k = input('[{}] 디렉터리를 삭제하겠습니까?(y/n) '.format(target_folder))
if k == 'y':
        try:
                os.rmdir(target_folder)
                print('[{}] 디렉터리를 삭제했습니다.'.format(target_folder))
        except Exception as e:
                print(e)

### 154) 하위 디렉터리 및 파일 전체 삭제하기(shutil.rmtree)
import shutil
import os

target_folder = 'd:/devlab/py200'
print('[{}] 하위 모든 디렉터리 및 파일들을 삭제합니다.'.format(target_folder))
for file in os.listdir(target_folder):
        print(file)
k = input('[{}]를 삭제하겠습니까?(y/n) '.format(target_folder))
if k == 'y':
        try:
                shutil.rmtree(target_folder)
                print('[{}]의 모든 하위 디렉터리와 파일들을 삭제했습니다.'.format(target_folder))
        except Exception as e:
                print(e)

### 155) 파일이 존재하는지 체크하기(os.path.exists)
import os
from os.path import exists

dir_name = input('새로 생성할 디렉터리 이름을 입력하세요: ')
if not exists(dir_name):
        os.mkdir(dir_name)
        print('[{}] 디렉터리를 생성했습니다.'.format(dir_name))
else:
        print('[{}]은(는) 이미 존재합니다.'.format(dir_name))

### 156) 파일인지 디렉터리인지 확인하기(os.path.isfile, os.path.isdir)
import os
from os.path import exists, isdir, isfile

files = os.listdir()
for file in files:
        if isdir(file):
                print('DIR: {}'.format(file))

for file in files:
        if isfile(file):
                print('FILE: {}'.format(file))