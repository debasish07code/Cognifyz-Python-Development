def cel_to_fahren(cel):
    return (cel*9/5)+32
def fahren_to_cel(fahren):
    return (fahren -32)*5/9

print("             Temperature Converter")
print("            ------------------------")

while True:
    temp = float(input("Enter the temperature value: "))
    unit = input("Enter the unit of measurement (C/F) : ").strip().upper()

    if unit == 'C':
        converted_temp = cel_to_fahren(temp)
        print(f"{temp}C is equal to {converted_temp}F")
    elif unit == 'F':
        converted_temp = fahren_to_cel(temp)
        print(f"{temp}F is equal to {converted_temp}C")
    else:
        print("Invalid unit of measurement. Please enter 'C' for celcius or 'F' for fahrenheit")
    continue_choice = input("Want to reverse another string ? (yes to continue, no to exit) : ").strip().lower()
    if continue_choice != "yes":
        print("Exiting.....Goodbye!")
        break

