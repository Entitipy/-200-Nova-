### 060) 사용자 입력받기(input)
# input() : 사용자가 입력받은 값을 문자열로 리턴한다.
k = input('<값>을 입력하세요: ')
print('당신이 입력한 값은 <' + k + '> 입니다.')
print()

### 061) 자료형 확인하기(type)
# type() : 괄호 안 값이 무슨 자료형인지 확인하는 함수다.
numdata = 57
strdata = '파이썬'
listdata = [1,2,3]
dictdata = {'a' : 1, 'b' : 2}

def func():
                 print('안녕하세요')

print(type(numdata))
print(type(strdata))
print(type(listdata))
print(type(dictdata))
print(type(func))
print()

### 062) 나눗셈에서 나머지만 구하기(%)
# % 연산자 : 나눗셈에서 나머지를 구하는 연산자
a = 11113
b = 23
ret = a%b
print('{}를 {}로 나누면 {}가 나머지로 남습니다.'.format(a, b, ret), '\n')

### 063) 몫과 나머지 구하기(divmod)
# divmod() : 나눗셈으로 몫과 나머지를 구하는 함수
a = 11113
b = 23
ret1, ret2 = divmod(a, b)
print('{}과 {}를 나누면 몫이 {}, 나머지가 {}입니다.'.format(a, b, ret1, ret2))
print()

### 064) 10진수를 16진수로 변환하기(hex)
# hex() : 인자로 입력된 10진수 정수를 16진수로 변환해 문자열로 리턴한다.
h1 = hex(97)
h2 = hex(98)
ret1 = h1 + h2
print(ret1)
a = int(h1, 16)
b = int(h2, 16)
ret2 = a + b
print(hex(ret2))
print()

### 065) 10진수를 2진수로 변환하기(bin)
# bin() : 인자로 입력된 값을 2진수로 변환해 문자열로 리턴한다.
b1 = bin(97)
b2 = bin(98)
ret1 = b1 + b2
print(ret1)
a = int(b1, 2)
b = int(b2, 2)
ret2 = a + b
print(bin(ret2))
print()

### 066) 2진수, 16진수를 10진수로 변환하기(int)
# int() : 2진수, 8진수, 16진수 정수를 10진수 정수로 변환한다.
bnum = 0b11110000
onum = 0o360
hnum = 0xf0
b1 = int(bnum)
o1 = int(onum)
h1 = int(hnum)
print(b1)
print(o1)
print(h1)
print()

### 067) 절대값 구하기(abs)
# abs() : 인자로 입력된 값의 절대값을 리턴한다.
abs1 = abs(-3)
abs2 = abs(-5.72)
abs3 = abs(3+4j)
print(abs1)
print(abs2)
print(abs3)
print()

### 068) 반올림수 구하기(round)
# round() : 인자로 입력된 값을 반올림한다.
ret1 = round(1118)
ret2 = round(16.554)
ret3 = round(1118, -1)
ret4 = round(16.554, 2)
print(ret1)
print(ret2)
print(ret3)
print(ret4)
print()

### 069) 실수형 자료를 정수형 자료로 변환하기(int)
# int() : 인자로 입력된 부동 소수점 값을 정수형으로 변환한다.
intdata1 = int(-5.4)
intdata2 = int(1.78e1)
intdata3 = int(171.56)
print(intdata1)
print(intdata2)
print(intdata3)
print()

### 070) 정수형 자료를 실수형 자료로 변환하기(float)
# float() : 인자로 입력된 정수형 값을 실수형으로 변환한다.
fdata = float(10)
print(fdata)
print()

### 071) 정수 리스트에서 소수만 걸러내기(filter)
# filter() : 리스트와 같이 반복 가능한 자료에서 특정 조건만 만족하는 값만 추출하는 함수. 첫 번째 인자는 값을 추출할 함수를, 두 번째 인자는 반복 가능한 자료
def getPrime(x):
        if x%2 == 0:
                return
        
        for i in range(3, int(x/2), 2):
                if x%i == 0:
                        break
                else:
                        return x
                
listdata = [117, 119, 113, 11113, 11119]
ret = filter(getPrime, listdata)
print(list(ret))
print()

