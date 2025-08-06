while True:
    print("Welcome to Bill Splitter App")

    total = float(input("Enter the total bill amount: Rs "))
    people = int(input("Enter the number of people: "))
    tip_percent = int(input("Enter tip percentage (0, 5, 10, 15, 20): "))

    tip = (tip_percent / 100) * total
    total_with_tip = total + tip
    per_person = total_with_tip / people

    print(f"\nTip Amount: Rs {tip:.2f}")
    print(f"Total Bill with Tip: Rs {total_with_tip:.2f}")
    print(f"Each Person Pays: Rs {per_person:.2f}")

    again = input("\nDo you want to split another bill? (y/n): ")
    if again.lower() != 'y':
        print("Thank you for using the Bill Splitter App!")
        break
