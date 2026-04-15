s1 = "hello"
s2 = s1 + "world"
print(s1,id(s1))
print(s2,id(s2))


s1 = "python"
s2 = "python"
print(s1,id(s1))
print(s2,id(s2))
print(s1 is s2)

a = [1, 2, 3] #list - seperate
b = a
c = [1, 2, 3]

#is  => address
#== => content
print(a is b)#true
print(a is c)#false
print(a == c)#true


s1 = "" #string
res = bool(s1) #t/F
print(res) #false
print(type(res))

s1 = "  " #string
res = bool(s1) #t/F
print(res) #ture
print(type(res))

text = "hello"

print(len(text))
print(text.upper())