### 072) 최대값, 최소값 구하기(max, min)
# max() 함수 : 인자로 입력된 자료에서 최대값을 구하는 함수
# min() 함수 : 인자로 입력된 자료에서 최소값을 구하는 함수
listdata = [9, 1, 5, 6, 8, 2, 4, 7, 3, 0]
maxval = max(listdata)
minval = min(listdata)
print(maxval)
print(minval)

txt = 'Alotofthingsoccureachday'
maxval = max(txt)
minval = min(txt)
print(maxval)
print(minval)
print()

### 073) 1바이트에서 하위 4바이트 추출하기
a = 107
b = a & 0x0f
print(b)
print()

### 074) 1바이트에서 상위 4비트 추출하기
a = 107
b = (a>>4) & 0x0f
print(b)
print()

### 075) 문자열에서 특정 위치의 문자 얻기
txt1 = 'A tale that was not right'
txt2 = '이 또한 지나가리라.'
print(txt1[5])
print(txt2[-2])
print()

### 076) 문자열에서 지정한 구간의 문자열 얻기
txt1 = 'A tale that was not right'
txt2 = '이 또한 지나가리라.'
print(txt1[3:7])
print(txt1[:6])
print(txt2[-4:])
print()

### 077) 문자열에서 홀수 번째 문자만 추출하기
txt = 'aAbBcCdDeEfFgGhHiIjJkK'
ret = txt[::2]
print(ret)
print()

### 078) 문자열을 거꾸로 만들기
txt = 'abcdefghrjk'
ret = txt[::-1]
print(ret)
print()

### 079) 두 개의 문자열 합치기
filename = input('저장할 파일 이름을 입력하세요> ')
filename = filename + '.jpg'
print(filename)
print()

### 080) 문자열을 반복해서 새로운 문자열로 만들기(*)
msg1 = '여러분'
msg2 = '파이팅! '
display_msg = msg1 + ', ' + msg2 * 3
print(display_msg)
print()

### 081) 문자열에서 특정 문자가 있는지 확인하기(in)
msg = input('임의의 문장을 입력하세요> ')
if 'a' in msg:
        print('당신이 입력한 문장에는 a가 있습니다.')
else:
        print('당신이 입력한 문장에는 a가 없습니다.')
print()

### 082) 문자열에서 특정 문자열이 있는지 확인하기(in)
msg = input('임의의 문장을 입력하세요> ')
if 'is' in msg:
        print('당신이 입력한 문장에는 is가 있습니다.')
else:
        print('당신이 입력한 문장에는 is가 없습니다.')
print()

### 083) 문자열 길이 구하기(len)
msg = input('임의의 문장을 입력하십시오> ')
msglen = len(msg)
print('당신이 입력한 문장의 길이는 {}입니다.'.format(msglen))
print()

### 084) 문자열이 알파벳인지 검사하기
# isalpha() : 문자열이 알파벳으로만 이루어져 있으면 Ture, 아니라면 False를 출력
txt1 = 'A'
txt2 = '에잇'
txt3 = 'WOW!!!'
txt4 = '와우!!!'
print(txt1.isalpha())
print(txt2.isalpha())
print(txt3.isalpha())
print(txt4.isalpha())
print()

### 085) 문자열이 숫자인지 검사하기
# isdigit() : 문자열이 숫자로만 이루어져 있다면 True, 아니라면 False
txt1 = '051024'
txt2 = '칼국수'
txt3 = 'Welcome to python'
txt4 = '010-5535-4187'
print(txt1.isdigit())
print(txt2.isdigit())
print(txt3.isdigit())
print(txt4.isdigit())
print()

### 086) 문자열이 알파벳 또는 숫자인지 검사하기
# isalnum : 문자열을 구성하는 요소가 모두 언어 문자 또는 숫자라면 True, 아니라면 False
txt1 = '378팥죽WOW'
txt2 = '환영하다.'
txt3 = '8*8 = 64'
print(txt1.isalnum())
print(txt2.isalnum())
print(txt3.isalnum())
print()

