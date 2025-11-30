### 049) 클래스 이해하기(class)
class MyClass:
                 var = '안녕하세요'
                 def sayHello(self):
                         print(self.var)

obj = MyClass()
print(obj.var)
obj.sayHello()
print()

### 050) 클래스 맴버와 인스턴스 맴버 이해하기
# 클래스 맴버 : 클래스 내에서 선언된 변수
# 인스턴스 맴버 : 
class MyClass:
                 var = '안녕하세요'
                 def sayHello(self):
                         param1 = '안녕!'
                         self.param2 = '하이'
                         print(param1)
                         print(self.var)

obj = MyClass()
print(obj.var)
obj.sayHello()
print()

### 051) 클래스 메소드 이해하기
# 클래스 메소드 : 클래스 내에서 정의된 함수를 가리키는 말. 첫 번째 인자는 self를 넣어줘야 한다.
# self : 클래스의 인스턴스 객체를 지시하는 참조자
class MyClass:
        def sayHello(self):
                print('안녕하세요')
        def sayBye(self, name):
                print('{} 다음에 보자!'.format(name))

obj = MyClass()
obj.sayHello()
obj.sayBye('철수')
print()

### 052) 클래스 생성자 이해하기
# __init__ : 클래스의 인스턴스 객체가 생성될 때 자동적으로 호출되는 특수 메소드
class MyClass:
        def __init__(self):
                self.var = '안녕하세요!'
                print('MyClass 인스턴스 객체가 생성되었습니다.')

obj = MyClass()
print(obj.var)
print()

### 053) 클래스 소멸자 이해하기
# 
class MyClass:
        def __del__(self):
                print('MyClass 인스턴스 객체가 메모리에서 제거됩니다.')

obj = MyClass()
del obj
print()

### 054) 클래스 상속 이해하기
# 상속 : 특정 클래스가 자신이 가지고 있는 맴버와 메소드를 다른 클래스에게 상속해 사용할 수 있게 해주는 것을 의미한다.
# 부모 클래스 or 슈퍼 클래스 : 특정 클래스에게 상속을 해주는 클래스
# 자식 클래스 or 서브 클래스 : 특정 클래스에게 맴버와 메소드를 상속받는 클래스
class Add:
        def add(self, n1, n2):
                return n1 + n2

class Calculator(Add):
        def sub(self, n1, n2):
                return n1-n2
        
obj = Calculator()
print(obj.add(1,2))
print(obj.sub(1,2))
print()

### 055) 예외처리 이해하기 ❶(try~except)
# 예외(Exception) : 프로그램이 실행되는 동안 오류가 발생하면 프로그램이 강제로 다운되며, 진행할 수 없는 상태
# try ~ except : 코드에 예외가 발생하더라도 적절한 처리를 해줘 프로그램을 계속 진행하게 만들 수 있는 구문
try:
        print('안녕하세요.')
        print(param)
except:
        print('예외가 발생했습니다!')
print()

### 056) 예외처리 이해하기 ❷(try ~ except ~ else)
# else : 예외가 발생하지 않았을 때 실행되는 구문
try:
        print('안녕하세요.')
        param = 10
        print(param)
except:
        print('예외가 발생했습니다!')
else:
        print('예외가 발생하지 않았습니다.')
print()

### 057) 예외처리 이해하기 ❸(try ~ except ~ finally)
# finally : 예외 발생 여부와 관련없이 무조건 실행하는 구문
try:
        print('안녕하세요.')
        print(param2)
except:
        print('예외가 발생했습니다!')
finally:
        print('무조건 실행하는 코드')
print()

### 058) 예외처리 이해하기 ❹(try~except Exception as e)
# Exception as e : 코드에서 예외가 발생했을 시 그 원인이 무엇인지 파악하는 것이 매우 중요하다. except Exception as e를 적어주면 e를 통해 예외 객체에 접근할 수 있다.
try:
        print(param2)
except Exception as e:
        print(e)
print()

### 059) 예외처리 이해하기 ❺(try~except 특정 예외)
# 특정 예외 명시 : 특정 예외 상황이 발생하였을 때 except 구문에서 처리할 수 있는 방법. except 다음에 특정 예외를 적어주면 된다.
import time
count = 1
try:
        while True:
                print(count)
                count += 1
                time.sleep(0.5)
except KeyboardInterrupt:
        print('사용자에 의해 프로그램이 중단되었습니다.')