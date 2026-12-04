from Domain.domain import Person, Event
from validate import Validation
from datetime import datetime

class RepositoryError(Exception):
    pass

class Repository:
    """
    Class for the repository of the application
    """
    def __init__(self):
        self.__repo = {}

    def items_by_id(self) -> dict:
        """
        Method that returns a dictionary where the keys are the id's and the values are the objects
        :return:
        """
        return self.__repo

    def items(self) -> list:
        """
        Method that returns the list of objects
        :return:
        """
        return list(self.__repo.values())

    def ids(self) -> list:
        """
        Method that returns a list of all id's
        :return:
        """
        return list(self.__repo.keys())

    def add(self, element):
        """
        Method that adds an instance to the list
        :param element:
        :return:
        """
        Validation.validate_id_uniqueness(element, self, "This person is already attending this event!")
        self.items_by_id()[element.id()] = element

    def modify(self):
        """
        Placeholder function for the modification of an object
        :return:
        """
        pass

    def delete(self, object_id:str):
        """
        Method that deletes the object with a given id
        :param object_id:
        :return:
        """
        Validation.validate_ids_presence(object_id, self)
        del self.items_by_id()[object_id]

    def number_of_items(self):
        """
        Method that returns the number of items in the repository
        :return:
        """
        return len(self.items())

class FileRepository(Repository):
    def __init__(self, file_name:str):
        super().__init__()
        self.__file_name = file_name
        self.__read_from_file()

    @property
    def file_name(self):
        """
        Property for the file_name
        :return:
        """
        return self.__file_name

    def __read_from_file(self):
        """
        Method that reads the object list from the file
        :return:
        """
        try:
            with open(self.__file_name, 'r') as file:
                lines = file.readlines()
                for line in lines:
                    if not line.strip():
                        continue
                    fields = line.strip().split(',')
                    #checks whether the contents of the files are people or events
                    if len(fields) == 3:
                        person_id, name, address = fields
                        element = Person(person_id, name, address)
                    else:
                        event_id, date, time, description = fields
                        date_format = "%Y-%m-%d"
                        time_format = "%H:%M:%S"
                        element = Event(event_id, datetime.strptime(date, date_format).date(), datetime.strptime(time, time_format).time(), description)
                    super().add(element)
        except IOError as e:
            raise RepositoryError(e)

    def __write_to_file(self):
        """
        Method that writes the object list to the file
        :return:
        """
        with open(self.file_name, 'w') as file:
            for elem in self.items():
                if type(elem) == Person:
                    line = f"{elem.id()},{elem.name()},{elem.address()}\n"
                else:
                    line = f"{elem.id()},{elem.date()},{elem.time()},{elem.description()}\n"
                file.write(line)

    def add(self, element):
        """
        Remade add method for file storage
        :param element:
        :return:
        """
        super().add(element)
        self.__write_to_file()

    def delete(self, object_id:str):
        """
        Remade delete method for file storage
        :param object_id:
        :return:
        """
        super().delete(object_id)
        self.__write_to_file()

    def modify(self):
        """
        Function for updating an object rewritten for file storage
        :return:
        """
        self.__write_to_file()


class AttendanceRepository(Repository):
    """
    Class for the attendances repositories
    """
    def attendances_by_param(self, search_id, criteria = "event"):
        """
        Method for getting all attendances with a certain person
        :param search_id:
        :param criteria:
        :return:
        """
        l = []
        for attendance in self.items():
            if criteria == "person":
                if search_id == attendance.person().id():
                    l.append(attendance)
            else:
                if search_id == attendance.event().id():
                    l.append(attendance)
        return l

    def delete_all_attendances_by_param(self, delete_by_id, criteria="person"):
        """
        Method for deleting all attendances for a person or event
        :param delete_by_id:
        :param criteria:
        :return:
        """
        for elem in self.attendances_by_param(delete_by_id, criteria):
            self.delete(elem.id())

    def nr_attendances_by_param(self, search_id, criteria = "event"):
        """
        Method for returning the number of attendances for a person or event
        :param search_id:
        :param criteria:
        :return:
        """
        return len(self.attendances_by_param(search_id, criteria))
