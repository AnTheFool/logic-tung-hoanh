# Sequence of arithmetic progression
import random

def create_sequence(d, start, length = 30):
    return [start + i * d for i in range(length)]

def insert_missing(sequence):
    """
    After generating the sequence, insert missing values
    """
    if len(sequence) < 3:
        raise ValueError("Sequence must have at least 3 elements")
    idx = random.randint(1, len(sequence) - 2)
    missing = sequence[idx]
    sequence[idx] = '?'
    return sequence, missing, idx

def gen_progression(difficulty, length):
    """
    Generate a sequence of arithmetic progression
    """
    # Determine the step, start and slice_start depending on difficulty
    if difficulty == 'hard':
        # Big numbers and hard for reasoning
        if random.choice([True, False]):
            # Mode 1
            d = random.randint(100, 500)
            start = random.randint(1, 5)
            min_off, max_off = 0, 10
        else:
            # Mode 2
            while True:
                d = random.randint(500, 1000)
                if all(d % p != 0 for p in [2,3,5,7,11,13,17,19]):
                    break
            start = random.randint(1, 10)
            min_off, max_off = 0, 10

    elif difficulty == 'medium':
        d = random.randint(50, 100)
        start = random.randint(1, 10)
        min_off, max_off = 0, 10
    
    else:
        d = random.randint(25, 75)
        start = random.randint(1, 10)
        min_off, max_off = 10, 50

    full_length = length + max_off
    full_sequence = create_sequence(d, start, full_length)

    slice_start = random.randint(min_off, max_off)

    sliced = full_sequence[slice_start : slice_start + length]

    final_seq, missing_value, missing_index = insert_missing(sliced)

    return {
        'sequence': final_seq,
        'missing_value': missing_value,
        'missing_index': missing_index,
        'd': d,
        'start': start,
        'slice_start': slice_start
    }
