#String Slicing

text = "kodnest"
print(text[2:2]) #empty

print("original string:", text)
print("-------------------------------")

#positive index slicing
print(text[0:4])
print(text[1:5])
print(text[2:7])
print(text[3:6])
print(text[4:7])

#negative index slicing
print(text[-4:-1])
print(text[-7:-3])
print(text[-5:-2])
print(text[-6:-4])
print(text[-3:-1])

#mixed positive and negative
print(text[1:-1])
print(text[2:-2])
print(text[0:-3])
print(text[-5:6])
print(text[-4:7])

print("---------------------------")

# edge cases
print(text[2:2])
print(text[5:3])
print(text[10:15])
print(text[-10:3])
print(text[-2:5])

print("--------------------------")


# String slicing question on "KODNEST"

s = "KODNEST"

print(s[0:4])
print(s[2:7])
print(s[:5])
print(s[3:])
print(s[-4:])

print("------------------")

print(s[3:6:-1])
print(s[1:5:-1])
print(s[-2:0:-2])
print(s[0:7:-1])
print(s[3::-1])


print(s[0:7:2])
print(s[1:6:2])
print(s[::3])
print(s[2:7:3])
print(s[5:7:1])