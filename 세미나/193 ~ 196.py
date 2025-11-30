### 193) 에코 서버 만들기 ❶
import socket

HOST = ''
PORT = 9009

def runServer():
                 with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                         sock.bind((HOST, PORT))
                         sock.listen(1)
                         print('클라이언트 연결을 기다리는 중...')
                         conn, addr = sock.accept()
                         while True:
                                 data = conn.recv(1024)
                                 if not data:
                                         break
                                 print('메세지 수신 [{}]'.format(data.decode()))
                                 conn.sendall(data)

### 194) 에코 클라이언트 만들기 ❶
import socket

HOST = 'localhost'
PORT = 9009

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                 sock.connect((HOST, PORT))
                 msg = input('메세지 입력:')
                 sock.sendall(msg.encode())
                 data = sock.recv(1024)

print('에코 서버로부터 받은 데이터 [{}]'.format(data.decode()))

### 195) 에코 서버 만들기 ❷
import socketserver

HOST = ''
PORT = 9009

class MyTcpHandler(socketserver.BaseRequestHandler):
        # 이 클래스는 서버 하나당 단 한 번 초기화됩니다.
        # handle() 메소드에 클라이언트 연결 처리를 위한 로직을 구현합니다.
        def handle(self):
                print('[{}] 연결됨'.format(self.client_address[0]))

                try:
                        while True:
                                self.data = self.request.recv(1024)
                                if self.data.decode() == '/quit':
                                        print('[{}] 사용자에 의해 중단'.format(self.client_address[0]))
                                        return
                                print("[{}]".format(self.data.decode()))
                                self.request.sendall(self.data)
                except Exception as e:
                        print(e)
                 
def runServer():
        print('+++에코 서버를 시작합니다.')
        print('+++에코 서버를 끝내려면 Ctrl+C를 누르세요.')

        try:
                server = socketserver.TCPServer((HOST, PORT), MyTcpHandler)
                server.serve_forever()
        except KeyboardInterrupt:
                print('---에코 서버를 종료합니다.')

runServer()

### 196) 에코 클라이언트 만들기 ❷
import socket

HOST = 'localhost'
PORT = 9009

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        while True:
                msg = input('메세지 입력: ')
                if msg == '/quit':
                        sock.sendall(msg.encode())
                        break
                sock.sendall(msg.encode())
                data = sock.recv(1024)
                print('에코 서버로부터 받은 데이터 [{}]'.format(data.decode()))

print('클라이언트 종료')