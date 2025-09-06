# global
x = "awesome"

def myfunc():
    x ='scope'
    print("Python is " + x)

myfunc()

def myfuncX():
  global x
  x = "fantastic"

myfuncX()

print("Python is " + x)

x = "awesome"

def myfuncY():
  global x
  x = "fantastic"

myfuncY()

print("Python is " + x)