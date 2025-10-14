def mean(numbers):
    """Returns the average of the numbers in the list."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def median(numbers):
    """Returns the median of the numbers in the list."""
    if not numbers:
        return 0
    numbers = sorted(numbers)
    n = len(numbers)
    mid = n // 2
    if n % 2 == 0:
        return (numbers[mid - 1] + numbers[mid]) / 2
    else:
        return numbers[mid]

def mode(numbers):
    """Returns the mode of the numbers in the list."""
    if not numbers:
        return 0
    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1
    max_freq = max(frequency.values())
    modes = [key for key, value in frequency.items() if value == max_freq]
    if len(modes) == 1:
        return modes[0]
    else:
        return min(modes)
def main():
    """Tests the statistical functions with a sample list."""
    sample_data = [1, 2, 3, 4, 5, 5, 5, 6]
    print("Sample data:", sample_data)
    print("Mean:", mean(sample_data))
    print("Meadian:", median(sample_data))
    print("Mode:", mode(sample_data))

if __name__ == "__main__":
    main()
