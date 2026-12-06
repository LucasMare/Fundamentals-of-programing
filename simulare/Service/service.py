from unittest import result

from Domain.domain import Material, Value_filter_DTO, Sale_DTO
from Repository.repository import Repository

class Service:
    def __init__(self, repo):
        self.__repo:Repository = repo

    @property
    def repo(self):
        return self.__repo

    def items(self):
        return self.repo.items()

    def item_by_id(self, s_id):
        return self.repo.item_by_id(s_id)

    def filter_by_value(self, value:int):
        filtered_entries = []
        for material in self.items():
            stock_value = material.quantity * material.price
            if stock_value > value:
                value_filter_dto = Value_filter_DTO(material)
                filtered_entries.append(value_filter_dto)
        return filtered_entries

    def update_material_quantity(self, material:Material, new_quantity:int):
        self.repo.update_material_quantity(material, new_quantity)

    def check_if_sale_possible(self, s_id, quantity:int):
        material = self.item_by_id(s_id)
        if material.quantity < quantity:
            raise ValueError("Not enough stock of this material!")
        new_quantity = material.quantity - quantity
        self.update_material_quantity(material, new_quantity)
        return Sale_DTO(material.name, quantity, quantity*material.price)



