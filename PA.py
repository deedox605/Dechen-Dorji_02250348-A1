def perfect_number_sum():
    start = int(input("Enter the start of the range: "))
    end = int(input("Enter the end of the range: "))

    def is_perfect(n):
        if n < 2:
            return False
        divisors = [i for i in range(1, n) if n % i == 0]
        return sum(divisors) == n

    total = sum(num for num in range(start, end + 1) if is_perfect(num))
    return f"Sum of perfect numbers from {start} to {end} = {total}"


def weight_converter():
    value = float(input("Enter the weight value: "))
    direction = input("Enter 'K' to convert kilograms to pounds or 'P' for pounds to kilograms: ").upper()

    if direction == 'K':
        converted = value * 2.205
        return f"{value} kilograms = {converted:.2f} pounds"
    elif direction == 'P':
        converted = value / 2.205
        return f"{value} pounds = {converted:.2f} kilograms"
    else:
        return "Invalid input! Please enter 'K' or 'P'."


def vowel_counter():
    text = input("Enter a text string: ")
    vowels = "aeiouAEIOU"
    count = sum(1 for ch in text if ch in vowels)
    return f"The string contains {count} vowels."


def average_and_range_finder():
    n = int(input("How many numbers will you enter? "))
    numbers = []

    for i in range(n):
        num = float(input(f"Enter number {i + 1}: "))
        numbers.append(num)

    average = sum(numbers) / len(numbers)
    value_range = max(numbers) - min(numbers)

    return f"Average = {average:.2f}, Range = {value_range:.2f}"


def reverse_string():
    text = input("Enter a string: ")
    return f"Reversed string: {text[::-1]}"


def palindrome_checker():
    text = input("Enter a string: ").lower()
    if text == text[::-1]:
        return f"'{text}' is a palindrome."
    else:
        return f"'{text}' is not a palindrome."


def show_menu():
    print("\n=== MAIN MENU ===")
    print("1. Perfect Number Sum Calculator")
    print("2. Weight Unit Converter")
    print("3. Vowel Counter")
    print("4. Average and Range Finder")
    print("5. Reverse String")
    print("6. Palindrome Checker")
    print("0. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (0-6): ")

        if choice == "0":
            print("Exiting program. Goodbye!")
            break
        elif choice == "1":
            print(perfect_number_sum())
        elif choice == "2":
            print(weight_converter())
        elif choice == "3":
            print(vowel_counter())
        elif choice == "4":
            print(average_and_range_finder())
        elif choice == "5":
            print(reverse_string())
        elif choice == "6":
            print(palindrome_checker())
        else:
            print("Invalid choice! Please enter a number from 0–6.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()


