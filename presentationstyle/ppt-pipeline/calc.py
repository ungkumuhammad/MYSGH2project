"""Every CALC figure used in a deck, with working. Run: python3 calc.py
Inputs carry their origin (DB = repo file, WEB = internet, TEAM = user input, ASSUMPTION = recorded in memory.md).
If an input is unknown the result is a GAP, not a guess (CLAUDE.md section 7).  EXAMPLE content: replace per deck.
"""
# Slide 2: current crackers vs theoretical minimum (inputs: MYSGH2project CLAUDE.md section 5, DB)
theory = 0.88                  # MWh per t NH3, theoretical minimum (DB)
current = (1.17, 1.76)         # MWh per t NH3, current crackers (DB)
print("== Slide 2: ratio of current cracker energy to theoretical minimum ==")
for c in current:
    print(f"{c} / {theory} = {c / theory:.2f}")
