import random
# Ask for two numbers and make sure they are between 0 and 9
a = int(input("Enter a number between 0 to 9: "))
b = int(input("Enter another number between 0 to 9: "))

if not (0 <= a <= 9 and 0 <= b <= 9):
    print("Please enter numbers between 0 and 9!")
    exit()

actual_sum = a + b  # Add the numbers
print("Sum:", actual_sum)
bin_string = bin(actual_sum)[2:]  # Get binary string (without '0b')
print("Binary:", bin_string)

bit_length = len(bin_string)  # How many bits in the binary number
bit_position = random.randint(0, bit_length - 1)  # Pick a random bit to flip

bit_list = list(bin_string)  # Make the binary string a list so we can change it

# Flip the chosen bit
bit_list[bit_position] = '0' if bit_list[bit_position] == '1' else '1'

mutated_binary = ''.join(bit_list)  # Put the bits back together
mutated_decimal = int(mutated_binary, 2)  # Convert back to decimal

print("Mutated binary:", mutated_binary)
print("Mutated decimal:", mutated_decimal)