
names = []
phone_numbers = []
addresses = []
num = 2

for i in range(num):
    name_input = input("Name: ")
    phone_input = input("Phone Number: ")
    address_input = input("Address: ")
    names.append(name_input)
    phone_numbers.append(phone_input)
    addresses.append(address_input)

print("\nName\t\t\tPhone Number\t\t\tAddress")
for i in range(num):
    print("{}\t\t\t{}\t\t\t{}".format(names[i], phone_numbers[i], addresses[i]))

search_term = input("\nEnter Search Term: ")
print("Search result:")
if search_term in names:
    index = names.index(search_term)
    phone = phone_numbers[index]
    address = addresses[index]
    print("Name: {}, Phone Number: {}, Address: {}".format(search_term, phone, address))
else:
    print("Name Not Found")


