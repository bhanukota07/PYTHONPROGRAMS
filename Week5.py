
path = input("Enter file path : ")

try:
    file = open(path, "r")
    file.close()

    print("File exists.")

    mode = int(input("Enter file permission in octal : "))

    owner = mode // 100
    group = (mode // 10) % 10
    others = mode % 10

    print("Owner permissions:")

    if owner & 4:
        print("Readable")
    if owner & 2:
        print("Writable")
    if owner & 1:
        print("Executable")

    print("Group permissions:")

    if group & 4:
        print("Readable")
    if group & 2:
        print("Writable")
    if group & 1:
        print("Executable")

    print("Others permissions:")

    if others & 4:
        print("Readable")
    if others & 2:
        print("Writable")
    if others & 1:
        print("Executable")

    if others & 2:
        print("WARNING!! Anyone can modify this file.")

except FileNotFoundError:
    print("File does not exist.")
except PermissionError:
    print("Permission denied.")
