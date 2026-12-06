"""
Keep a list of expenses as dicts like {"item": "coffee", 
"amount": 4.5, "category": "food"}. 
Write these functions: add_expense(), total_spent(), 
total_by_category() (returns a dict) 
and biggest_expense(). Run a while loop menu (add / show summary / quit) 
that uses input(), 
and reject amounts that are negative or not numbers.
"""
item_list = []

# Add Expense
def add_expense():
    item = input("Enter the name of item: ")

    # Validate amount
    while True:
        try:
            amount = float(input(f"Enter the amount of {item}: "))

            if amount < 0 :
                print("Amount cannot be negative. Try again.")
            else:
                break
        
        except ValueError:
            print("Invalid amount ! Please enter a number.")

    category = input("Enter the category: ")

    expense = {
        "item" : item,
        "amount" : amount,
        "category" : category
    }

    item_list.append(expense)
    print("Expense added sucessfully!")

#Calculate total spending
def total_spent():
    total = 0

    for expense in item_list:
        total +=expense["amount"]

    return total

# Calculate spending by catergory

def total_by_category():
    category_total = {}

    for expense in item_list:
        category = expense["category"]
        spent = expense["amount"]

        if category in category_total:
            category_total[category] += spent
        else:
            category_total[category] = spent

    return category_total


# Find the biggest expense
def biggest_expense():
    if len(item_list) < 0:
        return None
    else:
        biggest = item_list[0]

        for expenses in item_list:
            if expenses["amount"] > biggest["amount"]:
                biggest = expenses
    
    return biggest

# Show Summary

def show_summary():
    if len(item_list) < 0:
        print("\nNo expenses recorded yet!")
        return
    print("="*34)
    print("\n-------Expense Summary-------")

    print(f"Total Spent : ${total_spent():.2f}")

    print("\nSpending by Category:")

    category_total = total_by_category()

    for category, amount in category_total.items():
        print(f"{category} : {amount}")

    print("\nBiggest Expense")

    biggest = biggest_expense()
    
    print(
        f"{biggest["item"]} - "
        f"${biggest["amount"]:.2f} "
        f"{biggest["category"]}"
    )

    print("="*34)

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add expense")
    print("2. Show summary")
    print("3. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        show_summary()

    elif choice == "3":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please select 1, 2, or 3.")


