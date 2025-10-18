# logic/two_a_three_b.py
# Dãy truy hồi theo quy tắc: a_n = 2 * a_(n-1) + 3 * a_(n - 2)

import random

# --- RÀNG BUỘC ---
MIN_ELEMENT_VALUE = 20
MAX_ELEMENT_VALUE = 1000000

def create_sequence_and_check(a, b, length, min_val, max_val):
    """
    Tạo một dãy truy hồi (a, b, ...) và kiểm tra
    các ràng buộc MIN/MAX ngay trong lúc tạo.
    """
    
    if a < min_val or b < min_val:
        return None
    if a > max_val or b > max_val:
        return None

    sequence = [a, b]
    
    for _ in range(length - 2):
        # Áp dụng quy tắc truy hồi
        # a là a_(n-2), b là a_(n-1)
        next_val = 2 * b + 3 * a
        
        # Kiểm tra ràng buộc
        if next_val > max_val:
            return None # Dãy số vượt quá 1 triệu
        
        sequence.append(next_val)
        
        # Cập nhật hai số cuối
        a, b = b, next_val
        
    return sequence # Trả về dãy hợp lệ

def insert_missing(sequence):
    """
    Chèn một giá trị bị thiếu '?'
    (không phải 2 vị trí đầu hoặc vị trí cuối).
    """
    if len(sequence) < 4:
        raise ValueError("Dãy truy hồi phải có ít nhất 4 phần tử")
    
    idx = random.randint(2, len(sequence) - 2) 
    missing = sequence[idx]
    sequence[idx] = '?'
    return sequence, missing, idx

def generate_2a_3b_sequence(difficulty, length):
    """
    Tạo một dãy truy hồi (2b+3a) dựa trên độ khó.
    """
    
    while True:
        a = 0
        b = 0

        if difficulty == 'hard':
            # Mode 1, 2, 3: "Số càng lớn"
            a = random.randint(MIN_ELEMENT_VALUE, 100)
            b = random.randint(a + 1, a + 100)

        else: # difficulty == 'medium' or 'easy'
            # Mode 4, 5: "Số càng nhỏ"
            a = random.randint(MIN_ELEMENT_VALUE, 40)
            b = random.randint(a + 1, a + 50)
        
        # 1. Tạo dãy số và kiểm tra ràng buộc
        sequence = create_sequence_and_check(
            a, b, length, 
            MIN_ELEMENT_VALUE, MAX_ELEMENT_VALUE
        )

        # 2. Kiểm tra xem dãy có hợp lệ không
        if sequence is None:
            continue 

        # 3. Chèn giá trị '?'
        if len(sequence) < 4:
            continue
            
        final_seq, missing_value, missing_index = insert_missing(sequence)
        
        # 4. Trả về kết quả
        return {
            'sequence': final_seq,
            'missing_value': missing_value,
            'missing_index': missing_index,
            'a': a,
            'b': b
        }