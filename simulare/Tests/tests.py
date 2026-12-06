from Domain.domain import Value_filter_DTO
from unittest import TestCase
from Repository.repository import Repository
from Service.service import Service


class TestsService(TestCase):
    def setUp(self) -> None:
        self.repo = Repository("test.txt")
        self.service = Service(self.repo)
        self.dto1 = Value_filter_DTO(self.repo.items()[0])
        self.dto2 = Value_filter_DTO(self.repo.items()[1])

    def test_filter_by_value(self):
        self.assertEqual(self.service.filter_by_value(400), [self.dto1])
        self.assertEqual(self.service.filter_by_value(1000), [])

    #def test_check_if_sale_possible(self):

