---
title: "Bài tập"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/exercises.md
source_hash: "20cd7258"
translator: agent
reviewed_by: ""
---

::: exercise exr:anbv-trivial {level=1}
Cho $x \ge 3$ và $Q \le \sqrt x$.

1. Hãy đếm các số hạng trong mỗi lớp, và chứng tỏ rằng $\sum_{q \le Q} E^*(x, q) = O(x \log^2 x)$.
2. Hãy dùng @thm:anls-brun-titchmarsh, và chứng tỏ rằng tổng này là $O(x \log x)$. Vậy @thm:anbv-bombieri-vinogradov phải tiết kiệm được bao nhiêu?
:::

::: exercise exr:anbv-from-grh {level=1}
Hãy chứng tỏ rằng giả thuyết Riemann tổng quát kéo theo @eq:anbv-bombieri-vinogradov với $B = A + 2$ và một hằng số tuyệt đối.
:::

::: exercise exr:anbv-totient-sum {level=1}
Hãy chứng tỏ rằng $\sum_{q \le Q} \frac{1}{\varphi(q)} = O(\log Q)$ với $Q \ge 2$, bằng một tích Euler trên các số nguyên tố $p \le Q$ và công thức Mertens. Bạn không được dùng @lem:anbv-phi-sum.
:::

::: exercise exr:anbv-zeta-product {level=1}
Hãy chứng tỏ rằng $\prod_p \big( 1 + \frac{1}{p(p - 1)} \big) = \frac{\zeta(2) \zeta(3)}{\zeta(6)}$, và tính tích trên $p \le 7$.
:::

::: exercise exr:anbv-theta-cost {level=2}
1. Hãy đếm các lũy thừa nguyên tố, và chứng tỏ rằng $0 \le \psi(y; q, a) - \theta(y; q, a) = O(\sqrt x \log x)$ với $2 \le y \le x$ và mọi $q$ và $a$. Bạn có thể tiết kiệm lôgarit ở đâu?
2. Vì sao với $q = 8$ và $a = 1$, hiệu này gần lớn bằng với $q = 1$? Với $q = 8$ và $a = 3$, nó xấp xỉ bằng bao nhiêu?
:::

::: exercise exr:anbv-abel {level=2}
Cho $f(q) \ge 0$ và $F(t) = \sum_{q \le t} \frac{q}{\varphi(q)} f(q)$. Hãy viết $\sum_{R < q \le Q} \frac{f(q)}{\varphi(q)}$ theo $F$ và một tích phân. Từ đó hãy suy ra @eq:anbv-large-conductors từ @thm:anbv-vaughan-mean mà không chia thành các khối.
:::

