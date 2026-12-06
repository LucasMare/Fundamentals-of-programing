class Material:
    def __init__(self, material_id, name, unit, quantity:int, price:int):
        self.__id = material_id
        self.__name = name
        self.__unit = unit
        self.__quantity = quantity
        self.__price = price

    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @property
    def unit(self):
        return self.__unit

    @property
    def quantity(self):
        return self.__quantity

    @property
    def price(self):
        return self.__price

    def set_quantity(self, new_quantity):
        self.__quantity = new_quantity

    def __str__(self) -> str:
        return f"{self.id},{self.name},{self.unit},{self.quantity},{self.price}\n"

class Value_filter_DTO:
    def __init__(self, material):
        self.__id = material.id
        self.__name = material.name
        self.__quantity = material.quantity
        self.__price = material.price

    @property
    def id(self):
        return self.__id

    def __str__(self):
        return f"{self.__id},{self.__name},{self.__quantity},{self.__price}\n"

    def __eq__(self, other):
        return self.id == other.id

class Sale_DTO:
    def __init__(self, name, sold_quantity, sold_value):
        self.__name = name
        self.__sold_quantity = sold_quantity
        self.__sold_value = sold_value

    def __str__(self) -> str:
        return f"{self.__name},{self.__sold_quantity},{self.__sold_value}\n"
