### 163) URL에서 호스트 도메인 추출하기
url = 'https://lms.scnu.ac.kr/mod/ubboard/view.php?id=124953'

tmp = url.split('/')
domain = tmp[2]
print(domain)
print()

### 164) URL에서 쿼리 문자열 추출하기
url = 'https://news.naver.com/main/read/nhn?mode=LSD&mid=shm&sid1=105&oid=028&aid=0002334601'

tmp = url.split('?')
queries = tmp[1].split('&')
for query in queries:
                 print(query)
print()

### 165) 스택 구현하기(append, pop)
mystack = []

def putdata(data):
        global mystack
        mystack.append(data)

def popdata():
        global mystack
        if len(mystack) == 0:
                return None
        return mystack.pop()

putdata('데이터1')
putdata([3, 4, 5, 6])
putdata(12345)

print('<스택 상태>: ', end=''); print(mystack)

ret = popdata()
while ret != None:
        print('스택에서 데이터 추출: ', end=''); print(ret)
        print('<스택상태>: ', end=''); print(mystack)
        ret = popdata()