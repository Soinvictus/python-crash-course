'''
bicycles=['trek','canondale','redline','specialized']
message=f"My first bicycle was a {bicycles[0].title()}"
print(message)
'''
#assignment 3.1:Create a list ,and list all items in the list 1 by 1
Names=['Charles','Tallia','Gideon','Kimmy']
#solution 1 :loop
'''
for i in Names:
    print(i)
'''
#solution 2 
'''
print(Names[0].title())
print(Names[1].title())
print(Names[2].title())
print(Names[3].title())
'''

#Assignment 3.2:Using the list in 3.1 print out a common message but custom to user in  list
'''
for i in Names:
    print(f'{i.title()} is my friend')
'''
#Assignment 3.3 List od car brands
'''
Car_brands=['volvo','mercedes','jetuor','range rover']
for i in Car_brands:
    print(f'I would like to own a {i.title()}')

'''
'''
#Modifying elements in a list :modifying elements (replcing)
motorcycles=['honda','yamaha','suzuki']
print(motorcycles)

motorcycles[0]='ducati'
print(motorcycles)

##adding elements to a list (AT THE END)
motorcycles.append('honda')
print(motorcycles)
'''
#adding elements to an empty list
'''
motorcycles=[]
motorcycles.append('honda')
motorcycles.append('yamaha')
motorcycles.append('suzuki')
print(motorcycles)
'''
#inserting elements to a list
'''
motorcycles = ['honda','yamaha','suzuki']
motorcycles.insert(2,'ducati')
print(motorcycles)
'''

#removing items from a list
'''
del motorcycles[2]
print(motorcycles)
'''

#remove the last item using pop(pop by default removes the last value of a list)
'''
popped_motorcycle=motorcycles.pop()
print(motorcycles)
print(popped_motorcycle)

'''
Motorcycles=['honda','yamaha','suzuki']
'''
#Popping last owned motorcycle
last_owned=Motorcycles.pop()
print(f'The last motorcycle I owned was a {last_owned.title()}')
'''

#Popping any number
'''
first_owned=Motorcycles.pop(0)
print(f'My first motorcycle I owned was a {first_owned.title()}')
'''
#remove an item by value(use remove();Used when the position in the list is not known)
Motorcycles.append('ducati')
print (Motorcycles)

#Motorcycles.remove('ducati')
too_expensive='ducati'
Motorcycles.remove(too_expensive)
print(Motorcycles)
print(f'\n A {too_expensive.title()} is too expensive for me')


