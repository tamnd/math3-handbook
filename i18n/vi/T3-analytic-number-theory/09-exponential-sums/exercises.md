---
title: "Bài tập"
source: content/T3-analytic-number-theory/09-exponential-sums/exercises.md
source_hash: "253ee1ce"
translator: agent
reviewed_by: ""
---

::: exercise exr:anex-root-of-unity {level=1}
Cho $q \ge 2$. Hãy tìm $|\sum_{n \le N} e(\frac nq)|$ như một hàm của $N$. Với những $N$ nào thì nó bằng 0? Giá trị lớn nhất của nó là bao nhiêu khi $q$ chẵn?
:::

::: exercise exr:anex-distance-period {level=1}
Cho $\gcd(a, q) = 1$. Hãy chứng tỏ rằng $\sum_{n = 1}^q \lVert \frac{an}{q} \rVert$ bằng $\frac q4$ khi $q$ chẵn và bằng $\frac{q^2 - 1}{4q}$ khi $q$ lẻ.
:::

::: exercise exr:anex-real {level=1}
Hãy chứng tỏ rằng $S(a, b; q)$ là số thực và $S(a, b; q) = S(b, a; q)$.
:::

::: exercise exr:anex-near-half {level=1}
Cho $f'$ đơn điệu với $|f'(x) - \frac12| \le \frac14$ trên $[a, b]$. Hãy chứng tỏ rằng $|\sum_{n = a}^b e(f(n))| \le 1 + \sqrt2$. Khi $f' = \frac12$, tổng có thể có những độ lớn nào?
:::

::: exercise exr:anex-weyl-two {level=2}
Cho $f(x) = \alpha x^2 + \beta x$, và cho $\alpha$ và $\frac aq$ như trong @thm:anex-weyl. Hãy chứng tỏ rằng $|\sum_{n \le N} e(f(n))|^2 \le 12 (\frac{N^2}{q} + N + q) \log 8q$.
:::

::: exercise exr:anex-squares-rate {level=2}
Đặt $S_k = \sum_{n \le N} e(kn^2\alpha)$, và cho $\alpha$ và $\frac aq$ như trong @thm:anex-weyl.

1. Hãy chứng tỏ rằng $\sum_{k \le H} |S_k|^2 = O_\varepsilon((HNq)^\varepsilon (\frac{HN^2}{q} + HN + q))$ với các số nguyên $H, N \ge 1$.
2. Cho $\alpha = \sqrt2$ và $0 \le c < d \le 1$. Hãy chứng tỏ rằng trong các số $n \le N$ có $(d - c) N + O_\varepsilon(N^{1/2 + \varepsilon})$ số thỏa mãn $c \le \{n^2 \sqrt2\} < d$.
:::

::: exercise exr:anex-heilbronn {level=2}
Hãy chứng tỏ rằng với mọi số thực $\alpha$, mọi $N \ge 1$ và mọi $\varepsilon > 0$, có một $n \le N$ với $\lVert n^2\alpha \rVert = O_\varepsilon(N^{-1/2 + \varepsilon})$. Hãy dùng @exr:anex-squares-rate và chuỗi Fourier của $\max(0, 1 - K \lVert x \rVert)$.
:::

::: exercise exr:anex-difference-theorem {level=2}
Giả sử với mỗi số nguyên $h \ge 1$, dãy $x_{n + h} - x_n$ phân bố đều modulo 1. Hãy chứng tỏ rằng $x_n$ phân bố đều modulo 1.
:::

::: exercise exr:anex-zeta-block {level=2}
Hãy chứng tỏ rằng $|\sum_{N < n \le 2N} n^{it}| \le 2.4 \sqrt t + 30.1 \frac{N}{\sqrt t}$ với $t \ge 1$. Nếu không kể các hằng số, cận này tốt hơn cận tầm thường với những $N$ nào, và @thm:anex-kusmin-landau tốt hơn với những $N$ nào?
:::

::: exercise exr:anex-mobius-sum {level=2}
Cho $N$, $\alpha$ và $\frac aq$ như trong @thm:anex-vinogradov. Dùng @lem:anex-vaughan-mobius và $U = V = \lfloor N^{1/3} \rfloor$, hãy chứng tỏ rằng
$$ \sum_{n \le N} \mu(n) e(n\alpha) = O\Big( \Big( \frac{N}{\sqrt q} + N^{5/6} + \sqrt{Nq} \Big) \log^3 N \Big) . $$
:::

