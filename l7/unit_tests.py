from unittest import TestCase

from Domain.domain import Person, Event, Attendance
from Repository.repository import Repository, AttendanceRepository
from Service.service import PeopleService, EventService, AttendanceService
from validate import Validation

from datetime import date,time

from validate import ValidationError


class TestRepository(TestCase):
    def setUp(self) -> None:
        self.repo = Repository()
        self.attendance_repo = AttendanceRepository()
        self.per1 = Person("1", "Lucas", "unnamed road, 38")
        self.per2 = Person("2", "Lucas", "unnamed road, 38")
        self.per3 = Person("3", "Lucas", "unnamed road, 38")
        self.eve1 = Event("1",date(2024,10,24),time(15,30), "goonsesh")
        self.eve2 = Event("2",date(2023,10,24),time(15,30), "goonsesh")
        self.eve3 = Event("3",date(2022,10,24),time(15,30), "goonsesh")
        self.att1 = Attendance(self.per1, self.eve2)
        self.att2 = Attendance(self.per2, self.eve3)
        self.att3 = Attendance(self.per3, self.eve1)
        self.att4 = Attendance(self.per3, self.eve2)
        self.attendance_repo.add(self.att1)
        self.attendance_repo.add(self.att2)
        self.attendance_repo.add(self.att3)
        self.attendance_repo.add(self.att4)

    def tearDown(self) -> None:
        pass

    def test_repo_items_by_id(self):
        self.assertEqual(self.repo.items_by_id(), {})
        self.repo.add(self.per1)
        self.assertEqual(self.repo.items_by_id(), {
            "1": self.per1
        })

    def test_repo_items(self):
        self.assertEqual(self.repo.items(), [])
        self.repo.add(self.per1)
        self.assertEqual(self.repo.items(), [self.per1])

    def test_repo_ids(self):
        self.assertEqual(self.repo.ids(), [])
        self.repo.add(self.per1)
        self.assertEqual(self.repo.ids(), ["1"])

    def test_repo_add(self):
        self.repo.add(self.per1)
        self.assertEqual(self.repo.items_by_id(), {
            "1": self.per1
        })
        with self.assertRaises(ValidationError):
            self.repo.add(self.per1)

    def test_repo_delete(self):
        self.repo.add(self.per1)
        self.repo.add(self.per2)
        self.assertEqual(self.repo.items_by_id(), {
            "1": self.per1,
            "2": self.per2
        })
        self.repo.delete("1")
        self.assertEqual(self.repo.items_by_id(), {
            "2": self.per2
        })
        with self.assertRaises(ValidationError):
            self.repo.delete("1")

    def test_repo_number_of_items(self):
        self.assertEqual(self.repo.number_of_items(), 0)
        self.repo.add(self.per1)
        self.assertEqual(self.repo.number_of_items(), 1)

    def test_attendances_by_param(self):
        self.assertEqual(self.attendance_repo.attendances_by_param("4"), [])
        self.assertEqual(self.attendance_repo.attendances_by_param("3", "person"), [self.att3,self.att4])
        self.assertEqual(self.attendance_repo.attendances_by_param("2"), [self.att1, self.att4])

    def test_delete_all_attendances_by_param(self):
        self.attendance_repo.delete_all_attendances_by_param("1")
        self.assertEqual(self.attendance_repo.items(), [self.att2, self.att3, self.att4])
        self.attendance_repo.delete_all_attendances_by_param("2", "event")
        self.assertEqual(self.attendance_repo.items(), [self.att2, self.att3])

    def test_nr_attendances_by_param(self):
        self.assertEqual(self.attendance_repo.nr_attendances_by_param("2"),2)
        self.assertEqual(self.attendance_repo.nr_attendances_by_param("3", "person"), 2)

class TestValidation(TestCase):
    def setUp(self) -> None:
        self.repo = Repository()
        self.per = Person("lfkj3", "Lucas", "alkjf")
        self.per2 = Person("lfkj4", "Lucas", "alkjf")

    def tearDown(self) -> None:
        pass

    def test_validate_person_name(self):
        with self.assertRaises(ValidationError):
            Validation.validate_person_name("")
        try:
            Validation.validate_person_name("Lucas")
        except ValidationError:
            self.fail("Wrongly filtered out name")

    def test_validate_ids_uniqueness(self):
        self.repo.add(self.per)
        with self.assertRaises(ValidationError):
            Validation.validate_id_uniqueness(self.per, self.repo)
        try:
            Validation.validate_id_uniqueness(self.per2, self.repo)
        except ValidationError:
            self.fail("Wrongly flagged id as not unique")

    def test_validate_ids_presence(self):
        self.repo.add(self.per)
        with self.assertRaises(ValidationError):
            Validation.validate_ids_presence(self.per2.id(), self.repo)
        try:
            Validation.validate_ids_presence(self.per.id(), self.repo)
        except ValidationError:
            self.fail("Wrongly said person is already present")

    def test_validate_id(self):
        with self.assertRaises(ValidationError):
            Validation.validate_id("")
        try:
            Validation.validate_id("klsjdf")
        except ValidationError:
            self.fail("Wrongly flagged id as invalid")

class TestService(TestCase):
    def setUp(self) -> None:
        self.people_repo = Repository()
        self.event_repo = Repository()
        self.attendance_repo = AttendanceRepository()
        self.people_service = PeopleService(self.people_repo)
        self.event_service = EventService(self.event_repo)
        self.attendance_service = AttendanceService(self.attendance_repo)
        self.per1 = Person("1", "Lucas", "unnamed road, 38")
        self.per2 = Person("2", "Lucas", "unnamed road, 38")
        self.per3 = Person("3", "Lucas", "unnamed road, 38")
        self.eve1 = Event("1",date(2024,10,24),time(15,30), "goonsesh")
        self.eve2 = Event("2",date(2023,10,24),time(15,30), "goonsesh")
        self.eve3 = Event("3",date(2022,10,24),time(15,30), "goonsesh")
        self.att1 = Attendance(self.per1, self.eve2)
        self.att2 = Attendance(self.per2, self.eve3)
        self.att3 = Attendance(self.per3, self.eve1)
        self.att4 = Attendance(self.per3, self.eve2)
        self.attendance_repo.add(self.att1)
        self.attendance_repo.add(self.att2)
        self.attendance_repo.add(self.att3)
        self.attendance_repo.add(self.att4)

    def tearDown(self) -> None:
        pass

    def test_modify_person(self):
        self.people_service.modify_person(self.per1, new_name="prostu")
        self.assertEqual(self.per1, Person("1", "prostu", "unnamed road, 38"))

    def test_modify_event(self):
        self.event_service.modify_event(self.eve1, new_description="sugus pulus")
        self.assertEqual(self.eve1, Event("1",date(2024,10,24),time(15,30), "sugus pulus"))