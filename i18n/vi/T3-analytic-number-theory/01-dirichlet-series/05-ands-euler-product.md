---
title: "Tích Euler"
source: content/T3-analytic-number-theory/01-dirichlet-series/05-ands-euler-product.md
source_hash: "a211dc64"
translator: agent
reviewed_by: ""
---

Chỉ lấy các số nguyên không có ước nguyên tố nào khác 2 và 3. Tích của $1 + 2^{-s} + 4^{-s} + \cdots$ và $1 + 3^{-s} + 9^{-s} + \cdots$ chứa mỗi số $2^i 3^j$ đúng một lần. Với tất cả các số nguyên tố, ta được mỗi số nguyên một lần, vì cách phân tích ra thừa số nguyên tố là duy nhất. Đây là tích Euler của $\zeta(s)$ (@thm:gz-euler-product). Cách làm này cũng dùng được khi các hệ số tạo thành một hàm nhân tính (@def:arf-multiplicative).

::: theorem thm:ands-euler-product (Tích Euler của một hàm nhân tính)
Cho $f$ là một hàm nhân tính, và cho $F(s) = \sum f(n) n^{-s}$ hội tụ tuyệt đối tại $s$. Khi đó
$$ F(s) = \prod_p \Big( 1 + \frac{f(p)}{p^s} + \frac{f(p^2)}{p^{2s}} + \cdots \Big) , $$ {#eq:ands-euler-product}
trong đó tích theo các số nguyên tố hội tụ tuyệt đối. Nếu $f$ nhân tính hoàn toàn, thì
$$ F(s) = \prod_p \frac{1}{1 - f(p) p^{-s}} , $$ {#eq:ands-euler-complete}
và $F(s) \ne 0$.
:::

::: proof
Đặt $u_p = \sum_{k \ge 1} f(p^k) p^{-ks}$. Các lũy thừa của số nguyên tố là những số nguyên khác nhau, nên $\sum_p \lvert u_p \rvert \le \sum_n \lvert f(n) \rvert n^{-\sigma} < \infty$. Theo @thm:ent-product-convergence, tích của các thừa số $1 + u_p$ hội tụ, và nó chỉ bằng 0 khi có một thừa số bằng 0.

Cho $N \ge 2$, và nhân các thừa số với $p \le N$. Đây là một tích hữu hạn của các chuỗi hội tụ tuyệt đối, nên ta có thể nhân ra và sắp xếp các số hạng tùy ý. Mỗi cách chọn các số mũ $k_p \ge 0$ với $p \le N$ cho tích của các số $f(p^{k_p}) p^{-k_p s}$, và tích này là $f(n) n^{-s}$ với $n = \prod_{p \le N} p^{k_p}$. Theo @thm:fundamental-theorem-arithmetic, mỗi số nguyên $n$ có mọi ước nguyên tố không vượt quá $N$ xuất hiện đúng một lần. Mọi $n \le N$ đều nằm trong số đó. Vậy tích hữu hạn sai khác $F(s)$ không quá $\sum_{n > N} \lvert f(n) \rvert n^{-\sigma}$, và tổng này tiến tới 0.

Nếu $f$ nhân tính hoàn toàn, thì $f(p^k) p^{-ks} = (f(p) p^{-s})^k$. Chuỗi hình học hội tụ, nên $\lvert f(p) p^{-s} \rvert < 1$, và thừa số là $\frac{1}{1 - f(p) p^{-s}} \ne 0$.
:::

## Một bảng các chuỗi

Để tìm hàm ứng với một $f$ nhân tính, hãy viết $X = p^{-s}$ và tính tổng của chuỗi trong thừa số tại $p$. Hãy so sánh nó với các lũy thừa của $\frac{1}{1 - X}$ ứng với $\zeta(s)$, của $\frac{1}{1 - pX}$ ứng với $\zeta(s - 1)$ và của $\frac{1}{1 - X^2}$ ứng với $\zeta(2s)$.

::: example ex:ands-two-omega (Hai thừa số)
Hàm $2^{\omega(n)}$ bằng 2 tại mỗi lũy thừa $p^k$ của số nguyên tố với $k \ge 1$. Thừa số của nó là $1 + 2X + 2X^2 + \cdots = \frac{1 + X}{1 - X} = \frac{1 - X^2}{(1 - X)^2}$. Vậy chuỗi của nó là $\frac{\zeta(s)^2}{\zeta(2s)}$ với $\sigma > 1$. Hàm $\sigma(n)$ bằng $1 + p + \cdots + p^k$ tại $p^k$. Tích của $1 + X + X^2 + \cdots$ và $1 + pX + p^2X^2 + \cdots$ có các hệ số này, nên chuỗi là $\zeta(s)\, \zeta(s - 1)$ với $\sigma > 2$.
:::

| $f(n)$ | thừa số tại $p$, với $X = p^{-s}$ | chuỗi | hội tụ tuyệt đối |
| --- | --- | --- | --- |
| $1$ | $\frac{1}{1 - X}$ | $\zeta(s)$ | $\sigma > 1$ |
| $\mu(n)$ | $1 - X$ | $\frac{1}{\zeta(s)}$ | $\sigma > 1$ |
| $\mu(n)^2$ | $1 + X$ | $\frac{\zeta(s)}{\zeta(2s)}$ | $\sigma > 1$ |
| $\lambda(n)$ | $\frac{1}{1 + X}$ | $\frac{\zeta(2s)}{\zeta(s)}$ | $\sigma > 1$ |
| $\tau(n)$ | $\frac{1}{(1 - X)^2}$ | $\zeta(s)^2$ | $\sigma > 1$ |
| $2^{\omega(n)}$ | $\frac{1 + X}{1 - X}$ | $\frac{\zeta(s)^2}{\zeta(2s)}$ | $\sigma > 1$ |
| $\varphi(n)$ | $\frac{1 - X}{1 - pX}$ | $\frac{\zeta(s - 1)}{\zeta(s)}$ | $\sigma > 2$ |
| $\sigma(n)$ | $\frac{1}{(1 - X)(1 - pX)}$ | $\zeta(s)\, \zeta(s - 1)$ | $\sigma > 2$ |
| $\log n$ | không nhân tính | $-\zeta'(s)$ | $\sigma > 1$ |
| $\Lambda(n)$ | không nhân tính | $-\frac{\zeta'(s)}{\zeta(s)}$ | $\sigma > 1$ |

Các dòng của $\mu(n)^2$ và $\lambda(n)$ là @exr:ands-squarefree-series.

Một thừa số $\zeta(2s)$ có ý nghĩa gì? Chuỗi $\zeta(2s) = \sum m^{-2s}$ có hệ số 1 tại các số chính phương và 0 tại các số khác. Mỗi số nguyên viết được theo đúng một cách thành tích của một số chính phương và một số không có ước chính phương, nên $\zeta(s) = \zeta(2s) \cdot \frac{\zeta(s)}{\zeta(2s)}$. Một thừa số $\zeta(2s)$ ở mẫu lấy các số chính phương ra, như @fig:ands-table cho thấy.

::: figure fig:ands-table {fig=t3-ands-table width=1}
Các hệ số của năm chuỗi với $n \le 30$. Ô vuông đậm là hệ số $1$, ô vuông rỗng là $-1$, và dấu chấm là $0$. Ở hàng cuối, hệ số lớn hơn 1 được in trong ô vuông.
:::

## Lôgarit của hàm zeta

Từ tích này ta được một chuỗi của lôgarit, và phần đầu của chuỗi này là một tổng theo các số nguyên tố. Theo @eq:gz-log-zeta, với $\sigma > 1$ thực,
$$ \log \zeta(\sigma) = \sum_p \sum_{k = 1}^{\infty} \frac{1}{k p^{k\sigma}} = \sum_p \frac{1}{p^\sigma} + \sum_p \sum_{k \ge 2} \frac{1}{k p^{k\sigma}} . $$ {#eq:ands-log-zeta}
Tổng kép với $k \ge 2$ không vượt quá $\sum_p \frac{1}{2 p (p - 1)} < \frac12$, kể cả tại $\sigma = 1$. Vế trái là $\log \frac{1}{\sigma - 1} + O(\sigma - 1)$ với $1 < \sigma \le 2$. Vậy $\sum p^{-\sigma} = \log \frac{1}{\sigma - 1} + O(1)$, và biểu thức này không bị chặn khi $\sigma \to 1$. Bằng cách này Euler thấy rằng $\sum \frac1p$ phân kỳ, và T1 có một chứng minh khác (@prop:cheb-reciprocals). Trong @sec:ands-mertens, cũng đẳng thức này cho hằng số trong tổng của $\frac1p$ với $p \le x$.

::: check chk:ands-euler-product
1. Cho $f(n) = 1$ với $n$ lẻ và $f(n) = 0$ với $n$ chẵn. Viết chuỗi của $f$ theo $\zeta(s)$.
2. Hàm nhân tính nào có thừa số $1 + X^2 + X^4 + \cdots$?
3. Dùng bảng để viết $\mu(n)^2$ thành tích chập của hai hàm.
:::
