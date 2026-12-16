---
title: Lời giải
source: content/S20-sequences-and-series/07-recursion-fibonacci/solutions.md
source_hash: "2bb8e715"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rcs-rules
1. 2, 4, 10, 28, 82.
2. $a_1 = 7$ và $a_{n+1} = a_n + 4$. Công thức tường minh là $a_n = 4n + 3$.
3. Đặt $b_n = 3^{n-1} + 1$. Khi đó $b_1 = 1 + 1 = 2 = a_1$. Và $3b_n - 2 = 3^n + 3 - 2 = 3^n + 1 = b_{n+1}$, nên $(b_n)$ tuân theo quy tắc. Theo @prop:rcs-same-start, $a_n = b_n$ với mọi $n$.
4. $p = \frac{6}{1 - 0.5} = 12$. Theo @prop:rcs-linear, $a_n = 12 + 8 \cdot 0.5^{n-1}$.
:::

::: answer chk:rcs-rabbits
1. $F_{21} = 4181 + 6765 = 10\,946$ và $F_{22} = 6765 + 10\,946 = 17\,711$.
2. 2, 5, 7, 12, 19, 31.
3. Các cặp thỏ con ở tháng 10 là các cặp trưởng thành của tháng 9, nên có $A_9 = F_8 = 21$ cặp.
4. $F_0 = 0$ và $F_{-1} = 1$. Từ $F_0 = F_{-1} + F_{-2}$ ta được $F_{-2} = -1$, và từ $F_{-1} = F_{-2} + F_{-3}$ ta được $F_{-3} = 2$.
:::

::: answer chk:rcs-counting
1. $c_6 = F_7 = 13$.
2. Ba ô vuông; một ô vuông rồi một quân domino; một quân domino rồi một ô vuông.
3. $F_{11} = F_7 F_5 + F_6 F_4 = 13 \cdot 5 + 8 \cdot 3 = 65 + 24 = 89$.
4. Hai bước dài 2 lên được 4 bậc, nên còn lại 3 bước dài 1. Cách leo có 5 bước, và ta chọn 2 vị trí của các bước dài trong 5 vị trí. Có 10 cách.
:::

::: answer chk:rcs-patterns
1. $F_{17} - 1 = 1597 - 1 = 1596$.
2. $F_7 F_8 = 13 \cdot 21 = 273$.
3. 3 không chia hết 100, nên $F_{100}$ lẻ.
4. $F_{11} F_9 - F_{10}^2 = 89 \cdot 34 - 55^2 = 3026 - 3025 = 1 = (-1)^{10}$.
:::

::: answer chk:rcs-golden
1. $\frac{233}{144} \approx 1.6181$. Nó lớn hơn $\phi \approx 1.6180$: các tỉ số $F_{n+1} / F_n$ với $n$ chẵn nằm phía trên $\phi$.
2. $\left(\frac{1 + \sqrt5}{2}\right)^2 = \frac{1 + 2\sqrt5 + 5}{4} = \frac{6 + 2\sqrt5}{4} = \frac{3 + \sqrt5}{2} = 1 + \frac{1 + \sqrt5}{2}$.
3. $\phi^3 = \phi \cdot \phi^2 = \phi^2 + \phi = 2\phi + 1$, và $\phi^4 = 2\phi^2 + \phi = 3\phi + 2$.
4. $\phi^{20} / \sqrt5 \approx 6765.00003$, nên $F_{20} = 6765$.
:::

## Bài tập

::: solution exr:rcs-first-terms
(a) 3, 5, 9, 17, 33. (b) 1, 3, 7, 13, 21. (c) $1, \frac12, \frac23, \frac35, \frac58$. Các phân số ở câu (c) là $\frac{F_n}{F_{n+1}}$, nghịch đảo của các tỉ số trong @sec:rcs-golden.
:::

::: solution exr:rcs-to-rule
(a) $a_1 = 5$, $a_{n+1} = a_n + 3$, và $a_n = 3n + 2$. (b) $a_1 = 3$, $a_{n+1} = 2a_n$, và $a_n = 3 \cdot 2^{n-1}$. (c) $a_1 = 1$, $a_{n+1} = a_n + 2n + 1$, và $a_n = n^2$, vì $(n + 1)^2 = n^2 + 2n + 1$.
:::

::: solution exr:rcs-fib-table
Các số từ $F_{21}$ đến $F_{25}$ là 10 946, 17 711, 28 657, 46 368 và 75 025. Tổng là $F_{22} - 1 = 17\,710$.
:::

::: solution exr:rcs-backwards
$F_0 = 0$, $F_{-1} = 1$, $F_{-2} = -1$, $F_{-3} = 2$, $F_{-4} = -3$, $F_{-5} = 5$, $F_{-6} = -8$. Vậy $F_{-n} = F_n$ với $n$ lẻ và $F_{-n} = -F_n$ với $n$ chẵn: $F_{-n} = (-1)^{n+1} F_n$.
:::

::: solution exr:rcs-stairs-five
Bước đầu tiên dài 1 trong năm cách: 1+1+1+1+1, 1+1+1+2, 1+1+2+1, 1+2+1+1, 1+2+2. Bước đầu tiên dài 2 trong ba cách: 2+1+1+1, 2+1+2, 2+2+1. Tất cả có $5 + 3 = 8 = F_6$ cách.
:::

::: solution exr:rcs-pond-limit
Điểm bất động là $p = \frac{50}{1 - 0.9} = 500$. Theo @prop:rcs-linear, $a_n = 500 - 400 \cdot 0.9^{n-1}$, và $a_{10} = 500 - 400 \cdot 0.9^9 \approx 345.0$ lít.
:::

