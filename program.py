a=[1,2,4,2,4,2,6]
b=[]
for x in a:
    if x!=2:
        b.append(x)
        print(b)
num = [9, 2, 11, 7, 11, 3]
largest = max(num)
second = None

for x in num:
    if x != largest:
        if second is None or x > second:
            second = x

print(second)
a = [10, 20, 30, 40, 50]

first = a[0]

for i in range(len(a)-1):
    a[i] = a[i+1]

a[-1] = first

print(a)
a = [1, 2, 3, 4, 5]
k = 2
value = 99

a.append(0)

for i in range(len(a)-1, k, -1):
    a[i] = a[i-1]

a[k] = value

print(a)
a = [5, 6, 7, 8, 9, 10]
k = 2
for i in range(k, len(a) - 1):
    a[i] = a[i+1]  
a.pop()

print("Final List:", a)
text = input("Enter a line of text: ")
words = text.split()

longest_word = ""
for w in words:
    if len(w) > len(longest_word):
        longest_word = w

print("Longest word:", longest_word)
print("Length:", len(longest_word))

s = input("Enter sentence: ")
words = s.split() 
result = " | ".join(words)

print(result)

a = [3, 3, 2, 3, 1, 2, 4, 4]
u = [] 

for x in a:
    if x not in u:
        u.append(x)

print(u) 

a = [1, 1, 1, 2, 2, 3, 4, 4]
seen = []  
for x in a:
    if x not in seen:
        count = a.count(x)
        print(f"{x} occurs {count} times")
        seen.append(x)

a = [8, 3, 5, 2, 9, 1]
n = len(a)

# Outer loop: Ye puri list ko bar bar scan karne ke liye hai
for i in range(n):
    for j in range(0, n - i - 1):
        if a[j] > a[j+1]:
            a[j], a[j+1] = a[j+1], a[j]

print("Sorted List:", a)





