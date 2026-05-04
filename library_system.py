from typing import Dict, List
import asyncio

# -----------------------------
# Library data store
# -----------------------------
catalogue: Dict[str, bool] = {
    "Data Science 101": True,
    "Intro to AI": True,
    "Web Development": True,
    "Networking Basics": True
}

# -----------------------------
# Async functions (simulate endpoints)
# -----------------------------
async def check_availability(title: str) -> str:
    """Check if a book is available"""
    if title in catalogue:
        status = "Available" if catalogue[title] else "Borrowed"
        return f"'{title}' is {status}."
    return f"'{title}' not found in catalogue."

async def issue_book(user: str, title: str) -> str:
    """Borrow a book"""
    if catalogue.get(title):
        catalogue[title] = False
        return f"{user} successfully borrowed '{title}'."
    return f"Sorry {user}, '{title}' is already borrowed."

async def receive_book(user: str, title: str) -> str:
    """Return a book"""
    if title in catalogue and not catalogue[title]:
        catalogue[title] = True
        return f"{user} returned '{title}'."
    return f"{user} cannot return '{title}' (not borrowed)."

async def show_catalogue() -> str:
    """Display all books"""
    return "\n".join([f"{title}: {'Available' if status else 'Borrowed'}"
                      for title, status in catalogue.items()])

# -----------------------------
# Main simulation
# -----------------------------
async def simulate_users() -> None:
    actions: List[asyncio.Task] = [
        issue_book("Mariama", "Data Science 101"),
        issue_book("John", "Data Science 101"),
        receive_book("Mariama", "Data Science 101"),
        check_availability("Intro to AI"),
        show_catalogue()
    ]

    results: List[str] = await asyncio.gather(*actions)
    for msg in results:
        print(msg)

# -----------------------------
# Run program
# -----------------------------
if __name__ == "__main__":
    asyncio.run(simulate_users())
