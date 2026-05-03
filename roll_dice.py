from random import*
def roll():
    a=0
    ch=""
    d=input("do you want to roll your dice (y/n)")
    comp=""
    for i in range(3):
        while d.upper()!="N" and d.upper()!="Y":
            print("invalid choice")
            d=input("do you want to roll your dice (y/n)")
        if d.upper()=="Y":
            a=randint(1,6)
            print(a)
            comp=comp+str(a)
    
    if tester(comp):
        ch="you won because you got three alike"
    else:
        ch="try again"
    return ch
def tester(ch):
    i=1
    while i<len(ch) and ch[i]==ch[i-1]:
        i=i+1
    return i==len(ch)
print(roll())
#well done good work for this code