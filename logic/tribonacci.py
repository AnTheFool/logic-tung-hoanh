# logic/tribonacci.py
# Các dãy số theo quy luật Tribonacci (số sau = 3 số trước cộng lại)

import random

# --- RÀNG BUỘC ---
MIN_ELEMENT_VALUE = 20
MAX_ELEMENT_VALUE = 1000000

def create_sequence_and_check(a, b, c, length, min_val, max_val):
    """
    Tạo một dãy Tribonacci (a, b, c, a+b+c, ...) và kiểm tra
    các ràng buộc MIN/MAX ngay trong lúc tạo.
    """
    
    # Kiểm tra 3 số bắt đầu
    if a < min_val or b < min_val or c < min_val:
        return None # Số bắt đầu quá nhỏ
    if a > max_val or b > max_val or c > max_val:
        return None # Số bắt đầu quá lớn

    sequence = [a, b, c]
    
    # Bắt đầu vòng lặp để tạo 'length - 3' số còn lại
    for _ in range(length - 3):
        next_val = a + b + c
        
        # Kiểm tra ràng buộc
        if next_val > max_val:
            return None # Dãy số vượt quá 1 triệu
        
        sequence.append(next_val)
        
        # Cập nhật ba số cuối
        a, b, c = b, c, next_val
        
    return sequence # Trả về dãy hợp lệ

def insert_missing(sequence):
    """
    Chèn một giá trị bị thiếu '?'
    (không phải 3 vị trí đầu hoặc vị trí cuối).
    """
    if len(sequence) < 5:
        # Cần ít nhất 5 phần tử (a, b, c, a+b+c, ?)
        raise ValueError("Dãy Tribonacci phải có ít nhất 5 phần tử")
    
    # Không ẩn 3 số đầu (mồi) và số cuối
    idx = random.randint(3, len(sequence) - 2) 
    missing = sequence[idx]
    sequence[idx] = '?'
    return sequence, missing, idx

def generate_tribonacci_sequence(difficulty, length):
    """
    Tạo một dãy Tribonacci dựa trên độ khó.
    """
    
    while True:
        a = 0
        b = 0
        c = 0

        if difficulty == 'hard':
            # Mode 1, 2, 3: "Số càng lớn"
            a = random.randint(500, 1000)
            b = random.randint(a + 1, a + 1000)
            c = random.randint(b + 1, b + 1000)

        else: # difficulty == 'medium' or 'easy'
            # Mode 4, 5: "Số càng nhỏ"
            a = random.randint(MIN_ELEMENT_VALUE, 50)
            b = random.randint(a + 1, a + 50)
            c = random.randint(b + 1, b + 50)
        
        # 1. Tạo dãy số và kiểm tra ràng buộc
        sequence = create_sequence_and_check(
            a, b, c, length, 
            MIN_ELEMENT_VALUE, MAX_ELEMENT_VALUE
        )

        # 2. Kiểm tra xem dãy có hợp lệ không
        if sequence is None:
            continue 

        # 3. Chèn giá trị '?'
        if len(sequence) < 5:
            continue 
            
        final_seq, missing_value, missing_index = insert_missing(sequence)
        
        # 4. Trả về kết quả
        return {
            'sequence': final_seq,
            'missing_value': missing_value,
            'missing_index': missing_index,
            'a': a,
            'b': b,
            'c': c
        }