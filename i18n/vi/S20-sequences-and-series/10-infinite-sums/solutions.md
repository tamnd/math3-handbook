---
title: Lời giải
source: content/S20-sequences-and-series/10-infinite-sums/solutions.md
source_hash: "7dfe86c7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:inf-zeno
1. $\frac12, \frac34, \frac78, \frac{15}{16}, \frac{31}{32}$.
2. Ta cần $2^n > 10\,000$. Vì $2^{13} = 8192$ và $2^{14} = 16\,384$, khoảng cách nhỏ hơn $0.0001$ từ $n = 14$ trở đi.
3. Các chặng mất $2$ s, $0.2$ s và $0.02$ s. Theo @thm:gsm-sum, $n$ chặng đầu tiên mất $\frac{20}{9}\left(1 - \frac1{10^n}\right)$ s, và các thời gian này ổn định gần $\frac{20}{9}$ s. Kiểm tra: $10t = 20 + t$ cho $t = \frac{20}{9} \approx 2.22$ s.
4. $2, 0, 2, 0, 2, 0$. Chúng nhảy giữa 2 và 0 và không ổn định.
:::

::: answer chk:inf-partial-sums
1. $\frac12, \frac23, \frac34, \frac45$.
2. Ta cần $\frac1{n + 1} < 0.001$, nên $n + 1 > 1000$. Lựa chọn nhỏ nhất là $N = 1000$.
3. Chuỗi này bằng $5$ lần chuỗi của Zeno, nên tổng là $5 \cdot 1 = 5$.
4. $0.7 + 0.07 + 0.007 + \dots$ Với $a = 0.7$ và $r = 0.1$, $S_n = \frac79\left(1 - \frac1{10^n}\right)$. Khoảng cách $\frac{7}{9 \cdot 10^n}$ nhỏ hơn $\frac1{10^n}$, nên tổng là $\frac79$.
:::

::: answer chk:inf-without-bound
1. $S_n = 2n$. Với mọi số $M$, $S_n > M$ khi $n > \frac M2$, nên các tổng riêng vượt qua mọi số.
2. Theo @thm:gau-sum, $S_n = \frac{n(3n + 7)}{2}$. Vì $S_{24} = 948$ và $S_{25} = 1025$, chúng lớn hơn 1000 từ $n = 25$ trở đi.
3. Với $m = 11$, $H_{2048} \ge 1 + \frac{11}{2} = 6.5 > 6$. (Thật ra $H_n > 6$ ngay từ $n = 227$.)
4. Không. Các số hạng ổn định gần 0 không cho một tổng: chuỗi điều hòa phân kỳ theo @thm:inf-harmonic.
:::

::: answer chk:inf-no-sum
1. $2, -1, 1, -2, 0, -3$. Vì $S_{2m} = -m$, các tổng riêng xuống dưới mọi số, nên chuỗi không có tổng. Các số hạng cũng không thỏa mãn @thm:inf-term-test.
2. $\frac{2k}{k + 3} = 2 - \frac6{k + 3}$, và các số hạng này ổn định gần 2, không phải gần 0. Vậy chuỗi phân kỳ.
3. Không. Các số hạng ổn định gần 0 không chứng minh được có tổng (@pit:inf-converse). Chuỗi này đúng là có tổng, nhưng lý do là @ex:inf-squares.
4. $1 + (-1 + 1) + (-1 + 1) + \dots$ giữ lại các tổng riêng $S_1, S_3, S_5, \dots$, và chúng đều bằng 1.
:::

::: answer chk:inf-compare
1. $\frac1{k^3} \le \frac1{k^2}$, nên mỗi tổng riêng không vượt quá tổng riêng tương ứng của $\sum \frac1{k^2}$, mà tổng riêng này nhỏ hơn 2. Theo @thm:inf-bounded, chuỗi có tổng.
2. Có. $\frac1{10^k + k} < \frac1{10^k}$, và $\sum \frac1{10^k} = 0.111\dots = \frac19$. Phần 1 của @thm:inf-compare cho một tổng.
3. Không. $\frac2k \ge \frac1k$, và chuỗi điều hòa phân kỳ, nên ta áp dụng phần 2 của @thm:inf-compare.
4. $s_4 = \frac{65}{24} \approx 2.7083$, và $\frac{65}{24} < e \le \frac{65}{24} + \frac1{96} = \frac{87}{32} = 2.71875$.
:::

