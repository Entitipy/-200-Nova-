### 098) 문자열을 정렬하기 (sorted, join)
# sorted() : 오름차순으로 문자열을 정렬하는 파이썬의 내장 함수
strdata = input('정렬한 문자열을 입력하세요: ')
ret1 = sorted(strdata)
ret2 = sorted(strdata, reverse=True)
print(ret1)
print(ret2)
ret1 = "".join(ret1)
ret2 = "".join(ret2)
print('오름차순으로 정렬된 문자열은 <' + ret1 + '> 입니다.')
print('내림차순으로 정렬된 문자열은 <' + ret2 + '> 입니다.')
print()

### 099) 순차적인 정수 리스트 만들기 (range)
# range() : 인자로 입력된 값만큼 범위를 지정하는 함수
range1 = range(10)
range2 = range(10, 20)
range3 = range(10, 20, 2)
print(list(range1))
print(list(range2))
print(list(range3))
print()

### 100) 리스트에서 특정 위치의 요소 얻기
listdata = [1, 2, 'a', 'b', 'c', [4, 5, 6]]
val1 = listdata[1]
val2 = listdata[3]
val3 = listdata[5][1]
print(val1)
print(val2)
print(val3)
print()

### 101) 리스트에서 특정 요소의 위치 구하기
# index() : 리스트에서 인자로 입력된 요소가 몇 번째에서 최초로 나왔는지 출력하는 함수
solarsys = ['태양', '수성', '금성', '지구', '화성', '목성', '토성', '천왕성', '해왕성', '지구']
planet = '지구'
pos = solarsys.index(planet)
print('{}은(는) 태양계에서 {}번째에 위치하고 있습니다.'.format(planet, pos))
pos = solarsys.index(planet, 5)
print('{}은(는) 태양계에서 {}번째에 위치하고 있습니다.'.format(planet, pos))
print()

### 102) 리스트에서 특정 위치의 요소를 변경하기
solarsys = ['태양', '수성', '금성', '지구', '화성', '목성', '토성', '천왕성', '해왕성', '지구']
planet = '화성'
pos = solarsys.index(planet)
solarsys[pos] = 'Mars'
print(solarsys)
print()

### 103) 리스트에서 특정 구간에 있는 요소 추출하기
solarsys = ['태양', '수성', '금성', '지구', '화성', '목성', '토성', '천왕성', '해왕성', '지구']
rock_planet = solarsys[1:4]
gas_planet = solarsys[4:]
print('태양계의 암석형 행성: ', end=''); print(rock_planet)
print('태양계의 가스형 행성: ', end=''); print(gas_planet)
print()

### 104) 리스트에서 짝수 번째 요소만 추출하기
listdata = list(range(1, 21))
evenlist = listdata[1::2]
print(evenlist)
print()

### 105) 리스트 요소 순서를 역순으로 만들기 ❶(reverse)
# reverse() : 리스트의 모든 요소 순서를 거꾸로 변경한다. (영구적)
listdata = list(range(5))
listdata.reverse()
print(listdata)

### 106) 리스트 요소 순서를 역순으로 만들기 ❷(reversed)
# revsered : 인자로 입력된 시퀀스 자료형의 요소 순서를 역순으로 만들어 리턴함
listdata = list(range(5))
ret1 = reversed(listdata)
print('원본 리스트 ', end=''); print(listdata)
print('역순 리스트 ', end=''); print(list(ret1))

ret2 = listdata[::-1]
print('슬라이싱 이용 ', end=''); print(ret2)
print()

### 107) 리스트 합치기(+)
listdata1 = ['a', 'b', 'c', 'd', 'e']
listdata2 = ['f', 'g', 'h', 'i', 'j']
listdata3 = listdata1 + listdata2
listdata4 = listdata2 + listdata1
print(listdata3)
print(listdata4)
print()

### 108) 리스트 반복하기(*)
listdata = list(range(3))
ret = listdata * 3
print(ret)
print()

### 109) 리스트에 요소 추가하기(append)
# append() : 인자로 입력된 요소를 지정한 리스트에 추가하는 함수
listdata = []
for i in range(3):
                 txt = input('리스트에 추가할 값을 입력하세요[{}/3]: '.format(i+1))
                 listdata.append(txt)
                 print(listdata)
print()

### 110) 리스트의 특정 위치에 요소 삽입하기(insert)
# insert() : 리스트의 특정 위치에 인자로 입력된 요소를 추가하는 함수
solarsys = ['태양', '수성', '금성', '지구', '화성', '목성', '토성', '천왕성', '해왕성']
pos = solarsys.index('목성')
solarsys.insert(pos, '소행성')
print(solarsys)
print()

