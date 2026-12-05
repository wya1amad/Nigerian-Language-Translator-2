print("================================")
print("   NIGERIAN LANGUAGE TRANSLATOR")
print("=================================")

print("\nSelect a language:")
print("1. Hausa")
print("2. Igbo")
print("3. Kanuri")
print("4.Tiv")
print("5.Yoruba")

choice = input("\nEnter your choice (`1-5): ")

languages = {
    "1": "Hausa",
    "2": "Igbo",
    "3": "Kanuri",
    "4": "Tiv",
    "5": "Yoruba"
}

if choice in languages:
    print(f"\nYou selected {languages[choice]}.")
else:
    print("\nInvalid selection.")    