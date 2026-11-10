function solution(block, board) {
    var answer = 0;
    let a = 0,
        b = 0;
    let block1 = [[a, b], [a + 1, b], [a + 2, b]];

    for (let i = 1; i <= board.length ** 2; i++) {
        if (1 <= i <= 4) {
            a = 0;
        } else if (5 <= i <= 8) {
            a = 1;
        } else if (9 <= i <= 12) {
            a = 2;
        } else if (13 <= i <= 16) {
            a = 3;
        };
        if (i % 4 == 1) {
            b = 0;
        } else if (i % 4 == 2) {
            b = 1;
        } else if (i % 4 == 3) {
            b = 2;
        } else if (i % 4 == 4) {
            b = 3;
        };

        if (block1[a, b] = block[a, b]) {
            block[a, b] = 1
        }
        if (block[a] = 1) {
            answer = + 1
        }
    };

    return answer;
}