## Bài tập

::: solution exr:inf-first-sums
(a) $0.1, 0.11, 0.111, 0.1111$: chúng có vẻ ổn định gần $0.111\dots = \frac19$. (b) $1, 3, 6, 10$: chúng lớn lên. (c) $1, -1, 2, -2$: chúng nhảy qua lại và ngày càng cách xa nhau. Chỉ có (a) có vẻ ổn định.
:::

::: solution exr:inf-tolerance
Ta cần $2^N > \frac1\varepsilon$. Với $\varepsilon = 0.1$: $2^N > 10$, nên $N = 4$. Với $\varepsilon = 0.01$: $2^N > 100$, nên $N = 7$. Với $\varepsilon = 0.0001$: $2^N > 10\,000$, nên $N = 14$.
:::

::: solution exr:inf-decimals
$0.5 + 0.05 + \dots$ có $S_n = \frac59\left(1 - \frac1{10^n}\right)$, nên $0.555\dots = \frac59$. $0.12 + 0.0012 + \dots$ có $a = 0.12$ và $r = 0.01$, nên $S_n = \frac{0.12}{0.99}\left(1 - \frac1{100^n}\right)$ và $0.1212\dots = \frac{12}{99} = \frac4{33}$.
:::

::: solution exr:inf-use-rules
(a) $7 \cdot 1 = 7$. (b) $4 \cdot 1 = 4$. (c) $1 - 1 = 0$, với hệ số $c = -1$ cho chuỗi thứ hai.
:::

::: solution exr:inf-which-test
(a) Các số hạng $1 + \frac1k$ ổn định gần 1, nên chuỗi phân kỳ. (b) $|a_k| = 3$ với mọi $k$, nên chuỗi phân kỳ. (c) Các số hạng ổn định gần 0, nên phép thử không nói gì. Thật ra chuỗi phân kỳ, vì các tổng riêng của nó là $H_{n+5} - H_5$.
:::

::: solution exr:inf-down
Các số hạng là $a_k = 13 - 3k$, nên $a_k \le -2$ với $k \ge 5$. Với $n \ge 5$, $S_n \le S_4 - 2(n - 4) = 22 - 2(n - 4)$, và số này xuống dưới mọi số. Vậy chuỗi phân kỳ, theo nhận xét sau @prop:inf-beyond. Các số hạng cũng không thỏa mãn @thm:inf-term-test.
:::

::: solution exr:inf-hare
Các chặng mất $\frac{72}{8} = 9$ s, rồi $\frac{7.2}{8} = 0.9$ s, rồi $0.09$ s. Theo @thm:gsm-sum, $n$ chặng đầu tiên mất $10\left(1 - \frac1{10^n}\right)$ s, nên tổng thời gian là $10$ s. Kiểm tra: $8t = 72 + 0.8t$ cho $7.2t = 72$, nên $t = 10$.
:::

::: solution exr:inf-odd-pairs
$\left|\frac{n}{2n + 1} - \frac12\right| = \frac1{2(2n + 1)}$, và số này nhỏ hơn $\varepsilon$ khi $2n + 1 > \frac1{2\varepsilon}$. Vậy tổng là $\frac12$. Với $\varepsilon = 0.01$, ta cần $2n + 1 > 50$, nên $N = 25$.
:::

::: solution exr:inf-gap-two
$\frac1k - \frac1{k + 2} = \frac{(k + 2) - k}{k(k + 2)} = \frac2{k(k + 2)}$. Phần lớn các số hạng triệt tiêu nhau, và $S_n = 1 + \frac12 - \frac1{n + 1} - \frac1{n + 2}$. Khoảng cách tới $\frac32$ nhỏ hơn $\frac2{n + 1}$, nên tổng là $\frac32$.
:::

