"""Clinic report Week 4 lab (CPE325.23).
Style: procedural (step by step using loops and selection)
"""

def total_patients(days):
    # TODO: Uses repetition (for loop) to sum patients
    total = 0
    for count in days:
        total += count
    return total

def average_patients(days):
    # TODO: Uses sequence and selection to handle empty list safely
    if len(days) == 0:
        return 0
    total = total_patients(days)
    return total / len(days)

def zero_days(days):
    # TODO: Uses repetition (loop) + selection (if statement)
    zeros = 0
    for count in days:
        if count == 0:
            zeros += 1
    return zeros

if __name__ == "__main__":
    sample = [12, 15, 0, 14, 18, 0, 16]
    print("input:", sample)
    print("total:", total_patients(sample))
    print("average:", average_patients(sample))
    print("zero days:", zero_days(sample)) 