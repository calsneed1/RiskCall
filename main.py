# Grab Python's built-in 'random' tool bag so we can shuffle the scenario deck.
import random
# Reach into our local 'scenarios2.py' file and pull in the 'scenarios' list.
from scenarios import scenarios

from ai_generator import generate_ai_scenario

# Try generating 1 fresh AI Hard Mode scenario and adding it to your deck
try:
    print("Contacting AI Engine for a fresh Hard Mode OODA scenario...")
    ai_card = generate_ai_scenario()
    scenarios.append(ai_card)
    print("AI Scenario loaded into deck!\n")
except Exception as e:
    print(f"Running offline curated deck ({e})\n")


# Randomly reorder all 5 scenario cards in place so no round repeats.
random.shuffle(scenarios)
# Create a counter variable starting at 0 to track total correct answers.
score = 0
# Create a starting health variable set to 100% operational health.
health = 100
# Create a streak variable starting at 0 to count consecutive wins.
streak = 0
# Automatically count how many cards are in our deck (5) using len().
total_questions = len(scenarios)

# Print the top welcome banner and display starting 100% health.
print("====================================================")
print("   RISKCALL DOJO: OODA + 4-FILTER RBVM ASSESSMENT   ")
print(f"   STARTING OPERATIONAL HEALTH: {health}%             ")
print("====================================================")

# Outer loop: walk through all 5 cards one by one, numbering each round 1 to 5.
for round_num, scenario in enumerate(scenarios, start=1):
    # Print the live round number, remaining health %, and current streak.
    print(f"\n--- ROUND {round_num} OF {total_questions} | HEALTH: {health}% | STREAK: {streak}x ---")
    # Print the organization, CVE ID, CVSS score, Observe alert, and Orient pushback.
    print(f"Organization : {scenario['company']}")
    print(f"Vulnerability: {scenario['cve_id']} | Base CVSS: {scenario['cvss_score']}")
    print(f"[OBSERVE]    : {scenario['ooda_observe']}")
    print(f"[ORIENT]     : {scenario['ooda_orient_stakeholder']}\n")

    # Print header before listing multiple-choice options.
    print("Choose your RiskCall:")
    # Inner loop: pull each letter (A-D) and its text from 'choices' and print them.
    for letter, description in scenario["choices"].items():
        print(f"  [{letter}] {description}")

    # Pause for user input, strip stray spaces, and force uppercase ('b' -> 'B').
    user_choice = input("\n[DECIDE & ACT] Enter A, B, C, D, or E: ").strip().upper()

    # Print the post-mortem header after the user locks in their choice.
    print("\n=== OODA & 4-FILTER RBVM POST-MORTEM ===")
    # Inner loop: print all 4 hidden RBVM filters (Exposure, Exploit, Criticality, Controls).
    for filter_name, filter_detail in scenario["rbvm_4_filters"].items():
        print(f"  {filter_name}: {filter_detail}")
    # Print the winning explanation for this scenario.
    print(f"\nOptimal Call: {scenario['ooda_decide_act']}\n")

    # Check if the user's letter matches the locked 'correct_choice'.
    if user_choice == scenario["correct_choice"]:
        # Add 1 to total score and 1 to the active win streak.
        score += 1
        streak += 1
        # Build a bonus streak message only if the user has 2 or more wins in a row.
        streak_msg = f" | HOT STREAK: {streak}x!" if streak >= 2 else ""
        print(f"RESULT: CORRECT! Health intact ({health}%){streak_msg}")
    # Otherwise, check if they typed a valid letter (A-D) that was a distractor.
    elif user_choice in ["A", "B", "C", "D", "E"]:
        # Reset win streak back to 0 and subtract 25% from operational health.
        streak = 0
        health -= 25
        print(f"RESULT: MISSED! You picked [{user_choice}], optimal was [{scenario['correct_choice']}]. (-25% Health -> {health}%)")
    # Catch-all if they typed anything other than A, B, C, or D.
    else:
        streak = 0
        health -= 25
        print(f"RESULT: INVALID INPUT — Counted as missed. (-25% Health -> {health}%)")

    # Check if health dropped to 0% or below; if so, stop the loop early (Game Over).
    if health <= 0:
        print("\nCRITICAL BREACH / OUTAGE — Operational Health hit 0%. Simulation terminated!")
        break

# Print the final scoreboard once the loop finishes all 5 rounds (or breaks early).
print("\n====================================================")
# Use max(health, 0) so final health never prints as a negative number.
print(f"FINAL SCORE: {score}/{total_questions} | FINAL HEALTH: {max(health, 0)}%")

# Assign a final readiness rank based on both total score and surviving health.
if score == 5 and health == 100:
    print("RANK: PRINCIPAL RISK ANALYST — Flawless 100% Operational Health!")
elif score >= 3 and health > 0:
    print("RANK: SOLID OPERATIONAL ANALYST — Kept the business standing; review missed filters.")
else:
    print("RANK: JUNIOR TRIAGE — Focus on Exposure, Exploit Reality, Criticality, and Controls.")
print("====================================================")
