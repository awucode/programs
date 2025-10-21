"""
My name : LiChengkun
Filename : cmd.py
Write time : 2025/5/25 8:00
this code is a cmd
awu~
"""

#File def
class File:
    def __init__(self, filename, data, type, h):
        self.filename = filename
        self.data = data
        self.type = type
        self.h = h
    
    def change_file(self, data, changetype):
        if(changetype.lower() == "filename"):
            self.filename = data
        elif(changetype.lower() == "data"):
            self.data = data
        elif(changetype.lower() == "h"):
            self.h = data
        else:
            return None
    
    def read_file(self):
        return self.data
    
    def read_file_set(self):
        return [self.type, self.h]
   
#data def
systemfiles = []
nowpath = systemfiles[:]
nowpath2 = []

#find def
def find(filename, findfiles, type="file"):
    for file in findfiles:
        if file.type == "dir" and type == "file":
            f = find(filename, file.data, type)
            if f != None:
                return f
        elif file.filename == filename and file.type == type:
            return file
    return None

def listfind(ls, f):
    for i in ls:
        if i == f:
            return i.data
    print(f"{f.filename} is not found!")
def savefile(file, path, savepath):
    if len(path) == 0:
        savepath.append(file)
    else:
        savefile(file, path[1:], listfind(savepath, path[0]))

def lsview(path):
    if not path:
        print("Dir is empty!")
        return None
    print("filename\ttype\th")
    for file in path:
        print("%4s%16s\t%d"%(file.filename, file.type, file.h))

def print_help():
    """Display available commands"""
    print("\nAvailable commands:")
    print("mkfile  - Create a new file")
    print("mkdir   - Create a new directory")
    print("cd      - Change directory")
    print("ls      - List directory contents")
    print("refile  - Modify file properties")
    print("print   - Display file content")
    print("pwd     - Show current path")
    print("help    - Show this help")
    print("exit    - Exit the program\n")

#codes main
#main
while(True):
    code = input("> ")
    if code == "mkfile":
        file = File(input("filename: "), "", "file", False)
        nowpath.append(file)
        savefile(file, nowpath2, systemfiles)
    elif code == "mkdir":
        newdir = File(input("dirname: "), [], "dir", False)
        nowpath.append(newdir)
        savefile(newdir, nowpath2, systemfiles)
# ... (前面的File类和函数定义保持不变)

# 修改主循环中的cd命令部分
    elif code == "cd":
        dirname = input("Directory name (or '..'): ").strip()
        if dirname == "..":
            if nowpath2:
                # 返回上级目录时，nowpath2栈顶保存的是当前目录的父目录引用
                nowpath = nowpath2.pop()  # 直接恢复整个目录内容
            else:
                nowpath = systemfiles[:]  # 已经是根目录
        else:
            target = find(dirname, nowpath, "dir")
            if target:
                # 进入子目录前，保存当前目录的完整引用
                nowpath2.append(nowpath)
                nowpath = target.data
            else:
                print(f"Directory '{dirname}' not found")

# ... (其他部分保持不变)
    elif code == "exit":
        exit(0)
    elif code == "ls":
        dn = input("dirname: ")
        if dn == "":
            lsdir = nowpath
        else:
            lsdir = find(dn, systemfiles, "dir")
            lsdir = lsdir.data if lsdir else None
        if lsdir == None:
            raise RuntimeError
        else:
            lsview(lsdir)
    elif code == "refile":
        fn = input("filename:")
        dt = input("redata:")
        type = input("retype:")
        file = find(fn,nowpath)
        file.change_file(dt,type)
    elif code == "print":
        fn = input("filename:")
        file = find(fn,nowpath)
        print(file.data)
    elif code == "pwd":
        print("/" + "/".join(d.filename for d in nowpath2))
    elif code == "help":
        print_help()