s1 = [88, 92, 79]
t = 0
for x in s1:
    t = t + x
a = t / len(s1)
if a >= 90:
    print("Mia", a, "A")
elif a >= 80:
    print("Mia", a, "B")
else:
    print("Mia", a, "C")
s2 = [95, 98, 91]
t = 0
for x in s2:
    t = t + x
a = t / len(s2)
if a >= 90:
    print("Zoe", a, "A")
elif a >= 80:
    print("Zoe", a, "B")
else:
    print("Zoe", a, "C")