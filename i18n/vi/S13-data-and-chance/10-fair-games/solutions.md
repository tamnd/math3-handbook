---
title: Lời giải
source: content/S13-data-and-chance/10-fair-games/solutions.md
source_hash: "54839e8b"
translator: agent
reviewed_by: ""
---

::: answer chk:fair-game
1. Mỗi người chơi thắng với xác suất $\tfrac{3}{6} = \tfrac{1}{2}$, nên trò chơi là công bằng.
2. Mai thắng với xác suất $\tfrac{2}{6}$ và Leo với xác suất $\tfrac{1}{6}$, nên trò chơi không công bằng.
3. Nhiều mặt ngửa hơn nghĩa là 2 hoặc 3 mặt ngửa: $\tfrac{3}{8} + \tfrac{1}{8} = \tfrac{1}{2}$. Nhiều mặt sấp hơn cũng có xác suất $\tfrac{1}{2}$, nên trò chơi là công bằng.
4. 6 cặp từ (1, 1) đến (6, 6), nên Mai thắng với xác suất $\tfrac{6}{36} = \tfrac{1}{6}$. Leo thắng với xác suất $\tfrac{5}{6}$, nên trò chơi không công bằng.
:::

::: answer chk:fair-expected
1. $\tfrac{1}{5} \times 10 + \tfrac{4}{5} \times 0 = 2$.
2. $\tfrac{1}{2} \times 4 + \tfrac{1}{2} \times 1 = 2.5$.
3. $\tfrac{1}{3} \times 3 + \tfrac{1}{3} \times 6 + \tfrac{1}{3} \times 0 = 3$.
4. Tiền thắng trung bình mỗi ván là $120 \div 50 = 2.4$, nên giá trị kỳ vọng vào khoảng 2.4.
:::

::: answer chk:fair-price
1. $\tfrac{1}{4} \times 10 = 2.5$.
2. Giá công bằng là 3.5, lớn hơn giá 2. Người chơi được lời khoảng $3.5 - 2 = 1.5$ mỗi ván.
3. $q : p = \tfrac{1}{3} : \tfrac{2}{3}$, bằng $1 : 2$, nên Leo nên được 2 điểm.
4. Người chơi lỗ khoảng $3 - 2 = 1$ mỗi ván, nên cả lớp giữ lại khoảng $400 \times 1 = 400$.
:::

::: answer chk:fair-memory
1. $\tfrac{1}{6}$. Con xúc xắc không có trí nhớ.
2. Cả hai đều có xác suất $\tfrac{1}{16}$.
3. TT, H, TTT và HH. Danh sách có 3 lần đổi.
4. Có 20 cặp cạnh nhau, nên khoảng $20 \div 2 = 10$ lần đổi.
:::

::: solution exr:fair-die-high
Mai thắng với xác suất $\tfrac{2}{6} = \tfrac{1}{3}$ và Leo với xác suất $\tfrac{4}{6} = \tfrac{2}{3}$, nên trò chơi không công bằng. Nếu Mai thắng với 4, 5 hoặc 6, mỗi người chơi thắng với xác suất $\tfrac{1}{2}$, và theo @prop:fair-half, trò chơi là công bằng.
:::

::: solution exr:fair-two-heads
HH, HT, TH và TT là đồng khả năng. Mai thắng với HH và Leo với TT, mỗi người với xác suất $\tfrac{1}{4}$. Vậy trò chơi là công bằng, mặc dù một nửa số ván là hòa.
:::

::: solution exr:fair-coin-win
$E = \tfrac{1}{2} \times 5 + \tfrac{1}{2} \times 1 = 3$.
:::

::: solution exr:fair-spinner-win
$E = \tfrac{1}{2} \times 0 + \tfrac{1}{4} \times 4 + \tfrac{1}{4} \times 8 = 0 + 1 + 2 = 3$.
:::

::: solution exr:fair-mean-games
Tổng tiền thắng là $10 \times 6 + 12 \times 2 + 18 \times 0 = 84$, nên tiền thắng trung bình mỗi ván là $84 \div 40 = 2.1$. Theo @prop:fair-mean, số này cũng bằng $\tfrac{10}{40} \times 6 + \tfrac{12}{40} \times 2 + \tfrac{18}{40} \times 0 = 1.5 + 0.6 = 2.1$.
:::

