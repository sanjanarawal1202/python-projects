# import time
# import random
# a=int(input("enter first number "))
# b=int(input("enter second number "))
# lst=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18]
# target=a+b
# attempts=0
# start_time = time.time()
# while True:
#     index=random.randint(0,17)
#     num=lst[index]
#     attempts+=1
#     if num==target:
#         print("the sum is ",num)
#         print("number of attempts",attempts)
#         break
#     else:
#         error=abs(num-target)
#         print("error is",error)
        
# end_time = time.time()
# print("time elapsed",end_time-start_time)


import time
import random

# Ask user for two numbers
a = int(input("Enter first number (0–9): "))
b = int(input("Enter second number (0–9): "))

target = a + b
print("Target sum =", target)

# Search space (all possible sums 0–18)
lst = list(range(19))

attempts = 0
start_time = time.time()

while True:
    # Random guess
    num = random.choice(lst)
    attempts += 1

    if num == target:
        print("\n✅ Found the sum:", num)
        print("Attempts:", attempts)
        break
    else:
        error = abs(num - target) / target if target != 0 else 0
        print(f"Guess = {num}, Error = {error:.2f}")

        if error > 0.5:
            # ---- Crossover ----
            parent1 = num
            parent2 = random.choice(lst)

            # Convert to binary (4 bits)
            p1 = bin(parent1)[2:].zfill(4)
            p2 = bin(parent2)[2:].zfill(4)

            # Pick crossover point
            point = random.randint(1, 3)
            child = p1[:point] + p2[point:]

            num = int(child, 2)
            print(f"Crossover → {p1} x {p2} at {point} → {child} ({num})")

        else:
            # ---- Mutation ----
            p = bin(num)[2:].zfill(4)
            pos = random.randint(0, len(p) - 1)
            # Flip one bit
            mutated = list(p)
            mutated[pos] = '0' if mutated[pos] == '1' else '1'
            child = ''.join(mutated)

            num = int(child, 2)
            print(f"Mutation → {p} → {child} ({num})")

end_time = time.time()
print("Time elapsed:", round(end_time - start_time, 4), "seconds")
