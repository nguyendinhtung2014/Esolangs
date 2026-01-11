#FRACTRAN INTERPRETER
import time
n=[]
d=[]
while True:
    s=input()
    if s=="RUN":
        break
    num,den=map(int,s.split("/"))
    n.append(num)
    d.append(den)
r=int(input())
while True:
    c=False
    for i in range(len(n)):
        if (n[i]*r)%d[i]==0:
            c=True
            r=(n[i]*r)//d[i]
            break
    if not c:
        print("PROGRAM HALTED")
        break
    print(r)
    time.sleep(0.1)
print("Final n:",r)