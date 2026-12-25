---
title: "Bài tập"
source: content/T8-diophantine-approximation/06-linear-forms-in-logarithms/exercises.md
source_hash: "33fd9b18"
translator: agent
reviewed_by: ""
---

::: exercise exr:dbak-three-fifths {level=1}
Tìm $h(\frac35)$ từ các chỗ của $\mathbb{Q}$ và từ đa thức tối tiểu.
:::

::: exercise exr:dbak-root-two {level=1}
Tìm $h(\sqrt2)$ bằng hai cách.
:::

::: exercise exr:dbak-height-zero {level=1}
Chứng tỏ rằng $h(\alpha) = 0$ khi và chỉ khi $\alpha$ là $0$ hoặc là một căn của đơn vị.
:::

::: exercise exr:dbak-mahler-quadratic {level=1}
Tìm độ đo Mahler của $x^2 - 4x + 1$ và độ cao của các nghiệm của nó.
:::

::: exercise exr:dbak-height-inverse {level=2 lean=true}
Từ đa thức, chứng tỏ rằng $h(1/\alpha) = h(\alpha)$ với $\alpha \neq 0$.
:::

::: exercise exr:dbak-largest-coefficient {level=2}
Cho $P \in \mathbb{C}[x]$ có bậc $d$. Gọi $H(P)$ là giá trị tuyệt đối lớn nhất của các hệ số của nó, và $L(P)$ là tổng các giá trị tuyệt đối.

1. Chứng tỏ rằng $H(P) \leq \binom{d}{\lfloor d/2\rfloor}M(P)$, và rằng dấu bằng có thể xảy ra với mỗi $d$.
2. Chứng tỏ rằng giá trị trung bình của $\log\lvert z - a\rvert$ trên đường tròn đơn vị là $0$ với $\lvert a\rvert = 1$. Suy ra rằng $M(P) \leq L(P)$.
:::

::: exercise exr:dbak-height-sum {level=2}
Chứng tỏ rằng $h(\alpha_1 + \dots + \alpha_k) \leq h(\alpha_1) + \dots + h(\alpha_k) + \log k$. Có thể thay $\log k$ bằng một số nhỏ hơn không?
:::

::: exercise exr:dbak-degree-one {level=2}
Có bao nhiêu số đại số bậc $1$ có độ cao không quá $\log10$?
:::

::: exercise exr:dbak-trivial {level=2}
Cho $a, b \geq 1$ là các số nguyên. Chứng tỏ rằng $\lvert a\log2 - b\log3\rvert > \frac12 3^{-b}$.
:::

::: exercise exr:dbak-integral {level=2}
Chứng tỏ rằng $\int_0^1\frac{dx}{1 + x^3}$ siêu việt.
:::

::: exercise exr:dbak-pi-log-two {level=2}
Chứng tỏ rằng $\pi + \log2$ siêu việt.
:::

::: exercise exr:dbak-reduction-fails {level=2}
Cho $\nu = a + b\tau$ với các số nguyên $a, b$ và $\lvert b\rvert \leq M$. Chứng tỏ rằng $\varepsilon \leq 0$ trong @lem:dbak-reduction với mọi $q$. Vì sao điều này không đáng ngạc nhiên nếu $-M \leq b \leq 0$?
:::

::: exercise exr:dbak-powers-diverge {level=2}
Từ @thm:dbak-quantitative (phát biểu mà không chứng minh), suy ra rằng $\lvert2^a - 3^b\rvert \to \infty$ khi $\max(a, b) \to \infty$.
:::

::: exercise exr:dbak-constant-shape {level=2}
Cố định $K$ và $\alpha_1, \dots, \alpha_{n-1}$ trong @thm:dbak-matveev (phát biểu mà không chứng minh), và chỉ cho $\alpha_n$ và các $b_i$ thay đổi. Chứng tỏ rằng $\log\lvert\Gamma\rvert > -C\max(1, h(\alpha_n))(1 + \log B)$ với một số $C$ không phụ thuộc vào $\alpha_n$ và các $b_i$. Có thể đọc một thừa số $\alpha^k$ là $\alpha_n = \alpha^k$, $b_n = 1$ hoặc là $\alpha_n = \alpha$, $b_n = k$. Cách đọc nào tốt hơn với $k$ lớn?
:::

::: exercise exr:dbak-nonreciprocal {level=3}
Cho $P \in \mathbb{Z}[x]$ có bậc $d \geq 1$, với $P(0) \neq 0$ và $P^* \neq \pm P$, trong đó $P^*(x) = x^dP(1/x)$. Chứng tỏ rằng $M(P) \geq \frac{\sqrt5}2$. Gợi ý: với $P(0) = \pm1$ và hệ số cao nhất $1$, hãy viết $P(0)P/P^*$ thành một chuỗi lũy thừa, và thành thương của hai hàm có giá trị tuyệt đối $1$ trên đường tròn đơn vị.
:::

::: exercise exr:dbak-alternating {level=3}
Tìm mọi số Fibonacci có ít nhất hai chữ số và có các chữ số là $abab\dots$ với $a \neq b$.
:::

::: exercise exr:dbak-two-logs {level=4}
Cho $\alpha_1, \alpha_2 > 0$ là các số đại số thực độc lập nhân tính. Bằng phương pháp của chương này, chứng tỏ rằng có một số $C > 0$ tính được sao cho
$$ \lvert b_1\log\alpha_1 - b_2\log\alpha_2\rvert > e^{-C(\log B)^9} $$
với mọi số nguyên $b_1, b_2$ không cùng bằng $0$ và thỏa mãn $\lvert b_i\rvert \leq B$, trong đó $B \geq 3$.
:::

::: exercise exr:dbak-near-powers {level=3 compute=true}
Dùng @thm:dbak-two-logs (phát biểu mà không chứng minh) và liên phân số của $\frac{\log3}{\log2}$ để tìm mọi số nguyên $a, b \geq 0$ với $0 < \lvert2^a - 3^b\rvert < 100$.
:::
