# Limkokwing Library System (Async Simulation)

This project demonstrates a simple library system using Python's asynchronous programming (`async`/`await`).
It simulates multiple users borrowing and returning books concurrently without using FastAPI.

## Features
- Check book availability
- Borrow and return books
- Display full catalogue
- Demonstrate concurrency with asyncio

## How It Works
Each function acts like an API endpoint:
- `check_availability(title)` → GET /books/{title}
- `issue_book(user, title)` → POST /borrow
- `receive_book(user, title)` → POST /return
- `show_catalogue()` → GET /books

## How to Run
1. Clone the repository.
2. Open the folder in VS Code.
3. Run: `python library_system.py`
4. Observe concurrent actions in the terminal.

## Requirements
- Python 3.10+
- No external libraries required.

## Author
Student Name: [Memunatu Kamara]
Class: BIT1202
ID NO.: 905004624
Module: PROG315 – Object-Oriented Programming 2
Lecturer: Amandus Benjamin Coker
