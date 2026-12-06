from Domain.domain import Material

class RepositoryError(Exception):
    pass

class Repository:
    def __init__(self, file_name:str):
        self.__file_name = file_name
        self.__material_list = {}
        self.__read_from_file()

    def add(self, material:Material):
        self.__material_list[material.id] = material

    def __read_from_file(self):
        try:
            with open(self.__file_name, "r") as file:
                lines = file.readlines()
                for line in lines:
                    fields = line.strip().split(',')
                    m_id, name, unit, quantity, price = fields
                    self.add(Material(m_id, name, unit, int(quantity), int(price)))
        except IOError as e:
            raise RepositoryError(str(e))

    def __write_to_file(self):
        lines = []
        with open(self.__file_name, "w") as file:
            for material in self.items():
                lines.append(str(material))
            file.writelines(lines)

    def items(self):
        return list(self.__material_list.values())

    def update_material_quantity(self, material, new_quantity):
        material.set_quantity(new_quantity)
        self.__write_to_file()

    def item_by_id(self, s_id):
        if not self.__material_list[s_id]:
            raise RepositoryError("No item with such id!")
        return self.__material_list[s_id]