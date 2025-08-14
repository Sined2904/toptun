import sqlite3

con = sqlite3.connect('base_run_bot.db')

cur = con.cursor()

#cur.execute(""" INSERT INTO user (tg_id, tg_name, team_id, fio, achievement) VALUES ('343265332', 'Null', '1', 'Пиневич Денис', '1') """)
#cur.execute(""" INSERT INTO team (name, achievement) VALUES ('scdsdhcbsd12', '1') """)
#cur.execute(""" INSERT INTO team (name, achievement) VALUES ('dfvdgv2421', '1') """)
#cur.execute(""" INSERT INTO team (name, achievement) VALUES ('dfvdfvscd4', '1') """)
#cur.execute(""" DELETE FROM user WHERE ROWID = 1 """)
#cur.execute(""" DELETE FROM user WHERE ROWID = 2 """)
#cur.execute(""" DELETE FROM result WHERE id = 289 """)
#cur.execute(""" DELETE FROM result WHERE id = 340 """)
#cur.execute(""" DELETE FROM result WHERE id = 356 """)
#cur.execute(""" DELETE FROM result WHERE id = 287 """)
#cur.execute(""" DELETE FROM result WHERE id = 209 """)
#cur.execute(""" DELETE FROM result WHERE id = 210 """)
cur.execute(""" UPDATE user SET fio = 'Пиневич Денис Александрович' WHERE id = 1 """)


con.commit()
con.close()
print('OK')