import random

MIN_ELEMENT_VALUE = 20
MAX_ELEMENT_VALUE = 1000000

def create_sequence(a, b, length, min_val, max_val):
    if a < min_val or b < min_val:
        return None
    if a > max_val or b > max_val:
        return None

    sequence = [a, b]

    for _ in range(length - 2):
        next_val = a + b

        if next_val > max_val:
            return None
        
        sequence.append(next_val)

        a, b = b, next_val

    return sequence

def insert_missing(sequence):
    if len(sequence) < 4:
        raise ValueError("Fibonacci sequence must have at least 4 elements")
    
    idx = random.randint(2, len(sequence) - 2) 
    missing = sequence[idx]
    sequence[idx] = '?'
    return sequence, missing, idx

def gen_fibonacci(difficulty, length):
    while True:
        a = 0
        b = 0

        if difficulty == 'hard':
            # Mode 1, 2, 3
            a = random.randint(500, 2000)
            b = random.randint(a + 1, a + 3000)
        else:
            # Mode 4, 5
            a = random.randint(MIN_ELEMENT_VALUE, 100)
            b = random.randint(a + 1, a + 150)

        sequence = create_sequence(
            a, b, length,
            MIN_ELEMENT_VALUE, MAX_ELEMENT_VALUE
        )

        if sequence is None:
            continue

        if len(sequence) < 4:
            continue

        final_seq, missing_value, missing_index = insert_missing(sequence)

        return {
            'sequence': final_seq,
            'missing_value': missing_value,
            'missing_index': missing_index,
            'a': a,
            'b': b
        }