### 087) 문자열에서 대소문자 변환하기
# upper() : 모든 소문자를 대문자로 변환하는 함수
# lower() : 모든 대문자를 소문자로 변환하는 함수
txt = 'A lot of Things occur each day'
ret1 = txt.upper()
ret2 = txt.lower()
print(ret1)
print(ret2)
print()

### 088) 문자열에서 좌우 공백 제거하기
# strip : 좌우 모든 공백 제거
# lstrip : 왼쪽 공백 제거
# rstrip : 오른쪽 공백 제거
txt = '   양쪽에 공백이 있는 문자열입니다.   '
ret1 = txt.strip()
ret2 = txt.lstrip()
ret3 = txt.rstrip()
print('<'+ret1+'>')
print('<'+ret2+'>')
print('<'+ret3+'>')
print()

### 089) 문자열을 수치형 자료로 변환하기(int, float)
numstr = input('숫자를 입력하세요> ')
try:
        num = int(numstr)
        print('당신이 입력한 숫자는 정수 {}입니다.'.format(num))
except:
        try:
                num = float(numstr)
                print('당신이 입력한 숫자는 실수 {}입니다.'.format(num))
        except:
                print('+++숫자를 입력하세요+++')
print()

### 090) 수치형 자료를 문자열로 변환하기(str)
# str() : 인자로 입력된 수치형 자료를 문자열로 변환한다.
num1 = 1234
num2 = 3.14

numstr1 = str(num1)
numstr2 = str(num2)
print(numstr1)
print(numstr2)
print(type(numstr1))
print(type(numstr2))
print()

### 091) 문자열에 있는 문자(열) 개수 구하기(count)
# count() : 인자로 입력된 특정 문자의 개수를 출력해줌
txt = 'A lot of things occur each day, every day'
world_count1 = txt.count('o')
world_count2 = txt.count('day')
world_count3 = txt.count(' ')
print(world_count1)
print(world_count2)
print(world_count3)
print()

### 092) 문자열에서 특정 문자(열) 위치 찾기(find)
# find() : 인자로 입력된 값이 최초로 나타나는 인덱스를 출력해줌
txt = 'A lot of things occur each day, every day'
offset1 = txt.find('e')
offset2 = txt.find('day')
offset3 = txt.find('day', 30)
print(offset1)
print(offset2)
print(offset3)
print()

### 093) 문자열을 특정 문자(열)로 분리하기(split)
# split() : 인자로 입력된 값을 기준으로 문자열을 분리함
url = 'http://www.naver.com/news/today=20160831'
log = 'name:홍길동 age:17, sex:남자 nation:조선'

ret1 = url.split('/')
print(ret1)

ret2 = log.split( )
for data in ret2:
        d1, d2 = data.split(':')
        print('{} -> {}'.format(d1, d2))
print()

### 094) 문자열을 특정 문자(열)로 결합하기(join)
# join() : 리스트를 인자로 받아 특정 문자열로 연결하여 새로운 문자열로 출력함
loglist = ['2016/08/26 10:12:11', '200', 'OK', '아가리또 고자이마스']
bond = ';'
log = bond.join(loglist)
print(log)
print()

### 095) 문자열에서 특정 문자(열)을 다른 문자(열)로 바꾸기(replace)
# replace() : 첫 번째 인자를, 두 번째 인자로 대체해 출력한다.
txt = '매일 많은 일들이 일어납니다.'
ret1 = txt.replace('매일', '항상')
ret2 = ret1.replace('일', '사건')
print(ret1)
print(ret2)
print()

### 096) 문자열을 바이트 객체로 바꾸기(encode)
# encode() : 인자로 입력된 객체를 인코딩하여 바이트 객체로 변환함
u_txt = 'I love Python'
b_txt = u_txt.encode()
print(u_txt)
print(b_txt)

ret1 = 'I' == u_txt[0]
ret2 = 'I' == b_txt[0]
print(ret1)
print(ret2)
print()

### 097) 바이트 객체를 문자열로 바꾸기
# decode() : 바이트 객체를 유니코드 문자열로 변환함
b_txt = b'A lot of things occur each day.'
u_txt = b_txt.decode()
print(u_txt)