function solution(k, rates) {
    var answer = 0;
    let dollar = 0;

    for (let i = 0; i < rates.length; i++) {
        if (k >= rates[i]) {
            if (rates[i] > rates[i + 1]) {
            } else
                k = k - rates[i];
            dollar = dollar + 1;
        }
        else if (rates[i] > rates[i + 1] && dollar > 0) {
            dollar = dollar - 1;
            k = k + rates[i];
        }
    }
    k = k + rates[rates.length - 1]

    answer = k
    return answer;
}