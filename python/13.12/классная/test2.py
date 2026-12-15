a = {1,2,3,4}
b = {3,4,5,6}
#list1 = []
#list1.append(a|b)
#print(list1)

с = set()
w = set("Hello ")

print(w)
print(a)


for i in w:
    print(i)
    

el = w.pop()
print("Удаленный элемент: ", el)

w .remove("e")
print(w)

u = a.union(b)
print(u)

intersection = a.intersection(b)
print(intersection)

difference = a.difference(b)
print(difference)

summerize = a.symmetric_difference(b)
print(summerize)