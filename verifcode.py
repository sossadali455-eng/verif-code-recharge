def saisir() :
    code=input("code de recharge")
    while (code.isdecimal()==False or len(code)!=13) :
        code=input("code de recharge")
    if (verif(code)==False) :
        print("code non valide")
    elif (exist(code)) :
        print("code deja utilisé")
    else :
        print("code valide")
        f=open("codes.txt","a")
        f.write(code+"\n")
        f.close()
    
def verif(ch):
    p1=ch[0:3]
    p2=ch[3:8]
    p3=ch[8:]
    s=0
    m=convert(int(p2),2)
    nb=nombre(m)
    if (int(p3)%int(p1)==0):
        return True
    elif (premier(int(p1))==True) :
        return True
    elif (nb>8) :
        return True
    else :
        return False
    
def convert(n,b) :
    ch=""
    s="0123456789ABCDEF"
    while (n!=0) :
        ch=s[n%b]+ch
        n=n//b
    return ch
def nombre(ch):
    s=0
    for i in range (len(ch)) :
        if (ch[i]=="0"):
            s=s+1
    return s

def exist(x):
    f=open("codes.txt","r")
    ch=f.readline().rstrip()
    b=False
    while (ch!="" and b==False) :
        if (x==ch) :
            b=True
        else:
            ch=f.readline().rstrip()
    f.close()
    return b

def premier(n) :
    i=2
    b=True
    while (b and i<=n//2):
        if (n%i==0) :
            b=False
        else :
            i=i+1
    return b

#pp
saisir()