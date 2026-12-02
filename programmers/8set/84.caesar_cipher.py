def solution(s, n):

    # 정답 변수 초기화
    result = ''

    # 영어 인덱스 값, 영어 배열 선언
    alphabet_dict = { 'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6, 'h': 7, 'i': 8, 'j': 9, 'k': 10, 'l': 11, 'm': 12, 'n': 13, 'o': 14, 'p': 15, 'q': 16, 'r': 17, 's': 18, 't': 19, 'u': 20, 'v': 21, 'w': 22, 'x': 23, 'y': 24, 'z': 25 }
    alphabet_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

    # 문자 순회하면서 답 만들기
    for i in s:
        if i == ' ':
            result += i
        else:
            # 대소문자 판단
            isLower = i == (i.lower())
            result += alphabet_list[(alphabet_dict[i.lower()] + n) % 26] if isLower else alphabet_list[(alphabet_dict[i.lower()] + n) % 26].upper()

    return result

a = solution("a B z", 4)