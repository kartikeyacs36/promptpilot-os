import uuid
from datetime import datetime

class Mission:
    """
    Object-Oriented representation of a Developer Mission.
    Encapsulates the properties and behaviors of a mission.
    """
    
    def __init__(self, title: str, description: str):
        # Generate an 8-character unique identifier
        self.id = str(uuid.uuid4())[:8] 
        self.title = title
        self.description = description
        self.status = "ACTIVE"
        self.focus_score = 100
        self.created_at = datetime.now().isoformat()
        
    def to_dict(self):
        """Converts the object to a dictionary for future JSON storage."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "focus_score": self.focus_score,
            "created_at": self.created_at
        }
        
    def display_summary(self):
        """Returns a formatted string for CLI display."""
        return f"[{self.id}] {self.title} - Status: {self.status} (Focus: {self.focus_score})"
