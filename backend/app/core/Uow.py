from sqlmodel import Session
from app.core.database import engine


class UnitOfWork:

    def __init__(self):
        self.session = Session(engine)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):

        if exc_type:
            self.session.rollback()
        else:
            self.session.commit()

        self.session.close()