#list=[1,2,3,4]
"""print(list[1])
print(list.index(4))
print(list[0:2])
print(list[::2])
print(len(list))
print(max(list))
print(list[::-1])
print(list[5:0:-2])
print(list[5: :2])
list[1]=40
print(list)
list[0:3]=[20,30]
print(list)"""
"""list.clear()
print(list)
list1=[[2,3,4],
       [4,5,7],
       [5,9,0]]
print(list1[0][0])"""
"""for i in range(1,4):
    print(i)
    number=[]
for i in range(4):
    number.append(2**i)
    print(number)
number=[2**i for i in range(4) if i%2==0]
print(number)"""
"""dict={"key1":45,"key2":'khu',"key3":90}
print(dict["key2"])
dict["key3"]=88
print(dict)
dict.pop("key1")
print(dict)
dict.popitem()
print(dict)
del dict["key2"]
print(dict)

d={"A":1,"B":4,"C":6}
print(d.keys())
print(d.values())
print(d.items())
for k in d.keys():
    print(k)
for k in d.values():
    print(k)
x={k:k**2 for k in range(5)}
print(x) 
s={2,4,5}
print(s)
s=set({1,5,7})
print(s)
s.add(67)
print(s)
s.remove(1)
print(s)
s.clear()
print(s)
s1=set({8,9,6})
s2=set({6,4,2})
f=s1.union(s2)
print(f)
f=s1|s2
print(f)
s=s1^s2
print(s)
s=s1-s2
print(s)
def add(a,b):
    sum=a+b
    return sum
average = add(4,6)
print(average)
list=[4,7,8,9]
print(type(list))
x=len(list)
print(x)
print(list.index(7))
print(max(list))
print(sum(list))
import copy
d=[9,8,7]
c=copy.deepcopy(d)
d.append(2)
print(d)
print(c)
#loops
for i in range(3,8):
    print(i)
a=[7,8,9,5]
for i in  a:
    print(a)

j=["khushi","hello","ji"]
for g in j:
    print(g)

i=0
while(i<=9):
      print(i) 
      i+=1
print(" ")

j=0
while(j<=10):  
      if(j==4):
        break
      print(j)
      j+=1
else :
     print("k")

bool=True
print(type(bool))
bool=7.98
print(type(bool))
v=range(3)
print(type(v))

i=4
if i==4:
        print("hello")

elif i==3:
        print("how are u") 
else:
        print("hi")
class circle:
    def __init__(self,radius):
        self.radius=radius
        self.pi=3.14
        self.area=self.pi*self.radius*self.radius
    def circumference(self):
        return 2*self.pi*self.radius
c1=circle(4)
c2=circle(7)
k=c1.circumference()
l=c2.circumference()
print(k) 
print(l)
print(c1.radius)
print(c1.pi)
"""



"""class circle:
    pi=3.14
    def __init__(self,r):
        self.radius=r
        self.area=self.pi*self.radius*self.radius
    def circumference(self):
        return self.pi*self.radius
    
c=circle(4)
print(c.pi)
print(c.circumference())
print(c.radius)
print(circle.pi)
l=[[5,4,6,7],[4,7,8,9],[7,0,4,2]]
print(l)
x=l[1][3]
print(x)
l1=[2,6,7]
l2=[5,6,7]
r=[x for x in l1 if x in l2 ]
print(r)"""
def f():
    print("hello")
f()

def f(name):
    print("hello"+name)
f("khushi")
def add(x,y):
    print(x+y)
add(3,6)

def add(x,y):
    return x+y
u=add(3,7)
print(u)

def add(s1,s2,s3):
    sum=s1+s2+s3
    return sum
    avg=add(2,4,5)
    print(avg)

print("hello")
print("hi my mane is","khushi mittal",sep="@")
print("I am from haryana",end=".....")
print(" ")
a=bin(4)
print(a)
b=oct(2)
print(b)
c=hex(45)
print(c)
print(complex(5,6))
print(complex(6,9))
print((4/3))
print((4//3))
for i in range(6):
    print(i)
    print(" ")
for i in range(0,7):
    print(i)
    print(" ")
if i==0:
    print("hello")
elif i<10:
    print("hi")
else :
    print("namste")
    print("")

for j in range(20):
    if j==5:
        break
    print(j)
    j=j+1
    print(" ")

for i in range (20):
    if i==5:
        continue
    print(i)
    i=i+1
print(" ")
i=1
while(i<5):
    print(i)
    i=i+1

list=[10,89,78]
q=list.append(788)
print(q)
k=list.reverse()
print(k)

s={1,2,3,"hello"}
print(s)
s=set({1,8,9})
print(s)
s=set([4,6,7])
print(s)
s.add(5)
print(s)
s.update({45,78})
print(s)
s.remove(45)
print(s)
s.discard(1)
print(s)
s.add((3,2))
print(s)