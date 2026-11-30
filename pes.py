def count(n):
    if n < 10:
        return 1
    return 1 + count(n // 10)

n = int(input("Enter a number: "))
print("Number of digits:", count(n))