::: exercise exr:anex-last-digit {level=2}
Cho $\alpha$ là số vô tỉ. Hãy chứng tỏ rằng các số $p\alpha$, với các số nguyên tố $p$ có chữ số cuối là 3, phân bố đều modulo 1.
:::

::: exercise exr:anex-small-inverses {level=2}
Cho $p$ là một số nguyên tố và $1 \le M, N < p$. Hãy chứng tỏ rằng có $\frac{MN}{p} + O(p^{3/4} \log^2 p)$ cặp $(m, n)$ với $m \le M$ và $n \le N$ thỏa mãn $mn \equiv 1 \pmod p$.
:::

::: exercise exr:anex-zeta-one {level=3}
Hãy chứng tỏ rằng $\zeta(1 + it) = O\big( \frac{\log t}{\log\log t} \big)$ với $t \ge 3$.
:::

::: exercise exr:anex-piltz {level=3}
Cho $\tau_3(n)$ là số các bộ $(a, b, c)$ với $abc = n$. Hãy chứng tỏ rằng $\sum_{n \le x} \tau_3(n) = x P(\log x) + O(x^{3/5} \log x)$ với $x \ge 2$, trong đó $P$ là một đa thức bậc 2. Hãy viết $\tau_3 = \tau * \mathbf 1$ và dùng @thm:anex-divisor.
:::

::: exercise exr:anex-kloosterman-powers {level=3}
1. Cho $\gcd(q, r) = 1$, $r \bar r \equiv 1 \pmod q$ và $q \bar q \equiv 1 \pmod r$. Hãy chứng tỏ rằng $S(a, b; qr) = S(a \bar r, b \bar r; q) \, S(a \bar q, b \bar q; r)$.
2. Cho $p$ là một số nguyên tố lẻ, $p \nmid ab$ và $q = p^{2m}$ với $m \ge 1$. Hãy chứng tỏ rằng $|S(a, b; q)| \le 2 \sqrt q$.
:::

::: exercise exr:anex-exponent-pairs {level=4 source=vandercorput1922}
Ta gọi $(\kappa, \lambda)$ là một *cặp số mũ* nếu $\sum_{N < n \le 2N} e(f(n)) = O(D^\kappa N^\lambda)$ mỗi khi $f'$ có độ lớn $D \ge 1$ và $f$ giống một lũy thừa.

1. Hãy đọc bài báo năm 1922 của van der Corput. Ông chứng minh số mũ nào trong bài toán ước số?
2. Hai quá trình biến $(\kappa, \lambda)$ thành $\big( \frac{\kappa}{2\kappa + 2}, \frac{\kappa + \lambda + 1}{2\kappa + 2} \big)$ và thành $(\lambda - \frac12, \kappa + \frac12)$. Hãy giải thích công thức thứ nhất bằng @eq:anex-difference-step.
3. Bắt đầu từ $(0, 1)$. Bạn tìm được những số mũ nào cho $\zeta(\frac12 + it)$?
:::

::: exercise exr:anex-discrepancy {level=2 compute=true}
Với $\alpha = \frac{\sqrt5 - 1}{2}$, $\sqrt2$ và $\sqrt3$, xét tỉ lệ các số nguyên tố $p \le 10^6$ thỏa mãn $c \le \{p\alpha\} < d$. Hãy tìm hiệu lớn nhất giữa $d - c$ và tỉ lệ này. Hãy so sánh với lũy thừa $-\frac12$ của số các số nguyên tố.
:::

::: exercise exr:anex-lean {level=2 lean=true}
Hãy chứng minh @lem:anex-geometric trong Lean cho các số nguyên $0 \le n < N$.
:::

## Thảo luận

- Hãy dùng một hình vẽ để giải thích cho một người bạn vì sao chuyến đi với các bước $e(n\alpha)$ không ra khỏi một đĩa.
- “Các số nguyên tố không nhìn thấy tỉ lệ vàng.” Định lý nào nói điều này?
- Dự án: chiếu các tổng riêng của $e(n^2\alpha)$ thành một đoạn phim với $\alpha$ gần $\frac13$. Bạn thấy gì?
