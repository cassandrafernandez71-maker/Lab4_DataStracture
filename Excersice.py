from collections import defaultdict, Counter, deque

# ==========================================
# 1. STUDENT SETTINGS (FILL THESE IN)
# ==========================================
SEED_NUM = 8 # Replace with the last digit of your student number
STUDENT_MAJOR = "BSECE"
FAVORITE_ARTIST = "THE RIDLEYS"
LOCAL_HAZARD = "FLOOD"
CONTROL_NUM = max(3, SEED_NUM)

print(f"--- SETUP DATA ---")
print(f"CONTROL_NUM: {CONTROL_NUM}")
print(f"STUDENT_MAJOR: {STUDENT_MAJOR}\n")

# ==========================================
# EXERCISE 1: DATA AGGREGATOR
# ==========================================
stream = [
    ("TUP Manila", "BSECE"),
    ("TUP Taguig", f"BSME_v{CONTROL_NUM}"),
    ("TUP Manila", f"BSME_v{CONTROL_NUM}"),
    ("TUP Manila", "BSECE"),
    ("TUP Visayas", STUDENT_MAJOR),
    ("TUP Taguig", "BSECE"),
    ("TUP Manila", "BSECE")
]

# Data Expansion
for i in range(CONTROL_NUM + 3):
    stream.append(("TUP Manila", f"CUSTOM_PROG_{i}"))

campus_data = defaultdict(list)
for campus, program in stream:
    campus_data[campus].append(program)

manila_counts = Counter(campus_data["TUP Manila"])
top_manila = manila_counts.most_common(1)[0]

print(f"--- EXERCISE 1 RESULTS ---")
print(f"Expanded Stream Length: {len(stream)}")
print(f"Total Applications Manila: {len(campus_data['TUP Manila'])}")
print(f"Top Program Manila: {top_manila[0]}")
print(f"Exact Frequency: {top_manila[1]}\n")

# ==========================================
# EXERCISE 2: JACCARD SIMILARITY
# ==========================================
festival = {"Ben&Ben", "SB19", "Bini", "Eraserheads", FAVORITE_ARTIST, "Zild", f"Indie Artist {CONTROL_NUM}"}
user_a = {"Ben&Ben", "Bini", "Maki", "Dionela", FAVORITE_ARTIST}
user_b = {"SB19", "Eraserheads", "Zild", f"Indie Artist {CONTROL_NUM}", "Parokya ni Edgar"}

# Data Expansion
for i in range(CONTROL_NUM):
    festival.add(f"NewArtist_{i}")

def calculate_jaccard(set_user, set_fest):
    intersect = set_user.intersection(set_fest)
    union = set_user.union(set_fest)
    similarity = (len(intersect) / len(union)) * 100
    return similarity, len(intersect), len(union)

sim_a, int_a, uni_a = calculate_jaccard(user_a, festival)
sim_b, _, _ = calculate_jaccard(user_b, festival)
dealbreakers = user_a.difference(festival)

print(f"--- EXERCISE 2 RESULTS ---")
print(f"Total Artists in Festival: {len(festival)}")
print(f"Length of Intersection (A): {int_a}")
print(f"Length of Union (A): {uni_a}")
print(f"User A Jaccard Similarity: {sim_a:.2f}%")
print(f"User B Jaccard Similarity: {sim_b:.2f}%")
print(f"User A Dealbreaker Artists: {dealbreakers}\n")

# ==========================================
# EXERCISE 3: SLIDING WINDOW
# ==========================================
burst = [
    (CONTROL_NUM, "WEATHER"),
    (CONTROL_NUM + 1, "TRAFFIC"),
    (CONTROL_NUM + 2, "WEATHER"),
    (CONTROL_NUM + 3, "WEATHER"),
    (CONTROL_NUM + 4, LOCAL_HAZARD),
    (CONTROL_NUM + 5, "WEATHER"),
    (CONTROL_NUM + 6, "TRAFFIC")
]

# Data Expansion
last_ts = burst[-1][0]
for i in range(1, CONTROL_NUM + 3):
    burst.append((last_ts + i, "WEATHER" if i % 2 == 0 else LOCAL_HAZARD))

window = deque(maxlen=5)
for alert in burst:
    current_cats = [a[1] for a in window]
    if Counter(current_cats)[alert[1]] < 2:
        window.append(alert)

print(f"--- EXERCISE 3 RESULTS ---")
print(f"Total Burst Size: {len(burst)}")
print(f"Final Deque Length: {len(window)}")
print(f"Final Sum of Timestamps: {sum(a[0] for a in window)}")
print(f"Exact Final Deque Output: {list(window)}")