::: solution exr:fair-price-die
Giá công bằng là $E = 3.5$, và giá 4 lớn hơn số này. Vậy trò chơi không công bằng. Về lâu dài, gian hàng được lời khoảng $4 - 3.5 = 0.5$ mỗi ván.
:::

::: solution exr:fair-next-toss
$\tfrac{1}{2}$, theo @prop:fair-memory. Đồng xu không nhớ 8 mặt sấp.
:::

::: solution exr:fair-sum-seven
Tổng 7 có 6 cặp, nên Mai thắng với xác suất $\tfrac{6}{36}$. Các tổng 2, 3 và 12 có $1 + 2 + 1 = 4$ cặp, nên Leo thắng với xác suất $\tfrac{4}{36}$. Trò chơi không công bằng. Tổng 11 có 2 cặp, (5, 6) và (6, 5). Với 2, 3, 11 và 12, Leo có 6 cặp, và trò chơi là công bằng.
:::

::: solution exr:fair-six-low
Không có số 6 xảy ra ở $5 \times 5 = 25$ cặp, nên ít nhất một số 6 xảy ra ở $36 - 25 = 11$ cặp, và $p = \tfrac{11}{36}$. Cả hai con xúc xắc ra từ 3 trở xuống ở $3 \times 3 = 9$ cặp, nên $q = \tfrac{9}{36}$. Trò chơi không công bằng. Tỉ số $q : p$ là $9 : 11$, nên Mai được 9 điểm cho một lần thắng và Leo được 11 điểm. Khi đó cả hai giá trị kỳ vọng đều là $\tfrac{11 \times 9}{36} = \tfrac{9 \times 11}{36} = \tfrac{99}{36}$.
:::

::: solution exr:fair-three-coins
Trong 8 kết quả, HHH và TTT ra cùng một mặt, nên Mai thắng với xác suất $\tfrac{2}{8}$. HHT, HTH và THH có đúng hai mặt ngửa, nên Leo thắng với xác suất $\tfrac{3}{8}$. Tỉ số $q : p$ là $3 : 2$, nên Mai được 3 điểm và Leo được 2 điểm. Cả hai giá trị kỳ vọng đều là $\tfrac{2}{8} \times 3 = \tfrac{3}{8} \times 2 = \tfrac{6}{8}$.
:::

::: solution exr:fair-raffle-two
$E = \tfrac{1}{200} \times 100 + \tfrac{10}{200} \times 5 = 0.5 + 0.25 = 0.75$, nên giá công bằng là 0.75. 200 vé mang về $200 \times 1.5 = 300$, các giải thưởng tốn $100 + 50 = 150$, và cuộc xổ số giữ lại 150.
:::

::: solution exr:fair-find-win
Trò chơi là công bằng khi $E = 3$, tức là $\tfrac{1}{4} \times (8 + x) = 3$. Vậy $8 + x = 12$ và $x = 4$.
:::

::: solution exr:fair-same-points
Mai thắng với $p = \tfrac{1}{6}$ và Leo với $q = \tfrac{5}{6}$. Tỉ số $q : p$ là $5 : 1$, nên Mai nên được 5 điểm khi Leo được 1 điểm. Cả hai giá trị kỳ vọng đều là $\tfrac{1}{6} \times 5 = \tfrac{5}{6} \times 1 = \tfrac{5}{6}$.
:::

::: solution exr:fair-digits
$E = \tfrac{2}{10} \times 3 + \tfrac{3}{10} \times 1 + \tfrac{5}{10} \times 0 = 0.6 + 0.3 = 0.9$. Trong 20 chữ số, 0 hoặc 1 xuất hiện 4 lần và 2, 3 hoặc 4 xuất hiện 7 lần. Tổng tiền thắng là $4 \times 3 + 7 \times 1 = 19$, nên tiền thắng trung bình mỗi ván là $19 \div 20 = 0.95$, gần với 0.9.
:::

::: solution exr:fair-streak-list
Các chuỗi là HH, TTT, H, T, HHHH và T, với các độ dài 2, 3, 1, 1, 4 và 1. Danh sách có 5 lần đổi và 6 chuỗi, và $6 = 5 + 1$.
:::

