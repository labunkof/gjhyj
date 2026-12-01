import sqlite3
import random

def create_table():
    con = sqlite3.connect("db.db")
    cur = con.cursor()
    sql = '''create table if not exists players(player_id INTEGER
    PRIMARY KEY, username TEXT, role TEXT, mafia_vote INTEGER,
    citizen_vote INTEGER, voted INTEGER,dead INTEGER)'''

    cur.execute(sql)
    con.commit()
    con.close()

create_table()

def insert_player(player_id, username):
    con = sqlite3.connect("db.db")
    cur = con.cursor()

    sql = f'''INSERT INTO players (player_id, username) VALUES ('{player_id}','{username}')'''
    cur.execute(sql)
    con.commit()
    con.close()

def players_amount():
    con = sqlite3.connect("db.db")
    cur = con.cursor()

    sql = ''' SELECT * FROM players'''
    cur.execute(sql)

    result = len(cur.fetchall())
    con.close()

    return result
def get_players_role():
    con = sqlite3.connect("db.db")
    cur = con.cursor()

    sql = ''' SELECT player_id, role FROM players'''
    cur.execute(sql)

    result = cur.fetchall()
    con.close()

    return result  
def get_mafia_usernames():
    con = sqlite3.connect("db.db")
    cur = con.cursor()

    sql = '''SELECT username FROM players where role = 'mafia' '''
    cur.execute(sql)

    result = cur.fetchall()
    
    names = ""
    for i in result:
        name = i[0]
        names += name +'\n'
        
    con.close()
    return names