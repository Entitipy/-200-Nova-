def printName():
    print(f'module_b의 __name__ = {__name__}')

if __name__ == '__main__':
    print('이 모듈이 처음 실행되는 코드입니다.')
    printName()