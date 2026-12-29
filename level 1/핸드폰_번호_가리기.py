# 문제: 핸드폰 번호 가리기
# 난이도: Lv.1
# 풀이 날짜: 2026-12-29

def solution(phone_number):
    last = phone_number[-4:]
    star = '*' * (len(phone_number) - len(last))
    answer =  star + last
    return answer


# 배운 내용
#- 접근법: 나머지 번호 * 처리 + 마지막 번호 추출
#- phone_number, last 모두 문자열 -> len 처리