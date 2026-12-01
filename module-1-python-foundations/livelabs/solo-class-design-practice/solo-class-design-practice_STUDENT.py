#!/usr/bin/env python3
"""Lab: Solo Class Design Rep
GitBook Quest 1.8: Meet the Objects

HOW TO RUN
    Open a terminal in this file's folder and run:
        python3 solo-class-design-practice_STUDENT.py
    Or make it executable once:
        chmod +x solo-class-design-practice_STUDENT.py
    and from then on run it directly:
        ./solo-class-design-practice_STUDENT.py
    The first line, #!/usr/bin/env python3 (the "shebang"), is what
    makes ./ work. python3 <file> ignores it as a comment.

ANSWER EVERYTHING IN THIS FILE
    - Code goes under each step's banner.
    - Written answers go in # comments under each "# Your answer:"
      line.
    - Run the file after every change. It runs top to bottom, so a
      later step can use anything an earlier step made.

HINTS live in the worksheet (LiveLabOverview&Steps.md), collapsed
under each step. Open one only when you are stuck.

SUBMIT
    Commit this file (you may rename it solo-class-design-practice.py) to your own data
    challenge repo, inside your Module 1 folder. Paste its direct GitHub URL
    into the LMS.
"""

# ===== Step 1: Read the Stakeholder Need =====
# A new stakeholder need. Not the board-game or office-supply domain from
# lecture, and not one of the project's own 4 scenarios.

# Your answer:
# The coordinator needs to identify tools, see how many are ready to borrow,
# and know which tools need a safety check after use.
# I will represent each physical tool as its own object.

# ===== Step 2: Decide Your Attributes, Each With a Reason From the Scenario =====

# Your answer:
# tool_name: identifies "what the tool is."
# requires_check: represents the rule that power tools need inspection
# after every use, while most other tools do not.
# on_loan: tracks whether a neighbor currently has the tool, which affects
# "how many are free to borrow right now."
# check_pending: tracks whether this tool currently needs its safety check
# "before it goes out again."
# Assumption: tools start at the center, inspected and ready to borrow.
# Each object represents one tool, so its available count is either 0 or 1.

# ===== Step 3: Write __init__ and a Method, From Scratch =====
# There is no single correct design here. Your class name, your attribute
# names and your method can all differ from everyone else's and still be
# right. The test is whether each one traces back to the stakeholder
# paragraph.

# TODO: Write __init__ and a Method, From Scratch

class LendingTool:
    """Track one physical tool's borrowing and inspection state."""

    def __init__(self, tool_name, requires_check):
        self.tool_name = tool_name
        self.requires_check = requires_check
        self.on_loan = False
        self.check_pending = False

    def available_count(self):
        """Return 1 if this tool can be borrowed, otherwise 0."""
        if self.on_loan or self.check_pending:
            return 0
        return 1

    def borrow(self):
        """Lend the tool only when it is available."""
        if self.available_count() == 0:
            return False
        self.on_loan = True
        return True

    def return_tool(self):
        """Record a return and flag any required safety inspection."""
        if not self.on_loan:
            return False
        self.on_loan = False
        self.check_pending = self.requires_check
        return True

    def inspect(self):
        """Clear a pending inspection after a completed safety check."""
        if self.on_loan or not self.check_pending:
            return False
        self.check_pending = False
        return True


# ===== Step 4: Instantiate 2+ Objects, Confirm Independent Storage =====
# The same proof Day 13's lecture asked for, now on a class you designed
# yourself. Predict what each print() will show before you run it.

# TODO: Instantiate 2+ Objects, Confirm Independent Storage

drill = LendingTool("Drill", True)
ladder = LendingTool("Ladder", False)

# Prediction: both tools start available.
print("Starting availability:", drill.available_count(), ladder.available_count())
# Expected: Starting availability: 1 1

# Prediction: borrowing the drill does not change the ladder.
print("Borrow drill:", drill.borrow())
print("After borrowing:", drill.available_count(), ladder.available_count())
# Expected: Borrow drill: True
# Expected: After borrowing: 0 1

# Prediction: an already borrowed drill cannot be borrowed again.
print("Borrow drill again:", drill.borrow())
# Expected: Borrow drill again: False

# Prediction: returning the drill triggers its inspection requirement.
print("Return drill:", drill.return_tool())
print("Drill check pending:", drill.check_pending)
print("Borrow before inspection:", drill.borrow())
# Expected: Return drill: True
# Expected: Drill check pending: True
# Expected: Borrow before inspection: False

# Prediction: inspecting the returned drill makes it available.
print("Inspect drill:", drill.inspect())
print("Drill availability:", drill.available_count())
# Expected: Inspect drill: True
# Expected: Drill availability: 1

# Prediction: the ladder does not require a check after returning.
ladder.borrow()
ladder.return_tool()
print("Ladder check pending:", ladder.check_pending)
print("Ladder availability:", ladder.available_count())
# Expected: Ladder check pending: False
# Expected: Ladder availability: 1

# These assertions verify independent state and the inspection rule.
assert drill is not ladder

drill.borrow()
assert drill.on_loan is True
assert ladder.on_loan is False
assert ladder.available_count() == 1

drill.return_tool()
assert drill.check_pending is True
assert drill.available_count() == 0
assert ladder.check_pending is False

drill.inspect()
assert drill.available_count() == 1

print("All checks passed.")


# ===== Step 5: Justify Your Design Choice in 2-3 Sentences =====

# Your answer:
# I chose tool_name to identify each tool and on_loan to track whether it
# is currently borrowed.
# requires_check stores the inspection rule, while check_pending records
# whether a returned tool still needs that inspection.
# My methods track borrowing, returns, and completed inspections so the
# coordinator can check availability without lending an unchecked tool.

# ----- Share Out -----
# Last 15 minutes, back together as a class. Bring:
#
# Come ready to show your class and defend it. Specifically:
# - The attribute list you chose, and for each one, the phrase in the
#   coordinator's request it came from. If you can't point at a phrase for
#   an attribute, say so - that's a real finding, not a failure.
# - One attribute you considered and rejected, and why. - Your method: what
#   question does it answer, and why would the coordinator reach for it
#   first?
# - Anything you got stuck on. Designing from a paragraph with nobody to
#   check against is genuinely hard, and naming where it was hard is worth
#   more to the room than a tidy answer.
#
# Expect to be asked "why that attribute and not another?" - there is no
# single right list here, so the reasoning IS the answer.
#
# Be ready to answer "why did you do it that way?"

# Your notes for the share out:
# My class is LendingTool. The drill and ladder are separate instances,
# and changing the drill's attributes does not change the ladder.
# I considered color but rejected it because the coordinator did not ask
# for it and it does not help determine availability or safety.
# available_count answers whether this particular tool is ready to borrow.
# borrow, return_tool, and inspect support the borrowing and safety workflow.
# I separated requires_check from check_pending because needing inspections
# after use is different from currently waiting for an inspection.
# To count several tools, I could sum available_count() across their objects.
# A limitation is that inspect() records a completed check; the software
# cannot physically inspect the tool.
# AI helped draft this design. I still need to run it and compare the
# actual output with the predictions before claiming it works.