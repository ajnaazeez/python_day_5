def sum_even(numbers):
    total = 0
    for n in numbers:
        if n % 2 == 0:   # check even
            total += n
    return total

# Taking input from user
nums = list(map(int, input("Enter numbers separated by space: ").split()))

print("Sum of even numbers:", sum_even(nums))
