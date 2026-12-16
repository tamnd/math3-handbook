---
title: Lời giải
source: content/S20-sequences-and-series/06-sigma-notation/solutions.md
source_hash: "29b5d4c1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sig-symbol
1. $8 + 7 + 6 + 5 + 4 = 30$.
2. $\sum_{k=1}^{10} k^3$, vì $1000 = 10^3$.
3. $\sum_{k=1}^{6} \frac{1}{3^k}$, vì $729 = 3^6$.
4. Có. Cả hai đều có nghĩa là $1 + 8 + 27 + 64 + 125$. Chỉ số là một chữ câm.
:::

::: answer chk:sig-counting
1. $30 - 0 + 1 = 31$ số hạng, và $40 - 15 + 1 = 26$ số hạng.
2. Có 20 số hạng, nên tổng bằng $20 \cdot 5 = 100$.
3. Đặt $k = j + 1$: $\sum_{j=0}^{7} 2^j$.
4. Đặt $k = j + 4$: $\sum_{j=1}^{16} \frac1j$.
:::

::: answer chk:sig-rules
1. $2 \cdot \frac{30 \cdot 31}{2} - 30 = 900$.
2. $\sum_{k=1}^{40} k - \sum_{k=1}^{20} k = 820 - 210 = 610$.
3. $4 \cdot 12 - 5 + 10 \cdot 1 = 53$.
4. Không. Vế trái bằng $4 + 9 + 16 + 25 = 54$, còn vế phải bằng $30 + 4 = 34$. Bình phương của $k + 1$ không phải là $k^2 + 1$.
:::

::: answer chk:sig-known
1. $5 \cdot 820 - 80 = 4020$.
2. $\frac{3^8 - 1}{3 - 1} = 3280$.
3. $(2^6 - 1) - 21 = 42$.
4. $n^2 + 4n = 96$ cho $(n - 8)(n + 12) = 0$, nên $n = 8$.
:::

::: answer chk:sig-telescoping
1. Tổng thu gọn lại thành $\sqrt{21} - \sqrt{1} = \sqrt{21} - 1 \approx 3.58$.
2. $1 - \frac{1}{10} = \frac{9}{10}$.
3. $\frac{1}{(k + 1)(k + 2)} = \frac{1}{k + 1} - \frac{1}{k + 2}$, nên tổng bằng $\frac12 - \frac{1}{n + 2} = \frac{n}{2(n + 2)}$.
4. Đặt $F(n) = n^2 + n$. Khi đó $F(0) = 0$ và $F(k) - F(k - 1) = k^2 + k - (k^2 - k) = 2k$.
:::

## Bài tập

::: solution exr:sig-expand
(a) $1 + 8 + 27 + 64 + 125 = 225$. (b) $5 + 8 + 11 + 14 + 17 = 55$. (c) $1 + 2 + 4 + 8 + 16 = 31$. (d) $-1 + 2 - 3 + 4 = 2$.
:::

::: solution exr:sig-write
(a) $\sum_{k=1}^{30} 3k$. (b) $\sum_{k=1}^{50} \frac1k$. (c) $\sum_{k=1}^{19} k(k + 1)$. (d) $\sum_{k=1}^{100} \frac{(-1)^{k+1}}{k}$. Các dạng khác cũng đúng, chẳng hạn (c) bằng $\sum_{k=2}^{20} (k - 1)k$.
:::

::: solution exr:sig-count
(a) 40. (b) 41. (c) $25 - 7 + 1 = 19$. (d) $2m - m + 1 = m + 1$.
:::

::: solution exr:sig-const
(a) 60. (b) Có 8 số hạng, nên tổng bằng 32. (c) $n$ số hạng bằng $n$ cho $n^2$. (d) Các số hạng là $n - 1, n - 2, \dots, 0$, nên tổng bằng $\frac{(n - 1)n}{2}$. Theo các quy tắc, tổng này cũng bằng $n^2 - \frac{n(n + 1)}{2}$.
:::

::: solution exr:sig-linear
(a) $4 \cdot 210 - 3 \cdot 20 = 780$. (b) $7 \cdot 30 - 2 \cdot 465 = -720$. (c) $465 - 55 = 410$.
:::

::: solution exr:sig-shift
(a) Đặt $k = j + 1$: $\sum_{j=0}^{9} j^2 = 285$. (b) Đặt $k = j + 3$: $\sum_{j=0}^{9} 2^j = 2^{10} - 1 = 1023$.
:::

