import socketserver
from os.path import exists, getsize

HOST = ''
PORT = 9010
CHUNK_SIZE = 256*1024

class MyTcpHandler(socketserver.BaseRequestHandler):
   def handle(self):
      data_transferred = 0
      print('[%s] 연결됨' %self.client_address[0])
      filename = self.request.recv(1024)
      filename = filename.decode()
        
      if not exists(filename):
         return

      fsize = getsize(filename)      
      data = f'#{fsize}#'
      self.request.send(data.encode())
      with open(filename, 'rb') as f:            
         try:
            print(f'파일 {filename} / {fsize} 바이트 전송 시작...')
            data = f.read(CHUNK_SIZE)
            while data:
               data_transferred += self.request.send(data)
               data = f.read(CHUNK_SIZE)
         except Exception as e:
            print(e)

      print(f'전송완료 {filename}, 전송량 {data_transferred:,}/{fsize:,} 바이트')
        
def runServer():
   print('+++ 파일 서버를 시작합니다.')
   print('+++ 파일 서버를 끝내려면 Ctrl-C를 누르세요.')

   try:
      server = socketserver.TCPServer((HOST, PORT), MyTcpHandler)       
      server.serve_forever()
   except KeyboardInterrupt:
      print('--- 파일 서버를 종료합니다.')

runServer()
