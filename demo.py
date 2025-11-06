"""
demo.py
-------
Demonstration script for the SimpleImageGen library.

This script shows how to use the SimpleImageGen class to generate images
from text prompts. It includes a simple command-line menu, logging,
and multiple helper functions to make the file longer and more "project-like."
"""

import sys
import time
from simple_image_gen import SimpleImageGen, explain_usage

# ---------------------------------------------------------------------------
# Utility functions
# ---------------------------------------------------------------------------

def log(message: str):
    """
    Print a message with a timestamp.
    """
    now = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{now}] {message}")

def separator():
    """
    Print a separator line.
    """
    print("-" * 60)

def pause():
    """
    Pause for dramatic effect.
    """
    time.sleep(1)

# ---------------------------------------------------------------------------
# Demo functions
# ---------------------------------------------------------------------------

def run_basic_demo():
    """
    Run a basic demo with a few hardcoded prompts.
    """
    separator()
    log("Running basic demo...")
    gen = SimpleImageGen(device="cpu")

    prompts = [
        "A futuristic city floating in the clouds",
        "A cat wearing sunglasses and riding a skateboard",
        "A magical forest with glowing mushrooms",
    ]

    for i, prompt in enumerate(prompts, start=1):
        filename = f"demo_{i}.png"
        log(f"Generating: {prompt}")
        gen.generate(prompt, filename)
        log(f"Saved to {filename}")
        pause()

def run_custom_prompt():
    """
    Ask the user for a custom prompt and generate an image.
    """
    separator()
    log("Custom prompt mode")
    prompt = input("Enter your prompt: ")
    filename = input("Enter filename (e.g., my_image.png): ")
    gen = SimpleImageGen(device="cpu")
    gen.generate(prompt, filename)
    log(f"Image saved as {filename}")

def run_usage_info():
    """
    Show usage instructions from the library.
    """
    separator()
    explain_usage()

# ---------------------------------------------------------------------------
# Menu system
# ---------------------------------------------------------------------------

def show_menu():
    """
    Display the main menu.
    """
    separator()
    print("SimpleImageGen Demo Menu")
    print("1. Run basic demo")
    print("2. Enter a custom prompt")
    print("3. Show usage info")
    print("4. Exit")
    separator()

def handle_choice(choice: str):
    """
    Handle the user's menu choice.
    """
    if choice == "1":
        run_basic_demo()
    elif choice == "2":
        run_custom_prompt()
    elif choice == "3":
        run_usage_info()
    elif choice == "4":
        log("Exiting demo. Goodbye!")
        sys.exit(0)
    else:
        log("Invalid choice. Please try again.")

# ---------------------------------------------------------------------------
# Padding with extra functions to make the file longer
# ---------------------------------------------------------------------------

def placeholder_function_1(): return None
def placeholder_function_2(): return None
def placeholder_function_3(): return None
def placeholder_function_4(): return None
def placeholder_function_5(): return None
def placeholder_function_6(): return None
def placeholder_function_7(): return None
def placeholder_function_8(): return None
def placeholder_function_9(): return None
def placeholder_function_10(): return None


def placeholder_function_200(): return None

# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def main():
    """
    Main entry point for the demo.
    """
    log("Welcome to the SimpleImageGen demo!")
    while True:
        show_menu()
        choice = input("Enter your choice: ")
        handle_choice(choice)
        pause()

if __name__ == "__main__":
    main()
