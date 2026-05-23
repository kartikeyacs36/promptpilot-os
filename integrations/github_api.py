import requests
from core.logger import setup_logger

logger = setup_logger()

class GitHubRadar:
    """Wrapper for the GitHub Public REST API."""
    
    BASE_URL = "https://api.github.com"
    
    @staticmethod
    def analyze_user(username: str) -> dict:
        """
        Fetches public GitHub profile data.
        Returns a dictionary of insights or an error message.
        """
        logger.info(f"Initiating GitHub Radar scan for user: {username}")
        
        # Best practice: Explicitly state what format we accept
        headers = {
            "Accept": "application/vnd.github.v3+json"
        }
        
        try:
            # 1. Execute the GET request
            user_url = f"{GitHubRadar.BASE_URL}/users/{username}"
            
            # We add a 5-second timeout. NEVER make an API call without a timeout!
            response = requests.get(user_url, headers=headers, timeout=5)
            
            # 2. Handle known API Error Codes (The ones we tested in Postman)
            if response.status_code == 404:
                logger.warning(f"GitHub user {username} not found.")
                return {"error": "User not found on GitHub."}
            elif response.status_code == 403:
                logger.warning("GitHub API rate limit exceeded.")
                return {"error": "API Rate limit exceeded. Try again later."}
                
            # Raise an exception for any other unexpected status codes (e.g., 500 Server Error)
            response.raise_for_status()
            
            # 3. Parse JSON Response
            user_data = response.json()
            
            # 4. Extract needed data safely using .get() to avoid KeyError
            insights = {
                "username": user_data.get("login"),
                "public_repos": user_data.get("public_repos", 0),
                "followers": user_data.get("followers", 0),
                "company": user_data.get("company", "Independent Developer"),
                "radar_summary": ""
            }
            
            # Generate a basic heuristic insight
            if insights["public_repos"] > 30:
                insights["radar_summary"] = "Highly active builder."
            elif insights["public_repos"] > 10:
                insights["radar_summary"] = "Consistent learner."
            else:
                insights["radar_summary"] = "Early-stage developer."
                
            logger.info(f"Radar scan successful for {username}")
            return insights

        except requests.exceptions.Timeout:
            logger.error("GitHub API Request timed out.")
            return {"error": "Connection to GitHub timed out."}
        except requests.exceptions.RequestException as e:
            # Catches DNS failures, connection resets, etc.
            logger.error(f"GitHub API Communication Error: {str(e)}", exc_info=True)
            return {"error": "Failed to communicate with GitHub."}
