---
title: "Các quy luật trong dãy số Fibonacci"
source: content/S20-sequences-and-series/07-recursion-fibonacci/04-rcs-patterns.md
source_hash: "50f8288f"
translator: agent
reviewed_by: ""
---

Hãy viết các số Fibonacci thành một hàng và tìm các quy luật. Nhiều quy luật xuất hiện. Một số quy luật suy ra được trong vài dòng từ quy tắc $F_{n+2} = F_{n+1} + F_n$ và một tổng thu gọn. Những quy luật khác cần phương pháp của Chương 8.

## Tổng các số hạng đầu

Cộng các số Fibonacci đầu tiên:
$$ 1, \quad 1 + 1 = 2, \quad 1 + 1 + 2 = 4, \quad 4 + 3 = 7, \quad 7 + 5 = 12, \quad 12 + 8 = 20. $$
Mỗi tổng 1, 2, 4, 7, 12, 20 nhỏ hơn một số Fibonacci một đơn vị: 2, 3, 5, 8, 13, 21.

::: proposition prop:rcs-sum (Tổng các số Fibonacci)
Với mọi $n \ge 1$,
$$ \sum_{k=1}^{n} F_k = F_{n+2} - 1. $$
:::

::: proof
Viết quy tắc dưới dạng $F_k = F_{k+2} - F_{k+1}$. Với $b_k = F_{k+1}$, mỗi số hạng là $F_k = b_{k+1} - b_k$. Theo @thm:sig-telescope,
$$ \sum_{k=1}^{n} F_k = b_{n+1} - b_1 = F_{n+2} - F_2 = F_{n+2} - 1. $$
:::

Với $n = 10$, tổng là $F_{12} - 1 = 143$. Bạn có thể kiểm tra: $1 + 1 + 2 + 3 + 5 + 8 + 13 + 21 + 34 + 55 = 143$.

## Tổng các bình phương

Đặt các hình vuông có cạnh 1, 1, 2, 3, 5, 8 cạnh nhau, như trong @fig:rcs-squares. Bắt đầu với hai hình vuông cạnh 1. Mỗi hình vuông mới được đặt dọc theo cạnh dài của hình chữ nhật đang có, và kết quả lại là một hình chữ nhật. Các cạnh của các hình chữ nhật là $1 \times 2$, $2 \times 3$, $3 \times 5$, $5 \times 8$ và $8 \times 13$.

::: figure fig:rcs-squares {fig=s20-rcs-squares width=0.55}
Các hình vuông có cạnh 1, 1, 2, 3, 5 và 8 lấp đầy một hình chữ nhật $8 \times 13$. Vậy $1^2 + 1^2 + 2^2 + 3^2 + 5^2 + 8^2 = 8 \cdot 13 = 104$.
:::

Diện tích hình chữ nhật là tổng diện tích các hình vuông. Vậy hình vẽ nói rằng $F_1^2 + F_2^2 + \dots + F_n^2 = F_n F_{n+1}$. Một tổng thu gọn chứng minh điều này với mọi $n$.

::: proposition prop:rcs-squares (Tổng các bình phương)
Với mọi $n \ge 1$,
$$ \sum_{k=1}^{n} F_k^2 = F_n F_{n+1}. $$
:::

::: proof
Dùng $F_0 = 0$. Với mọi $k \ge 1$, quy tắc cho $F_{k+1} - F_{k-1} = F_k$, nên
$$ F_k F_{k+1} - F_{k-1} F_k = F_k \left(F_{k+1} - F_{k-1}\right) = F_k^2. $$
Với $b_k = F_{k-1} F_k$, mỗi số hạng là $F_k^2 = b_{k+1} - b_k$. Theo @thm:sig-telescope, tổng bằng $b_{n+1} - b_1 = F_n F_{n+1} - F_0 F_1 = F_n F_{n+1}$.
:::

## Chẵn và lẻ

Đánh dấu các số Fibonacci chẵn: 2, 8, 34, 144, 610 và 2584. Đó là $F_3, F_6, F_9, F_{12}, F_{15}$ và $F_{18}$. @fig:rcs-parity cho thấy quy luật.

::: figure fig:rcs-parity {fig=s20-rcs-parity width=0.8}
Các số Fibonacci từ $F_1$ đến $F_{18}$ xếp thành các hàng sáu số. Một chấm đặc đánh dấu một số chẵn và một chấm rỗng đánh dấu một số lẻ. Mẫu lẻ, lẻ, chẵn lặp lại, nên các số chẵn nằm ở cột thứ ba và cột thứ sáu.
:::

