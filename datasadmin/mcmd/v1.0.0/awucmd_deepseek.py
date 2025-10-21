"""
My name: LiChengkun
Filename: cmd.py
Write time: 2025/5/25 8:00
Version: 1.0.0
A simple file system simulator
"""

class File:
    def __init__(self, filename, data, type, h=False):
        self.filename = filename
        self.data = data
        self.type = type  # "file" or "dir"
        self.h = h  # Hidden flag
    
    def change_file(self, data, changetype):
        changetype = changetype.lower()
        if changetype == "filename":
            self.filename = data
        elif changetype == "data":
            self.data = data
        elif changetype == "h":
            self.h = data
        else:
            raise ValueError(f"Invalid change type: {changetype}")
    
    def read_file(self):
        return self.data
    
    def read_file_set(self):
        return [self.type, self.h]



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
    return None

def listfind(ls, target_file):
    """Find a directory in current path"""
    for item in ls:
        if item == target_file:
            return item.data
    print(f"Directory '{target_file.filename}' not found!")
    return None

def savefile(file, path, savepath):
    """Save file to specified path"""
    if not path:
        savepath.append(file)
        return
    
    next_dir = listfind(savepath, path[0])
    if next_dir:
        savefile(file, path[1:], next_dir)

def lsview(path):
    """Display directory contents with formatting"""
    if not path:
        print("Directory is empty")
        return
    
    # Calculate column widths
    max_name = max(len(f.filename) for f in path) if path else 0
    col_width = max(max_name, 8)
    
    # Print header
    print(f"{'Filename':<{col_width}}\t{'Type':<8}\tHidden")
    print("-" * (col_width + 15))
    
    # Print contents
    for file in path:
        hidden = "Yes" if file.h else "No"
        print(f"{file.filename:<{col_width}}\t{file.type:<8}\t{hidden}")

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

def all_print(dir):
    list = dir
    for fi in list:
        print("%6s\t%4s\t%d"%(fi.filename,fi.type,fi.h))
        if fi.type == "dir":
            all_print(fi.data)

def main():

    # Initialize file system
    systemfiles = []
    nowpath = systemfiles[:]  # Current directory contents
    nowpath2 = []  # Directory stack for cd ..

    print("Simple File System Simulator")
    print("Type 'help' for available commands\n")
    
    while True:
        try:
            cmd = input("> ").strip().lower()
            
            if cmd == "mkfile":
                filename = input("Filename: ")
                hidden = input("Hidden? (y/n): ").lower() == 'y'
                new_file = File(filename, "", "file", hidden)
                nowpath.append(new_file)
                savefile(new_file, nowpath2, systemfiles)
                
            elif cmd == "mkdir":
                dirname = input("Directory name: ")
                hidden = input("Hidden? (y/n): ").lower() == 'y'
                new_dir = File(dirname, [], "dir", hidden)
                nowpath.append(new_dir)
                savefile(new_dir, nowpath2, systemfiles)
                
            elif cmd == "cd":
                dirname = input("Directory name (or '..'): ").strip()
                if dirname == "..":
                    if nowpath2:  # 栈不为空
                        nowpath = nowpath2.pop().data  # 返回上级目录
                    else:
                        nowpath = systemfiles[:]  # 已经是根目录则刷新
                else:
                    target = find(dirname, nowpath, "dir")
                    if target:
                        # 进入子目录前保存当前目录引用
                        nowpath2.append(File("", nowpath, "dir", False))  
                        nowpath = target.data
                    else:
                        print(f"Directory '{dirname}' not found")
                        
            elif cmd == "ls":
                dirname = input("Directory (leave empty for current): ").strip()
                if not dirname:
                    lsview(nowpath)
                else:
                    target = find(dirname, systemfiles, "dir")
                    if target:
                        lsview(target.data)
                    else:
                        print(f"Directory '{dirname}' not found")
                        
            elif cmd == "refile":
                filename = input("Filename: ")
                file = find(filename, nowpath)
                if file:
                    print(f"Current: {file.filename} | {file.type} | Hidden: {file.h}")
                    new_data = input("New data (leave empty to skip): ")
                    change_type = input("Change type (filename/data/h): ").lower()
                    if new_data:
                        file.change_file(new_data, change_type)
                else:
                    print(f"File '{filename}' not found")
                    
            elif cmd == "print":
                filename = input("Filename: ")
                file = find(filename, nowpath)
                if file:
                    print(f"\nContents of {filename}:")
                    print("-" * 40)
                    print(file.data if file.data else "(Empty file)")
                    print("-" * 40)
                else:
                    print(f"File '{filename}' not found")
                    
            elif cmd == "pwd":
                path = "/" + "/".join(d.filename for d in nowpath2)
                print(f"Current path: {path}")
                
            elif cmd == "help":
                print_help()
                
            elif cmd == "exit":
                print("Exiting file system...")
                break

            elif cmd == "all_print":
                all_print(systemfiles)
                
            else:
                print(f"Unknown command: {cmd}. Type 'help' for available commands")
            
                
        except KeyboardInterrupt:
            print("\nUse 'exit' to quit")
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()