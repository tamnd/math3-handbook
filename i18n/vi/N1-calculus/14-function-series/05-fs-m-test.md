---
title: Chuỗi hàm và tiêu chuẩn M
source: content/N1-calculus/14-function-series/05-fs-m-test.md
source_hash: "d215efb8"
translator: agent
reviewed_by: ""
---

Chuỗi $\sum_{k \ge 1} x^k/k^2$ hội tụ tại mỗi $x \in [-1, 1]$ theo @thm:comparison-test, vì $|x^k/k^2| \le 1/k^2$ và $\sum 1/k^2$ hội tụ (@prop:p-series). Tổng của nó là một hàm trên $[-1, 1]$. Hàm này có liên tục không? Mỗi tổng riêng là một đa thức, nên câu hỏi là các tổng riêng có hội tụ đều hay không.

::: definition def:fs-series-of-functions (Chuỗi hàm)
Cho $u_k : D \to \mathbb{R}$ với $k \ge 1$. **Chuỗi hàm** $\sum_{k \ge 1} u_k$ là dãy các tổng riêng $s_n = u_1 + \cdots + u_n$ của nó. Chuỗi hội tụ điểm, hoặc hội tụ đều, trên $D$ khi $(s_n)$ hội tụ như vậy, và tổng của chuỗi là giới hạn $f = \lim s_n$, viết là $f(x) = \sum_{k=1}^\infty u_k(x)$.
:::

::: lean def:fs-series-of-functions
:::

Định nghĩa này lặp lại @def:series-converges tại mỗi điểm, và thêm vào sự hội tụ đều. Tiêu chuẩn Cauchy của @prop:uniform-cauchy trở thành một tiêu chuẩn chỉ cần một chuỗi số.

