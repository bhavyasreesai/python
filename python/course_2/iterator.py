#an iterable is an object that allows us to access its elements one by one
students=['priya','rahul','arun']
for stud in students:
  print(stud)

word="python"
for ch in word:
  print(ch)
#a string is iterable because python can access each character one by one
#DICT
student={"name":"priya","age":22}
for d in student:
  print(d)
  
student={"name":"priya","age":22}
for d in student.values():
  print(d)

##iterator
#an iterater is an object thet gives us element at a time whenever we request the next element
# we use 2 important functions iter() and next()
numbers=[10,20,30]
result = iter(numbers)
print(next(result))
#iterator remembers the element where you stoped , when you call next time it will continue from there
fruits=["apple","banana","mango"]
f=iter(fruits)
print(next(f))
print(next(f))
print(next(f))
print(next(f))
# here we have onlt 3 elements when we call 4th one it will raises a StopIteration exception,python automatically goes back to the beginning

#to start again we need to write iter function again
numbers=[10,20,30]
x=iter(numbers)
print(next(x))
print(next(x))
print(next(x))

x=iter(numbers)#it creates fresh iterator and starts from beginning

print(next(x))


numbers=[1,2,3,4,5]
x=iter(numbers)
while True:
  try:
    n=next(x)
    print(n)
  except StopIteration:
    break
#normal for loop automatically handels StopIteration , but in Manual we use while ,we handle iteration,we catch StopIteration
#by function
def code():
  numbers=[1,2,3,4,5]
  x=iter(numbers)
  print(next(x))
code()

#by using class

class Code:
  def __init__(self):
    self.value=1
  def __iter__(self):
    return self
  def __next__(self):
    if self.value <=5:
      result=self.value
      self.value+=2
      return result
    else:
      raise StopIteration
obj=Code()
for n in obj:
  print(n)

#__init__()=initializes the object
#__iter__()=returns the iterator
#__next__()=gives next value

#for loop ising iterator
nums=[10,20,30,40]
x=iter(nums)
for i in x:
  print(i)
#An iterator is also an iterable, but an iterable is not necessarily an iterator
