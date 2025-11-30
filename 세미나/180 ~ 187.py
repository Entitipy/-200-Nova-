### 180) 남녀 파트너 정해주기 프로그램 만들기(zip)
from random import shuffle

male = ['슈퍼맨', '심봉사', '로미오', '이몽룡', '마루치']
female = ['원더우먼', '빵덕', '줄리엣', '성춘향', '아라치']
shuffle(male)
shuffle(female)
couples = zip(male, female)

for i, couple in enumerate(couples):
                 print("커플{}: [{}]-[{}]".format(i+1, couple[0], couple[1]))
print()

### 181) 데이터 처리하기 ❶ 연도별 출생아 수 계산하기
# def countBirths():
#         ret = []
#         for y in range(1880, 2016):
#                 count = 0
#                 filename = 'names/yob%d.txt' %y
#                 with open(filename, 'r') as f:
#                         data = f.readlines()
#                         for d in data:
#                                 if d[-1] == '\n':
#                                         d = d[:-1]
#                                 birth = d.split(',')[2]
#                                 count += int(birth)
#                 ret.append((y, count))
#         return ret
# 
# result = countBirths()
# with open('birth_by_year.csv', 'w') as f:
#         for year, birth in result:
#                 data = "{}, {}\n".format(year, birth)
#                 print(data)
#                 f.write(data)

### 182) 데이터 처리하기 ❷ 연도별 성별 출생아 수 계산하기
# def countBirthsBySex():
#         ret = []
#         for y in range(1880, 2016):
#                 count_f = 0
#                 count_m = 0
#                 filename = 'names/yob%d.txt' %y
#                 with open(filename, 'r') as f:
#                         data = f.readlines()
#                         for d in data:
#                                 if d[-1] == '\n':
#                                         d = d[:-1]
#                                   
#                                 tmp = d.split(',')
#                                 sex = tmp[1]
#                                 birth = tmp[2]
# 
#                                 if sex == 'F':
#                                         count_f += int(birth)
#                                 else:
#                                         count_m += int(birth)
#                 ret.append((y, count_f, count_m))
#         return ret
# 
# result = countBirthsBySex()
# with open('birth_by_sex.csv', 'w') as f:
#         for y, bf, bm in result:
#                 data = '{}, {}, {}\n'.format(y, bf, bm)
#                 print(data)
#                 f.write(data)

### 183) 데이터 처리하기 ❸ 연도별 인기있는 상위 10개 성별 출생아 이름 구하기
from os.path import exists

def getTop10BabyName(year):
        nameF = { }
        nameM = { }

        filename = 'names/yob%s.txt' %year
        if not exists(filename):
                print('[{}] 파일이 존재하지 않습니다.'.format(filename))
                return None
        
        with open(filename, 'r') as f:
                data = f.readlines()
                for d in data:
                        if d[-1] == '\n':
                                d = d[:-1]
                        tmp = d.split(',')
                        name = tmp[0]
                        sex = tmp[1]
                        birth = tmp[2]

                        if sex == 'F':
                                ret = nameF
                        else:
                                ret = nameM

                        if name in ret:
                                ret[name] += int(birth)
                        else:
                                ret[name] = int(birth)

                retF = sorted(nameF.items(), key=lambda x:x[1], reverse=True)
                retM = sorted(nameM.items(), key=lambda x:x[1], reverse=True)

                for i, name in enumerate(retF):
                        if i > 9:
                                break
                        print("TOP_{} 여자아기이름: {}".format(i + 1, name))
                print()

                for i, name in enumerate(retM):
                        if i > 9:
                                break
                        print("TOP_{} 남자아기이름: {}".format(i + 1, name))
                print()

y = input('인기순 상위 10개 이름을 알고 싶은 출생년도를 입력하세요(예:2001): ')
getTop10BabyName(y)

### 184) 웹서버 로그 처리하기 ❶ 총 페이지뷰 수 계산하기
pageviews = 0

with open('access_log.log', 'r') as f:
        logs = f.readlines()
        for log in logs:
                log = log.split()
                status = log[8]
                if status == '200':
                        pageviews += 1

print('총 페이지뷰: [{}]'.format(pageviews))
print()

### 185) 웹서버 로그 처리하기 ❷ 고유 방문자 수 계산하기
visit_ip = []

with open('access_log.log', 'r') as f:
        logs = f.readlines()
        for log in logs:
                log = log.split()
                ip = log[0]
                if ip not in visit_ip:
                        visit_ip.append(ip)

print('고유 방문자 수: [{}]'.format(len(visit_ip)))
print()

### 186) 웹서버 로그 처리하기 ❸ 총 서비스 용량 계산하기
KB = 1024
total_service = 0

with open('access_log.log', 'r') as f:
        logs = f.readlines()
        for log in logs:
                log = log.split()
                servicebyte = log[9]
                if servicebyte.isdigit():
                        total_service += int(servicebyte)

total_service /= KB
print('총 서비스 용량: {}KB'.format(total_service))
print()

### 187) 웹서버 로그 처리하기 ❹ 사용자별 서비스 용량 계산하기
services = { }

with open('access_log.log', 'r') as f:
        logs = f.readlines()
        for log in logs:
                log = log.split()
                ip = log[0]
                servicebyte = log[9]
                if servicebyte.isdigit():
                        servicebyte = int(servicebyte)
                else:
                        servicebyte = 0
                 
                if ip not in services:
                        services[ip] = servicebyte
                else:
                        servicebyte = 0
                
ret = sorted(services.items(), key=lambda x: x[1], reverse=True)

print('사용자IP-서비스 용량')
for ip, b in ret:
        print("[{}]-[{}]".format(ip, b))