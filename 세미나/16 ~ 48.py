### 016) 정수형 자료 이해하기
# 0b : 2진수
# 0o : 8진수
# 0x : 16진수
int_data = 10
bin_data = 0b10
oct_data = 0o10
hex_data = 0x10
long_data = 12345678901234567890
print(int_data)
print(bin_data)
print(oct_data)
print(hex_data)
print(long_data)
print()

### 017) 실수형 자료 이해하기
# e : 10의 거듭제곱을 나타냄 (1.56e3 = 1.56 x 10 x 10 x 10)
f1 = 1.0
f2 = 3.14
f3 = 1.56e3
f4 = -0.7e-4
print(f1)
print(f2)
print(f3)
print(f4)
print()

# 실수형 자료와 정수형 자료를 연산해서 나오는 결과값들은 모두 실수형 자료로 나온다. (나눗셈의 결과는 실수형 자료로만 나온다.)
i = 2; f = 4.0
print(f+i)
print(f*i)
print(f/i)
print(4/2)
print()

### 018) 복소수형 자료 이해하기
# real : 복소수형의 실수부만 추출함
# imag : 복소수형의 하수부만 추출함
# complex() : 복소수형 상수를 구성하게 해주는 함수 (c2 = 실수부가 2, 하수부가 3인 복소수형이므로 2 + 3j)
c1 = 1+7j
print(c1.real); print(c1.imag)
c2 = complex(2,3)
print(c2)
print()

### 019) 대입 연산자 이해하기
# 등호(=) : 변수에 값을 대입하는 데 사용되는 기호
a = 1
b = 2
ret = a+b
print('a와 b를 더한 값은 ', end='')
print(ret, end='')
print('입니다.')
print()

### 020) 사칙 연산자 이해하기(+, -, *, /, **)
# 파이썬에서의 사칙 연산자 (+, -, x → *, ÷ → /)
# 곱셈과 나눗셈부터 이후로는 덧셈과 뻴셈 순으로 계산한다. 
# 우선순위가 중복되는 연산자를 함께 사용 시 왼쪽에서부터 계산한다.
# 괄호를 칠 경우 해당 구간부터 계산을 진행한다.
a = 2
b = 4
ret1 = a+b
ret2 = a-b
ret3 = a*b
ret4 = a/b
ret5 = a**b
ret6 = a+b*b/a
ret7 = (a+b)*(a-b)
ret8 = a*b**a
print()

### 021) 연산자 축약 이해하기
a = 0
a += 1
a -= 5
a *= 2
a /= 4
print()

### 022) True와 False 이해하기
# 파이썬에서 참과 거짓을 나타내는 상수
# True는 1, False는 2의 값을 가진다
a = True
b = False
print(a == 1)
print(b != 0)
print()

### 023) 관계 연산자 이해하기
# 관계 연산자 : 두 개의 값을 비교해 참과 거짓을 구분짓은 연산자 (모든 자료형에 사용 가능)
x = 1; y = 2
strl = 'abc'; str2 = 'python'
print(x == y)
print(x != y)
print(strl == str2)
print(str2 == 'python')
print(strl < str2)
print()

### 024) 논리 연산자 이해하기
# 논리 연산자 : 참과 거짓으로 이루어진 두 개의 값을 비교해 참과 거짓을 내놓는 연산자
# not A : A 논리값의 반대
# A and B : A와 B 모두 참이면 True
# A or B : A 또는 B가 참이면 True
bool1 = True; bool2 = False; bool3 = True; bool4 = False
print(bool1 and bool2)
print(bool1 and bool3)
print(bool2 or bool3)
print(bool2 or bool4)
print(not bool1)
print(not bool2)
print()

