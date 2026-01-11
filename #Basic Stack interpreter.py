#Basic Stack interpreter
stack=[]
reg=0
program=""
line=input()
while line!="RUN": #Program is inputted until the RUN command because I dont want to read a file lol
    program+=line
    program+=";" if program[-1]!=";" else ""
    line=input()
lines=program.split(";")
inp=input("input:")
inpid=0
i=0
while True:
    token=lines[i].split()
    if token[0]=="push":
        if token[1]=="reg":
            stack.append(reg)
        else:
            stack.append(int(token[1]))
        i+=1
    elif token[0]=="pop":
        stack.pop()
        i+=1
    elif token[0]=="+":
        a=stack[-1]
        stack.pop()
        b=stack[-1]
        stack.pop()
        stack.append(a+b)
        i+=1
    elif token[0]=="-":
        a=stack[-1]
        stack.pop()
        b=stack[-1]
        stack.pop()
        stack.append(b-a)
        i+=1
    elif token[0]=="set":
        reg=stack[-1]
        i+=1
    elif token[0]=="cond":
        if token[1]=="reg":
            if stack[-1]!=reg:
                i+=1
        else:
            if stack[-1]!=int(token[1]):
                i+=1
        i+=1
    elif token[0]=="condr":
        if token[1]=="top":
            if stack[reg]!=stack[-1]:
                i+=1
        else:
            if stack[reg]!=int(token[1]):
                i+=1
        i+=1
    elif token[0]=="goto":
        i=int(token[1])-1
    elif token[0]=="in":
        try:
            stack.append(ord(inp[inpid]))
        except:
            stack.append(0)
        inpid+=1
        i+=1
    elif token[0]=="out":
        print(chr(stack[-1]),end="")
        i+=1
    elif token[0]=="stop":
        break
    elif token[0]=="istop":
        if reg!=len(stack)-1:
            i+=1
        i+=1
'''
Example programs

Hello world program
push 72;out;push 101;out;push 108;out;push 108;out;push 111;out;push 32;out;push 119;out;push 111;out;push 114;out;push 108;out;push 100;out;push 33;out;stop
RUN

Truth machine
goto 4
out
goto 2
in
cond 49
goto 2
out
stop
RUN
'''