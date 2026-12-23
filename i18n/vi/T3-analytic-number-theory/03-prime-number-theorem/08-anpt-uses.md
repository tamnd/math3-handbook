---
title: "Các ứng dụng đầu tiên"
source: content/T3-analytic-number-theory/03-prime-number-theorem/08-anpt-uses.md
source_hash: "4edcb14e"
translator: agent
reviewed_by: ""
---

Một công thức tiệm cận cho $\pi(x)$ trả lời những câu hỏi mà các cận Chebyshev để ngỏ.

## Số nguyên tố trong các khoảng ngắn

Định đề Bertrand cho một số nguyên tố giữa $n$ và $2n$. Số các số nguyên tố trong $(x, 1.1x]$ là 106 với $x = 10^4$ và 7216 với $x = 10^6$. Định lý số nguyên tố giải thích các con số này.

::: corollary cor:anpt-short-intervals (Số nguyên tố giữa x và (1 + ε)x)
Cho $\varepsilon > 0$. Khi đó $\pi((1 + \varepsilon)x) - \pi(x) \sim \frac{\varepsilon x}{\log x}$ khi $x \to \infty$. Vậy có một số $x_0(\varepsilon)$ sao cho với mọi $x \ge x_0(\varepsilon)$ có một số nguyên tố $p$ với $x < p \le (1 + \varepsilon)x$.
:::

::: proof
Vì $\log((1 + \varepsilon)x) \sim \log x$, từ @thm:anpt-prime-number ta được $\pi((1 + \varepsilon)x) \cdot \frac{\log x}{x} \to 1 + \varepsilon$. Trừ đi giới hạn $\pi(x) \cdot \frac{\log x}{x} \to 1$, ta được điều phải chứng minh.
:::

Nói riêng, $\frac{p_{n + 1}}{p_n} \to 1$.

::: pitfall pit:anpt-short
Trong hệ quả này, $\varepsilon$ cố định còn $x \to \infty$. Định lý không nói gì về khoảng $(x, x + \sqrt x]$, vì sai số $o\big( \frac{x}{\log x} \big)$ của nó có thể lớn hơn số các số nguyên tố trong khoảng đó.
:::

## Bội chung nhỏ nhất

Theo T1 (@exr:cheb-lcm), $\psi(n) = \log \operatorname{lcm}(1, 2, \dots, n)$. Vậy $\psi(n) \sim n$ nói rằng $\operatorname{lcm}(1, 2, \dots, n) = e^{n + o(n)}$, và căn bậc $n$ của số này tiến tới $e$. Với $n = 100$, bội chung này có 41 chữ số, và căn bậc 100 của nó là $e^{0.940453} = 2.561$. Với $n = 10^6$, căn là $e^{0.99958660} = 2.7172$. Định lý số nguyên tố tương đương với giới hạn này, theo @prop:anpt-equivalents.

## Khoảng cách giữa các số nguyên tố

Hai số nguyên tố liên tiếp cách nhau bao xa? Trung bình của $N$ khoảng cách đầu tiên là $\frac{p_{N + 1} - 2}{N} \sim \log N$, vì $p_{N + 1} \sim N \log N$. Với $N = 78\,498$, số nguyên tố $p_{N + 1}$ là $1\,000\,003$, và khoảng cách trung bình là $12.739$. Từng khoảng cách riêng lẻ thì khác xa trung bình. Giữa $492\,113$ và số nguyên tố tiếp theo có một khoảng cách bằng 114, khoảng cách lớn nhất với các số nguyên tố nhỏ hơn $10^6$. Còn khoảng cách 2 vẫn xuất hiện ở gần $10^6$, chẳng hạn với $999\,959$ và $999\,961$.

## Tích của hai số nguyên tố

Có bao nhiêu số nguyên không vượt quá $x$ là tích của hai số nguyên tố? Với $x = 30$ đó là $4, 6, 9, 10, 14, 15, 21, 22, 25, 26$, mười số. Với $x$ lớn, ta lấy tổng theo $p$, thừa số nguyên tố nhỏ hơn trong hai thừa số. Với mỗi $p$ nhỏ, có khoảng $\frac{x}{p \log x}$ số nguyên tố $q$ với $pq \le x$, và $\sum \frac1p$ vào khoảng $\log \log x$.

