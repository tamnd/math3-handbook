---
title: Lời giải
source: content/S20-sequences-and-series/02-arithmetic-sequences/solutions.md
source_hash: "46429271"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ari-same-step
1. (a) Là cấp số cộng, $d = 4$. (b) Không là cấp số cộng: các hiệu là $-2, 2, -2, \dots$. (c) Là cấp số cộng, $d = 0.3$.
2. $4, 1, -2, -5, -8$.
3. Không. Ba số hạng không xác định một dãy số. Chẳng hạn, số hạng tiếp theo của $a_n = 5n + (n - 1)(n - 2)(n - 3)$ là $20 + 6 = 26$.
4. Dãy hằng 5 có $d = 0$, và $-2a_n$ có $d = -6$. Vậy $5 - 2a_n$ có công sai $-6$.
:::

::: answer chk:ari-nth-term
1. $a_{25} = -6 + 24 \cdot 5 = 114$.
2. $d = \frac{30 - 10}{7 - 3} = 5$, $a_1 = 10 - 2 \cdot 5 = 0$, và $a_{20} = 19 \cdot 5 = 95$.
3. $a_n = 7n - 5$. Từ $7n - 5 = 200$ ta được $n = \frac{205}{7}$, không phải số tự nhiên, nên 200 không phải là một số hạng. Từ $7n - 5 = 205$ ta được $n = 30$, nên 205 là số hạng thứ 30.
4. $\frac{1 - 100}{-3} + 1 = 33 + 1 = 34$ số hạng.
:::

::: answer chk:ari-graphs
1. $a_n = 4n + 3$. Hệ số góc là 4.
2. Có, theo @thm:ari-linear, với $d = -0.5$. Dãy số đi xuống.
3. $a_n = 4n + 1 > 1000$ khi $n > 249.75$. Vậy đó là các số hạng từ $a_{250} = 1001$ trở đi.
4. Không. Các hiệu $a_2 - a_1 = 3$ và $a_3 - a_2 = 5$ không bằng nhau.
:::

::: answer chk:ari-middle
1. $x = \frac{7 + 21}{2} = 14$.
2. Có: $\frac12 = \frac{1}{2}\left(\frac13 + \frac23\right)$, với $d = \frac16$.
3. $3 + 15 = 9 + 9 = 7 + 11$, nên theo @prop:ari-pairs, $2a_9 = 50$ và $a_9 = 25$, và $a_7 + a_{11} = 50$.
4. $d = \frac{10 - (-2)}{4} = 3$: các số là $1, 4, 7$.
:::

::: answer chk:ari-uses
1. $80 + 9 \cdot 6 = 134$ cm.
2. $5150, 5300, 5450$, với $d = 150$.
3. $23 - 2 = 21 = 3 \cdot 7$, nên ngày 23 là thứ Hai. $29 - 2 = 27 = 3 \cdot 7 + 6$, nên ngày 29 là 6 ngày sau một thứ Hai: một Chủ nhật.
4. Danh sách là $1, 7, \dots, 499$, vì $499 = 6 \cdot 83 + 1$. Nó có $\frac{499 - 1}{6} + 1 = 84$ số hạng.
:::

## Bài tập

::: solution exr:ari-which
(a) Là cấp số cộng, $d = 5$. (b) Không là cấp số cộng: các hiệu là $4, 12, 36, \dots$. (c) Là cấp số cộng, $d = -3$. (d) Không là cấp số cộng: $a_2 - a_1 = -\frac12$ nhưng $a_3 - a_2 = -\frac16$. (e) $a_{n+1} - a_n = \frac15$, nên nó là cấp số cộng với $d = \frac15$.
:::

::: solution exr:ari-terms
(a) $-7, -3, 1, 5, 9$ và $a_{20} = -7 + 19 \cdot 4 = 69$. (b) $12, 9.5, 7, 4.5, 2$ và $a_{20} = 12 - 19 \cdot 2.5 = -35.5$.
:::

::: solution exr:ari-formula
$a_1 = 5$ và $d = 7$, nên $a_n = 5 + 7(n - 1) = 7n - 2$ và $a_{50} = 348$.
:::

