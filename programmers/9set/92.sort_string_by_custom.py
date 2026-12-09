def solution(strings, n):
    
    # 정렬
    for i in range(len(strings)):
        for j in range(i+1, len(strings)):
            if strings[i][n] > strings[j][n]:
                strings[i], strings[j] = strings[j], strings[i]
            if strings[i][n] == strings[j][n]:
                if strings[i] > strings[j]:
                    strings[i], strings[j] = strings[j], strings[i]

    return strings

a = solution(["abce", "abcd", "cdx"], 2)