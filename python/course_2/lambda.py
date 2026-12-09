#a lambda function is small,anonymous function written in a single expresion
def add(a, b):
    return a + b
print(add(10, 20))

#using lambda
add = lambda a, b: a + b
print(add(10, 20))
#Lambda can define a small function in a single expression

from functools import reduce
nums=[3,2,5,6,7,1,3]
evens=list(filter(lambda a : a%2==0,nums))
print(evens)
odds=list(filter(lambda b :b%2!=0,nums))
print(odds)
doubles=list(map(lambda c : c*2 ,evens))
print(doubles)
triples=list(map(lambda d:d*3,odds))
print(triples)
total=reduce(lambda e,f:e+f,evens)
print(total)
sort=sorted(nums)
print(sort)
students = [("Arun", 85), ("Priya", 95), ("Rahul", 75)]
sort = sorted(students, key=lambda g: g[1], reverse=True)
result = sorted(students, key=lambda x: x[1])
print(sort)
print(result)

from functools import reduce
employees = [
    ("Arun", 25000),
    ("Priya", 45000),
    ("Rahul", 30000),
    ("Sneha", 60000),
    ("Kiran", 20000)
]
abc=tuple(filter(lambda a:a[1]>30000,employees))
print(abc)
aaa=tuple(map(lambda b:(b[0] , b[1]*1.10),abc))
print(aaa)
bbb=reduce(lambda c,d:c+d,map(lambda x:x[1] ,aaa))
print(bbb)
ccc=sorted(employees,key=lambda e:e[1] , reverse=True)
print(ccc)
