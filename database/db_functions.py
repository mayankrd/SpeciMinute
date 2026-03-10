import os
from typing import Optional, Dict, Any
from tinydb import Query, TinyDB
from utils.paths import FULL_DATABASE_FOLDER
import datetime
from tinydb import TinyDB, Query
from datetime import datetime
import os

class EntryDatabase:
    def __init__(self, db_dir=FULL_DATABASE_FOLDER):
        self.db_dir = db_dir
        os.makedirs(self.db_dir, exist_ok=True)
    
    def _get_db_path(self, date_str):
        return os.path.join(self.db_dir, f"{date_str}.json")
    
    def create_or_update_entry(self, entry :dict):
        date_str = datetime.fromtimestamp(entry["start_time"]).strftime("%Y-%m-%d")
        db_path = self._get_db_path(date_str)
        db = TinyDB(db_path)
        
        unique_identifier = {"base_name": entry["base_name"], "start_time": entry["start_time"]}
        EntryQuery = Query()
        
        existing_entry = db.search((EntryQuery.base_name == entry["base_name"]) &
                                   (EntryQuery.start_time == entry["start_time"]))
        
        if existing_entry:
            db.update(entry, (EntryQuery.base_name == entry["base_name"]) &
                             (EntryQuery.start_time == entry["start_time"]))
        else:
            db.insert(entry)
        
        db.close()

    def _check_date_format(self, date):
        try:
            datetime.strptime(date, '%Y-%m-%d').date()
        except ValueError:
            raise ValueError("Invalid date format. Please use 'YYYY-MM-DD' format.")
        

    def get_entries_by_date(self, date_str):
        self._check_date_format(date_str)
        db_path = self._get_db_path(date_str)
        if not os.path.exists(db_path):
            return []
        
        db = TinyDB(db_path)
        entries = db.all()
        db.close()
        return entries
