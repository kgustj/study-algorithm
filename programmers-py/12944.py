# 프로그래머스 12944번 평균 구하기
# https://school.programmers.co.kr/learn/courses/30/lessons/12944

# 풀이 1
def solution_loop(arr):
    a = 0
    for i in range(len(arr)):
        a = a + arr[i]
    answer = a / len(arr)
    return answer


# 풀이 2
def solution(arr):
    return sum(arr) / len(arr)
