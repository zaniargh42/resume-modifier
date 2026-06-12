def get_user_approval(proposed_content):
    """Prompts the user for approval of the proposed changes."""
    print("\nProposed Augmented Skills Section:")
    print(proposed_content)
    print("\n" + "="*30)

    max_retries = 3
    for attempt in range(max_retries):
        user_input = input("Do you approve this updated Skills section? (yes/no): ").strip().lower()

        if user_input == "yes":
            print("Approved. Proceeding...")
            return True
        elif user_input == "no":
            print("Cancelled. No files were modified.")
            return False
        else:
            remaining = max_retries - attempt - 1
            if remaining > 0:
                print(f"Invalid input. Please enter 'yes' or 'no'. ({remaining} attempts remaining)")
            else:
                print("Max retries exceeded. Cancelled without modifications.")
                return False
    return False

if __name__ == "__main__":
    print(get_user_approval("Sample content"))
