"""
My name : LiChengkun
Filename : cmd.py
Write time : 2025/5/25 8:00
this code is a cmd.
update log:
main update:file save to compter
other update:
1.
2.
3.
awu~
"""
from colorama import Fore, Back, Style, init
from json import dumps,loads
init(autoreset=True)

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
            "data": self.data if self.type == "file" else [f.to_dict() for f in self.data],
            "type": self.type,
            "h": self.h
        }

# Initialize filesystem
root = File("", [], "dir", False)
systemfiles = root.data
nowpath = systemfiles  # Current directory contents
path_stack = []  # Stack for tracking directory hierarchy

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

def lsview(path):
    """Display directory contents"""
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
    print("mkfile  - Create a new file")
    print("mkdir   - Create a new directory")
    print("cd      - Change directory")
    print("ls      - List directory contents")
    print("refile  - Modify file properties")
    print("print   - Display file content")
    print("pwd     - Show current path")
    print("help    - Show this help")
    print("exit    - Exit the program\n")

def get_full_path():
    """Helper function to get current full path"""
    if not path_stack:
        return "/"
    
    components = []
    current = systemfiles
    for level in path_stack:
        found = False
        for item in current:
            if item.type == "dir" and item.data is level:
                components.append(item.filename)
                current = level
                found = True
                break
        if not found:
            break
    return "/" + "/".join(components)

def save_to_compter():
    print("Debug - systemfiles content:", [f.filename for f in systemfiles])
    save_data = [f.to_dict() for f in systemfiles]
    print("Debug - save_data:", save_data)
    path = input("Save directory path: ").strip()
    filename = input("File name (without extension): ").strip()
    
    if not path.endswith("/"):
        path += "/"
    
    full_path = path + filename + ".json"
    
    try:
        # 转换为可序列化的数据结构
        save_data = [f.to_dict() for f in systemfiles]
        with open(full_path, "w") as f:
            f.write(dumps(save_data, indent=2))
        print(Fore.GREEN + f"Successfully saved to {full_path}")
    except Exception as e:
        print(Fore.RED + f"Save failed: {str(e)}")

def load_in_compter():
    global systemfiles, nowpath, path_stack
    
    path = input("Load directory path: ").strip()
    filename = input("File name (without extension): ").strip()
    
    if not path.endswith("/"):
        path += "/"
    
    full_path = path + filename + ".json"
    
    try:
        with open(full_path, "r") as f:
            data = loads(f.read())
        
        # 递归重建文件系统对象
        def build_obj(d):
            if d["type"] == "file":
                return File(d["filename"], d["data"], "file", d["h"])
            else:
                dir_obj = File(d["filename"], [], "dir", d["h"])
                dir_obj.data = [build_obj(item) for item in d["data"]]
                return dir_obj
        
        systemfiles = [build_obj(item) for item in data]
        nowpath = systemfiles[:]
        path_stack = []
        print(Fore.GREEN + f"Successfully loaded from {full_path}")
    except Exception as e:
        print(Fore.RED + f"Load failed: {str(e)}")

load = input("do you want load in compter?")
if load.lower() == "y":
    load_in_compter()
while True:
    try:
        code = input("> ").strip().lower()
        
        if code == "mkfile":
            filename = input("Filename: ")
            if find(filename, nowpath):
                print(Fore.RED + f"File '{filename}' already exists!")
                continue
            content = input("Content (optional): ")
            new_file = File(filename, content, "file")
            nowpath.append(new_file)
            print(Fore.GREEN + f"File '{filename}' created")
            
        elif code == "mkdir":
            dirname = input("Directory name: ")
            if find(dirname, nowpath, "dir"):
                print(Fore.RED + f"Directory '{dirname}' already exists!")
                continue
            new_dir = File(dirname, [], "dir")
            nowpath.append(new_dir)
            print(Fore.GREEN + f"Directory '{dirname}' created")
            
        elif code == "cd":
            dirname = input("Directory name (or '..'): ").strip()
            if dirname == "..":
                if path_stack:
                    nowpath = path_stack.pop()
                else:
                    nowpath = systemfiles[:]
            else:
                target = find(dirname, nowpath, "dir")
                if target:
                    path_stack.append(nowpath)
                    nowpath = target.data
                else:
                    print(Fore.RED + f"Directory '{dirname}' not found")
                    
        elif code == "ls":
            dirname = input("Directory (leave empty for current): ").strip()
            if not dirname:
                lsview(nowpath)
            else:
                target = find(dirname, systemfiles, "dir")
                if target:
                    lsview(target.data)
                else:
                    print(Fore.RED + f"Directory '{dirname}' not found")
                    
        elif code == "refile":
            filename = input("Filename: ")
            file = find(filename, nowpath)
            if file:
                print(f"Current properties: {file.filename} | {file.type} | Hidden: {file.h}")
                new_data = input("New data (leave empty to keep): ")
                change_type = input("Change type (filename/data/h): ").lower()
                if new_data:
                    file.change_file(new_data, change_type)
                    print(Fore.GREEN + "File updated")
            else:
                print(Fore.RED + f"File '{filename}' not found")
                
        elif code == "print":
            filename = input("Filename: ")
            file = find(filename, nowpath)
            if file:
                print(f"\nContents of {filename}:")
                print("-" * 40)
                print(file.data if file.data else "(Empty file)")
                print("-" * 40)
            else:
                print(Fore.RED + f"File '{filename}' not found")
                
        elif code == "pwd":
            path = get_full_path()
            print(Fore.BLUE + f"Current path: {path}")
            
        elif code == "help":
            print_help()
            
        elif code == "exit":
            save = input("Do you want save to compter?(y/n)")
            if save.lower() == "y":
                save_to_compter()
            
            print(Fore.CYAN + "Exiting file system...")
            break
            
        else:
            print(Fore.RED + f"Unknown command: {code}. Type 'help' for available commands")
            
    except KeyboardInterrupt:
        print("\nUse 'exit' to quit")
    except Exception as e:
        print(Fore.RED + f"Error: {str(e)}")