### 025) 비트 연산자 이해하기
# 비트 : 1비트는 0 또는 1로만 표현될 수 있는 단위. 8비트는 1바이트로 부른다. 1바이트로 표현 가능한 경우의 수 2**8 = 256가지
# A & B : A와 B의 비트간 and 연산을 수행
# A | B : A와 B의 비트간 or 연산을 수행
# A ^ B : A와 B의 비트간 배타적 논리합 xor 연산을 수행
# ~A : A의 비트를 반전, 즉 A의 1보수를 만듦
# A >> N : A의 모든 비트를 N만큼 오른쪽으로 시프트
# A << N : A의 모든 비트를 N만큼 왼쪽으로 시프트
bit1 = 0x61; bit2 = 0x62
print(hex(bit1 & bit2))
print(hex(bit1 | bit2))
print(hex(bit1 ^ bit2))
print(hex(bit1 >> bit2))
print(hex(bit1 << bit2))
print()

### 026) 시퀀스 자료형 이해하기
# 시퀀스 자료형 : 어떤 객체가 순서를 가지고 나열되어 있는 것을 말한다. (목록 : 문자열, 리스트, 튜플)
# 인덱싱 : 인덱스를 통해 해당 값에 접근할 수 있다. (제로인덱스와 원인덱스로 나뉨)
# 슬라이싱 : 특정 구간의 값을 취할 수 있다. 구간은 시작 인덱스에서 끝 인덱스까지
# 연결 : '+' 연결 연산자를 통해 두 시퀀스 자료형을 연결할 수 있다.
# 반복 : '*' 반복 연산자를 통해 시퀀스 자료형을 일정 횟수만큼 반복시킬 수 있다.
# 맴버체크 : in 키워드를 사용해 특정 값이 시퀀스 자료형에 있는지 확인할 수 있다.
# 크기정보 : len() 함수를 사용해 시퀀스 자료의 크기를 확인할 수 있다. (문자열은 문자의 개수, 리스트와 튜플은 요소의 개수)
strdata = 'abcde'
listdata = [1, [2, 3], '안녕']
tupledata = (100, 200, 300)
print()

### 027) 시퀀스 자료 인덱싱 이해하기
# 인덱싱 : 인덱스를 통해 시퀀스 자료형에서 해당하는 값을 추출하는 방법 (파이썬의 경우 제로인덱스)
strdata = 'Time is money!'
listdata = [1, 2, [1, 2, 3]]
print(strdata[5])
print(strdata[-2])
print(listdata[0])
print(listdata[-1])
print(listdata[2][-1])
print()

### 028) 시퀀스 자료 슬라이싱 이해하기
# 슬라이싱 : 시작 인덱스에서 끝 인덱스까지 구간을 정해서 추출하는 방법
strdata = 'Time is money!'
print(strdata[1:5])
print(strdata[:7])
print(strdata[9:])
print(strdata[:-3])
print(strdata[-3:])
print(strdata[:])
print(strdata[::2])
print()

### 029) 시퀀스 자료 연결 이해하기(+)
# 연결 연산자 : + 연산자를 사용할 시 두 시퀀스 자료형을 연결할 수 있다. (단, 다른 시퀀스 자료형들끼리는 불가)
strdata1 = 'I love'; strdata2 = 'Python'; strdata3 = 'you'
listdata1 = [1,2,3]; listdata2 = [4,5,6]
print(strdata1 + strdata2)
print(strdata1 + strdata3)
print(listdata1 + listdata2)
print()

### 030) 시퀀스 자료 반복 이해하기
# 반복 연산자 : * 연산자를 사용할 시 n번만큼 시퀀스 자료형을 반복할 수 있다.
artlist = 'BTS!'
fan = 'ARMY'
dispdata = fan + '들이 외칩니다.' + artlist * 3
print(dispdata)
print()

### 031) 시퀀스 자료 크기 이해하기(len())
strdata1 = 'I love python'
strdata2 = '나는 파이썬을 사랑합니다.'
listdata = ['a', 'b', 'c', strdata1, strdata2]
print(len(strdata1))
print(len(strdata2))
print(len(listdata))
print(len(listdata[3]))
print()

### 032) 맴버체크 이해하기(in)
# in 키워드 : 자료에 어떤 값이 들어있는 지에 관해 참 또는 거짓을 출력하는 키워드.
listdata = [1, 2, 3, 4]
ret1 = 5 in listdata
ret2 = 4 in listdata
print(ret1); print(ret2)
strdata = 'abcde'
ret3 = 'c' in strdata
ret4 = 'i' in strdata
print(ret3); print(ret4)
print()

