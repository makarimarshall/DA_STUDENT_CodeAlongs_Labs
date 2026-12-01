#!/usr/bin/env python3
"""Lab: Stress-Test Your Code: Timing & Efficiency
GitBook Quest 1.9: Lookups Matter

HOW TO RUN
    Open a terminal in this file's folder and run:
        python3 stress-test-timing-practice_STUDENT.py
    Or make it executable once:
        chmod +x stress-test-timing-practice_STUDENT.py
    and from then on run it directly:
        ./stress-test-timing-practice_STUDENT.py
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
    Commit this file (you may rename it stress-test-timing-practice.py) to your own data
    challenge repo, inside your Module 1 folder. Paste its direct GitHub URL
    into the LMS.
"""

# ===== Step 1: Generate Batches of Your Class at Three Sizes (10, 1,000, and 100,000) =====
# Any class works: your own from Day 15's lab, a new one, or the sample
# LibraryTool on today's slides.

import random  # Python's built-in module for random values

# TODO: paste your class here (or the sample LibraryTool from the slides)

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


def make_batch(size):
    # TODO: make an empty list called batch
    # TODO: loop `size` times with: for i in range(size):
    # TODO: inside the loop, create one object and append it to batch
    # TODO: give each object a unique name, e.g. f"Tool{i}"
    # TODO: use random.randint(0, 5) for any number attribute
    # TODO: after the loop, return batch
    batch = []
    for i in range(size):
        tool = LendingTool(
            f"Tool{i}",
            bool(random.randint(0, 1))
        )
        batch.append(tool)
    return batch


# TODO: small_batch = make_batch(10)
# TODO: make medium_batch (1,000) and large_batch (100,000) the same way
# TODO: print len() of all three batches to check their sizes

# My class has no numeric quantity attribute.
# I vary requires_check instead and give every object a unique name.
random.seed(42)

small_batch = make_batch(10)
medium_batch = make_batch(1_000)
large_batch = make_batch(100_000)

print(
    "Batch sizes:",
    len(small_batch),
    len(medium_batch),
    len(large_batch)
)

assert len(small_batch) == 10
assert len(medium_batch) == 1_000
assert len(large_batch) == 100_000
assert small_batch[0] is not small_batch[1]

# ===== Step 2: Write Two Searches Over That Batch - a Linear Scan and a Dict Lookup - and Confirm They Agree =====
# Same two functions Day 16's lecture wrote over SupplyItem - now over your
# own class and a much bigger batch.

def find_by_name_linear(batch, name):
    # TODO: loop over batch, one object at a time
    # TODO: if the object's name equals name, return the object
    # TODO: after the loop, return None (nothing matched)
    for tool in batch:
        if tool.tool_name == name:
            return tool
    return None


def build_lookup(batch):
    # TODO: return a dict: {obj.name: obj for obj in batch}
    # TODO: (use your class's real name attribute, e.g. tool_name)
    return {tool.tool_name: tool for tool in batch}


# TODO: lookup = build_lookup(large_batch)
# TODO: pick a name you know is in large_batch, like "Tool99999"
# TODO: print what find_by_name_linear returns for that name
# TODO: print what lookup.get() returns for the same name
# TODO: check both printed lines show the same object

lookup = build_lookup(large_batch)
target = "Tool99999"

linear_result = find_by_name_linear(large_batch, target)
dict_result = lookup.get(target)

print("Linear result:", linear_result)
print("Dictionary result:", dict_result)
print("Same object:", linear_result is dict_result)

assert linear_result is large_batch[-1]
assert linear_result is dict_result

assert find_by_name_linear(large_batch, "NotThere") is None
assert lookup.get("NotThere") is None

assert find_by_name_linear([], "NotThere") is None
assert build_lookup([]).get("NotThere") is None

print("Both searches agree and handle missing names and empty batches.")

# ===== Step 3: Put a Stopwatch on Both Searches at All Three Sizes and Record the Numbers =====
# Predict the pattern before running: which column should grow as size
# grows, and which should stay roughly flat?

