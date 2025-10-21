"""awucmd.py use's functions and classes and variables"""
from colorama import Fore, Back, Style, init
from json import dumps,loads
from importlib import import_module
import sys
import zipfile
import requests
import json
import os

class File:
    def __init__(self, filename, data, type, h=False):
        self.filename = filename
        self.data = data.replace("\\n", "\n") if isinstance(data, str) else data
        self.type = type  # "file" or "dir"
        self.h = h  # Hidden flag
    
    def change_file(self, data, changetype):
        changetype = changetype.lower()
        if changetype == "filename":
            self.filename = data
        elif changetype == "data":
            self.data = data.replace("\\n", "\n") if isinstance(data, str) else data
        elif changetype == "h":
            self.h = data
        else:
            raise ValueError(f"Invalid change type: {changetype}")
        
    def to_dict(self):
        return {
            "filename": self.filename,
            "data": self.data if self.type == "file" else [f.to_dict() for f in self.data], # pyright: ignore[reportAttributeAccessIssue]
            "type": self.type,
            "h": self.h
        }

# Initialize filesystem
root = File("", [], "dir", False)
systemfiles = root.data
nowpath = systemfiles  # Current directory contents
path_stack = []  # Stack for tracking directory hierarchy
packages = []
eimvars = {} # Environment variables
private_eimvars = {"PATH":[]}
version = "1.5.0"

def get_update():
    """获取更新"""
    #download_update(ver)

def download_update(ver):
    """下载更新"""
    try:
        response = requests.get(f"http://127.0.0.1/api/mcmdupdate/v{ver}",verify=False)
        if response.text=="File not found":
            print(Fore.RED + f"File not found")
        else:
            #print(response.text)
            with open(sys.path[0].removesuffix(version)+ver+".zip","wb") as f:
                f.write(response.content)
            print(Fore.GREEN + f"Successfully downloaded to {sys.path[0].removesuffix(version)}{ver}")
            path = sys.path[0].removesuffix(version)+ver+".zip"
            with zipfile.ZipFile(path,"r") as zip_ref:
                zip_ref.extractall()
            print(Fore.GREEN + f"Successfully extracted to {sys.path[0].removesuffix(version)}{ver}",path)
    except Exception as e:
        print(Fore.RED + f"Download failed: {str(e)}")



def find(filename, findfiles, type="file"):
    """Recursively find a file or directory"""
    for file in findfiles:
        if file.type == "dir":
            if type == "file":
                result = find(filename, file.data, type)
                if result:
                    return result
            if file.filename == filename and file.type == type:
                return file
        elif file.filename == filename and file.type == type:
            return file
    return None

def findByDir(dirs:list,findfiles=systemfiles,i=0):
    if len(dirs)==i:
        return findfiles
    data=findfiles
    findfile = None
    for file in data:
        if file.name==dirs[i]: # pyright: ignore[reportAttributeAccessIssue]
            findfile=file
            break
    if findfile:
        findByDir(dirs,findfiles,i+1)
    else:
        return None

def lsview(path):
    """Display directory contents"""
    # print(path)
    if not path:
        print(Fore.YELLOW + "Directory is empty!")
        return
    
    # Calculate column widths
    max_name = max(len(f.filename) for f in path) if path else 0
    col_width = max(max_name, 8)
    
    # Print header
    print(Fore.GREEN + f"{'Filename':<{col_width}}\t{'Type':<8}\tHidden")
    print("-" * (col_width + 15))
    
    # Print contents
    for file in path:
        hidden = "Yes" if file.h else "No"
        print(f"{file.filename:<{col_width}}\t{file.type:<8}\t{hidden}")

def print_help():
    """Display available commands"""
    print(Fore.BLUE + "\nAvailable commands:")
    names = ["mkfile","mkdir","cd","ls","refile","print","pwd","help","loadpackage","exit","python",]
    helpstrs = [
        "Create a new file",
        "Create a new directory",
        "Change directory",
        "List directory contents",
        "Modify file properties",
        "Display file content",
        "Show current path",
        "Show this help",
        "Load third-party packages",
        "Exit the program",
        "Run the Python code",
    ]

    for package in packages:
        try:
            help_dict = package.help()
            #print(help_dict)
            for name,helpstr in help_dict.items():
                names.append(name)
                helpstrs.append(helpstr)
        except Exception as e:
            print(str(package.__name__).title()+" hasn't help!")
    nlen = 0
    for name in names:
        if name.__len__() > nlen:
            nlen = name.__len__()
    
    for name,helpstr in zip(names,helpstrs):
        print(f"%-{nlen}s - %s"%(name,helpstr))
    print()
    


def get_full_path():
    """获取当前完整路径"""
    if not path_stack:
        return "/"  # 根目录
    
    # 直接从 path_stack 中提取目录名
    components = [dirname for dirname, _ in path_stack]
    
    # 添加当前目录名（如果不是根目录）
    # if nowpath is not systemfiles:
    #     # 查找当前目录名
    #     current_dirname = None
    #     parent = path_stack[-1][1] if path_stack else systemfiles
    #     for item in parent:
    #         if item.type == "dir" and item.data is nowpath:
    #             current_dirname = item.filename
    #             break
    #     if current_dirname:
    #         components.append(current_dirname)
    
    return "/" + "/".join(components)


