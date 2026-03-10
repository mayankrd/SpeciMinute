import os  

FOLDER_PATH = "Internals"
if not os.path.exists(FOLDER_PATH):
    os.makedirs(FOLDER_PATH)

DATABASE_FOLDER = "Database"
FULL_DATABASE_FOLDER = os.path.join(FOLDER_PATH, DATABASE_FOLDER)
if not os.path.exists(FULL_DATABASE_FOLDER):
    os.makedirs(FULL_DATABASE_FOLDER)

