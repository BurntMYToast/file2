import os

# Create a new file safely
try:
    new_file = open('New_File.txt', 'x')
    new_file.close()
except FileExistsError:
    print("New_File.txt already exists.")

print("Checking if my_file exists or not.....")

if os.path.exists("my_file.txt"):
    os.remove("my_file.txt")
    print("my_file.txt has been deleted.")
else:
    print("The file does not exist, creating one...")
    with open("my_file.txt", 'w') as my_file:
        my_file.write("Hi! I am a penguin. I'm 1 year old.")

# Try removing Codingal.txt safely
if os.path.exists('Codingal.txt'):
    os.remove('Codingal.txt')
    print("Codingal.txt deleted.")
else:
    print("Codingal.txt does not exist.")

# Try removing Folder safely
if os.path.exists('Folder'):
    try:
        os.rmdir('Folder')
        print("Folder deleted.")
    except OSError:
        print("Cannot delete Folder: not empty.")
else:
    print("Folder does not exist.")
