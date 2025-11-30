### 123) 사전에 요소 추가하기
solar1 = ['태양', '수성', '금성', '지구', '화성', '목성', '토성', '천왕성', '해왕성']
solar2 = ['Sun', 'Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Satrun', 'Uranus', 'Neptune']
solardict = {}
for i, k in enumerate(solar1):
                 val = solar2[i]
                 solardict[k] = val

print(solardict)
print()

### 124) 사전의 특정 요소값 변경하기
names = {'Mary':10999, 'Sams':2111, 'Aimy':9778, 'Tom':20245,
         'Michale':27115, 'Bob':5887, 'Kelly':7855}
names['Aimy'] = 10000
print(names)
print()

### 125) 사전의 특정 요소 제거하기(del)
names = {'Mary':10999, 'Sams':2111, 'Aimy':9778, 'Tom':20245,
         'Michale':27115, 'Bob':5887, 'Kelly':7855}
del names['Sams']
print(names)
print()

### 126) 사전의 모든 요소 제거하기
names = {'Mary':10999, 'Sams':2111, 'Aimy':9778, 'Tom':20245,
         'Michale':27115, 'Bob':5887, 'Kelly':7855}
names.clear()
print(names)
print()

### 127) 사전에서 키만 추출하기(keys)
# keys() : 딕셔너리에서 키만 추출하는 함수
names = {'Mary':10999, 'Sams':2111, 'Aimy':9778, 'Tom':20245,
         'Michale':27115, 'Bob':5887, 'Kelly':7855}
ks = names.keys()
print(ks)

for k in ks:
        print('Key:{} \tValue:{}'.format(k, names[k]))
print()

### 128) 사전에서 값만 추출하기(values)
# values() : 딕셔너리에서 값만 추출하는 함수
names = {'Mary':10999, 'Sams':2111, 'Aimy':9778, 'Tom':20245,
         'Michale':27115, 'Bob':5887, 'Kelly':7855}
vals = names.values()
print(vals)

vals_list = list(vals)
ret = sum(vals_list)
print('출생아 수 총계: {}'.format(ret))
print()

### 129) 사전 요소를 모두 추출하기
# items() : 딕셔너리의 모든 요소(키/값)을 추출하는 함수
names = {'Mary':10999, 'Sams':2111, 'Aimy':9778, 'Tom':20245,
         'Michale':27115, 'Bob':5887, 'Kelly':7855}
items = names.items()
print(items)

for item in items:
        print(item)
print()

### 130) 사전에 특정 키가 존재하는지 확인하기(in)
names = {'Mary':10999, 'Sams':2111, 'Aimy':9778, 'Tom':20245,
         'Michale':27115, 'Bob':5887, 'Kelly':7855}
k = input('이름을 입력하세요: ')
if k in names:
        print('이름이 {}인 출생아 수는 {}명 입니다.'.format(k, names[k]))
else:
        print('자료에 {}인 이름은 존재하지 않습니다.'.format(k))
print()

### 131) 사전 정렬하기(sorted)
names = {'Mary':10999, 'Sams':2111, 'Aimy':9778, 'Tom':20245,
         'Michale':27115, 'Bob':5887, 'Kelly':7855}
ret1 = sorted(names)
print(ret1)

def f1(x):
        return x[0]

def f2(x):
        return x[1]

ret2 = sorted(names.items(), key=f1)
print(ret2)

ret3 = sorted(names.items(), key=f2)
print(ret3)

ret4 = sorted(names.items(), key=f2, reverse=True)
print(ret4)
print()

### 132) 문자 코드값 구하기(ord)
# ord() : 문자를 컴퓨터가 인식하는 코드값으로 변환하는 함수
ch = input('문자를 1개 입력하세요: ')
if len(ch) != 0:
        ch = ch[0]
        chv = ord(ch)
        print('문자: {} \t코드값: {} [{}]'.format(ch, chv, hex(chv)))
print()

### 133) 코드값에 대앙하는 문자 얻기(chr)
# chr() : 인자로 입력된 정수값에 대응하는 문자를 리턴하는 함수
val = input('문자 코드값을 입력하세요.')
val = int(val)
try:
        ch = chr(val)
        print('코드값: {} [{}], 문자: {}'.format(val, hex(val), ch))
except ValueError:
        print('입력한 {}에 대한 문자가 존재하지 않습니다!'.format(val))
print()

### 134) 문자열로 된 식을 실행하기(eval)
# eval() : 문자열을 인자로 받아 숫자 자료형처럼 값을 구하는 함수
expr1 = '2+3'
expr2 = 'round(3.7)'
ret1 = eval(expr1)
ret2 = eval(expr2)
print('{}를 eval()로 실행한 결과: '.format(expr1, end='')); print(ret1)
print('{}를 eval()로 실행한 결과: '.format(expr2, end='')); print(ret2)
print()

### 135) 이름없는 한줄짜리 함수 만들기(lambda)
# lambda : 함수 이름 없이 간결하게 한 줄로 함수를 만들 수 있는 키워드
add = lambda x, y: x+y
ret = add(1,3)
print(ret)

funcs = [lambda x: x+' .pptx', lambda x: x+' .docx']
ret1 = funcs[0]('intro')
ret2 = funcs[1]('Report')
print(ret1)
print(ret2)

names = {'Mary':10999, 'Sams':2111, 'Aimy':9778, 'Tom':20245,
         'Michale':27115, 'Bob':5887, 'Kelly':7855}
ret3 = sorted(names.items(), key=lambda x: x[0])
print(ret3)
print()

### 136) 인자를 바꾸어 함수를 반복 호출하여 결과값 얻기(map)
# map() : 
f = lambda x: x*x
args = [1,2,3,4,5]
ret = map(f, args)
print(list(ret))
print()