#malbolge interpreter
table="5z]&gqtyfr$(we4{WP)H-Zn,[%\\3dL+Q;>U!pJS72FhOA1CB6v^=I_0/8|jsb9m<.TVac`uY*MK'X~xDl}REokN:#?G\"i@"
#example code: (=<`#9]~6ZY327Uv4-QsqpMn&+Ij"'E%e{Ab~w=_:]Kw%o44Uqp0/Q?xNvL:`H%c#DD2^WV>gY;dts76qKJImZkj
def rotate(n):
    n%=lim
    s=""
    k=lim//3
    while k>=1:
        s+=str(n//k)
        n%=k
        k//=3
    s=s[-1]+s[:-1]
    r=0
    for i in range(10):
        r+=int(s[i])*(3**(9-i))
    return r%lim
def crazy_op(n1,n2):
    n1%=lim;n2%=lim
    s1=""
    k=lim//3
    while k>=1:
        s1+=str(n1//k)
        n1%=k
        k//=3
    s2=""
    k=lim//3
    while k>=1:
        s2+=str(n2//k)
        n2%=k
        k//=3
    res=""
    for i in range(10):
        if s1[i]=="0":
            if s2[i]=="0":
                res+="1"
            elif s2[i]=="1":
                res+="0"
            else:
                res+="0"
        if s1[i]=="1":
            if s2[i]=="0":
                res+="1"
            elif s2[i]=="1":
                res+="0"
            else:
                res+="2"
        if s1[i]=="2":
            if s2[i]=="0":
                res+="2"
            elif s2[i]=="1":
                res+="2"
            else:
                res+="1"
    res=res[::-1]
    r=0
    for i in range(10):
        r+=int(res[i])*(3**i)
    return r%lim
code=input()
code=code.replace(" ","")
inpid=0
lim=59049
inp=input()+chr(lim-1)
mem=[0]*lim
a=0
d=0
c=0
for i in range(lim):
    if i<len(code):
        mem[i]=ord(code[i])
    else:
        mem[i]=crazy_op(mem[i-2],mem[i-1])
while True:
    bef_c=c
    ins=(mem[c]+c)%94
    #print(f"Step: c={c}, d={d}, a={a}, ins={ins}, char={chr(mem[c])}")
    if ins==4:
        c=mem[d]
    elif ins==5:
        print(chr(a%256),end="")
    elif ins==23:
        a=ord(inp[inpid])
        inpid+=1
    elif ins==39:
        new=rotate(mem[d])
        mem[d]=new
        a=new
    elif ins==40:
        d=mem[d]
    elif ins==62:
        new=crazy_op(mem[d],a)
        mem[d]=new
        a=new
    elif ins==81:
        break
    if 33<=mem[c]<=126:
            mem[c]=ord(table[(mem[c]-33)%94])           
    c=(c+1)%lim
    d=(d+1)%lim
