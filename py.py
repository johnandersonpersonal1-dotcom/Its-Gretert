# --- STEP 1: CREATE A SAMPLE FILE FOR DEMONSTRATION ---
# This ensures the file exists before we try to read it.
with open("just.txt", "w") as file:
    file.write("Hello World!\n")
    file.write("Python file handling.\n")
    file.write("Reading files is easy.\n")

file.close()


# --- STEP 2: DIFFERENT WAYS TO READ THE FILE ---

print("--- Method 1: Read entire file at once ---")
with open("just.txt", "r") as file:
    content = file.read()
    print(content)

file.close()
print("--- Method 3: Read all lines into a list ---")
with open("just.txt", "r") as file:
    lines_list = file.readlines()
    print(lines_list)

file.close()
print("\n--- Method 4: Read a specific number of characters ---")
with open("just.txt", "r") as file:
    first_five_chars = file.read(5)
    print(f"First 5 characters: {first_five_chars}")
file.close()