::: proposition prop:anpt-two-primes (Tích của hai số nguyên tố)
Gọi $\pi_2(x)$ là số các số nguyên $n \le x$ có dạng $n = pq$ với các số nguyên tố $p \le q$. Các bình phương $p^2$ cũng được tính. Khi $x \to \infty$
$$ \pi_2(x) \sim \frac{x \log \log x}{\log x} . $$ {#eq:anpt-two-primes}
:::

::: proof
Thừa số nguyên tố nhỏ hơn trong hai thừa số thỏa mãn $p \le \sqrt x$, và với mỗi $p$ như vậy số nguyên tố $q$ chạy từ $p$ đến $\frac xp$. Vậy $\pi_2(x) = \sum_{p \le \sqrt x} \big( \pi(\frac xp) - \pi(p) + 1 \big)$. Phần $\sum_{p \le \sqrt x} (\pi(p) - 1)$ không vượt quá $\pi(\sqrt x)^2 = O\big( \frac{x}{\log^2 x} \big)$. Đây cũng là một cận cho số các bình phương.

Lấy $\varepsilon > 0$. Với $p \le \sqrt x$ ta có $\frac xp \ge \sqrt x$. Vậy khi $x$ lớn, tất cả các số này nằm trong phạm vi mà $\pi(y)$ khác $\frac{y}{\log y}$ không quá $\varepsilon \frac{y}{\log y}$. Ta cần tổng $S(x) = \sum_{p \le \sqrt x} \frac{1}{p \log(x/p)}$. Với $u = \frac{\log p}{\log x} \le \frac12$ ta có $\log \frac xp = (1 - u) \log x$ và $1 \le \frac{1}{1 - u} \le 1 + 2u$. Theo @thm:ands-mertens, $\sum_{p \le \sqrt x} \frac1p = \log \log \sqrt x + O(1) = \log \log x + O(1)$ và $\sum_{p \le \sqrt x} \frac{\log p}{p} = O(\log x)$. Vậy
$$ S(x) = \frac{1}{\log x} \Big( \log \log x + O(1) + \frac{2}{\log x}\, O(\log x) \Big) = \frac{\log \log x}{\log x} + O\Big( \frac{1}{\log x} \Big) . $$
Vậy $\pi_2(x)$ nằm giữa $(1 - \varepsilon)\, x S(x)$ và $(1 + \varepsilon)\, x S(x)$, sai khác $O\big( \frac{x}{\log^2 x} \big)$. Điều này đúng với mọi $\varepsilon > 0$ khi $x$ lớn, và từ đó ta được điều phải chứng minh.
:::

| $x$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- |
| $\pi_2(x)$ | 34 | 299 | 2 625 | 23 378 | 210 035 |
| $\frac{x \log \log x}{\log x}$ | 33.2 | 279.8 | 2 410.7 | 21 223.7 | 190 061.2 |

Tại $10^6$ thương là $1.105$. Số hạng tiếp theo chỉ nhỏ hơn $\log \log x$ lần, và tại $10^6$ số này là $2.6$. Vậy các tích của hai số nguyên tố xuất hiện nhiều hơn các số nguyên tố, gấp khoảng $\log \log x$ lần, một thừa số tăng chậm. Với tích của $k$ số nguyên tố, xem @exr:anpt-k-primes.

::: check chk:anpt-uses
1. Có khoảng bao nhiêu số nguyên tố có đúng 100 chữ số?
2. Căn bậc $n$ của tích các số nguyên tố không vượt quá $n$, tức là $\sqrt[n]{p_1 p_2 \cdots p_{\pi(n)}}$, có giới hạn nào?
3. Nếu không tính các bình phương thì @eq:anpt-two-primes còn đúng không? Bao nhiêu trong 210 035 tích không vượt quá $10^6$ là bình phương?
:::
