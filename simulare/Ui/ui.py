from statistics import quantiles

from Service.service import Service

class UI:
    def __init__(self, service):
        self.__service:Service = service

    @property
    def service(self):
        return self.__service

    @staticmethod
    def menu():
        print("""
        1. Filter by value
        2. Try a sale
        """)

    def value_filter(self):
        value = input("Please enter a price to filter by: ")
        valid_entries = self.service.filter_by_value(int(value))
        with open("filtered_materials.txt", "w") as file:
            file.writelines([])
            for entry in valid_entries:
                file.write(str(entry))
        print("Outputted the filtered list to filtered_materials.txt")

    def sale_checker(self):
        s_id = input("Enter the id of the material you want to buy: ")
        quantity = input("Enter the quantity you want to buy:")
        sale = self.service.check_if_sale_possible(s_id, int(quantity))
        with open("sales.txt","a") as file:
            file.write(str(sale))
        print("Successfully made the purchases. Details added to sales.txt")

    def run(self):
        while True:
            try:
                self.menu()
                choice = input()
                match choice:
                    case "1":
                        self.value_filter()
                    case "2":
                        self.sale_checker()
                    case "0":
                        print("BYeee!")
                        return
                    case _:
                        print("Invalid choice!")
            except Exception as e:
                print(e)
