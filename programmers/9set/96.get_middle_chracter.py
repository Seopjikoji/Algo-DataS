def solution(s):

    result = ''
    
    # 가운데 인덱스 구하기
    c_len = len(s)

    if c_len % 2 == 0:
        result = s[c_len//2-1] + s[c_len//2]
    else:
        result = s[c_len//2]

    return result

a = solution("qwer")
print(a)