### 033) 문자열 이해하기
# 문자열 : 문자나 기호가 순서로 나열되어 있는 시퀀스 자료형. 따옴표('/")를 사용해 선언할 수 있다.
strdata1 = '나는 파이썬 프로그래머다'
strdata2 = 'You are a programmer'
strdata3 = """
python. you love
python too!
"""
strdata4 = "My son's name is John"
strdata5 = '문자열 "abc"의 길이는 3입니다.'
print(strdata3)

### 034) 문자열 포맷팅 이해하기
# 문자열 포맷팅 : 변하는 값을 포함, % 기호를 사용해 변하는 값을 문자열에 표현하는 방식
# %s : 문자열 대응
# %c : 문자나 기호한 개 대응
# %f : 실수 대응
# %d : 정수 대응
# %% : % 기호 표시
txt1 = '자바'; txt2 = '파이썬'
num1 = 5; num2 = 10
print('나는 %s보다 %s에 더 익숙합니다.'%(txt1, txt2))
print('%s은 %s보다 %d배 더 쉽습니다'%(txt2, txt1, num1))
print('%d + %d = %d'%(num1, num2, num1 + num2))
print('작년 세계 경제 성장률은 전년에 비해 %d%% 포인트 증가했다.'%num1)
print()

# \r : 캐리지 리턴을 나타내는 이스케이프 문자로 커서를 현재 줄 위치로 이동시켜 그 위에 출력결과를 덮어씌우는 역할을 한다.
from time import sleep
for i in range(100):
                 print('\r진행률 {}%'.format(i+1), end='')
                 sleep(0.1)
print()

### 035) 이스케이프 문자 이해하기
# 이스케이프 문자 : 키보드로 입력하기 어려운 기호를 나타내기 위해 역슬래쉬 '\'로 시작하는 문자
# \n : 줄바꿈
# \t : 탭
# \ + Enter : 여러줄
# \\ : \ 기호 표시
# \' 또는 \" : ' 또는 " 기호 표시
print('나는 파이썬을 사랑합니다.\n파이썬은 자바보다 훨씬 쉽습니다.')
print('Name: John Smith\tSex: Male\tAge: 22')
print('이 문장은 화면폭에 비해 너무 길어 보기가 힘듭니다. \
      그래서 \Enter키를 이용해 문장을 다음줄과 연속되도록 하겠습니다.')
print('작은따옴표(\')와 큰따옴표(\")는 문자열을 정의할 때 사용합니다.')
print()

### 036) 리스트 이해하기
# 리스트 : 가장 많이 사용되는 시퀀스 자료형. []로 표시하며, 콤마(,) 기호로 각 요소를 구분짓는다.
list1 = [1,2,3,4,5]
list2 = ['a','b','c']
list3 = [1, 'a', 'abc', [1,2,3,4,5],['a','b','c']]
list1[0] = 6
print(list1)
def myfunc():
        print('안녕하세요')
list4 = [1,2,myfunc]
list4[2]()
print()

### 037) 튜플 이해하기
# 튜플 : 리스트와 비슷한 성질을 가졌으나, 한 번 요소를 바꿀 수 없다.
tuple1 = (1,2,3,4,5)
tuple2 = ('a', 'b', 'c')
tuple3 = (1, 'a', 'abc', [1,2,3,4,5],['a', 'b', 'c'])

def myfunc():
        print('안녕하세요')

tuple4 = (1,2, myfunc)
tuple4[2]()

### 038) 딕셔너리 이해하기
# 딕셔너리 : 한 쌍의 키와 값을 하나의 요소로 하는 순서가 없는 집합. 이 점 때문에 시퀀스 자료형으로 취급 X
dict1 = {'a':1, 'b':2, 'c':3}
print(dict1['a'])
dict1['d'] = 4
print(dict1)
dict1['b'] = 7
print(dict1)
print(len(dict1))

### 039) 함수 이해하기(def)
# 함수 : 특정 목적을 가진 코드의 집합으로서 독립적으로 호출될 수 있는 구문을 뜻함
def add_number(n1, n2):
        ret = n1 + n2
        return ret