::: solution exr:fair-hot-coin
Theo @prop:fair-memory, một đồng xu cân đối cho mặt ngửa sau năm mặt ngửa với xác suất $\tfrac{1}{2}$, như sau bất kỳ danh sách nào khác. Đồng xu không có trí nhớ, nên nó không thể “nóng”. Bản thân đồng xu có cân đối hay không là một câu hỏi khác. Mai có thể tung nó nhiều lần và so sánh tần số tương đối của mặt ngửa với $\tfrac{1}{2}$.
:::

::: solution exr:fair-bag-game
Gọi tên các thẻ là $\text{R}_1$, $\text{R}_2$ và B. Khi lấy không hoàn lại, có $3 \times 2 = 6$ đường đi, và cả hai thẻ đều đỏ ở 2 đường đi trong số đó, $\text{R}_1\text{R}_2$ và $\text{R}_2\text{R}_1$. Hai thẻ xanh lam không thể xảy ra. Vậy Mai thắng với xác suất $\tfrac{2}{6} = \tfrac{1}{3}$ và Leo với xác suất $\tfrac{2}{3}$, và trò chơi không công bằng. Tỉ số $q : p$ là $2 : 1$, nên Mai được 2 điểm cho một lần thắng và Leo được 1 điểm.
:::

::: hint exr:fair-spinner-n
Viết tổng $1 + 2 + \ldots + n$ hai lần, một lần theo chiều xuôi và một lần theo chiều ngược, rồi cộng hai dòng theo từng số hạng.
:::

::: solution exr:fair-spinner-n
Mỗi số có xác suất $\tfrac{1}{n}$, nên $E = \tfrac{1}{n} \times (1 + 2 + \ldots + n)$. Đặt $S = 1 + 2 + \ldots + n$. Viết $S$ theo chiều xuôi và chiều ngược:
$$S = 1 + 2 + \ldots + n, \qquad S = n + (n - 1) + \ldots + 1.$$
Các số hạng ở cùng một vị trí cộng lại được $n + 1$, và có $n$ vị trí. Vậy $2 \times S = n \times (n + 1)$, và $S = \tfrac{n \times (n + 1)}{2}$. Khi đó $E = \tfrac{1}{n} \times \tfrac{n \times (n + 1)}{2} = \tfrac{n + 1}{2}$. Với con xúc xắc, $n = 6$ và $E = 3.5$, như trong @ex:fair-die.
:::

::: hint exr:fair-shift
Dùng định nghĩa của giá trị kỳ vọng, và sự kiện $p_1 + p_2 + \ldots + p_k = 1$.
:::

::: solution exr:fair-shift
1. Các khoản thắng mới là $w_1 + d, \ldots, w_k + d$ với cùng các xác suất. Vậy giá trị kỳ vọng mới là $p_1 \times (w_1 + d) + \ldots + p_k \times (w_k + d)$. Số này bằng $p_1 \times w_1 + \ldots + p_k \times w_k$ cộng với $(p_1 + \ldots + p_k) \times d$, tức là $E + 1 \times d = E + d$.
2. Giá trị kỳ vọng mới là $p_1 \times (k \times w_1) + \ldots + p_k \times (k \times w_k) = k \times (p_1 \times w_1 + \ldots + p_k \times w_k) = k \times E$.
:::

::: hint exr:fair-streak-count
Đọc danh sách từ trái sang phải. Mỗi chuỗi bắt đầu ở đâu?
:::

::: solution exr:fair-streak-count
Mỗi chuỗi bắt đầu hoặc ở kết quả đầu tiên của danh sách, hoặc ở một kết quả khác với kết quả ngay trước nó, tức là ở một lần đổi. Chuỗi đầu tiên bắt đầu ở kết quả đầu tiên. Mỗi lần đổi bắt đầu đúng một chuỗi mới, và mỗi chuỗi khác bắt đầu ở đúng một lần đổi. Vậy có một chuỗi cho đầu danh sách và một chuỗi cho mỗi lần đổi: tổng cộng $c + 1$ chuỗi.
:::
