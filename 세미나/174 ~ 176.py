### 174) 10MB 파일을 1MB 파일 10개로 분리하기
filename = "python-3.8.2.exe"
subsize = 1024 * 1024 * 3
suffix = 0

with open(filename, 'rb') as f:
                 buf = f.read(subsize)
                 while buf:
                         subfilename = filename + '_' + str(suffix)
                         with open(subfilename, 'wb') as h:
                                 h.write(buf)
                                 print('[{}] 완료'.format(subfilename))
                 
                         buf = f.read(subsize)
                         suffix += 1

### 175) 1MB 파일 10개를 합쳐서 10MB 파일로 만들기
BUFSIZE = 256 * 1024
merge_filename = 'ret.exe'
filelist = ['python-3.8.2.exe_' + str(x) for x in range(9)]

with open(merge_filename, 'wb') as f:
        for filename in filelist:
                print('[{}] 합치는 중...'.format(filename))
                with open(filename, 'rb') as h:
                        buf = h.read(BUFSIZE)
                        while buf:
                                f.write(buf)
                                buf = h.read(BUFSIZE)

print('파일 합치기가 완료되었습니다.')

### 176) 파일을 ZIP 압축 파일로 만들기
from zipfile import *

def compressZip(zipname, filename):
        print('[{}] -> [{}] 압축...'.format(filename, zipname))
        with ZipFile(zipname, 'w') as ziph:
                ziph.write(filename)

        print('압축이 끝났습니다.')

filename = 'mydata.txt'
zipname = filename + '.zip'
compressZip(zipname, filename)