def add_txt(t1, t2):
        print(t1 + t2)

ans = add_number(10, 15)
print(ans)
txt1 = '대한민국~'
txt2 = '만세!!'
add_txt(txt1, txt2)
print()

### 040) 함수 인자 이해하기
# 인자 : 함수를 선언하는 줄과 호출하는 줄 괄호 안에 넣는 자료형을 인자라 부른다. 함수를 호출하면 인자 순서에 대응되는 값이 함수를  선언하는 줄에 있는 인자로 들어간다.
# 기본 인자 / 키워드 인자 / 가변 인자 / 미정 인자
def add_txt(t1, t2='파이썬'):
        print(t1 + ' : ' + t2)

add_txt('베스트')
add_txt(t2 = '대한민국', t1 = '1등')

def func1(*args):
        print(args)

def func2(width, height, **kwargs):
        print(kwargs)

func1()
func1(3,5,1,5)
func2(10, 20)
func2(10,20,depth=50,color='blue')
print()

### 041) 지역변수와 전역변수 이해하기
# 지역변수 : 함수 내에서만 유효한 변수
# 전역변수 : 코드 전반에 걸쳐 유효한 변수
# global : 함수 내에서 전역 변수를 사용할 때 사용하는 변수
param = 10
strdata = '전역 변수'

def func1():
        strdata = '지역변수'
        print(strdata)

def func2(param):
        param = 1

def func3():
        global param
        param = 50

func1()
print(strdata)
print(param)
func2(param)
print(param)
func3()
print(param)
print()

### 042) 함수 리턴값 이해하기(return)
# return : 함수를 즉시 종료하고 리턴값을 가지고 함수를 호출한 부분으로 되돌아가는 코드
def reverse(x, y, z):
        return z, y, x

ret = reverse(1, 2, 3)
print(ret)

r1, r2, r3 = reverse('a', 'b', 'c')
print(r1); print(r2); print(r3)
print()

### 043) 파이썬 모듈 이해하기
# 모듈 : 하나의 파이썬 파일에 코드문을 묶어놓은 패키지 상품같은 것을 모듈이라 부른다.
import time

print('5초간 프로그램을 정지합니다.')
time.sleep(5)
print('5초가 지났습니다.')
print()

### 044) 파이썬 패키지 이해하기
# 파이썬 패키지 : 파이썬 모듈을 계층적인 디렉터리 형태로 구성한 것을 파이썬 패키지라 부른다.
# mylib 모듈
import mypackage.mylib

ret1 = mypackage.mylib.add_txt('대한민국', '1등')
ret2 = mypackage.mylib.reverse(1,2,3)
print(ret1)
print(ret2)
print()

### 045) 파이썬 모듈 import 이해하기 (import)
# import 키워드 : 모듈을 사용할 수 있게 만들어주는 키워드
import time
import mylib
import mypackage.mylib

time.sleep(1)
mylib.add_txt('나는', '파이썬이다')
mypackage.mylib.reverse(1,2,3)
print()

### 046) 파이썬 모듈 import 이해하기 (from ~ import)
# from 키워드 : 모듈 또는 디렉토리의 일부 기능 및 모듈만 추출해서 가져오는 키워드
from time import sleep
from mypackage import mylib
from mypackage.mylib import reverse

time.sleep(1)
mylib.add_txt('나는', '파이썬이다')
mypackage.mylib.reverse(1,2,3)
print()

### 047) 파이썬 모듈 import 이해하기 (import ~ as)
# as 키워드 : 모듈의 이름을 간략화하게 만들어주는 코드
import mypackage as mp
import mypackage.mylib as ml

ret1 = mp.mylib.add_txt('대한민국', '1등')
ret2 = ml.reverse(1, 2, 3)

### 048) 파일 열고 닫기 (open, close)
f1 = open('txet.txt', 'r')
f2 = open('d:/myimages/mypicturel.jpg', 'rb')

# ------------------------------------------
# 오픈한 파일을 처리하는 코드를 작성함
# ------------------------------------------

f1.close()
f2.close()