::: exercise exr:anbv-sieve-weight {level=2}
1. Cho $q$ không có ước chính phương. Có bao nhiêu cặp số nguyên dương $(d, d')$ có bội chung nhỏ nhất là $q$?
2. Cho $A > 0$ và $B = 2A + 15$. Hãy chứng tỏ rằng $\sum_{q \le Q} \mu(q)^2 3^{\omega(q)} E^*(x, q) = O_A\big( x (\log x)^{-A} \big)$ với $x \ge 3$ và $Q \le \sqrt x \, (\log x)^{-B}$.
:::

::: exercise exr:anbv-squarefree-shift {level=2}
Hãy dùng @cor:anbv-pi-form để chứng tỏ rằng số các số nguyên tố $p \le x$ mà $p - 1$ không có ước chính phương là $\operatorname{li}(x) \prod_p \big( 1 - \frac{1}{p(p - 1)} \big) + O_A\big( x (\log x)^{-A} \big)$. Những môđun nào xuất hiện?
:::

::: exercise exr:anbv-omega-shift {level=2}
Hãy chứng tỏ rằng $\sum_{p \le x} \omega(p - 1) = \pi(x) \log\log x + O(\pi(x))$ với $x \ge 3$. Các thừa số nguyên tố lớn hơn $x^{1/3}$ không cần đến định lý nào.
:::

::: exercise exr:anbv-phi-shift {level=2}
Hãy chứng tỏ rằng với mọi $A > 0$ và $x \ge 3$
$$ \sum_{p \le x} \frac{\varphi(p - 1)}{p - 1} = \operatorname{li}(x) \prod_p \Big( 1 - \frac{1}{p(p - 1)} \Big) + O_A\Big( \frac{x}{(\log x)^A} \Big) . $$
:::

::: exercise exr:anbv-almost-all {level=2}
Cho $A \ge 1$, $x \ge 3$ và $Q \le \sqrt x \, (\log x)^{-2A - 5}$. Hãy chứng tỏ rằng $E^*(x, q) \le \frac{x}{\varphi(q) (\log x)^A}$ với mọi $q \le Q$, trừ nhiều nhất $O_A\big( Q (\log x)^{-A} \big)$ ngoại lệ.
:::

::: exercise exr:anbv-fixed-class {level=2}
Giả sử bạn chỉ cần tổng trong @thm:anbv-bombieri-vinogradov với $a = 1$. Hãy đi lại từng bước của chứng minh. Bước nào trở nên dễ hơn? Giá trị lớn nhất theo $a$ biến mất ở đâu, và vì sao ở đó nó không tốn gì?
:::

::: exercise exr:anbv-least-prime {level=3}
Gọi $P(q)$ là số nhỏ nhất sao cho mỗi lớp nguyên tố cùng nhau với $q$ chứa một số nguyên tố $p \le P(q)$. Hãy chứng tỏ rằng có một $B$ sao cho $P(q) \le q^2 (\log q)^B$ với mọi $q \le Q$, trừ nhiều nhất $O\big( \frac{Q}{\log^2 Q} \big)$ ngoại lệ. Hãy dùng @exr:anbv-almost-all với $A = 2$ cho $q$ giữa $Q_1$ và $2Q_1$.
:::

::: exercise exr:anbv-prime-plus-product {level=3}
Gọi $R(n)$ là số cách viết $n = p + ab$ với một số nguyên tố $p$ và các số nguyên $a, b \ge 1$. Hãy chứng tỏ rằng với $n \ge 16$
$$ R(n) = C(n) \, n + O\Big( \frac{n (\log\log n)^2}{\log n} \Big) , \qquad C(n) = \prod_{p \nmid n} \Big( 1 + \frac{1}{p(p - 1)} \Big) \prod_{p \mid n} \Big( 1 - \frac1p \Big) . $$
Chứng minh dùng giá trị lớn nhất theo $y$ trong @cor:anbv-pi-form ở đâu?
:::

::: exercise exr:anbv-bdh-asymptotic {level=3}
Gọi $V(x)$ là vế trái của @eq:anbv-bdh với $Q = x$. Hãy chứng tỏ rằng $V(x) = x^2 \log x + O(x^2 \log\log x)$ với $x \ge 10$, theo các bước sau.

1. Hãy nhân bình phương ra. Hãy chứng tỏ rằng $V(x)$ bằng $\sum \Lambda(m) \Lambda(n)$ trên $q \le x$ và $m, n \le x$ với $m \equiv n \pmod q$ và $\gcd(mn, q) = 1$, trừ đi $C x^2 \log x$, sai khác $O(x^2)$.
2. Hãy chứng tỏ rằng các số hạng với $m = n$ cho $x^2 \log x + O(x^2)$.
3. Hãy chứng tỏ rằng các số hạng với $m \ne n$ cho $2 \sum_{m < n} \Lambda(m) \Lambda(n) \tau(n - m)$, sai khác $O(x)$.
4. Hãy tính tổng này bằng phương pháp của @thm:anbv-titchmarsh với mỗi $m$.
:::

::: exercise exr:anbv-gallagher {level=4 source=gallagher1968}
Bài báo ngắn của Gallagher chứng minh định lý mà không cần các không điểm và không cần đồng nhất thức Vaughan.

1. Cho $L = L(s, \chi)$, và cho $G$ là một hàm bất kỳ. Hãy kiểm tra rằng $\frac{L'}{L} = \frac{L'}{L} (1 - LG)^2 + 2L'G - L' L G^2$.
2. Cho $x \ge 3$, $1 \le z \le x$ và $G(s, \chi) = \sum_{n \le z} \mu(n) \chi(n) n^{-s}$. Hãy chứng tỏ rằng với $\operatorname{Re} s = 1 + \frac{1}{\log x}$ và $R \ge 1$
$$ \sum_{r \le R} \frac{r}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, |1 - L(s, \chi) G(s, \chi)|^2 = O\Big( \Big( 1 + \frac{R^2}{z} \Big) \log^5 x \Big) . $$
3. Hãy đọc bài báo đó. Ông lấy tích phân của mỗi phần trong ba phần trên đường thẳng nào, và ở đó ông cần những giá trị trung bình nào? Hãy so sánh với bốn tổng của Mục 11.3.
:::

::: exercise exr:anbv-compute {level=2 compute=true}
Hãy lập bảng của Mục 11.1 với $x = 10^7$ và $Q = 10, 100, 1000, 3162$. Hãy so sánh các tỉ lệ với các tỉ lệ khi $x = 10^6$.
:::

::: exercise exr:anbv-lean {level=2 lean=true}
Hãy phát biểu và chứng minh trong Lean cận thứ nhất của @lem:anbv-reduction. Cho $\chi$ là một đặc trưng Dirichlet modulo $q \ge 1$. Các tổng $\sum_{n \le N} \Lambda(n) \chi(n)$ và $\sum_{n \le N} \Lambda(n) \chi^*(n)$ khác nhau không quá tổng của $\Lambda(n)$ trên các $n \le N$ không nguyên tố cùng nhau với $q$.
:::

## Thảo luận

- “Trung bình theo $q$” có thể che giấu một môđun xấu. Một môđun xấu làm hỏng những ứng dụng nào, và không ảnh hưởng tới những ứng dụng nào?
- Giả thuyết Riemann tổng quát và định lý đạt tới cùng số mũ $\frac12$ cho tổng các sai số. Mỗi bên nói được điều gì mà bên kia không nói?
- Dự án: chỉ tính các sai số với $a = 1$, cho các môđun vượt quá $\sqrt x$. Tổng này tăng như thế nào so với tổng của các sai số lớn nhất?
