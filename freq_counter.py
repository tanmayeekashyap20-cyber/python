numbers=list(map(int,input("Enter numbers separated by space: ").split()))
freq={}
for num in numbers:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1
print("\nFrequency of elements:")
for key in freq:
    print(key,"=",freq[key])