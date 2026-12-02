import sqlite3

def search_games(keyword):

    with sqlite3.connect("db/TopGamesDB.db") as connection:
        cursor = connection.cursor()
        cursor.execute('''
            SELECT Game.name, Publisher.name
            FROM Game
            JOIN GamePublisher ON Game.id = GamePublisher.gameId
            JOIN Publisher ON Publisher.id = GamePublisher.publisherId
            WHERE LOWER(Publisher.name) = LOWER(?)
            ORDER BY Game.name;
        ''', (keyword,))
        return cursor.fetchall()

