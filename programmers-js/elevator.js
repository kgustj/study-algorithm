function solution(money, cost) {
    var answer = 0;
    let save = 0,
        used = 0;

    for (let i = 0; i < cost.length; i++) {
        if (cost[i] > money) {
            save = answer;
            answer = 0;
        } else {
            if (money > used + cost[i]) {
                used = used + cost[i];
                answer += 1;
            }
        }
    }
    if (save > answer) {
        save = answer;
    }

    return answer;
}