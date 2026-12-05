s1 = input()
s2 = input()

if len(s1) != len(s2):
    print("Not Anagram")
elif sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")