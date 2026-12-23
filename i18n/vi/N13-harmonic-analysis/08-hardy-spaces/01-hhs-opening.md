---
title: "Sự khác biệt do trung bình bằng không"
source: content/N13-harmonic-analysis/08-hardy-spaces/01-hhs-opening.md
source_hash: "82634c69"
translator: agent
reviewed_by: ""
---

Cho $f \in L^1(\mathbb{R})$ bằng $0$ ở ngoài $[-r, r]$. Với hầu hết mọi $x$ có $|x| > r$, theo @lem:hht-away, vốn cũng đúng với $p = 1$ nhờ @thm:hht-kolmogorov, ta có
$$ Hf(x) = \frac1\pi \int \frac{f(y)}{x - y} \, dy = \frac{1}{\pi x} \int f \, dy + \frac{1}{\pi x} \int \frac{y f(y)}{x - y} \, dy . $$ {#eq:hhs-tail}
Với $|x| \ge 2r$, số hạng thứ hai không quá $\frac{2r}{\pi x^2} \lVert f \rVert_1$. Vậy $Hf$ khả tích ở vô cực khi và chỉ khi $\int f = 0$.

## Chuẩn lớn đến đâu?

Cho $f_N = 1_{[0, 1]} - 1_{[N, N+1]}$ với $N \ge 1$. Tất cả các hàm này có chuẩn $2$ trong $L^1$ và có tích phân $0$. Với $L(t) = t \log |t|$, $L(0) = 0$, ta có
$$ Hf_N(x) = \frac1\pi \log \Big| \frac{x (x - N - 1)}{(x - 1)(x - N)} \Big| = F'(x) , \qquad F(x) = \frac1\pi \big( L(x) - L(x - 1) - L(x - N) + L(x - N - 1) \big) . $$ {#eq:hhs-antiderivative}
Hàm $F$ liên tục và có giới hạn $0$ tại $\pm\infty$. Biến đổi bằng $0$ ở nơi thương là $-1$, tức là tại $x_{1, 2} = \frac12 (N + 1 \mp \sqrt{N^2 + 1})$. Nó dương giữa hai điểm này và âm ở ngoài $[x_1, x_2]$. Do đối xứng, $F(x_1) = - F(x_2)$. Vậy
$$ \lVert Hf_N \rVert_1 = 4 F(x_2) = \frac4\pi \big( \log N + 1 + \log 2 \big) + o(1) \qquad (N \to \infty) . $$ {#eq:hhs-growth}
Ở bước cuối ta dùng $x_2 - N - \frac12 \to 0$. Vậy $L(x_2) - L(x_2 - 1) = \log N + 1 + o(1)$, và hai số hạng còn lại của $\pi F(x_2)$ dần tới $2 \cdot \frac12 \log 2$.

Với $N = 10$, $100$ và $1000$ các chuẩn là $5.0886$, $8.0193$ và $10.9510$. Hai hiệu là $2.9307$ và $2.9317$, gần $\frac4\pi \log 10 = 2.9317$ (@fig:hhs-growth). Mỗi khối có một đuôi cỡ $\frac{1}{\pi |x|}$ ở cả hai phía, cho tới khoảng cách $N$. Bốn đuôi này cho thừa số $\frac4\pi$.

::: figure fig:hhs-growth {fig=n13-hhs-growth width=0.95}
Chuẩn của $Hf_N$ trong $L^1(\mathbb{R})$ theo $\log_{10} N$ với $N = 1, 2, 4, \dots, 2^{20}$. Đường thẳng là $\frac4\pi (\log N + 1 + \log 2)$.
:::

Vậy tích phân bằng $0$ không cho cận nào của $\lVert Hf \rVert_1$. Ta tìm một không gian mà chuẩn của nó với $f_N$ chỉ tăng như $\log N$. Không gian này là $H^1(\mathbb{R})$.

Các không gian Hardy gồm các hàm giải tích trong hình tròn là một chủ đề của N29. Ở đây $H^1(\mathbb{R}^n)$ là một không gian các hàm trên $\mathbb{R}^n$, còn không gian Sobolev có cùng chữ cái là $W^{1,2}(\mathbb{R}^n)$.

::: check chk:hhs-opening
1. Với $c$ nào thì biến đổi của $1_{[0, 1]} - c \, 1_{[0, 4]}$ khả tích?
2. Tính $\lVert Hf_1 \rVert_1$ từ @eq:hhs-growth, trong đó $x_2 = 1 + \frac{\sqrt2}{2}$.
3. Tìm số hạng chính của $Hf_N(x)$ khi $x \to \infty$.
:::
