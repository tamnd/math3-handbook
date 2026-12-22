---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/summary.md
source_hash: "979a2a68"
translator: agent
reviewed_by: ""
---

- $\zeta(s) = X(s) \zeta(1 - s)$. Các không điểm ở ngoài [[critical-strip|dải tới hạn]] là $-2, -4, \dots$, và các không điểm khác đối xứng qua trục thực và qua đường tới hạn (@prop:anzf-zeros).
- Với một hàm $C^2$ giảm đủ nhanh, $\sum f(n + x) = \sum \hat f(n) e(nx)$ (@thm:anzf-poisson). Điều này cho $\theta(\frac1t) = \sqrt t \, \theta(t)$, và cả công thức có một phép tịnh tiến (@cor:anzf-theta-shift).
- $\zeta(s)$ là một tổng của $N$ lũy thừa, vài số hạng với các số Bernoulli và một sai số có cận tường minh (@thm:anzf-zeta-em). Với $|t| \le 2x$, tổng theo $n \le x$ và thêm một số hạng cho $\zeta(s)$ với sai số $O(x^{-\sigma})$ (@lem:anzf-approximation).
- $\log\Gamma(z) = (z - \frac12) \log z - z + \frac12 \log 2\pi + O_\delta(\frac{1}{|z|})$ trong hình quạt $|\arg z| \le \pi - \delta$ (@thm:anzf-stirling). Vậy $|X(s)|$ có độ lớn cỡ $(\frac{|t|}{2\pi})^{1/2 - \sigma}$ (@prop:anzf-factor-size).
- Một hàm tăng vừa phải trong một dải bị chặn bởi cận của nó trên các cạnh (@thm:anzf-phragmen-lindelof). Vậy $\zeta(\frac12 + it) = O_\varepsilon(|t|^{1/4 + \varepsilon})$ (@thm:anzf-convexity).
- Ở gần $\sigma = 1$, $\zeta$ là $O(\log|t|)$ và $\zeta'$ là $O(\log^2|t|)$ (@prop:anzf-near-one).
- $\xi(s) = \frac12 e^{Bs} \prod_\rho (1 - \frac s\rho) e^{s/\rho}$, và có vô hạn không điểm không tầm thường (@thm:anzf-product, @cor:anzf-infinitely-many).
- $\frac{\zeta'}{\zeta}$ là một tổng theo các không điểm cộng với các số hạng đơn giản, trong đó $B = \frac12 \log 4\pi - 1 - \frac\gamma2$ (@cor:anzf-log-derivative).
- Với $\sigma > \frac12$, trung bình của $|\zeta(\sigma + it)|^2$ là $\zeta(2\sigma)$ (@thm:anzf-mean-square).
- $\zeta'(0) = -\frac12 \log 2\pi$, và không có không điểm không tầm thường nào với $|\gamma_\rho| \le 14$ (@prop:anzf-no-low-zero).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $X(s)$ | thừa số trong $\zeta(s) = X(s) \zeta(1 - s)$ | 2.1 |
| $\rho = \beta_\rho + i\gamma_\rho$ | một không điểm không tầm thường | 2.1 |
| $\hat f(\xi)$ | $\int f(x) e(-\xi x) \, dx$ | 2.2 |
| $\tilde B_k(x)$ | hàm Bernoulli tuần hoàn | 2.3 |
| $T_k(s, N)$ | số hạng của công thức Euler-Maclaurin | 2.3 |
| $\log\Gamma(z)$ | nhánh lôgarit nhận giá trị thực với $z > 0$ | 2.4 |
| $\xi(s)$ | hàm xi Riemann | 2.6 |
| $B$ | hằng số trong công thức tích, $-0.0230957\ldots$ | 2.6 |
| $Z(t)$ | hàm Hardy | 2.8 |
| $\vartheta(t)$ | góc của hàm Hardy | 2.8 |