def save_to_compter():
    """保存文件系统结构"""
    try:
        # 直接保存整个文件系统结构
        save_data = [f.to_dict() for f in systemfiles] # pyright: ignore[reportAttributeAccessIssue]
        
        path = input("Save directory path: ").strip()
        filename = input("File name (without extension): ").strip()
        
        if not path.endswith("/"):
            path += "/"
        
        full_path = path + filename + ".json"
        
        with open(full_path, "w") as f:
            f.write(dumps(save_data, indent=2))
        
        print(Fore.GREEN + f"Successfully saved to {full_path}")
        return True
    except Exception as e:
        print(Fore.RED + f"Save failed: {str(e)}")
        return False

def load_in_compter():
    """加载文件系统结构"""
    global systemfiles, nowpath, path_stack
    
    try:
        path = input("Load directory path: ").strip()
        filename = input("File name (without extension): ").strip()
        

        if not path.endswith("/"):
            path += "/"
        
        full_path = path + filename + ".json"
        
        with open(full_path, "r") as f:
            data = loads(f.read())
        # print(data)
        
        # 递归重建文件系统对象
        def build_obj(d):
            if d["type"] == "file":
                print(d["filename"])
                return File(d["filename"], d["data"], "file", d.get("h", False))
                
            else:
                # 确保目录对象有data属性
                dir_obj = File(d["filename"], [], "dir", d.get("h", False))
                if "data" in d:
                    dir_obj.data = [build_obj(item) for item in d["data"]]
                return dir_obj
        
        # 重建整个文件系统
        new_systemfiles = [build_obj(item) for item in data]
        # print(new_systemfiles)
        # 更新全局变量
        root = File("",new_systemfiles,"dir")
        systemfiles = root.data
        nowpath = systemfiles  # 当前路径设为根目录
        # print(nowpath)
        path_stack = []  # 重置路径栈
        
        print(Fore.GREEN + f"Successfully loaded from {full_path}")
        return True
    except Exception as e:
        print(Fore.RED + f"Load failed: {str(e)}")
        # 失败时完全重置文件系统
        reset_filesystem()
        return False

def reset_filesystem():
    """重置文件系统到初始状态"""
    global root, systemfiles, nowpath, path_stack
    root = File("", [], "dir", False)
    systemfiles = root.data
    nowpath = systemfiles
    path_stack = []
    
    
    path = input("Load directory path: ").strip()
    filename = input("File name (without extension): ").strip()
    
    if not path.endswith("/"):
        path += "/"
    
    full_path = path + filename + ".json"
    
    try:
        with open(full_path, "r") as f:
            data = loads(f.read())
        
        # 重建整个文件系统树
        def build_obj(d):
            if d["type"] == "file":
                return File(d["filename"], d["data"], "file", d["h"])
            else:
                dir_obj = File(d["filename"], [], "dir", d["h"])
                dir_obj.data = [build_obj(item) for item in d["data"]]
                return dir_obj
        
        # 完全重建文件系统
        new_systemfiles = [build_obj(item) for item in data]
        
        # 更新所有引用
        root = File("", new_systemfiles, "dir", False)
        systemfiles = root.data
        nowpath = systemfiles[:]
        path_stack = []
        
        print(Fore.GREEN + f"Successfully loaded from {full_path}")
        
    except Exception as e:
        print(Fore.RED + f"Load failed: {str(e)}")
        # 失败时完全重置
        root = File("", [], "dir", False)
        systemfiles = root.data
        nowpath = systemfiles
        path_stack = []

def load_third_party_package():
    nm = "pkgs."+input("package name:")
    try:
        packages.append(import_module(nm))
    except Exception as e:
        print(Fore.RED+"Error!"+str(e))

def setvars():
    pass
    varname = input("Environment variable name:")
    mode = input("set mode(append/set/remove/get):")
    settype = input("set type(pri/non):")
    if mode=="append" or mode=="set":
        if settype == "pri":
            varvalue = input("Environment variables value:")
            a = private_eimvars[varname]=[varvalue] if mode=="set" else private_eimvars[varname].append(varvalue) # pyright: ignore[reportArgumentType]
        else:
            varvalue = input("Environment variables value:")
            a = eimvars[varname]=[varvalue] if mode=="set" else eimvars[varname].append(varvalue)
    elif mode=="get":
        print(eimvars[varname] if settype=="non" else private_eimvars[varname])
    else:
        a = eimvars[varname].pop() if settype=="non" else print("Can't remove private vars!")


def debug(*args):
    if sys.argv[1] == "debug":
        print(*args,sep=":")    

"""The included packages"""
def python():
    
    fn = input("filename:")
    if fn:
        code = find(fn,systemfiles).data # pyright: ignore[reportOptionalMemberAccess, reportAttributeAccessIssue]
        exec(compile(code,"<string>","exec"))
    else:
        while True:
            code = input(">>>")
            if code == "exit":
                return
            code = compile(code,"<string>","exec")
            exec(code)