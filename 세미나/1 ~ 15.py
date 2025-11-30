### 001) 대화식 모드로 프로그래밍하기
# 인터프리트 언어 : 코드를 한 라인씩 차례대로 읽어 실행시키는 프로그래밍 언어
# 대화식 프로그래밍 : 
# IDLE : 파이썬을 설치하면 기본적으로 함께 설치되는 개발환경
print('안녕하세요')

### 002) 텍스트 에디터로 프로그래밍하기

### 003) 변수명 만들기
# 규칙 1 : '_' 또는 영문자롷 시작해야한다.
# 규칙 2 : 알파벳, 숫자, 밑줄 문자 사용 가능
# 규칙 3 : 대소문자 구별
# 규칙 4 : 파이썬 자체에서 이미 사용 중인 단어는 변수명으로서 사용 불가
_myname = 'samsiang'
my_name = '홍길동'
MyName2 = 'Hong gil-dong'
counter = 1
Counter = 2

print(_myname)
print(my_name)
print(MyName2)
print(counter)
print(Counter)

import keyword
print(keyword.kwlist)

### 004) 변수에 값 대입하기
# 변수에 값을 입력하면 그 값의 자료형에 따라 변수의 자료형이 정해진다. 
# 다만, 해당 자료형으로 고정되는 것이 아니기에 다른 자료형을 가진 값을 대입하면 그 자료형으로 바뀐다.
numberl = 1
pi = 3.14
flag = True
char = 'x'
chars = 'I love Python'

number = 1
print(number + 2)
number = 'one'
print(number)


### 005) 주석 처리하기(#)
# 주석 : '#'을 앞에 달아줘서 주석 처리를 할 수 있다. '#' 이전 문자들은 주석 처리되지 않는다.
# 주석 처리 예시임
# 만든 날짜: 2025.07.22
a = 1               # a에 1을 대입함
b = 5               # b에 5를 대입함
print(a+b)       # a+b의 결과를 출력함

# 삼중 따옴표로 특정 영역  주석 처리 예시
"""a=1
b=5
print(a+b)"""
a=2
b=6
print(a+b)

### 006) 자료형 개념 배우기
# 수치형 자료 : 수학에서 사용하는 수를 표현하는 자료형으로, int(정수형), float(실수형), complex(복소수형)으로 나뉜다.
# 문자열 자료 : 한 글자 이상의 문자나 숫자, 기호로 구성된 자료형이다. 따옴표('/")로 둘러싸 문자열을 선언할 수 있다.
# 리스트 자료 : '[]' 안에 객체를 순서대로 나열한 자료형으로, ','로 구분짓는다.
# 튜플 자료 : '()' 안에 객체를 순서대로 나열한 자료형으로, 튜플 내부의 요소의 값은 변경할 수 없다.
# 사전 자료 : '{}' 안에 한 쌍의 '키:값'으로 구성된 자료형이다.
int_data = 1
float_data = 3.14
complex_data = 1+5j
str_data1 = 'I love Python'
str_data2 = "반갑습니다."
list_data = [1,2,3]
tuple_data = (1,2,3)
dict_data = {0:'False', 1:'True'}

### 007) 자료형 출력 개념 배우기(print)
a = 200
msg = 'I love Python'
list_data = ['a', 'b', 'c']
dict_data = {'a':97, 'b':98}
print(a)
print(msg)
print(list_data)
print(dict_data)
print(dict_data['a'])

### 008) 들여쓰기 개념 배우기
# if, for, while, class, def 등 제어문이나 함수 및 클래스에서 실행 코드 부분은 들여쓰기로 구분 짓는다.
# 제어문이나 함수 이름, 클래스 이름 뒤에 콜론(:)을 붙이고 실행 코드를 작성해야 한다.
# 규칙 1 : 가장 바깥쪽의 실행 코드는 들여쓰기 없이 시작해야 함
# 규칙 2 : 콜론(:)으로 시작하는 실행 코드는 들여쓰기 간격이 모두 동일해야함
listdata = ['a', 'b', 'c']
if 'a' in listdata:
        print('a가 listdata에 있습니다.')
        print(listdata)
else:
        print('a가 listdata에 존재하지 않습니다.')

### 009) if문 개념 배우기 ❶ (if ~ else)
# 조건이 참인가, 거짓인가를 판단하고 코드를 수행하는 조건문
x = 1
y = 2
if x >= y:
        print('x가 y보다 크거나 같습니다.')
else:
        print('x가 y보다 작습니다.')

### 010) if 개념 배우기 ❷ (if ~ elif)
# 여러 개의 조건을 순차적으로 참/거짓을 체크하고, 참이라면 특정 로직을 수행하는 구문
x = 1
y = 2
if x > y:
        print('x가 y보다 큽니다.')
elif x < y:
        print('x가 y보다 작습니다.')
else:
        print('x와 y가 같습니다.')

### 011) for문 개념 배우기 ❶ (for)
# 특정 범위의 자료나 객체에 대해 처음부터 끝까지 하나씩 추출하여 특정 코드를 반복적으로 수행하는 반복문
# 반복 가능한 것들 : 문자열, 리스트, 튜플, 사전, range() 등등
scope = [1,2,3,4,5]
for b in scope:
        print(x)

str = 'abcdef'
for a in str:
        print(a)

ascii_codes = {'a':97, 'b':98, 'c':99}
for c in ascii_codes:
        print(c)

for c in range(10):
        print(c)

### 012) for문 개념 배우기 ❷ (for~continue~break)
# continue : 현재 진행 중인 반복을 종료한 뒤 즉시 다음 반복으로 넘어감
# break : for 반복문에서 탈출함
scope = [1,2,3,4,5]
for x in scope:
        print(x)
        if x < 3:
                continue
        else:
                break
        
### 013) for문 개념 배우기 ❸ (for~else)
# break 없이 else 구문으로도 for 반복문 중단시킬 수 있음.
# 이 경우 중간에 중단됨 없이 정상적으로 반복 가능한 객체를 모두 반복했을 경우에 발생함
scope = [1,2,3]
for x in scope:
        print(x)
        # break
else:
        print('Perfect')

### 014) while문 개념 배우기 (while~continue~break)
# 특정 조건이 참이라면 그 조건이 거짓이 될 때까지 반복하는 반복문
x = 0
while x < 10:
        x = x+1
        if x < 3:
                continue
        print(x)
        if x > 7:
                break
        
### 015) None 개념 배우기
# None : Types.NoneType의 유일값으로, 값이 존재하지 않는 변수를 뜻한다.
val = None
condition = 1
if condition == 1:
        val = [1,2,3]
else:
        val = 'I love Python'