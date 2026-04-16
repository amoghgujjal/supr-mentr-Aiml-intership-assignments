# Function to check FizzBuzz condition
def fizzbuzz_check(num):
    if num % 3 == 0 and num % 5 == 0:
        return "FizzBuzz"
    elif num % 3 == 0:
        return "Fizz"
    elif num % 5 == 0:
        return "Buzz"
    else:
        return str(num)

# Main program
fizz_count = 0
buzz_count = 0
fizzbuzz_count = 0

print("FizzBuzz Output (1–50):\n")

for i in range(1, 51):
    result = fizzbuzz_check(i)
    print(result)

    # Counting occurrences
    if result == "Fizz":
        fizz_count += 1
    elif result == "Buzz":
        buzz_count += 1
    elif result == "FizzBuzz":
        fizzbuzz_count += 1

# Display counts
print("\n--- Counts ---")
print("Fizz count     :", fizz_count)
print("Buzz count     :", buzz_count)
print("FizzBuzz count :", fizzbuzz_count)