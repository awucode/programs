from typing import Callable,Dict
from types import ModuleType
import _ctypes

def python(package):
    find = package.find
    systemfiles = package.systemfiles
    fn = input("filename:")
    if fn:
        code = find(fn,systemfiles).data
        exec(compile(code,"<string>","exec"))
    else:
        while True:
            code = input(">>>")
            if code == "exit":
                return
            code = compile(code,"<string>","exec")
            exec(code)

def help():
    return {"python":"Run the python code"}

codes : Dict[str,Callable[[ModuleType],None]]={"python":python,'help':help}