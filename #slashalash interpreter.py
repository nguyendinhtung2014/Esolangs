#/// interpreter
n=int(input("number of lines:"))
program=""
for i in range(n-1):
    program+=input()
    program+="\n"
program+=input()
program=program[::-1]
i=len(program)-1
def read():
    global i
    global program
    s=""
    while True:
        if i<0:
            return None
        if program[i]=="\\":
            program=program[:-1]
            i-=1
            if i>=0:
                s+=program[i]
                program=program[:-1]
                i-=1
        elif program[i]=="/":
            program = program[:i+1]
            program=program[:-1]
            i-=1
            return s
        else:
            s+=program[i]
            program=program[:-1]
            i-=1
while True:
    if i<0:
        break
    if program[i]=="\\":
        program=program[:-1]
        i-=1
        if i>=0:
            print(program[i],end="")
            program=program[:-1]
            i-=1
    elif program[i]=="/":
        program=program[:-1]
        i-=1
        pattern=read()
        replacement=read()
        if pattern is None or replacement is None:
            break
        if i<0:
            break
        plen=len(pattern)
        program=program[::-1]
        np=program.replace(pattern,replacement)
        while np!=program:
            program=np
            np=program.replace(pattern,replacement)
        program=program[::-1]
        i=len(program)-1
    else:
        print(program[i],end="")
        i-=1
