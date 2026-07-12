def create_table():
    number = int(input("Enter a number: "))

    with open("Multiplication_Table.txt", "a") as file:
        for i in range(1, 11):
            file.write(f"{number} X {i} : {number * i}\n")

        file.write("\n")


create_table()