import sys
import os
import time
if len(sys.argv) < 2:
    print("Usage: python main.py <input_file>")
    sys.exit(1)

input_file = sys.argv[1]

with open(input_file, "r") as f:
    lines = f.readlines()

vars:list = [0]
gotos:dict = {}
index:int = 0
number:bool = False
comp:bool = False
compidx:int = 0
goto:bool = False
gotonm:str = ""
goton:bool = False
gotonnm:str = ""
i:int = 0
ll = len(lines)



for line in lines:
    while True:
        time.sleep(0.02)
        letter = line[i].strip()
        #print(letter)
        if letter == ">":
            index += 1
            if index >= len(vars):
                vars.append(0)
        elif letter == "<":
            index -= 1
        elif letter == "(":
            print(vars[index],end="")
            #print("a")
        elif letter == ")":
            vars[index] = int(input())
        elif letter == "[":
            number = True
            vars[index] = 0
        elif letter == "]":
            number = False
            vars[index] = chr(vars[index])
        elif number and letter.isdigit():
            vars[index] = vars[index] * 10 + int(letter)
        elif number and (letter.isdigit() == False):
            raise ValueError("Invalid character in number")
        elif letter == "{":
            comp = True
            compidx = index
            
        elif letter == "+":
            comp = False
            vars[compidx] = int(vars[compidx]) + int(vars[index])
        elif letter == "-":
            comp = False
            vars[compidx] = int(vars[compidx]) - int(vars[index])
        elif letter == "*":
            comp = False
            vars[compidx] = int(vars[compidx]) * int(vars[index])
        elif letter == "/":
            comp = False
            vars[compidx] = int(vars[compidx]) / int(vars[index])
        elif letter == "%":
            comp = False
            vars[compidx] = int(vars[compidx]) % int(vars[index])
        elif letter == "^":
            comp = False
            vars[compidx] = int(vars[compidx]) ** int(vars[index])
        elif letter == " ":
            pass
        elif letter == "_":
            os.system("cls" if os.name == "nt" else "clear")
        elif letter == ":":
            goto = True
            gotonm = ""
            # print("goto start")
        elif letter == ";":
            goto = False
            gotos[gotonm] = i+1
            # print("goto end")
            # print(letter)
        elif goto:
            gotonm += letter
        elif letter == "`":
            goton = True
            gotonnm = ""
            # print("goton start")

        elif letter == "~":
            goton = False
            #print(gotos)
            # print("goton end")
            # print(letter)
            # print(letter)
            if gotonnm in gotos:
                i = gotos[gotonnm] - 1
            else:
                raise ValueError("Undefined label")
        elif goton:
            gotonnm += letter
        elif letter:
            # print(letter,end="")
            # print(goton)
            # print(i)
            raise ValueError("Invalid character in input")
        i += 1
        if i >= len(line):
            break
        