import time  # Python's built-in module; time.perf_counter() is new

# TODO: predict first: which time grows with size? Write it here:
# Prediction:
# Linear search time should increase as input size grows.
# Dictionary lookup time should stay roughly flat, with some timing noise.

# TODO: make a list of (size, batch) pairs for your three batches
# TODO: loop over that list: for size, batch in pairs:
# TODO:   lookup = build_lookup(batch)
# TODO:   start = time.perf_counter()
# TODO:   run find_by_name_linear(batch, "NotThere")
# TODO:   linear_time = time.perf_counter() - start
# TODO:   time lookup.get("NotThere") the same way, as dict_time
# TODO:   print(size, linear_time, dict_time)
# TODO: search for "NotThere" on purpose: a missing name is the worst case
# TODO: 1.5e-06 in your output means 0.0000015 seconds

pairs = [
    (10, small_batch),
    (1_000, medium_batch),
    (100_000, large_batch),
]

repeats = 100
timing_results = []

print("\nTimes are in seconds.")
print("Search times are averages across 100 searches.")
print("Size | dictionary build | linear per search | dictionary per search")

for size, batch in pairs:
    start = time.perf_counter()
    lookup = build_lookup(batch)
    build_time = time.perf_counter() - start

    start = time.perf_counter()
    for _ in range(repeats):
        find_by_name_linear(batch, "NotThere")
    linear_time = (time.perf_counter() - start) / repeats

    start = time.perf_counter()
    for _ in range(repeats):
        lookup.get("NotThere")
    dict_time = (time.perf_counter() - start) / repeats

    timing_results.append((size, build_time, linear_time, dict_time))

    print(
        f"{size} | {build_time:.9f} | "
        f"{linear_time:.9f} | {dict_time:.9f}"
    )

# ===== Step 4: Answer Your Manager's Question in One Sentence, in Big-O Terms =====

# Your answer:
# Pending my measured results: I will connect the change in linear-search
# time to O(n) and dictionary-lookup time to O(1) average-case.

# ===== Step 5: Optional Stretch: Ask an AI How to Speed Up Your Linear Scan, Then Make It Prove It =====
# Stretch work only - beyond the core lab budget. Take it if you finish
# Steps 1-4 early. Same 'verify before trusting' habit from Module 0's
# AI-literacy lesson, now applied to a code-optimization claim instead of a
# chatbot fact claim.

# Your answer:
# Optional stretch not attempted.
#

# ----- Share Out -----
# Last 15 minutes, back together as a class. Bring:
#
# Bring your numbers, not a summary of them. Specifically:
# - Your timings at each batch size, for both searches. Everyone tested a
#   different class on a different laptop, so the raw numbers won't match -
#   put yours up anyway.
# - Which column changed as the batch grew, and which one didn't. - The
#   batch size where the difference stopped being something you had to
#   squint at.
# - Whether anything surprised you. A linear scan that looked suspiciously
#   flat is worth raising - say what you found out was going on.
# - If you tried the AI stretch: what it claimed, and whether your own
#   timings actually backed it up. "It was wrong" is a good answer if you
#   can show the number that proves it.
#
# Be ready for "why does that happen?" - the timings are evidence, and the
# explanation is what's being assessed.
#
# Be ready to answer "why did you do it that way?"

# Your notes for the share out:
# I used my LendingTool class from the previous lab.
# Every generated object has a unique tool_name.
# Linear search checks objects one at a time.
# Dictionary lookup uses tool_name as a key to retrieve the object.
# I searched for "NotThere" so linear search must check the entire batch.
# I averaged 100 searches to reduce timing noise.
# Building the dictionary is measured separately and takes O(n) time.
# The dictionary also needs O(n) additional storage for its index.
# O(1) average-case does not mean identical timing on every run.
# These timings include loop overhead and are not exact operation counts.
# I will add my actual timing results and observations after running.
# AI helped draft the code; I will run it and review how each part works.