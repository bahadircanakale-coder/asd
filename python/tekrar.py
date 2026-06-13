x=int(99)
y=str("doksandokuz")
z=float(99.999)

print(x)
print(y)
print(z)

hasan_age=20
real_hasan_age=39

print(hasan_age)
print(real_hasan_age)

KArim="asgimi"
karim="cok"
Karim="seviyorum"

print(KArim)
print(karim)
print(Karim)

if 2<5:
    print("red dead")
if 5>2:
    print("redemtion")

a,b,c="banana","apple","lemon"

print(a)
print(b)
print(c) 


last="gay"
hasan=last

print(hasan)

text="wonderful"

def myfunction():
    text="awesome"
    print("pyhton is "+text)


myfunction()
print("my wife "+text)

x=str("ece mekikoğlu")
y=float(1.68)
z=int(68)
print(" isim:"+str(x)+" boy:"+str(y)+" kilo:"+str(z))

number=20
number=number*5
number=number+20
print(number)

emir="gay"
hasan=emir
print(hasan)

cblist=["bahadır","dilay","hasan","ece","kadir","deniz"]
print(type(cblist))
print(cblist)

myrange=range(15)
print(*myrange)

text="merhaba dünya"

def myfunction():
    global text 
    text="ben bir robotum"
    print("ben python "+ text)

myfunction()
print("ben python ben bir yazılım diliyim "+text)

mylist=["elma","armut","kiraz"]
a,b,c=mylist
print(a,b,c)

aşk="ece"
bahadır=aşk
print(bahadır)

mytuple=("dilay","hasan","bahadır","ece","kadir")
cblist=mytuple
print(cblist)
print(type(cblist))
print(type(bahadır))

name="hasan"
weight=82.45
age=20
real_age=39
comp=25j
print(" isim:"+name+" kilo:"+str(weight)+" yaş:"+str(age)+" gerçek yaşı:"+str(real_age)+" kompleks:"+str(comp))

myrange=range(70)
print(type(myrange))
print(*myrange)

#data typelar arası tür değişimi çalışması 
x=bool(1)

def myfunction():   
    x=bool(0)
    print(x)
    print(type(x))

myfunction()
print(type(x))
print(x)

#complex
x=complex(1,5)
print(x)
print(type(x))

y=complex(3)
print(y)
print(type(y))

z=complex(3j)
print(z)
print(type(z))

#str,int,float data type çalışması 

x=float(5)
print(x)
print(type(x))

y=str(25)
print(y)
print(type(y))

z=int(25)
print(z)
print(type(z))

#listeleme türleri
numbers=frozenset([1, 2, 3, 4, 5])
print(number)
print(type(numbers))

a=frozenset([1, 2, 3])
b=frozenset([3, 4, 5])

# Kesişim
print(a & b)   # {3}

# Birleşim
print(a | b)   # {1, 2, 3, 4, 5}

mylist=["nilşen abla","serkan abi,","aşgim","lal"]
print(type(mylist))
print(mylist)

mytuple=("kola","fanta","gazoz")
print(type(mytuple))
print(mytuple)

myrange=range(156)
print(type(myrange))
print(myrange)
print(*myrange)

x=5 #int
y=2.54 #float
z=5j #complex
print("int:"+str(x)+" \nfloat:"+str(y)+" \ncomplex:"+str(z))

pi=3.15149

r=float(input("dairenin yarıçapı: "))
dairenin_alanı=pi*r*r
dairenin_çevresi=2*pi*r

print("alan:"+str(dairenin_alanı))
print("çevresi: "+str(dairenin_çevresi))
