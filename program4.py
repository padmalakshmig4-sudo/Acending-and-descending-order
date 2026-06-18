# Predefined array
arr = [45, 12, 78, 34, 23, 89]

# Choice input
choice = int(input("Enter 1 for Ascending or 2 for Descending: "))

# Sorting based on choice
if choice == 1:
    arr.sort()
    print("Ascending order:", arr)
elif choice == 2:
    arr.sort(reverse=True)
    print("Descending order:", arr)
else:
    print("Invalid choice")