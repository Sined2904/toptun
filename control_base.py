import datetime

from models import *
from sqlalchemy.orm import sessionmaker
from sqlalchemy import func

session = sessionmaker(bind=engine)()


def add_to_base(*entities):
    for entity in entities:
        session.add(entity)


def commit_base():
    session.commit()


def get_user(tg_id_in):
    user = session.query(User).filter(
        User.tg_id == tg_id_in).first()
    if user is None:
        return None

    return user


def get_team_for_id(id_team):
    return session.query(Team).filter(
        Team.id == id_team).first()


def get_team_for_name(name_team):
    team = session.query(Team).filter(
        Team.name == name_team).first()
    if team is None:
        team = Team(name_team)
        session.add(team)
        session.commit()
    return team


def add_result(user_id_tg, result):
    r = Result(user_id=user_id_tg, distance=result)
    session.add(r)
    session.commit()


def add_user(tg_id_in, tg_name_in, team_id_in, fio_in, achievement_in):
    u = User(tg_id=tg_id_in, tg_name=tg_name_in, team_id=team_id_in, fio=fio_in, achievement=achievement_in)
    session.add(u)
    session.commit()



def get_distance_any_all_for_user(id_user_tg):
    return session.query(func.sum(Result.distance).filter(
        Result.user_id == id_user_tg)).scalar()


def get_distance_any_day_for_user(id_user_tg):
    n = datetime.datetime.today()
    n = n.replace(hour=00)
    n = n.replace(minute=00)
    return session.query(func.sum(Result.distance).filter(
        Result.user_id == id_user_tg).filter(
        Result.time_created > n)).scalar()


def get_distance_all_for_user(id_user_tg):
    return session.query(func.sum(Result.distance).filter(
        Result.user_id == id_user_tg)).scalar()


def get_distance_any_team(user):
    return session.query(User, func.sum(Result.distance)).join(Result).filter(
        User.team_id == user.team_id).all()


def get_distance_team(user, type_distance):
    return session.query(User, func.sum(Result.distance)).join(Result).filter(
        User.team_id == user.team_id).filter(
        Result.type == type_distance).all()


def get_distance_any_for_team(team):
    return session.query(User, Team, func.sum(Result.distance)).join(Result).join(Team).filter(
        Team.id == team.id
    ).first()


def get_count_achievements_personal():
    return session.query(func.count(Achievements_personal.id)).scalar()


def get_count_achievements_team():
    return session.query(func.count(Achievements_team.id)).scalar()


def get_next_achievements_personal(user):
    return session.query(Achievements_personal).filter(
        Achievements_personal.id == user.achievement + 1
    ).first()


def get_next_achievements_team(team):
    return session.query(Achievements_team).filter(
        Achievements_team.id == team.achievement + 1
    ).first()


def get_distance_any_all():
    return session.query(func.sum(Result.distance)).scalar()


def get_all_team():
    return session.query(Team).all()


def get_all_user():
    return session.query(User).all()


def get_count_users(id_team):
    return session.query(User).filter(User.team_id == id_team).count()


def is_admin(tg_name):
    return session.query(Admin).filter_by(tg_name=tg_name).first() is not None


def get_count_admins():
    return session.query(Admin).first() is not None
