#BCT interpreter
program=input().replace(" ","")
data=input().replace(" ","")
if not (program=="" or data==""):
    i=0
    while True:
        if len(data)==0:
            break
        if program[i]=="0":
            data=data[1:]
        if program[i]=="1":
            if data[0]=="1":
                next=program[(i+1)%len(program)]
                data+=next
            i+=1
            i%=len(program)
        print(program,data)
        i+=1
        i%=len(program)