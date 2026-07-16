"""
Clue-Based Guessing Game
=========================
Reads clue files from the 'clues' directory and presents progressive hints
to the player. The player tries to guess the answer with as few clues as possible.
"""

import os
import random


def load_clue_file(filepath):
    with open(filepath, "r") as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]
    answer_line = lines[0]
    if not answer_line.startswith("# Answer:"):
        raise ValueError(f"Invalid format in {filepath}. First line must be '# Answer: <answer>'")
    answer = answer_line.replace("# Answer:", "").strip()
    clues = lines[1:]
    return answer, clues


def load_all_clues(clues_directory):
    puzzles = []
    if not os.path.isdir(clues_directory):
        print(f"Error: Clues directory '{clues_directory}' not found.")
        return puzzles
    for filename in os.listdir(clues_directory):
        if filename.endswith(".txt"):
            filepath = os.path.join(clues_directory, filename)
            try:
                answer, clues = load_clue_file(filepath)
                category = filename.replace(".txt", "").capitalize()
                puzzles.append({"category": category, "answer": answer, "clues": clues})
            except (ValueError, IOError) as e:
                print(f"Warning: Could not load '{filename}': {e}")
    return puzzles


def calculate_score(clue_number, total_clues):
    return max(1, total_clues - clue_number + 1)


def play_round(puzzle):
    category = puzzle["category"]
    answer = puzzle["answer"]
    clues = puzzle["clues"]
    total_clues = len(clues)

    print(f"\n{'='*50}")
    print(f"  Category: {category}")
    print(f"  You have {total_clues} clues. Guess with fewer for more points!")
    print(f"{'='*50}")

    for i, clue in enumerate(clues, 1):
        print(f"\n  Clue {i}/{total_clues}: {clue}\n")
        while True:
            choice = input("  [G]uess / [N]ext clue / [S]kip? ").strip().lower()
            if choice == "g":
                guess = input("  Your guess: ").strip()
                if guess.lower() == answer.lower():
                    points = calculate_score(i, total_clues)
                    print(f"\n  CORRECT! The answer is: {answer}")
                    print(f"  You earned {points} point(s)! (Guessed on clue {i}/{total_clues})")
                    return points
                else:
                    print(f"  Sorry, '{guess}' is not correct.")
            elif choice == "n":
                break
            elif choice == "s":
                print(f"\n  Skipped! The answer was: {answer}")
                return 0
            else:
                print("  Please enter G, N, or S.")

    print(f"\n  No more clues! Last chance to guess.")
    guess = input("  Your final guess: ").strip()
    if guess.lower() == answer.lower():
        print(f"\n  CORRECT! The answer is: {answer}")
        return 1
    else:
        print(f"\n  Sorry! The answer was: {answer}")
        return 0


def display_final_score(total_score, rounds_played, rounds_correct):
    print(f"\n{'='*50}")
    print(f"  GAME OVER!")
    print(f"{'='*50}")
    print(f"  Rounds played:  {rounds_played}")
    print(f"  Rounds correct: {rounds_correct}/{rounds_played}")
    print(f"  Total score:    {total_score} points")
    if rounds_played > 0:
        percentage = (rounds_correct / rounds_played) * 100
        print(f"  Accuracy:       {percentage:.0f}%")
    print()


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    clues_dir = os.path.join(script_dir, "clues")

    print("\n" + "=" * 52)
    print("          CLUE-BASED GUESSING GAME")
    print("=" * 52)
    print("  I'll give you clues one at a time.")
    print("  Guess with fewer clues for more points!")
    print()
    print("  Commands:")
    print("    [G] - Make a guess")
    print("    [N] - Get the next clue")
    print("    [S] - Skip this puzzle")
    print("=" * 52)

    puzzles = load_all_clues(clues_dir)
    if not puzzles:
        print("\nNo clue files found! Add .txt files to the 'clues' directory.")
        return

    print(f"\n  Loaded {len(puzzles)} puzzle(s).")
    random.shuffle(puzzles)

    total_score = 0
    rounds_played = 0
    rounds_correct = 0

    for puzzle in puzzles:
        points = play_round(puzzle)
        rounds_played += 1
        total_score += points
        if points > 0:
            rounds_correct += 1
        if puzzle != puzzles[-1]:
            if input("\n  Continue to next puzzle? [Y/N]: ").strip().lower() != "y":
                break

    display_final_score(total_score, rounds_played, rounds_correct)


if __name__ == "__main__":
    main()
