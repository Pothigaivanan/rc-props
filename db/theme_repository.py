import sqlite3
from exceptions.theme_exception import ThemeNotFoundError, DuplicateThemeError
import logging

logger = logging.getLogger(__name__)

class ThemeRepository:
    def __init__(self):
        pass

    def create_theme(self, theme_name, category, price):
        try:
            with sqlite3.connect("rcpropstudio.db") as connection:
                cursor = connection.cursor()
                cursor.execute("INSERT INTO rc_props(theme_name, category, price) VALUES(?,?,?)", (theme_name, category, price))
                connection.commit( )
                rows = cursor.rowcount
                if rows == 1:
                    return {"message":"Theme successfully added"}
                else:
                    raise DuplicateThemeError("Theme already exists")
        except sqlite3.IntegrityError as e:
            logger.error(f"Failed adding theme: {e}", exc_info=True)
            raise 

        except Exception as e:
            logger.error("Theme failed to add", exc_info=True)
            raise

    def get_all_themes(self):
        try:
            with sqlite3.connect("rcpropstudio.db") as connection:
                cursor = connection.cursor()
                cursor.execute("SELECT * FROM rc_props")
                rows = cursor.fetchall()
                return rows
        except Exception as e:
            logger.error(f'Get theme failed: {e}', exc_info=True)
            raise

    def get_theme_by_category(self,category):
        try:
            with sqlite3.connect("rcpropstudio.db") as connection:
                cursor = connection.cursor()
                cursor.execute("SELECT * FROM rc_props WHERE category=?",(category,))
                rows = cursor.fetchall
                return rows
        except Exception as e:
            logger.error(f"Get theme faile: {e}", exc_info=True)
            raise

    def update_theme_availablity(self,theme_name, availability):
        try:
            with sqlite3.connect("rcpropstudio.db") as connection:
                cursor = connection.cursor()
                result = cursor.execute("SELECT * FROM rc_props WHERE theme_name=?",(theme_name,))

                for i in result:
                    if i["is_available"] == availability:
                        return {"message": "No change in the availability"}
                else:
                    cursor.execute("UPDATE rc_props SET is_available =? WHERE theme_name=?",(theme_name,availability))
                connection.commit()
                rows = cursor.rowcount
                if rows == 1:
                    return {"message":"Availabilty has been updated"}
                else:
                    raise ThemeNotFoundError("Theme not found")
        except Exception as e:
            logger.error(f"Availablity update is failed: {e}", exc_info=True)
            raise
    def update_theme(self,theme_name,update_data):
        try:
            with sqlite3.connect("rcpropstudio.db") as connection:
                cursor = connection.cursor()
                sql_clause = ",".join((f"{key} = ?" for key in update_data.keys()))
                values = list(update_data.values())
                values.append(theme_name)

                cursor.execute(f"UPDATE rc_props SET {sql_clause} WHERE theme_name = ?", values)
                connection.commit()
                rows =cursor.rowcount
                if rows ==1:
                    return {"message":"Theme has been updated"}
                if rows ==0:
                    raise ThemeNotFoundError("Theme not found")
        except sqlite3.IntegrityError as e:
            logger.error(f"Duplicate theme found {e}", exc_info=True)
            raise DuplicateThemeError("Theme already exists")

        except Exception as e:
            logger.error(f"Update theme failed {e}", exc_info=True)
            raise
    def delete_them(self,theme_name):
        try:
            with sqlite3.connect("rcpropstudio.db") as connection:
                cursor = connection.cursor()
                cursor.execute("DELETE FROM rc_props WHERE theme_name =? ", (theme_name,))
                connection.commit()
                rows = cursor.rowcount

                if rows == 1:
                    return {"message":"Theme delete successfully"}
                else:
                    logger.error("Theme not found")
                    raise ThemeNotFoundError("Theme not found")
        except Exception as e:
            logger.error(f"Delete failed: {e}", exc_info=True)
            raise
