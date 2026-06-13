if 7>2:  
    print("python so easy") 
#pythona başlangıç 
if 5>2:
    print("red dead redemtion severim")
#tekrar etme satırı

#satır aralığı yorumu yapma
"""
merhaba
dünya
Sa 
"""

#yorum yapma diezi
#2. satırda kod açıklaması 

#değikenler(variable)
x=7 
y="python"

print(x)
print(y)

#aynı değikene farklı değerler atanabilir 

x=str(7) #metinsel ifade
y=int(7) #sayısal ifade 
z=float(7) #ondalıklı ifade

print(x)
print(y)
print(z)
"""
str=metinsel ifade 
int=sayisal ifade 
float=ondalikli ifade
"""
#değişkenlerin türü
print(type(x))
print(type(y))
print(type(z))

#büyük hark küçük harf değişken farklı
name="selam" 
NaMe="dünya"

print(name)
print(NaMe)

hasanin_yasi=20
dilayin_yasi=18

print(hasanin_yasi)
print(dilayin_yasi)


#tek satırda bir sürü değiken oluşturma 

a,b,c="banana","apple","lemon"

print(a)
print(b)
print(c)

t=l=u="red"
print(t)
print(l)
print(u)

#değişkenleri birbirlerine bağlamak

last="gey"
hasan=last

print(hasan)

#output variable(çıktı değişkenleri)

x="python"
y="is"
z="wonderful"
print(x,y,z)  #function_name()
#python is wonderful

x="python"
y="is"
z="wonderful"
print(x+y+z)
#pythoniswonderful

x="python "
y="is "
z="wonderful "
print(x+y+z)
#python is wonderful

x=5
y=15
print(x+y)
#toplama

x=5
y="adet at"
print(x,y) 

#global variables(evrensel değişkenler)

text="wonderful"

def myfunction():
    global text
    text="fantastic"
    print("python is "+text)

myfunction()
print("python is "+text)

#why variables

number=7
print(number)
number=19
print(19)

number=number+21
print(number)
number=number*22
print(number)

name="Bahadir" #string - str data type
age=18 #integer - int data type
weight=87.54 #float data type
comp=2j #complex data type

print("isim:",name,"yaş:",age,"kilo:",weight,"karmaşık sayı:",comp)
print("isim:"+name+" yaş:"+str(age)+" kilo:"+str(weight)+" karmaşık sayı:"+str(comp))

#listeleme çeşitleri

myList=["elma","armut","muz","kiraz","vişne"] #list data type 
mytuple=("elma","armut","muz","kiraz","vişne") #tuple data type
myrange=range(32)
print(type(myrange))
print(*myrange)
print(type(mytuple))
print(mytuple)

#veri=değer çiftleri 
myDict={"name":"bahdır","age":18} #dict data type
print(type(myDict))
print(myDict)

#set and frozenset
mySet={"elma","armut","muz","kiraz","vişne"} #set data type
myFrozen=frozenset({"red","blue","black","purple","pink"}) #frozenset data type
print(type(myFrozen))
print(myFrozen)

#bool data type=true,false
myBool=False
#myBool=True
print(type(myBool))
print(myBool)

#none type=boş,değer atanmamış
x=None
print(type(x))
print(x)

#bir tam sayı değişkenin hafızada kapladığı byte
import sys
x=7 #int 
print(sys.getsizeof(x))
#x=7 değeri 28 byte'lık yer kaplıyor

#byte data type
name=b"python" #bytes 01011001
print(type(name))
print(name)

#bytearray data type

name=bytearray(b"bahadir")

print(type(name))
print(name)

#memoryview data type

name=memoryview(bytes(5))

print(type(name))
print(name)

#frozen set'te birleşim ve kesişim 

a = frozenset([1, 2, 3])
b = frozenset([3, 4, 5])

# Kesişim
print(a & b)   # {3}

# Birleşim
print(a | b)   # {1, 2, 3, 4, 5}

"""dairenin alanı ve çevresini hesaplama"""

#dairenin alanı:pi*r*r
#dairenin çevresi:2*pi*r
#pi=3.14159
"""
pi=3.14159

r=float(input("yarı çap:"))
dairenin_alanı=pi*r*r
dairenin_çevresi=2*pi*r

print("alan:",dairenin_alanı)
print("çevre:",dairenin_çevresi)
"""

#kullanıcıdan toplama işlemi yaptırma 

#number1=float(input("birinci sayıyı girin:"))
#number2=float(input("ikinci sayıyı girin:"))

#sum=number1+number2

print("toplam:",sum)

#seed,getstate,setstate   RANDOM SAYILAR

import random

print(random.random())

state=random.getstate()

print(random.random())

random.setstate(state)

print(random.random())

print(random.random())
#getrandbits=girdiğim sayıya eş değerdeki bit sayısının büyüktüğü kadar sayı üretir

print(random.getrandbits(16)) 

#randrange=girdiğim değer aralığındaki sayılardan rastgele sayı verir

print(random.randrange(1,100))