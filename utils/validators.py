def get_non_empty_string(prompt: str) -> str:
    """Prompts the user until a valid, non-empty string is provided."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("[!] Validation Error: Input cannot be empty. Please try again.")

def get_valid_menu_choice(prompt: str, valid_choices: list) -> str:
    """Prompts the user until a choice from the valid_choices list is made."""
    while True:
        choice = input(prompt).strip()
        if choice in valid_choices:
            return choice
        print(f"[!] Invalid Command. Please choose from: {', '.join(valid_choices)}")
