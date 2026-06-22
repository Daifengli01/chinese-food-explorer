print("🍜 Welcome to Chinese Food Explorer 🍜")

print("\nChoose a flavor:")
print("1. Spicy")
print("2. Savory")
print("3. Sweet")
print("4. Light")

choice = input("\nEnter number: ")

if choice == "1":
    print("Recommended: Mapo Tofu (麻婆豆腐)")
elif choice == "2":
    print("Recommended: Lanzhou Beef Noodles (兰州牛肉面)")
elif choice == "3":
    print("Recommended: Sweet and Sour Pork (糖醋里脊)")
elif choice == "4":
    print("Recommended: Congee (粥)")
else:
    print("Invalid choice")