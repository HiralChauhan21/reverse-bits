def reverse_bits(n):
    binary = bin(n)[2:]
    reversed_binary = binary[::-1]
    reversed_number = int(reversed_binary, 2)
    return reversed_number

n = int(input("Enter a number: "))
print("Reversed bits number:", reverse_bits(n))