::: theorem thm:weierstrass-m-test (Tiêu chuẩn M Weierstrass)
Cho $u_k : D \to \mathbb{R}$, và cho các số $M_k$ thỏa
$$ |u_k(x)| \le M_k \quad\text{với mọi } x \in D \text{ và mọi } k , \qquad \sum_{k=1}^\infty M_k \text{ hội tụ} . $$
Khi đó $\sum u_k$ hội tụ đều trên $D$, hội tụ tuyệt đối tại mỗi $x \in D$, và tổng $f$ của nó thỏa
$$ |f(x) - s_n(x)| \le \sum_{k = n+1}^\infty M_k \quad\text{với mọi } x \in D . $$ {#eq:fs-m-tail}
:::

::: proof
Với $m > n$ và $x \in D$,
$$ |s_m(x) - s_n(x)| = \left| \sum_{k=n+1}^m u_k(x) \right| \le \sum_{k=n+1}^m M_k . $$
Cho $\varepsilon > 0$. Theo @prop:ser-cauchy, có một $N$ sao cho $\sum_{k=n+1}^m M_k < \varepsilon$ với mọi $m > n \ge N$. Vậy các tổng riêng thỏa @eq:fs-uniform-cauchy, và chúng hội tụ đều theo @prop:uniform-cauchy. Sự hội tụ tuyệt đối tại mỗi $x$ là @thm:comparison-test áp dụng cho $|u_k(x)| \le M_k$. Để có @eq:fs-m-tail, cho $m \to \infty$ trong công thức ở trên và dùng @prop:limit-preserves-le.
:::

::: lean thm:weierstrass-m-test
:::

Chữ M là chữ đầu của majorant, tức một cận trội, một cận từ phía trên. Cùng với các định lý của hai mục trước, tiêu chuẩn M suy ra các tính chất của tổng từ các tính chất của các số hạng.

::: corollary cor:fs-termwise (Tính liên tục, tích phân và đạo hàm của một chuỗi)
Cho $u_k$ liên tục trên $[a, b]$, với $|u_k| \le M_k$ trên $[a, b]$ và $\sum M_k$ hội tụ. Khi đó:

1. Tổng $f = \sum u_k$ liên tục trên $[a, b]$, và $\int_a^b f = \sum_{k=1}^\infty \int_a^b u_k$.
2. Nếu thêm vào đó mỗi $u_k$ có đạo hàm liên tục trên $[a, b]$, và $|u_k'| \le M_k'$ trên $[a, b]$ với $\sum M_k'$ hội tụ, thì $f$ khả vi và $f'(x) = \sum_{k=1}^\infty u_k'(x)$ với $x \in [a, b]$.
:::

::: proof
Mỗi tổng riêng $s_n$ liên tục theo @thm:continuity-algebra, và $s_n \to f$ đều theo @thm:weierstrass-m-test. Phần 1 suy ra từ @thm:uniform-limit-continuous và @thm:uniform-limit-integral, vì $\int_a^b s_n = \sum_{k=1}^n \int_a^b u_k$ theo tính tuyến tính của tích phân. Với phần 2, chuỗi $\sum u_k'$ hội tụ đều theo tiêu chuẩn M, nên $s_n' = \sum_{k \le n} u_k'$ hội tụ đều, và $(s_n(a))$ hội tụ. @thm:uniform-limit-derivative cho phần còn lại.
:::

::: lean cor:fs-termwise
:::

::: example ex:fs-m-test (Dùng tiêu chuẩn M)
1. $\sum_{k \ge 1} x^k/k^2$ trên $[-1, 1]$, với $M_k = 1/k^2$. Tổng $f$ liên tục trên $[-1, 1]$. Vì $\dfrac{1}{k^2} < \dfrac{1}{k(k-1)} = \dfrac{1}{k - 1} - \dfrac1k$ với $k \ge 2$, phần đuôi trong @eq:fs-m-tail được chặn bởi một tổng rút gọn:
$$ \lVert f - s_n \rVert_{[-1, 1]} \le \sum_{k=n+1}^\infty \frac{1}{k^2} < \sum_{k=n+1}^\infty \left( \frac{1}{k - 1} - \frac1k \right) = \frac1n . $$
@fig:fs-m-test vẽ các tổng riêng và các sai số.
2. Chuỗi hình học $\sum_{k \ge 0} x^k$ trên $[-r, r]$ với $0 < r < 1$, với $M_k = r^k$. Chuỗi hội tụ đều ở đó. Theo phần 2 của @cor:fs-termwise với $M_k' = k r^{k-1}$, có tổng hội tụ theo tiêu chuẩn tỉ số (@thm:ratio-test), ta có thể lấy đạo hàm từng số hạng: $\sum_{k \ge 1} k x^{k-1} = 1/(1 - x)^2$ với $|x| \le r$, và do đó với mọi $|x| < 1$.
3. Cũng chuỗi hình học đó không hội tụ đều trên $(-1, 1)$. Các tổng riêng của nó thỏa $s_n(x) - \dfrac{1}{1 - x} = -\dfrac{x^n}{1 - x}$. Với $n$ cố định, khi $x \to 1^-$, tử số dần tới 1 và mẫu số dần tới 0, nên $s_n - 1/(1 - x)$ không bị chặn trên $(-1, 1)$ với bất kỳ $n$ nào. Theo @prop:fs-uniform-norm, sự hội tụ không đều.
:::

::: figure fig:fs-m-test {fig=n1-m-test width=1}
(a) Các tổng riêng $s_1$, $s_2$ và $s_4$ của $\sum_{k \ge 1} x^k/k^2$ trên $[-1, 1]$ và tổng $f$ (nét liền màu xám). Chúng khớp nhau tốt gần 0 và tách xa nhau gần $x = 1$. (b) Các sai số đều $\lVert f - s_n \rVert$ với $n = 1, \dots, 10$ (chấm đặc), mỗi sai số nằm dưới cận $1/n$ của tiêu chuẩn M (chấm rỗng). Sai số lớn nhất đạt tại $x = 1$, nơi mọi số hạng đều dương.
:::

Tiêu chuẩn M là điều kiện đủ, không phải điều kiện cần. Chuỗi $\sum_{k \ge 1} (-1)^{k+1} x^k/k$ hội tụ đều trên $[0, 1]$: với mỗi $x$, nó là một chuỗi đan dấu có các số hạng giảm, nên theo @thm:alternating-series-test, phần đuôi sau $n$ số hạng của nó không vượt quá $x^{n+1}/(n+1) \le 1/(n+1)$. Nhưng $M_k$ tốt nhất là $\sup_{[0, 1]} x^k/k = 1/k$, và $\sum 1/k$ phân kỳ, nên tiêu chuẩn M không áp dụng được.

::: pitfall pit:fs-m-test-bound
Cận $M_k$ phải đúng với mọi $x \in D$ với cùng một số. Trên $(-1, 1)$ ta có $|x^k| \le |x|^k$, và $\sum |x|^k$ hội tụ với mỗi $x$; nhưng $|x|^k$ không phải là một số $M_k$, nó phụ thuộc vào $x$. Cận hằng tốt nhất là $M_k = \sup_{(-1, 1)} |x^k| = 1$, và $\sum 1$ phân kỳ. Phần 3 của @ex:fs-m-test chỉ ra rằng kết luận không đúng.
:::

::: check chk:fs-m-test
1. Chứng minh rằng $\sum_{k \ge 1} \dfrac{1}{k^2 + x^2}$ hội tụ đều trên $\mathbb{R}$, và tổng của nó liên tục.
2. Cho một cận của sai số của tổng riêng $s_{10}$ của $\sum_{k \ge 1} x^k/k^2$ trên $[-1, 1]$.
3. Tiêu chuẩn M có áp dụng được cho $\sum_{k \ge 1} x^k/k$ trên $[-\tfrac12, \tfrac12]$ không? Trên $[-1, 1]$ thì sao?
:::
