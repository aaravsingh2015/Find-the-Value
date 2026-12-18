my_dict = {}
my_dict = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
a = int(input("Enter the key to find the value: "))
if a in my_dict:
    print("The value for the key", a, "is:", my_dict[a])
else:
    print("Key not found in the dictionary.")
