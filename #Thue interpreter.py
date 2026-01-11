#Thue interpreter
import random
def lrules(s,sub):
    s=str(s)
    res=[]
    for i in sub:
        tmp=s.count(i[0])
        if tmp>0:
            res.append(i)
    return res
s=""
sub=[]
err=False
while s!="::=":
    s=input()
    if s!="":
        s1=s.strip()
        l=s1.split("::=")
        if len(l)>2 and s!="::=":
            err=True
        if s!="::=":
            if len(l)==1:
                sub.append([l[0],""])
            else:
                sub.append(l)
s=input()
while s=="":
    s=input()
while True:
    if err:
        break
    rules=lrules(s,sub)
    if len(rules)==0:
        break
    next=rules[random.randint(0,len(rules)-1)]
    f=next[0]
    last=next[1]
    if last==":::":
        inp=input()
        s=s.replace(f,inp)
    elif len(last)>0 and last[0]=="~":
        s=s.replace(f,"")
        print(last[1:],end="")
    else:
        s=s.replace(f,last)
if err:
    print("Error!")
else:
    print()
    print("Final string:",s)