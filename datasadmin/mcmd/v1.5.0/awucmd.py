"""
My name : LiChengkun
Filename : cmd.py
Write time : 2025/9/7 9:31
this code is a cmd.
update log:
main update: can get update or package from awu's server.
...
awu~
"""

from packages import *

init(autoreset=True)

vpackage = import_module("packages")

load = input("do you want load in compter?")
if load.lower() == "y":
    load_in_compter()

while True:
    try:
        code = input("> ").strip().lower()
        
        if code == "mkfile":
            filename = input("Filename: ")
            if find(filename, vpackage.nowpath):
                print(Fore.RED + f"File '{filename}' already exists!")
                continue
            content = input("Content (optional): ")
            new_file = File(filename, content, "file")
            vpackage.nowpath.append(new_file)
            print(Fore.GREEN + f"File '{filename}' created")
            
        elif code == "mkdir":
            dirname = input("Directory name: ")
            if find(dirname, vpackage.nowpath, "dir"):
                print(Fore.RED + f"Directory '{dirname}' already exists!")
                continue
            new_dir = File(dirname, [], "dir")
            vpackage.nowpath.append(new_dir)
            print(Fore.GREEN + f"Directory '{dirname}' created")
            
        elif code == "cd":
            dirname = input("Directory name (or '..'): ").strip()
            if dirname == "..":
                if vpackage.path_stack:
                    
                    vpackage.nowpath = vpackage.path_stack.pop()[1]  # pyright: ignore[reportAttributeAccessIssue] # 获取上一级目录对象
                else:
                    vpackage.nowpath = vpackage.systemfiles[:] # pyright: ignore[reportAttributeAccessIssue]
            else:
                target = find(dirname, vpackage.nowpath, "dir")
                if target:
                    vpackage.path_stack.append((dirname, vpackage.nowpath))  # 存储当前目录名和对象
                    vpackage.nowpath = target.data # pyright: ignore[reportAttributeAccessIssue]
                else:
                    print(Fore.RED + f"Directory '{dirname}' not found")

                    
        elif code == "ls":
            dirname = input("Directory (leave empty for current): ").strip()
            if not dirname:
                debug("vpackage.nowpath",vpackage.nowpath)
                lsview(vpackage.nowpath)
            else:
                target = find(dirname, vpackage.systemfiles, "dir")
                if target:
                    lsview(target.data)
                else:
                    print(Fore.RED + f"Directory '{dirname}' not found")
                    
        elif code == "refile":
            filename = input("Filename: ")
            file = find(filename, vpackage.nowpath)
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
            file = find(filename, vpackage.nowpath)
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
            
        elif code == "loadpackage":
            load_third_party_package()

        elif code=="python":
            python()

        elif code=="set":
            setvars()

        elif code=="test":
            a=input()
            a = a.split("/")
            print(findByDir(a).data)  # pyright: ignore[reportAttributeAccessIssue, reportOptionalMemberAccess]

        
        elif code=="pkglist":
            try:
                response = requests.get("http://127.0.0.1/api/mcmdpkglist",verify=False)
                if response.text=="No files found":
                    print(Fore.RED + f"No files found")
                else:
                    # print(response.text)
                    data = json.loads(response.text)
                    for i in range(len(data)):
                        print(i,":",data[i])
            except Exception as e:
                print("Error: Can't connect to server",e)
            
        elif code=="downloadpkg":
            try:
                pkgname = input("Package name:").removesuffix(".py") + ".py"
                response = requests.get(f"http://127.0.0.1/api/mcmdpkg/{pkgname}",verify=False)
                if response.text=="File not found":
                    print(Fore.RED + f"File not found")
                else:
                    #print(response.text)
                    with open(sys.path[0]+"\\pkgs\\"+pkgname,"w+") as f:
                        f.write(response.text)
                    
            except Exception as e:
                print("Error: Can't connect to server",e)
        
        elif code=="update":
            download_update("1.6.0")

        else:
            for package in packages:
                if code in package.codes.keys():
                    package.codes[code](vpackage)
                    break
            else:
                if code:
                    print(Fore.RED + f"Unknown command: {code}. Type 'help' for available commands")
            
    except KeyboardInterrupt:
        print("\nUse 'exit' to quit")
    except Exception as e:
        print(Fore.RED + f"Error: {str(e)}")