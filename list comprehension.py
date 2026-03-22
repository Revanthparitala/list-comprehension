#list comprehension
''' every list comprehension can be rewrtten as a for loop but every for loop cannot be rewritten in list comprehension'''
'''a=["codegnan","python","course"]'''
'''b=str(a)
print(b.upper())'''
'''for i in a:
    print(i.upper(),end=" ")'''
#syntax
#a=[expr for var in collection/range]
'''b=[i.upper() for i in a]
print(b)'''

'''a=["vja","hyd","vzg"]
b=[i.title() for i in a]
print(b)'''

'''a=[2,4,5,6,8,12,13]
b=[i*i for i in a]
print(b)'''
'''a=[2,4,5,6,8,12,13]
b=[i**2 for i in a]
print(b)'''


#if usage in list comprehension
'''a=[i for i in range(16) if i%2!==0]
print(a)'''
'''a=[i*i for i in range(16) if i%2==0]
print(a)'''

'''fruits["apple","bananna","mango","kiwi","berry","grapes"]
b=[i for i in fruits if "a" in i]
print(b)'''

#no elif usage in list comp
#if else usage in list comp
'''a=[i*i if i%2==0 else i*5 for i in range(21)]
print(a)'''

'''a=[1,2,3,4,5]
b=[5,4,3,2,1]'''
'''c=[a[i]+b[i] for i in range(len(a))]
print(c)'''

'''c=[a[i]+b[i] for i in range(5)]
print(c)'''

'''a=[20,30,40]
b=[40,30,20]
c=[a[i]+b[i] for i in range(3)]
print(c)'''

'''print(max(3,5,6,7,8,9,10,20,30))'''

'''print(min(3,5,6,7,8,9,10,20,30))'''

'''print(sum([1,2,3,4,5,6,7,8]))'''





























