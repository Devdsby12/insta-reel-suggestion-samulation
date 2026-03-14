import random
def inputt ():
    listt = []
    for i in range(15):
        listt.append(random.randint(0,30))
    return listt
def looop(x ,x1,x2):
    count = 0
    returnncount_x1 = 0
    returnncount_x2 = 0
    for i in range(0,len(x)):
        if x[i] in (x1):
            returnncount_x1 += 1
        if x[i] in (x2):
            returnncount_x2 += 1
    return [returnncount_x1,returnncount_x2]

def checks_watchs(person_reel_ids ,another):
    listtt = []
    for i in range (3):
        p = random.choice(another)
        if p not in person_reel_ids:
            listtt.append(p)
    return listtt

def reelsuggest(name,varr ,one,two ,x ,y):
    if varr[0]> varr[1]:
        print(f"{name} is suggested reel from {one} and reel ids is {checks_watchs(varr,x)}")
    elif varr[0]<varr[1]:
        print(f"{name} is suggested reel from {two} and reel ids is {checks_watchs(varr,y)}")
    else:
        print(f"{name} is suggested reel from {one} and {two} and reel ids is {checks_watchs(varr,x)} & {checks_watchs(varr,y)}")
        

a = inputt()
b = inputt()
c = inputt()
print(a,b,c)
A_b_c = looop(a ,b ,c)
B_c_a = looop(b ,c ,a)
C_a_b = looop(c ,a ,b)
print("A=",A_b_c,"B=",B_c_a,"C=",C_a_b)
reelsuggest("A",A_b_c,"B","C",b,c)
reelsuggest("B",B_c_a,"C","A",c,a)
reelsuggest("C",C_a_b,"A","B",a,b)
