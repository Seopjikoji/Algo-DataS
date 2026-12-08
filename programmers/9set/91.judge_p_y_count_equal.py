def solution(s):

    # p, y count 변수 초기화
    p_count = 0
    y_count = 0

    # 문자열 순회하면서(대문자화 하여) count 셈
    for char in s:
        if char.upper() == 'P':
            p_count += 1

        if char.upper() == 'Y':
            y_count += 1

    return p_count == y_count

a = solution("Pyy")

    