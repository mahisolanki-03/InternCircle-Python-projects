#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import random
import os

def number_guessing_game():
    print("\n--- Number Guessing Game (1 to 50) ---")
    secret_number = random.randint(1, 50)
    attempts = 0

    while True:
        try:
            guess = int(input("Apna guess enter karein (1-50): "))
            attempts += 1

            if guess < 1 or guess > 50:
                print("Kripya 1 se 50 ke beech ka number daalein.")
            elif guess < secret_number:
                print("Too low! Thoda bada number try karein.")
            elif guess > secret_number:
                print("Too high! Thoda chhota number try karein.")
            else:
                print(f"Badhai ho! Aapne {attempts} attempts me sahi number ({secret_number}) guess kar liya!")
                break
        except ValueError:
            print("Invalid input! Sirf number enter karein.")

def word_counter():
    print("\n--- File-Based Word Counter ---")
    filename = "sample_text.txt"

    # Agar file pehle se nahi hai to ek sample file bana dega
    if not os.path.exists(filename):
        with open(filename, "w") as f:
            f.write("Hello! Welcome to InternCircle Python Programming Internship.\n")
            f.write("This is a sample text file to test our word counter project.\n")
            f.write("Python makes file handling and automation very easy.")
        print(f"Ek sample file '{filename}' bana di gayi hai.")

    choice = input(f"Kya aap '{filename}' check karna chahte hain ya apni file ka naam denge? (1: Default / 2: Custom): ")
    if choice == '2':
        filename = input("Apni .txt file ka naam enter karein (jaise notes.txt): ")

    try:
        with open(filename, "r") as file:
            content = file.read()
            lines = content.splitlines()
            words = content.split()
            characters = len(content)

            print(f"\nFile '{filename}' ka Result:")
            print(f"- Total Lines: {len(lines)}")
            print(f"- Total Words: {len(words)}")
            print(f"- Total Characters: {characters}")
    except FileNotFoundError:
        print(f"Error: '{filename}' naam ki koi file nahi mili!")

def main():
    while True:
        print("\n=========================================")
        print("  Number Guessing Game & Word Counter    ")
        print("=========================================")
        print("1. Play Number Guessing Game")
        print("2. File-Based Word Counter")
        print("3. Exit")

        choice = input("Apna option chunein (1-3): ")

        if choice == '1':
            number_guessing_game()
        elif choice == '2':
            word_counter()
        elif choice == '3':
            print("Program band ho raha hai. Dhanyavaad!")
            break
        else:
            print("Galat option! Kripya 1, 2, ya 3 chunein.")

if __name__ == "__main__":
    main()

