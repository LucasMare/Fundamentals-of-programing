from Repository.repository import Repository
from Service.service import Service
from Ui.ui import UI

if __name__ == '__main__':
    repo = Repository("test.txt")
    service = Service(repo)
    ui = UI(service)

    ui.run()