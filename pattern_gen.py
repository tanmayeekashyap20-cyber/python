n=int(input("Enter number of rows: "))
print("Increasing Pattern:")
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

print("\n")

print("Decreasing Pattern:")
for i in range(n,0,-1):
    for j in range(1,i + 1):
        print(j,end=" ")
    print()