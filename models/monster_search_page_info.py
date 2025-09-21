from requests import Session

class MonsterSearchPageInfo:

    def __init__(
            self, 
            session: Session, 
            lastPage: int):
        self.session = session
        self.firstPage = 1
        self.lastPage = lastPage