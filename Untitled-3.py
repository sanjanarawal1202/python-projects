import time  # This helps us know how long things take, like a stopwatch
import random  # This helps us pick numbers in a surprise way

a = int(input("enter first number "))  # Ask you for a number and remember it
b = int(input("enter second number "))  # Ask you for another number and remember it
lst = [i for i in range(19)]  # Make a list of numbers from 0 to 18
target = a + b  # Add your two numbers together, this is what we want to find
attempts = 0  # Start counting how many tries we make

start_time = time.time()  # Start our stopwatch

while True:  # Keep trying again and again
    index = random.randint(0, len(lst) - 1)  # Pick a surprise spot in our list
    num = lst[index]  # Get the number from that spot
    attempts += 1  # Add one to our try counter

    if num == target:  # If our number is the answer
        print("the sum is ", num)  # Tell us we found it!
        print("number of attempts", attempts)  # Tell us how many tries it took
        break  # Stop trying, we did it!
    else:  # If our number is not the answer
        error = abs(num - target) / target if target != 0 else 0  # See how far away our guess is from the answer
        print("error is", error)  # Show how far off we are

        if error > 0.5:  # If we are really far away
            # crossover
            parent1 = num  # Pretend our number is a parent
            index2 = random.randint(0, len(lst) - 1)  # Pick another surprise parent
            parent2 = lst[index2]  # Get the other parent's number

            print(f"Crossover between {parent1} and {parent2}")  # Say which parents we picked

            max_length = 4  # We want our robot numbers to be 4 digits long
            bin_parent1 = bin(parent1)[2:].zfill(max_length)  # Turn parent1 into robot numbers (1s and 0s)
            bin_parent2 = bin(parent2)[2:].zfill(max_length)  # Turn parent2 into robot numbers

            print(f"Parent 1 binary: {bin_parent1}")  # Show parent1's robot number
            print(f"Parent 2 binary: {bin_parent2}")  # Show parent2's robot number

            crossover_point = random.randint(1, max_length - 1)  # Pick a surprise spot to mix the parents
            print(f"Crossover point: {crossover_point}")  # Show where we mix

            offspring1 = bin_parent1[:crossover_point] + bin_parent2[crossover_point:]  # Mix the parents to make a baby
            offspring2 = bin_parent2[:crossover_point] + bin_parent1[crossover_point:]  # Make another baby

            print("Offspring 1 binary:", offspring1)  # Show baby1's robot number
            print("Offspring 2 binary:", offspring2)  # Show baby2's robot number

            # Convert offspring to decimal and use one for next num
            num = int(offspring1, 2)  # Turn baby1's robot number back to a normal number
            print("Offspring 1 decimal used for next attempt:", num)  # Show the new number we will try next

        else:  # If we are kind of close
            mutation_attempts = 0  # Start counting how many times we try to change the number
            max_mutations = 10  # Only try changing it 10 times

            while error != 0 and mutation_attempts < max_mutations:  # Keep trying to change until we get it or run out of tries
                # mutation
                bin_string = bin(num)[2:]  # Turn our number into robot numbers
                print("Binary:", bin_string)  # Show our robot number
                bit_length = len(bin_string)  # See how many robot digits we have
                # Randomly select a bit position to flip
                bit_position = random.randint(0, bit_length - 1)  # Pick a surprise spot in our robot number
                bit_list = list(bin_string)  # Make our robot number into a list so we can change it

                # Flip the bit at bit_position
                bit_list[bit_position] = '0' if bit_list[bit_position] == '1' else '1'  # Change a 1 to a 0 or a 0 to a 1

                mutated_binary = ''.join(bit_list)  # Put our robot number back together
                mutated_decimal = int(mutated_binary, 2)  # Turn our robot number back to a normal number

                print("Mutated binary", mutated_binary)  # Show our changed robot number
                print("Mutated decimal:", mutated_decimal)  # Show our changed normal number

                num = mutated_decimal  # Use our new number for the next try
                error = abs(num - target) / target if target != 0 else 0  # See how close our new number is to the answer
                mutation_attempts += 1  # Add one to our change counter

end_time = time.time()  # Stop our stopwatch
print("time elapsed", end_time)  # Show how long