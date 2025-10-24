"""
Smart Student Portfolio Analyzer
Author: Agnibesh Maity
Version: 1.0
"""

import random
import time
import matplotlib.pyplot as plt
from colorama import Fore, Style, init

init(autoreset=True)

# --- Aesthetic header ---
def title_banner():
    print(Fore.CYAN + "=" * 70)
    print(Fore.MAGENTA + Style.BRIGHT + "⚡ SMART STUDENT PORTFOLIO ANALYZER ⚡".center(70))
    print(Fore.CYAN + "=" * 70 + "\n")

# --- Portfolio class ---
class Portfolio:
    def __init__(self, name, skills, projects, achievements):
        self.name = name
        self.skills = skills
        self.projects = projects
        self.achievements = achievements

    def analyze(self):
        score = (
            len(self.skills) * 8
            + len(self.projects) * 10
            + len(self.achievements) * 12
            + random.randint(5, 15)
        )
        score = min(score, 100)
        return score

    def visualize(self, score):
        labels = ['Skills', 'Projects', 'Achievements']
        values = [len(self.skills), len(self.projects), len(self.achievements)]
        plt.figure(figsize=(6, 4))
        plt.bar(labels, values, color=['#00C6FF', '#F72585', '#3A0CA3'])
        plt.title(f"{self.name}'s Portfolio Overview", fontsize=14, fontweight='bold')
        plt.ylabel("Count")
        plt.grid(axis='y', linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.show()

# --- Main function ---
def main():
    title_banner()
    name = input(Fore.YELLOW + "Enter your name: ")

    print(Fore.GREEN + "\nEnter your skills (comma separated): ")
    skills = [s.strip().title() for s in input().split(",")]

    print(Fore.GREEN + "\nEnter your projects (comma separated): ")
    projects = [p.strip().title() for p in input().split(",")]

    print(Fore.GREEN + "\nEnter your achievements (comma separated): ")
    achievements = [a.strip().title() for a in input().split(",")]

    portfolio = Portfolio(name, skills, projects, achievements)
    print(Fore.CYAN + "\nAnalyzing your portfolio...\n")
    time.sleep(1.5)

    score = portfolio.analyze()
    portfolio.visualize(score)

    print(Fore.MAGENTA + f"\n🔥 {name}'s Portfolio Strength Score: {score}/100 🔥")

    if score > 85:
        print(Fore.GREEN + "🏆 Excellent portfolio! You stand out brilliantly.")
    elif score > 65:
        print(Fore.BLUE + "💪 Good job! Add more impactful projects.")
    else:
        print(Fore.RED + "🚀 Needs improvement! Build more real-world projects.")

    print(Fore.CYAN + "\n✨ Keep building. Keep growing. ✨\n")

# --- Run ---
if __name__ == "__main__":
    main()