::: proposition prop:rcs-parity (Cứ ba số Fibonacci thì có một số chẵn)
$F_n$ chẵn nếu 3 chia hết $n$, và $F_n$ lẻ nếu 3 không chia hết $n$.
:::

::: proof
$F_{n+2}$ chẵn hay lẻ chỉ phụ thuộc vào $F_{n+1}$ và $F_n$: lẻ cộng lẻ là chẵn, lẻ cộng chẵn là lẻ, và chẵn cộng lẻ là lẻ. Gọi $p_n$ là cặp từ, “lẻ” hoặc “chẵn”, ứng với $F_n$ và $F_{n+1}$. Khi đó một quy tắc cố định tính $p_{n+1}$ từ $p_n$. Các cặp bắt đầu bằng $p_1 = (\text{lẻ}, \text{lẻ})$, rồi $p_2 = (\text{lẻ}, \text{chẵn})$ và $p_3 = (\text{chẵn}, \text{lẻ})$, và $p_4 = (\text{lẻ}, \text{lẻ})$ một lần nữa. Các dãy $(p_n)$ và $(p_{n+3})$ tuân theo cùng quy tắc và có cùng điểm bắt đầu, nên chúng bằng nhau theo @prop:rcs-same-start. Vậy mẫu lẻ, lẻ, chẵn lặp lại với chu kỳ 3.
:::

## Đẳng thức Cassini

Nhân hai số kề bên một số Fibonacci và so sánh với bình phương của số đó:
$$ F_2 F_4 = 1 \cdot 3 = F_3^2 - 1, \qquad F_3 F_5 = 2 \cdot 5 = F_4^2 + 1, \qquad F_4 F_6 = 3 \cdot 8 = F_5^2 - 1. $$
Hiệu luôn là 1, và dấu của nó đổi ở mỗi bước.

::: theorem thm:rcs-cassini (Đẳng thức Cassini)
Với mọi $n \ge 1$,
$$ F_{n+1} F_{n-1} - F_n^2 = (-1)^n. $$
:::

Bảng dưới đây kiểm tra đẳng thức với $n = 1$ đến $8$. Một bảng không chứng minh đẳng thức với mọi $n$. Chương 8 đưa ra chứng minh, bằng quy nạp [@graham1994, Section 6.6].

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $F_{n+1} F_{n-1}$ | 0 | 2 | 3 | 10 | 24 | 65 | 168 | 442 |
| $F_n^2$ | 1 | 1 | 4 | 9 | 25 | 64 | 169 | 441 |
| hiệu | $-1$ | 1 | $-1$ | 1 | $-1$ | 1 | $-1$ | 1 |

::: example ex:rcs-puzzle (Ô vuông đi đâu?)
Cắt một hình vuông $8 \times 8$ thành hai tam giác và hai hình thang, như trong @fig:rcs-puzzle. Ghép bốn mảnh lại theo một cách mới, và chúng dường như lấp đầy một hình chữ nhật $5 \times 13$. Nhưng $8 \cdot 8 = 64$ và $5 \cdot 13 = 65$. Đẳng thức Cassini với $n = 6$ nói rằng $F_7 F_5 - F_6^2 = 13 \cdot 5 - 64 = 1$. Các mảnh không khớp chính xác. Dọc theo đường chéo của hình chữ nhật có một khe hở mỏng với diện tích 1.
:::

::: figure fig:rcs-puzzle {fig=s20-rcs-puzzle width=0.8}
Bên trái: một hình vuông $8 \times 8$ được cắt thành bốn mảnh. Bên phải: cũng các mảnh đó trong một hình chữ nhật $5 \times 13$. Hai hệ số góc $\frac{3}{8}$ và $\frac{2}{5}$ không bằng nhau, nên các cạnh dài không nằm trên một đường thẳng. Khe hở mỏng giữa chúng có diện tích 1.
:::

::: check chk:rcs-patterns
1. Dùng @prop:rcs-sum để tìm $F_1 + F_2 + \dots + F_{15}$.
2. Dùng @prop:rcs-squares để tìm $1^2 + 1^2 + 2^2 + 3^2 + 5^2 + 8^2 + 13^2$.
3. $F_{100}$ chẵn hay lẻ?
4. Kiểm tra đẳng thức Cassini với $n = 10$.
:::
