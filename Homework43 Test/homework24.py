vowels = "aeiouAEIOU"
string = input("Enter your sentence ")
v_count = 0
c_count = 0
for char in string:
    if char == vowels:
        v_count += 1
    else:
        c_count += 1
print(f"The consonant count is {c_count} and the vowel count is {v_count}")        
