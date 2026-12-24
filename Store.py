import os
from myFunctions import *

TAX_PERCENT = 10
itemName = None
itemQuantity = None
itemPrice = None
itemCount = 0
subTotal = 0


while True:
    os.system("cls")

    print("=" * 45)
    print("\tSmall Shop Cash Register - v1")
    print("=" * 45)

    print("1- Add Item")
    print("2- Show Current Total")
    print("3- Print Invoice And Finish")
    print("0- Exit Without Invoice")

    print("=" * 45)
    while True:
        userInput = input("Please enter a valid number to perform the operation: ")
        if userInput.isdecimal():
            userInput = int(userInput)
            break
        print("\t Characters or text are not allowed!")
        input("\t Enter Any key to continue")
        print("\033[3A", end="")
        print("\033[J", end="")

    match userInput:
        case 1:
            itemName = input("Item Name: ")
            itemPrice = ItemDataEntry("price")
            itemQuantity = ItemDataEntry("qty")

            totalPrice = itemPrice * itemQuantity
            itemCount += itemQuantity
            subTotal += totalPrice
            input(f"{itemName}: {itemPrice:,} x {itemQuantity} = {totalPrice:,} IRT")
        case 2:
            input(
                f"Current number of items: {itemCount}\t | Current Total Amount: {subTotal}"
            )
        case 3:
            if itemCount == 0:
                input("No items have been added yet.")
            else:
                if subTotal >= 2_000_000:
                    perecent = 10
                elif subTotal >= 500_000:
                    perecent = 5
                else:
                    perecent = 0
                discount = subTotal * perecent // 100
                after_discount = subTotal - discount
                tax = after_discount * TAX_PERCENT // 100
                total = after_discount + tax

                print()
                print("=" * 46)
                print("\tINVOICE")
                print("=" * 46)
                print(f"{'items':<14}: {itemCount:>12}")
                print(f"{'Subtotal':<14}: {subTotal:>12,} IRT")
                print(f"{'Discount':<14}: {discount:>12,} IRT ({perecent}%)")
                print(f"{'Tax':<14}: {tax:>12,} IRT ({TAX_PERCENT}%)")
                print("-" * 46)
                print(f"{'Total to pay':<14}: {total:>12,} IRT")
                break
        case 0:
            os.system("cls")
            GoodBye()
            break
        case _:
            input("Invalid Choice")