::: solution exr:rcs-lucas
1, 3, 4, 7, 11, 18, 29, 47, 76, 123. Chẳng hạn $L_5 = 11 = F_4 + F_6 = 3 + 8$, và $L_6 = 18 = F_5 + F_7 = 5 + 13$.
:::

::: solution exr:rcs-odd-sum
Các tổng là 1, 3, 8, 21, nên ta đoán $F_{2n}$. Với $F_0 = 0$, quy tắc cho $F_{2k} = F_{2k-1} + F_{2k-2}$, nên $F_{2k-1} = F_{2k} - F_{2k-2}$. Đặt $b_k = F_{2k-2}$. Khi đó $F_{2k-1} = b_{k+1} - b_k$, và theo @thm:sig-telescope tổng bằng $b_{n+1} - b_1 = F_{2n} - F_0 = F_{2n}$.
:::

::: solution exr:rcs-even-sum
Tổng của tất cả các $F_k$ với $k = 1$ đến $2n$ là $F_{2n+2} - 1$ theo @prop:rcs-sum. Các số hạng có chỉ số lẻ cho $F_{2n}$ theo @exr:rcs-odd-sum. Vậy các số hạng có chỉ số chẵn cho $F_{2n+2} - 1 - F_{2n} = F_{2n+1} - 1$.
:::

::: solution exr:rcs-three
Các số dư là 1, 1, 2, 0, 2, 2, 1, 0, rồi lại là 1, 1, 2, 0, 2, 2, 1, 0. Số dư của $F_{n+2}$ chỉ phụ thuộc vào số dư của $F_{n+1}$ và $F_n$. Cặp số dư tại $n = 9$ là $(1, 1)$, giống như tại $n = 1$, nên các số dư lặp lại với chu kỳ 8 theo @prop:rcs-same-start, như trong @prop:rcs-parity. Trong một chu kỳ, các số 0 ở vị trí 4 và 8. Vậy 3 chia hết $F_n$ khi và chỉ khi 4 chia hết $n$.
:::

::: solution exr:rcs-strings
Các số đếm là 2, 3, 5, 8. Một xâu tốt độ dài $n + 2$ bắt đầu bằng 0 hoặc bằng 10. Sau một chữ số 0, có thể là bất kỳ xâu tốt nào độ dài $n + 1$. Sau 10, có thể là bất kỳ xâu tốt nào độ dài $n$. Vậy $s_{n+2} = s_{n+1} + s_n$, với $s_1 = 2 = F_3$ và $s_2 = 3 = F_4$. Theo @prop:rcs-two-start, $s_n = F_{n+2}$.
:::

::: solution exr:rcs-three-steps
$t_1 = 1$, $t_2 = 2$ và $t_3 = 4$ (1+1+1, 1+2, 2+1, 3). Bước đầu tiên dài 1, 2 hoặc 3, nên $t_{n+3} = t_{n+2} + t_{n+1} + t_n$. Khi đó $t_4 = 7$, $t_5 = 13$, $t_6 = 24$ và $t_7 = 44$.
:::

::: solution exr:rcs-dose
Sau một ngày, còn lại 75 % của $a_n$, rồi đến liều tiếp theo. Vậy $a_{n+1} = 0.75a_n + 100$. Điểm bất động là $\frac{100}{0.25} = 400$, và $a_n = 400 - 300 \cdot 0.75^{n-1}$. Ta cần $300 \cdot 0.75^{n-1} < 10$, tức là $0.75^{n-1} < \frac{1}{30}$. Điều này đúng lần đầu tiên với $n - 1 = 12$: $a_{12} \approx 387.3$ và $a_{13} \approx 390.5$. Vậy cần 13 liều.
:::

::: solution exr:rcs-golden-power
$\phi^3 = 2\phi + 1$, $\phi^4 = 3\phi + 2$ và $\phi^5 = 5\phi + 3$. Nếu $\phi^n = F_n\phi + F_{n-1}$ thì
$$ \phi^{n+1} = F_n\phi^2 + F_{n-1}\phi = F_n(\phi + 1) + F_{n-1}\phi = (F_n + F_{n-1})\phi + F_n = F_{n+1}\phi + F_n. $$
Vậy $\phi^{10} = 55\phi + 34 \approx 122.992$.
:::

::: solution exr:rcs-puzzle-two
Hình vuông có diện tích 169 và hình chữ nhật có diện tích $8 \cdot 21 = 168$. Đẳng thức Cassini với $n = 7$ cho $F_8 F_6 - F_7^2 = 168 - 169 = -1$. Lần này hình chữ nhật nhỏ hơn hình vuông, nên các mảnh chồng lên nhau dọc theo đường chéo, với một phần chồng mỏng có diện tích 1.
:::

::: hint exr:rcs-gap
Gợi ý. Tính $d_{n+1} = F_{n+1} + F_n - \phi F_{n+1} = (1 - \phi)F_{n+1} + F_n$. Khi đó $1 - \phi = \psi$ và $1 = -\phi\psi$. Ở bước cuối, $d_1 = 1 - \phi = \psi$, và dùng @prop:rcs-same-start.
:::

::: hint exr:rcs-gcd
Gợi ý. Một số chia hết $F_{n+1}$ và $F_n$ thì cũng chia hết hiệu của chúng là $F_{n-1}$. Đi xuống từng bước cho đến $F_2 = F_1 = 1$. Bạn cũng có thể dùng đẳng thức Cassini.
:::

::: hint exr:rcs-pell
Gợi ý. Nhìn vào viên gạch đầu tiên: một ô vuông đỏ, một ô vuông xanh hoặc một quân domino. Bạn được $p_3 = 12$, $p_4 = 29$, $p_5 = 70$ và $p_6 = 169$. Như trong @sec:rcs-golden, giới hạn $x$ thỏa mãn $x = 2 + \frac1x$.
:::
