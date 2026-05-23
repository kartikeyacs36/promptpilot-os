from models.mission import Mission

class AnalyticsEngine:
    """
    Generates productivity intelligence using advanced Python features 
    like list and dictionary comprehensions.
    """
    
    @staticmethod
    def calculate_stats(missions: list[Mission]) -> dict:
        if not missions:
            return {"total_missions": 0}
            
        # --- List Comprehensions ---
        # Instead of writing a 4-line for loop, we filter in one line.
        active_missions = [m for m in missions if m.status == "ACTIVE"]
        focus_scores = [m.focus_score for m in active_missions]
        
        avg_focus = sum(focus_scores) / len(focus_scores) if focus_scores else 0
        
        # --- Dictionary Comprehension ---
        # Creates a map of {Title: Score} for a quick heat map overview.
        heat_map = {m.title: m.focus_score for m in active_missions}
        
        return {
            "total_missions": len(missions),
            "active_missions": len(active_missions),
            "average_focus": round(avg_focus, 1),
            "heat_map": heat_map
        }
