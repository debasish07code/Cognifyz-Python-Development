def is_palindrome(s):
    return s == s[::-1]
while True:
    user_input = input("Enter the string: ").strip().lower()
    if is_palindrome(user_input):
        print(f"{user_input} is palindrome")
    else:
        print(f"{user_input} is not a palindrome")
    
    continue_choice = input("Want to check another string ? (yes to continue, no to exit): ").strip().lower()
    if continue_choice != "yes":
        print("Thank you......Exiting")
        break
