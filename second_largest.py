numbers=list(map(int,input("Enter numbers separated by space:").split()))
largest=second=None
for num in numbers:
    if largest is None or num>largest:
        second=largest
        largest=num
    elif num!=largest and (second is None or num>second):
        second=num
if second is None:
    print("No second largest number")
else:
    print("Second largest number:", second)