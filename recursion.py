def dec_to_bin(n):
    return str(n) if n <= 1 else dec_to_bin(n / 2) + str(n % 2)
num = int(input("Enter a non-negative integar: "))
print ("Binary:" if num >= 0 else "Error: Negative value!", dec_to_bin(num) if num >= 0 else "")