### 111) 리스트의 특정 위치의 요소 제거하기(del)
# del() : 인덱스값을 입력해 리스트의 특정 위치의 요소를 제거하는 함수
solarsys = ['태양', '수성', '금성', '지구', '화성', '목성', '토성', '천왕성', '해왕성']
del solarsys[0]
print(solarsys)
del solarsys[-2]
print(solarsys)
print()

### 112) 리스트에서 특정 요소 제거하기(remove)
# remove() : 인자로 입력된 요소의 값을 리스트에서 제거하는 함수
solarsys = ['태양', '수성', '금성', '지구', '화성', '목성', '토성', '천왕성', '해왕성']
solarsys.remove('태양')
print(solarsys)
print()

### 113) 리스트에서 특정 구간에 있는 모든 요소 제거하기
solarsys = ['태양', '수성', '금성', '지구', '화성', '목성', '토성', '천왕성', '해왕성']
del solarsys[1:3]
print(solarsys)
print()

### 114) 리스트에 있는 요소 개수 구하기(len)
listdata = [2, 2, 1, 3, 8, 5, 7, 6, 3, 6, 2, 3, 9, 4, 4]
listsize = len(listdata)
print(listsize)
print()

### 115) 리스트에서 특정 요소 개수 구하기(count)
listdata = [2, 2, 1, 3, 8, 5, 7, 6, 3, 6, 2, 3, 9, 4, 4]
c1 = listdata.count(2)
c2 = listdata.count(7)
print(c1)
print(c2)
print()

### 116) 리스트 제거하기(del)
listdata = [2, 2, 1, 3, 8, 5, 7, 6, 3, 6, 2, 3, 9, 4, 4]
del listdata
try:
   print(listdata)
except NameError:
   print("해당하는 리스트를 찾지 못했습니다!")
print()

### 117) 리스트 요소 정렬하기 ❶(sort)
# sort() : 리스트의 모든 요소를 내림차순으로 정렬하는 함수 (영구적으로 변경)
namelist = ['Marry', 'Sams', 'Aimy', 'Tom', 'Michale', 'Bob', 'Kelly']
namelist.sort()
print(namelist)
print()

### 118) 리스트 요소 정렬하기 ❷(sorted)
# sorted() : sort() 함수와 동일한 기능을 가지고 있지만, 원본 리스트를 변경하지 않음
namelist = ['Marry', 'Sams', 'Aimy', 'Tom', 'Michale', 'Bob', 'Kelly']
ret1 = sorted(namelist)
print(ret1)
print(namelist)
print()

### 119) 리스트 요소 무작위로 섞기(shuffle)
# shuffle() : random 모듈의 기능 중 하나로, 리스트의 요소를 무작위로 섞는 함수이다.
from random import shuffle

listdata = list(range(1, 11))
for i in range(3):
        shuffle(listdata)
        print(listdata)
print()

### 120) 리스트의 모든 요소를 인덱스와 쌍으로 추출하기(enumerate)
# enumerate() : 시퀀스 자료형을 인자로 받아 각 요소를 인덱스와 함께 쌍으로 묶는 함수
solarsys = ['태양', '수성', '금성', '지구', '화성', '목성', '토성', '천왕성', '해왕성']
ret = list(enumerate(solarsys))
print(ret)

for i, body in enumerate(solarsys):
        print('태양계의 {}번째 천체: {}'.format(i, body))
print()

### 121) 리스트의 모든 요소의 합 구하기(sum)
# sum() : 리스트의 모든 요소를 합쳐 총합을 구하는 함수
listdata = [2, 2, 1, 3, 8, 5, 7, 6, 3, 6, 2, 3, 9, 4, 4]
ret = sum(listdata)
print(ret)
print()

### 122) 리스트 요소가 모두 참인지 확인하기(all, any)
# all() : 인자로 입력된 리스트의 모든 요소가 참일 때 True를 출력함
# any() : 인자로 입력된 리스트의 모든 요소가 거짓일 때만 False를 출력함
listdata1 = [0, 1, 2, 3, 4]
listdata2 = [True, True, True]
listdata3 = ['', [], (), {}, None, False]
print(all(listdata1))
print(any(listdata1))
print(all(listdata2))
print(any(listdata2))
print(all(listdata3))
print(any(listdata3))