::: solution exr:ari-from-two
$d = \frac{39 - 14}{8 - 3} = 5$, $a_1 = 14 - 2 \cdot 5 = 4$, và $a_{20} = 4 + 19 \cdot 5 = 99$.
:::

::: solution exr:ari-is-term
$a_n = 7n - 5$. Từ $7n - 5 = 100$ ta được $n = 15$, nên 100 là số hạng thứ 15. Từ $7n - 5 = 300$ ta được $n = \frac{305}{7}$, không phải số tự nhiên, nên 300 không phải là một số hạng.
:::

::: solution exr:ari-count
$\frac{405 - 13}{4} + 1 = 99$ số hạng, và $\frac{70 - (-20)}{3} + 1 = 31$ số hạng.
:::

::: solution exr:ari-lamps
Các ngọn đèn đứng ở $0, 40, 80, \dots, 1200$ m. Có $\frac{1200}{40} + 1 = 31$ ngọn đèn.
:::

::: solution exr:ari-cans
Các hàng có $5, 6, \dots, 24$ lon, nên có $\frac{24 - 5}{1} + 1 = 20$ hàng.
:::

::: solution exr:ari-insert
Có 6 bước, nên $d = \frac{20 - (-4)}{6} = 4$ và các số là $0, 4, 8, 12, 16$. Từ 20 tới $-4$ ta được $d = -4$ và cùng các số đó theo thứ tự ngược lại.
:::

::: solution exr:ari-squares-sum
Viết các số dưới dạng $a - d, a, a + d$. Khi đó $3a = 21$, nên $a = 7$. Các bình phương cho $(7 - d)^2 + 49 + (7 + d)^2 = 147 + 2d^2 = 155$, nên $d^2 = 4$ và $d = \pm 2$. Các số là $5, 7, 9$.
:::

::: solution exr:ari-meet
$120 - 4n = 3 + 5n$ cho $9n = 117$ và $n = 13$: cả hai số hạng đều bằng 68. Khi đó $b_n > a_n$ nghĩa là $9n > 117$, nên $n \ge 14$.
:::

::: solution exr:ari-triangle
Viết các góc dưới dạng $a - d, a, a + d$. Tổng của chúng là $3a = 180^\circ$, nên $a = 60^\circ$. Nếu $60 + d = 2(60 - d)$ thì $d = 20$ và các góc là $40^\circ, 60^\circ, 80^\circ$.
:::

::: solution exr:ari-every-other
$a_{2k+1} - a_{2k-1} = (a_{2k+1} - a_{2k}) + (a_{2k} - a_{2k-1}) = 2d$ với mọi $k$, nên các số hạng có chỉ số lẻ lập thành một cấp số cộng với công sai $2d$. Tương tự, $a_{3k+3} - a_{3k} = 3d$ theo @prop:ari-two-terms.
:::

::: solution exr:ari-product
(a) $a_n = b_n = n$ cho $1, 4, 9, \dots$, không phải cấp số cộng. (b) Viết $a_n = pn + q$ và $b_n = rn + s$. Khi đó $a_{n+1}b_{n+1} - a_n b_n = pr(2n + 1) + ps + qr$. Hiệu này như nhau với mọi $n$ khi và chỉ khi $pr = 0$. Vậy $a_n b_n$ là cấp số cộng khi và chỉ khi một trong hai dãy số là dãy hằng.
:::

::: solution exr:ari-plans
Chi phí là $30 + 12n$ và $15n$. Phòng tập thứ nhất rẻ hơn khi $30 + 12n < 15n$, tức là khi $n > 10$. Với 10 lần tập, cả hai đều tốn 150.
:::

::: hint exr:ari-swap
Gợi ý. Theo @prop:ari-two-terms, $d = \frac{a_n - a_m}{n - m} = \frac{m - n}{n - m} = -1$. Khi đó $a_{m+n} = a_m + n \cdot d$.
:::

::: hint exr:ari-primes
Gợi ý. Xét số hạng $a_{1 + a_1} = a_1 + a_1 d$, và phân tích nó thành nhân tử.
:::

::: hint exr:ari-right-triangle
Gợi ý. Viết các cạnh dưới dạng $a - d, a, a + d$ với $d > 0$. Cạnh dài nhất là cạnh huyền. Khai triển $(a + d)^2 = a^2 + (a - d)^2$ để được $a = 4d$.
:::
