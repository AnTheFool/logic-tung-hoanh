import random
from fractions import Fraction

MAX_ELEMENT_VALUE = 1000000

def create_sequence(q, start, length, max_val):
    sequence = [start]
    curr = float(start)
    for _ in range(length - 1):
        curr = curr * q
        if curr < 1 or abs(curr - round(curr)) > 1e-9:
            return None
        if curr > max_val:
            return None
        sequence.append(int(round(curr)))
    return sequence

def insert_missing(sequence):
    if len(sequence) < 3:
        raise ValueError("Sequence must have at least 3 elements")
    idx = random.randint(1, len(sequence) - 2)
    missing = sequence[idx]
    sequence[idx] = '?'
    return sequence, missing, idx

def gen_exponentials(difficulty, length):
    """
    Tạo một dãy cấp số nhân
    """
    while True:
        q = None
        start = None
        slice_start = 0
        full_length = 0

        if difficulty == 'hard':
            # --- LOGIC MỚI CHO 'HARD' (Mode 1-3) ---
            # Mục tiêu: Số LỚN, công bội DỄ (nguyên).
            min_off, max_off = 3, 7  # Cắt từ giữa dãy
            slice_start = random.randint(min_off, max_off)
            full_length = length + max_off
            
            # Công bội NGUYÊN
            q_choice = random.choice(['easy_int', 'hard_int'])
            if q_choice == 'easy_int':
                q = Fraction(random.randint(2, 4))
            else: # 'hard_int'
                q = Fraction(random.randint(7, 13))

            try:
                # q.denominator là 1, nên base_start là 1
                base_start = q.denominator ** (full_length - 1)
            except OverflowError:
                continue
            
            # <<< THAY ĐỔI: CỐ TÌNH làm cho 'start' LỚN
            start = base_start * random.randint(50, 200) 

        else: 
            # --- LOGIC MỚI CHO 'MEDIUM'/'EASY' (Mode 4-5) ---
            # Mục tiêu: Số NHỎ, công bội KHÓ (hữu tỷ).
            min_off, max_off = 0, 2 # Cắt từ đầu dãy
            slice_start = random.randint(min_off, max_off)
            full_length = length + max_off

            # Công bội HỮU TỶ "khó"
            while True:
                q_num = random.randint(3, 9)
                q_den = random.randint(2, 5)
                q = Fraction(q_num, q_den)
                if q.denominator != 1 and q > 1:
                    break
            
            try:
                # base_start sẽ LỚN (ví dụ: 5^6 = 15625)
                base_start = q.denominator ** (full_length - 1)
            except OverflowError:
                continue
            
            # <<< THAY ĐỔI: CỐ TÌNH giữ 'start' ở mức NHỎ NHẤT CÓ THỂ
            start = base_start * random.randint(1, 2)

        # --- Tạo và kiểm tra dãy số (giữ nguyên) ---
        full_sequence = create_sequence(q, start, full_length, MAX_ELEMENT_VALUE)

        if full_sequence is None:
            continue 

        sliced = full_sequence[slice_start : slice_start + length]
        final_seq, missing_value, missing_index = insert_missing(sliced)
        
        return {
            'sequence': final_seq,
            'missing_value': missing_value,
            'missing_index': missing_index,
            'q': str(q), 
            'start': start,
            'slice_start': slice_start
        }