::: solution exr:sig-tele-basic
Theo @thm:sig-telescope: (a) $51^2 - 1^2 = 2600$. (b) $2^{31} - 2 = 2\,147\,483\,646$. (c) $1 - \frac{1}{10} = \frac{9}{10}$.
:::

::: solution exr:sig-true-false
(a) Đúng, theo @prop:sig-factor. (b) Sai: số 1 được cộng $n$ lần, nên vế phải phải kết thúc bằng $+n$. Với $n = 2$ và $a_1 = a_2 = 0$, vế trái bằng 2 và vế phải bằng 1. (c) Sai: với $a_1 = a_2 = 1$, vế trái bằng 2 và vế phải bằng 4. (d) Đúng, nhờ một phép dịch chuyển. (e) Sai: vế trái là $a_2 + \dots + a_{n+1}$, không có $a_1$. Quy tắc đúng là $\sum_{k=1}^{n} a_{k+1} = \sum_{k=1}^{n} a_k + a_{n+1} - a_1$.
:::

::: solution exr:sig-from-data
(a) $2 \cdot 50 - 3 \cdot 30 + 20 = 30$. (b) $(a_k + 2)^2 = a_k^2 + 4a_k + 4$, nên tổng bằng $400 + 4 \cdot 50 + 20 \cdot 4 = 680$.
:::

::: solution exr:sig-up-to-2n
$\sum_{k=1}^{n} 2k = 2 \cdot \frac{n(n + 1)}{2} = n(n + 1)$. Theo quy tắc tách khoảng, $\sum_{k=n+1}^{2n} k = \frac{2n(2n + 1)}{2} - \frac{n(n + 1)}{2} = \frac{n(3n + 1)}{2}$. Với $n = 3$: $4 + 5 + 6 = 15 = \frac{3 \cdot 10}{2}$.
:::

::: solution exr:sig-alternating
(a) Mỗi cặp $(-(2j - 1) + 2j)$ với $j = 1$ đến $n$ bằng 1, nên tổng bằng $n$. (b) Các cặp $(2j - 1)^2 - (2j)^2 = 1 - 4j$ với $j = 1$ đến 50 cho $50 - 4 \cdot 1275 = -5050$.
:::

::: solution exr:sig-tele-odd
Hiệu bằng $\frac12 \cdot \frac{(2k + 1) - (2k - 1)}{(2k - 1)(2k + 1)} = \frac{1}{(2k - 1)(2k + 1)}$. Với $b_k = \frac{1}{2k - 1}$, tổng bằng $\frac12\left(b_1 - b_{n+1}\right) = \frac12\left(1 - \frac{1}{2n + 1}\right) = \frac{n}{2n + 1}$.
:::

::: solution exr:sig-roots
Nhân cả tử và mẫu với $\sqrt{k + 1} - \sqrt{k}$. Mẫu trở thành $(k + 1) - k = 1$. Vậy tổng bằng $\sqrt{100} - \sqrt{1} = 9$.
:::

::: solution exr:sig-factorial
$(k + 1)! - k! = (k + 1)k! - k! = k \cdot k!$. Với $b_k = k!$, tổng bằng $(n + 1)! - 1! = (n + 1)! - 1$. Với $n = 3$: $1 + 4 + 18 = 23 = 24 - 1$.
:::

::: solution exr:sig-terms-from-sums
$a_1 = 2$ và $a_2 = 12 - 2 = 10$. Với $k \ge 1$, $a_k = k^2(k + 1) - (k - 1)^2 k = 3k^2 - k$. Kiểm tra bằng @prop:sig-guess: $F(n) = n^2(n + 1)$ có $F(0) = 0$, và $F(k) - F(k - 1) = 3k^2 - k$ theo cùng phép tính đó.
:::

::: hint exr:sig-tele-three
Gợi ý. Đặt $b_k = \frac{1}{k(k + 1)}$. Đáp số là $\frac14 - \frac{1}{2(n + 1)(n + 2)}$.
:::

::: hint exr:sig-factorial-fraction
Gợi ý. Các tổng là $\frac12$, $\frac56$, $\frac{23}{24}$. Chứng minh rằng $\frac{k}{(k + 1)!} = \frac{1}{k!} - \frac{1}{(k + 1)!}$.
:::

::: hint exr:sig-k-two-k
Gợi ý. $2S = \sum_{k=2}^{n+1} (k - 1)2^k$. Trong $2S - S$, các số hạng với $k = 2$ đến $n$ cho $-\sum_{k=2}^{n} 2^k$.
:::
