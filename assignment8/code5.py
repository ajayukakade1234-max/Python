def check_vowel_consonant(ch):
    
    if ch.lower() in ['a','e','i','o','u']:
        print(ch, " is a Vowel")
    else:
        print(ch, " is a consonant")
ch =(input("Enter the character: "))

print(check_vowel_consonant(ch))
