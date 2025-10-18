# test_logic.py
# (Đã cập nhật để test 2 file truy hồi mới)

import sys
import os

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

try:
    from logic.addition import gen_progression
    from logic.multiplication import gen_exponentials
    from logic.fibonacci import gen_fibonacci
    from logic.tribonacci import generate_tribonacci_sequence
    # <<< THAY ĐỔI Ở ĐÂY
    from logic.three_a_two_b import generate_3a_2b_sequence
    from logic.two_a_three_b import generate_2a_3b_sequence
except ImportError as e:
    print(f"LỖI: Không tìm thấy file logic: {e}")
    sys.exit(1)


def run_test():
    print("\n" + "="*40)
    print("--- 1. TEST CẤP SỐ CỘNG (ADDITION) ---")
    print("="*40)
    # ... (code test 1 giữ nguyên) ...
    print("\n[Addition] Difficulty: 'hard', Length: 8")
    data_add_hard = gen_progression(difficulty='hard', length=8)
    print(f"  -> Dãy số: {data_add_hard['sequence']}")
    print("\n[Addition] Difficulty: 'easy', Length: 5")
    data_add_easy = gen_progression(difficulty='easy', length=5)
    print(f"  -> Dãy số: {data_add_easy['sequence']}")


    print("\n" + "="*40)
    print("--- 2. TEST CẤP SỐ NHÂN (MULTIPLICATION) ---")
    print("="*40)
    # ... (code test 2 giữ nguyên) ...
    print("\n[Multiplication] Difficulty: 'hard', Length: 8")
    data_mul_hard = gen_exponentials(difficulty='hard', length=8) 
    print(f"  -> Dãy số: {data_mul_hard['sequence']}")
    print("\n[Multiplication] Difficulty: 'easy', Length: 5")
    data_mul_easy = gen_exponentials(difficulty='easy', length=5) 
    print(f"  -> Dãy số: {data_mul_easy['sequence']}")
    
    print("\n" + "="*40)
    print("--- 3. TEST DÃY FIBONACCI ---")
    print("="*40)
    # ... (code test 3 giữ nguyên) ...
    print("\n[Fibonacci] Difficulty: 'hard', Length: 8 (Số lớn)")
    data_fib_hard = gen_fibonacci(difficulty='hard', length=8) 
    print(f"  -> Dãy số: {data_fib_hard['sequence']}")
    print("\n[Fibonacci] Difficulty: 'easy', Length: 5 (Số nhỏ)")
    data_fib_easy = gen_fibonacci(difficulty='easy', length=5) 
    print(f"  -> Dãy số: {data_fib_easy['sequence']}")
    
    print("\n" + "="*40)
    print("--- 4. TEST DÃY TRIBONACCI ---")
    print("="*40)
    # ... (code test 4 giữ nguyên) ...
    print("\n[Tribonacci] Difficulty: 'hard', Length: 8 (Số lớn)")
    data_trib_hard = generate_tribonacci_sequence(difficulty='hard', length=8) 
    print(f"  -> Dãy số: {data_trib_hard['sequence']}")
    print("\n[Tribonacci] Difficulty: 'easy', Length: 5 (Số nhỏ)")
    data_trib_easy = generate_tribonacci_sequence(difficulty='easy', length=5) 
    print(f"  -> Dãy số: {data_trib_easy['sequence']}")
        
    # <<< KHỐI CODE TEST 5 & 6 MỚI
    print("\n" + "="*40)
    print("--- 5. TEST DÃY 3*a(n-1) + 2*a(n-2) ---")
    print("="*40)

    print("\n[3a+2b] Difficulty: 'hard', Length: 8 (Số lớn)")
    data_3a2b_hard = generate_3a_2b_sequence(difficulty='hard', length=8) 
    print(f"  -> Dãy số: {data_3a2b_hard['sequence']}")
    print(f"  -> Đáp án: {data_3a2b_hard['missing_value']}")
    print(f"  -> (Params: a={data_3a2b_hard['a']}, b={data_3a2b_hard['b']})")

    print("\n[3a+2b] Difficulty: 'easy', Length: 5 (Số nhỏ)")
    data_3a2b_easy = generate_3a_2b_sequence(difficulty='easy', length=5) 
    print(f"  -> Dãy số: {data_3a2b_easy['sequence']}")
    print(f"  -> Đáp án: {data_3a2b_easy['missing_value']}")
    print(f"  -> (Params: a={data_3a2b_easy['a']}, b={data_3a2b_easy['b']})")

    print("\n" + "="*40)
    print("--- 6. TEST DÃY 2*a(n-1) + 3*a(n-2) ---")
    print("="*40)

    print("\n[2a+3b] Difficulty: 'hard', Length: 8 (Số lớn)")
    data_2a3b_hard = generate_2a_3b_sequence(difficulty='hard', length=8) 
    print(f"  -> Dãy số: {data_2a3b_hard['sequence']}")
    print(f"  -> Đáp án: {data_2a3b_hard['missing_value']}")
    print(f"  -> (Params: a={data_2a3b_hard['a']}, b={data_2a3b_hard['b']})")

    print("\n[2a+3b] Difficulty: 'easy', Length: 5 (Số nhỏ)")
    data_2a3b_easy = generate_2a_3b_sequence(difficulty='easy', length=5) 
    print(f"  -> Dãy số: {data_2a3b_easy['sequence']}")
    print(f"  -> Đáp án: {data_2a3b_easy['missing_value']}")
    print(f"  -> (Params: a={data_2a3b_easy['a']}, b={data_2a3b_easy['b']})")
    # <<< KẾT THÚC KHỐI CODE MỚI
    
    print("\n" + "="*40)


if __name__ == "__main__":
    for i in range(3):
        print(f"\n\n<<<<<<<<<<<<<< CHẠY TEST LẦN {i + 1} >>>>>>>>>>>>>>")
        run_test()