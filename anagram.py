w1=input("Enter first word:")
w2=input("Enter second word:")
w1=w1.replace(" ","").lower()//remove space and convert to lowercase
w2=w2.replace(" ","").lower()
if sorted(w1)==sorted(w2):
    print("The given words are anagrams")
else:
    print("The given words are not anagrams")