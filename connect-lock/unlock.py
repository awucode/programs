import socket
b = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
b.connect(('127.0.0.1', 8080))
a=int(b.recv(1024))
s=a*20000000000001/3
b.send(str(s).encode())
s = b.recv(1024)
a = int(s)*3/2000000000001
print(a)