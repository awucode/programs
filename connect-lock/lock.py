import socket
a = int(input("Enter the lock number: "))
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(('127.0.0.1', 8080))
s.send(str(a*7).encode())
a = s.recv(1024).decode()
a = int(a)*142857142857142857142857143%(10**20)
s.send(str(a).encode())
s.close()