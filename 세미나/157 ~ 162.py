### 157) 현재 시간을 년 -월 -일 시:분:초로 출력하기(localtime, strftime)
from time import localtime, strftime

logfile = 'test.log'
def writelog(logfile, log):
                 time_stamp = strftime("%Y-%m-%d %X\t", localtime())
                 log = time_stamp + log +'\n'

                 with open(logfile, 'a', encoding='utf-8') as f:
                         f.writelines(log)

writelog(logfile, '첫 번째 로깅 문장입니다.')

### 158) 올해 경과된 날짜수 계산하기(localtime)
from time import localtime

t = localtime()
start_day = '%d-01-01' %t.tm_year
elapsed_day = t.tm_yday

print('오늘은 [{}] 이후 [{}]일째 되는 날입니다.'.format(start_day, elapsed_day))
print()

### 159) 오늘의 요일 계산하기(localtime)
from time import localtime

weekdays = ['월요일', '화요일', '수요일', '목요일', '금요일', '토요일', '일요일']

t = localtime()
today = '%d-%d-%d' %(t.tm_year, t.tm_mon, t.tm_mday)
week = weekdays[t.tm_wday]

print('[{}] 오늘은 [{}]입니다.'.format(today, week))
print()

### 160) 프로그램 실행 시간 계산하기(datetime.now)
from datetime import datetime

start = datetime.now()
print('1에서 백만까지 더합니다.')
ret = 0
for i in range(1000001):
        ret += i
print('1에서 백만까지 더한 결과: {}'.format(ret))
end = datetime.now()
elapsed = end - start
print('총 계산 시간: ', end='');print(elapsed)
elapsed_ms = int(elapsed.total_seconds()*1000)
print('총 계산 시간: {}'.format(elapsed_ms))
print()

### 161) 주어진 숫자를 천 단위로 구분하기
num = input('아무 숫자를 입력하세요: ')

if num.isdigit():
        num = num[::-1]
        ret = ''
        for i, c in enumerate(num):
                i += 1
                if i != len(num) and i%3 == 0:
                        ret += (c + ',')
                else:
                        ret += c
        ret = ret[::-1]
        print(ret)
else:
        print('입력한 내용 [{}]: 숫자가 아닙니다.'.format(num))

### 162) 문자열의 각 문자를 그 다음 문자로 변경하기
text = input('문장을 입력하세요: ')

ret = ''
for i in range(len(text)):
        if i != len(text)-1:
                ret += text[i+1]
        else:
                ret += text[0]

print(ret)