::: solution exr:inf-three-factors
$\frac1{k(k + 1)} - \frac1{(k + 1)(k + 2)} = \frac{(k + 2) - k}{k(k + 1)(k + 2)} = \frac2{k(k + 1)(k + 2)}$. Với $b_k = \frac1{k(k + 1)}$, @thm:sig-telescope cho $S_n = \frac12\left(\frac12 - \frac1{(n + 1)(n + 2)}\right)$. Tổng là $\frac14$.
:::

::: solution exr:inf-upper
Bước cơ sở: $H_1 = 1 \le 1$. Bước quy nạp: để có $H_{2^{m+2} - 1}$, ta cộng thêm vào $H_{2^{m+1} - 1}$ các số hạng từ $\frac1{2^{m+1}}$ đến $\frac1{2^{m+2} - 1}$, tức là $2^{m+1}$ số hạng. Mỗi số hạng không vượt quá $\frac1{2^{m+1}}$, nên chúng cộng thêm nhiều nhất là 1, và $H_{2^{m+2} - 1} \le m + 2$. Vì $2^m \le 2^{m+1} - 1$ và các tổng riêng tăng, $H_{2^m} \le H_{2^{m+1} - 1} \le m + 1$.
:::

::: solution exr:inf-doubling
Tom giả sử rằng chuỗi có một tổng $S$. Theo @thm:gsm-sum, các tổng riêng của nó là $2^n - 1$, và chúng lớn vượt mọi số. Theo @prop:inf-beyond, chuỗi phân kỳ, nên không có số $S$ nào để tính toán với nó.
:::

::: solution exr:inf-odd-harmonic
Nếu $\sum \frac1{2k}$ có một tổng $A$, thì theo @prop:inf-rules, $\sum \frac1k = \sum 2 \cdot \frac1{2k}$ sẽ có tổng $2A$. Điều này mâu thuẫn với @thm:inf-harmonic, nên $\sum \frac1{2k}$ phân kỳ. Vì $\frac1{2k - 1} \ge \frac1{2k}$, phần 2 của @thm:inf-compare chứng tỏ rằng $1 + \frac13 + \frac15 + \dots$ phân kỳ.
:::

::: solution exr:inf-decide
(a) Có: $\frac1{k \cdot 2^k} \le \frac1{2^k}$, và tổng không vượt quá 1. (b) Không: $2k + 1 \le 3k$, nên $\frac1{2k + 1} \ge \frac13 \cdot \frac1k$, và $\sum \frac13 \cdot \frac1k$ phân kỳ như trong @exr:inf-odd-harmonic. (c) Không: $k^2 + 1 \le 2k^2$, nên $\frac{k}{k^2 + 1} \ge \frac1{2k}$. (d) Không: các số hạng ổn định gần 1, không phải gần 0.
:::

::: hint exr:inf-root-sum
Gợi ý. Mỗi số hạng trong $n$ số hạng đều ít nhất bằng $\frac1{\sqrt n}$, nên tổng ít nhất bằng $n \cdot \frac1{\sqrt n} = \sqrt n$. Với một số $M > 0$, $\sqrt n > M$ khi $n > M^2$. Sau đó dùng @prop:inf-beyond.
:::

::: hint exr:inf-five-thirds
Gợi ý. Vế phải bằng $\frac1{k^2 - \frac14}$, lớn hơn $\frac1{k^2}$. Tổng của vế phải từ $k = 2$ đến $n$ thu gọn thành $\frac23 - \frac1{n + \frac12} < \frac23$. Vậy $S_n < 1 + \frac23 = \frac53 \approx 1.667$, và quả thật $\frac{\pi^2}{6} \approx 1.645 < \frac53$.
:::

::: hint exr:inf-squares-of-terms
Gợi ý. Theo @thm:inf-term-test, có một $K$ sao cho $a_k < 1$ với $k \ge K$, và khi đó $a_k^2 \le a_k$. Vậy mọi tổng riêng của $\sum a_k^2$ đều không vượt quá $a_1^2 + \dots + a_{K-1}^2 + S$, trong đó $S$ là tổng của $\sum a_k$. Dùng bước đầu tiên của chứng minh @thm:inf-compare, rồi dùng @thm:inf-bounded.
:::
