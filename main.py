import sys
from core.logger import setup_logger
from utils.validators import get_valid_menu_choice, get_non_empty_string
from services.mission_manager import MissionManager
from services.analytics_engine import AnalyticsEngine
from integrations.github_api import GitHubRadar
from ai.debugging_advisor import AIDebugger

logger = setup_logger()
mission_manager = MissionManager()

def display_banner():
    print("=" * 60)
    print("🚀 PROMPTPILOT OS - Developer Mission Control")
    print("=" * 60)

def display_menu():
    print("\n--- COMMAND CENTER ---")
    print("1. Deploy New Mission")
    print("2. Scan Radar (View Missions)")
    print("3. System Analytics")
    print("4. GitHub Skill Radar")
    print("5. AI Debugging Advisor")
    print("6. Terminate System")
    
def create_mission():
    print("\n[+] INITIALIZING NEW MISSION...")
    title = get_non_empty_string("Enter Mission Title (e.g., 'Learn FastAPI'): ")
    desc = get_non_empty_string("Enter Mission Objective: ")
    
    try:
        new_mission = mission_manager.add_mission(title, desc)
        print(f"\n[SUCCESS] Mission '{new_mission.title}' saved! ID: {new_mission.id}")
    except Exception as e:
        logger.error("Failed to create mission.", exc_info=True)
        print("\n[ERROR] System failure. Check logs.")

def view_missions():
    print("\n[~] SCANNING RADAR FOR MISSIONS...")
    missions = mission_manager.get_all_missions()
    if not missions:
        print("  -> No missions found in storage.")
        return
        
    for m in missions:
        print("  -> " + m.display_summary())

def view_analytics():
    print("\n[~] CALCULATING PRODUCTIVITY INTELLIGENCE...")
    missions = mission_manager.get_all_missions()
    stats = AnalyticsEngine.calculate_stats(missions)
    
    print(f"Total Missions: {stats.get('total_missions', 0)}")
    if stats.get('total_missions', 0) > 0:
        print(f"Active Missions: {stats.get('active_missions', 0)}")
        print(f"Average Focus Score: {stats.get('average_focus', 0)}")
        
        if stats.get('heat_map'):
            print("\n--- FOCUS HEAT MAP ---")
            for title, score in stats['heat_map'].items():
                print(f"  {title}: {score} focus")

def github_radar():
    print("\n[+] INITIALIZING GITHUB RADAR...")
    username = get_non_empty_string("Enter GitHub Username to scan: ")
    print("  -> Transmitting request to GitHub API...")
    
    insights = GitHubRadar.analyze_user(username)
    
    if "error" in insights:
        print(f"\n[!] RADAR ALERT: {insights['error']}")
    else:
        print("\n--- RADAR REPORT ---")
        print(f"Target: {insights.get('username')}")
        print(f"Company: {insights.get('company')}")
        print(f"Public Repositories: {insights.get('public_repos')}")
        print(f"Followers: {insights.get('followers')}")
        print(f"AI Insight: {insights.get('radar_summary')}")
        print("--------------------")

def ai_advisor():
    print("\n[+] INITIALIZING AI DEBUGGING ADVISOR...")
    print("  (Note: Requires Ollama running locally with a model like 'llama3')")
    error_log = get_non_empty_string("Paste your Python error or stack trace: ")
    print("\n  -> Transmitting error to AI Engine... (Please wait)")
    
    advice = AIDebugger.analyze_error(error_log)
    
    print("\n--- AI ADVISOR REPORT ---")
    print(advice)
    print("-------------------------")

def main():
    logger.info("PromptPilot OS booting sequence initiated.")
    display_banner()
    
    while True:
        display_menu()
        choice = get_valid_menu_choice("Awaiting Command (1-6): ", ["1", "2", "3", "4", "5", "6"])
        
        if choice == "1":
            create_mission()
        elif choice == "2":
            view_missions()
        elif choice == "3":
            view_analytics()
        elif choice == "4":
            github_radar()
        elif choice == "5":
            ai_advisor()
        elif choice == "6":
            print("\nShutting down PromptPilot OS. All data secured. Goodbye. 🚀")
            logger.info("System shutdown initiated.")
            sys.exit(0)

if __name__ == "__main__":
    main()
