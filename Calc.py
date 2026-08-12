print("Cloud Storage Calculator")

files = int(input("How many files do you want to store? "))
size = float(input("Size of each file (MB): "))

total = files * size

print("Total storage needed:", total, "MB")
