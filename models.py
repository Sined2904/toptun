import datetime
import json
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine, Column, Integer, Float, VARCHAR, func, Date, ForeignKey, Table, Boolean, String, DateTime, and_
from sqlalchemy.orm import relationship, backref, declared_attr

Base = declarative_base()
engine = create_engine('sqlite:///base_run_bot.db')


class BaseModel(Base):
    __abstract__ = True

    id = Column(Integer, nullable=False, unique=True, primary_key=True, autoincrement=True)
    time_created = Column(DateTime(), server_default=func.now())

    def __repr__(self):
        return "<{0.__class__.__name__}(id={0.id!r})>".format(self)

    @staticmethod
    def default_serl(obj):
        if isinstance(obj, (datetime.date, datetime.datetime)):
            return obj.isoformat()

    def to_JSON(self):
        return json.dumps({c.name: getattr(self, c.name) for c in self.__table__.columns}, default=self.default_serl)


class Achievements_personal(BaseModel):
    __tablename__ = 'Achievements_personal'

    distance = Column(Float)
    text = Column(VARCHAR(255))


class Achievements_team(BaseModel):
    __tablename__ = 'Achievements_team'

    distance = Column(Float)
    text = Column(VARCHAR(255))


class User(BaseModel):
    __tablename__ = 'User'

    tg_id = Column(VARCHAR(255))
    tg_name = Column(VARCHAR(255))
    team_id = Column(Integer, ForeignKey('Team.id'))
    fio = Column(VARCHAR(255))
    results = relationship('Result')
    team = relationship('Team')
    achievement = Column(Integer, ForeignKey(Achievements_personal.id), default=1)


class Team(BaseModel):
    __tablename__ = 'Team'

    name = Column(VARCHAR(255))
    achievement = Column(Integer, ForeignKey(Achievements_team.id), default=1)

    def __init__(self, name):
        self.name = name


class Result(BaseModel):
    __tablename__ = 'Result'

    user_id = Column(Integer, ForeignKey('User.id'))
    distance = Column(Float)


class Admin(BaseModel):
    __tablename__ = 'Admins'

    tg_name = Column(VARCHAR(255))


Base.metadata.create_all(engine)

