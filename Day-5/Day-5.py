# def add():
#     print("Addition function called")


# add()


# def add(a,b):  #a=2,b=3   #parameters
#     print(a+b)  #5

# add(6,3)    #arguments


def add(a,b):
    return a+b

a=add(2,3)
print(a)


# def greet(name,msg="Hello"):
#     print(msg,name)

# greet("priya","Good Morning")  
# greet("priya")  #default value will be used for msg

# greet(msg="Good Morning",name="priya")  #keyword arguments





#lambda function
# def add(a,b): 
#     print(a+b)
#     print(a-b)
#     print(a*b)

# add(2,3)


# add=lambda a,b:a+b
# print(add(2,3))




# def countdown(n):
#     if(n==0):      #Base case
#         return

#     print(n)
#     countdown(n-1)   #Recursive case

# countdown(5)