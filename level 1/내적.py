# 문제: 내적
# 난이도: Lv.1
# 풀이 날짜: 2026-12-23

def solution(a, b):
    answer = 0
    for i in range(len(a)):     #인덱스 번호를 전달
        answer += a[i]*b[i]
    return answer