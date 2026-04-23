# Simple Tax Calculator

# Step 1: Ask the user to enter gross income
income = float(input("Enter your gross income for the year: "))

# Step 2: Calculate the tax based on the rules in the image
if income <= 100000:
    tax = income * 0.01

elif income > 500000:
    tax_first_500k = 500000 * 0.05
    tax_above_500k = (income - 500000) * 0.02
    tax = tax_first_500k + tax_above_500k

else:
    # The screenshot does not specify what happens in this range.
    # Insert your rule here.
    tax = None
    print("Tax rule for income between $100,000 and $500,000 is not defined.")

# Output the result
if tax is not None:
    print(f"Your tax is: ${tax:,.2f}")




http_status = 404

match http_status:
    case 200:
        print("Success: OK")
    case 404:
        print("Client Error: Not Found")
    case 500:
        print("Server Error: Internal Server Error")
    case _:
        print("Unknown Status Code")
# Output: Client Error: Not Found

x = 5
match x:
    case "A":
        print('A')
    case 5:
        print('Zero')
    case 1 | 2 | 3:
        print ('eithe one, two, or three')
    case _:
        print('neither string nor interger')