T = int(input("Enter number of strings: ")) 
for _ in range(T):
    S = input("Enter a string: ")
    if S == S[::-1]:
        print(1)
    else:
        print(0)
