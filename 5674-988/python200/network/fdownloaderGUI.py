__author__ = 'samsjang@naver.com'

from tkinter import *
import tkinter.ttk as ttk
from time import time
from threading import Event, Thread
import socket
import json

CHUNK_SIZE = 256*1024
    
class Downloader():
    def __init__(self):
        self.filename = ''
        self.filesize = 0
        self.host = ''
        self.port = 0

        # Tkinter 객체 생성 및 타이틀 설정
        self.root = Tk()
        self.root.title('다운로더')
        self.statusmsg = StringVar()

        # 프로그레스바, 버튼 등이 놓일 프레임 생성 및 배치
        content = ttk.Frame(self.root, padding=(6, 6, 6, 6))
        content.grid(column=0, row=0, sticky=('NWES'))

         # 위젯 생성
        self.pgress = ttk.Progressbar(content, orient=HORIZONTAL, length=400, mode='determinate')
        startbtn = ttk.Button(content, text="다운로드시작", command=self.start)
        self.status = ttk.Label(content, textvariable=self.statusmsg, anchor='w')

        # content 내에 위젯 배치
        self.pgress.grid(column=0, row=0, pady=5, sticky='w')
        startbtn.grid(column=0, row=1,  sticky='e')
        self.status.grid(column=0, row=2,  sticky='w')

        # config.json 파일 읽음
        self.readConfig()        

    def readConfig(self):
        try:
            with open('config.json') as f:
                data = json.load(f)                 
        except Exception as e:
            print(str(e))
        
        self.filename = data['filename']
        self.host = data['host']
        self.port = int(data['port'])
        self.statusmsg.set(f'다운로드할 파일:{self.filename}')

    def start(self):
        Thread(target=self.startDownload).start()

    def startDownload(self):
        stime = time()
        count = 0
        drate = 0
        data_transferred = 0        
        self.pgress['value'] = 0        

        HOST = self.host
        PORT = self.port

        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:                
                sock.connect((HOST, PORT))                
                sock.sendall(self.filename.encode())

                data = sock.recv(1024)
                if not data:
                    self.statusmsg.set('서버에 파일이 존재하지 않습니다.')
                    return
                
                if data.decode()[0] == '#':
                    self.filesize = int(data.decode().split('#')[1])
                    self.pgress['maximum'] = self.filesize

                data = sock.recv(CHUNK_SIZE)
                with open(self.filename, 'wb') as f:
                    try:
                        while data:
                            f.write(data)
                            data_transferred += len(data)                            
                            self.pgress['value'] = data_transferred
                            count += 1
                            if count % 256 == 0:
                                t = time() - stime
                                if t != 0:
                                    drate = data_transferred / t
                                    drate /= 1024

                            msg1 = f'파일크기:{self.filesize:,}'
                            msg2 = f'받은양:{data_transferred:,}'
                            msg3 = f'전송속도:{int(drate):,}KB/s'                           
                            msg = f'{msg1} {msg2} {msg3}'
                            #msg = f'파일크기:{self.filesize:,}  받은양:{data_transferred:,}  전송속도:{int(drate):,}KB/s'
                            self.statusmsg.set(msg)
                            data  = sock.recv(CHUNK_SIZE)
                    except Exception as e:
                        self.statusmsg.set(str(e))
                        return

            self.statusmsg.set(f'{self.filename} 전송완료!!')
                        
        except Exception as e:
            self.statusmsg.set(str(e))            

    def run(self):
        self.root.mainloop()	

if __name__ == '__main__':
    lownloaderGUI = Downloader()
    lownloaderGUI.run()