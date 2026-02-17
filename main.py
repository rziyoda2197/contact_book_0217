contacts = {}

while True:
    print("1.Add 2.Search")
    c = input("> ")

    if c=="1":
        name = input("name: ")
        phone = input("phone: ")
        contacts[name]=phone

    if c=="2":
        n = input("name: ")
        print(contacts.get(n,"yoq"))
