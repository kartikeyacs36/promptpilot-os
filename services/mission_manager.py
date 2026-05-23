from models.mission import Mission
from utils.json_storage import JSONStorage
from core.logger import setup_logger

logger = setup_logger()

class MissionManager:
    """
    Business logic layer for managing missions.
    Acts as the bridge between the CLI layer and Storage layer.
    """
    
    def __init__(self):
        self.storage = JSONStorage()
        self.filename = "missions.json"
        self.missions = self._load_missions()

    def _load_missions(self) -> list:
        """Loads Raw JSON dictionaries and converts them back to Mission objects (Rehydration)."""
        raw_data = self.storage.load(self.filename, default_val=[])
        missions_list = []
        for item in raw_data:
            m = Mission(item['title'], item['description'])
            # Override generated fields with saved fields
            m.id = item.get('id', m.id)
            m.status = item.get('status', m.status)
            m.focus_score = item.get('focus_score', m.focus_score)
            m.created_at = item.get('created_at', m.created_at)
            missions_list.append(m)
            
        logger.info(f"Loaded {len(missions_list)} missions from storage.")
        return missions_list

    def save_all(self):
        """Converts Mission objects back to dictionaries and saves them to JSON."""
        # This is a List Comprehension! A clean Pythonic way to transform lists.
        data_to_save = [m.to_dict() for m in self.missions]
        self.storage.save(self.filename, data_to_save)

    def add_mission(self, title: str, description: str) -> Mission:
        new_mission = Mission(title, description)
        self.missions.append(new_mission)
        self.save_all()
        logger.info(f"Added and saved new mission: {new_mission.id}")
        return new_mission

    def get_all_missions(self):
        return self.missions
