word=input("enter the word")
vowels='aeiouAEIOU'
vowel=[]
for char in word:
    if char in vowels:
        vowel.append(char)
print("vowels in the word",vowel)
        
