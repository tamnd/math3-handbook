---
title: "Bài tập"
source: content/N16-ergodic-theory/03-ergodic-theorems/exercises.md
source_hash: "491c4185"
translator: agent
reviewed_by: ""
---

::: exercise exr:bkh-permutation {level=1}
Cho $T$ là một hoán vị của một tập hữu hạn. Tìm $\lim_N A_N f(x)$ cho mỗi điểm $x$.
:::

::: exercise exr:bkh-axis {level=1}
Cho $U$ là phép quay của $\mathbb{R}^3$ theo một góc $\varphi \in (0, 2\pi)$ quanh trục đi qua vectơ đơn vị $u$. Tìm $H^U$ và $Pf$, và tính $\lVert A_N f - Pf \rVert$.
:::

::: exercise exr:bkh-no-limit {level=1}
Tìm một số trong $[0, 1)$ mà tỉ lệ của chữ số $1$ trong $N$ chữ số nhị phân đầu tiên có giới hạn dưới $0$ và giới hạn trên $1$.
:::

::: exercise exr:bkh-third {level=1}
Tìm $\mathcal{I}$ và $\mathbb{E}[f \mid \mathcal{I}]$ cho phép quay $R_{1/3}$. Kết quả với $f = e_k$ là gì?
:::

::: exercise exr:bkh-lp {level=2}
Chứng minh @cor:bkh-lp.
:::

::: exercise exr:bkh-zero {level=2}
Cho $f \ge 0$ khả tích có $A_N f \to 0$ hầu khắp nơi. Chứng minh rằng $f = 0$ hầu khắp nơi. Điều kiện $f$ khả tích có cần thiết không?
:::

::: exercise exr:bkh-next-term {level=2}
Cho $f \in L^1(\mu)$. Chứng minh rằng $\frac1n f(T^n x) \to 0$ với hầu mọi $x$.
:::

::: exercise exr:bkh-infinite {level=2}
Cho hệ là ergodic và cho $f \ge 0$ đo được với $\int f \, d\mu = \infty$. Chứng minh rằng $A_N f \to \infty$ hầu khắp nơi.
:::

::: exercise exr:bkh-every-base {level=2}
Chứng minh rằng hầu mọi số là chuẩn tắc trong mọi cơ số $b \ge 2$ cùng một lúc.
:::

::: exercise exr:bkh-past {level=3}
Cho $T$ khả nghịch và $f \in L^1(\mu)$. Chứng minh rằng các trung bình của $f$ dọc theo $x, T^{-1}x, T^{-2}x, \dots$ có cùng giới hạn như $A_N f(x)$ với hầu mọi $x$.
:::

::: exercise exr:bkh-transfer {level=3}
Cho $g$ đo được và cho $f = g \circ T - g$ khả tích. Chứng minh rằng $\int f \, d\mu = 0$. Hàm $g$ không nhất thiết khả tích.
:::

::: exercise exr:bkh-differences {level=3}
Cho $n_1 < n_2 < \dots$ là các số nguyên dương, $A \in \mathcal{B}$ và $\varepsilon > 0$. Chứng minh rằng có $i < j$ với $\mu(A \cap T^{-(n_j - n_i)}A) > \mu(A)^2 - \varepsilon$. Suy ra @thm:bkh-khinchin.
:::

::: exercise exr:bkh-return-to-zero {level=3}
Cho hệ là ergodic, và cho $f : X \to \mathbb{Z}$ khả tích với $\int f \, d\mu = 0$. Chứng minh rằng với hầu mọi $x$, tổng $S_n f(x)$ bằng $0$ với vô hạn $n$. Gợi ý: gọi $A$ là tập mà trên đó $S_n f \ne 0$ với mọi $n \ge 1$, và so sánh các tổng tại những thời điểm thăm $A$.
:::

::: exercise exr:bkh-zero-exponent {level=3}
Các ma trận ngẫu nhiên độc lập bằng một trong hai ma trận có các hàng $(2, 0), (0, \frac12)$ và $(0, 1), (1, 0)$, mỗi ma trận với xác suất $\frac12$. Chứng minh rằng số mũ Lyapunov lớn nhất là $0$.
:::

::: exercise exr:bkh-no-rate {level=4 source=krengel1978}
Cho $\alpha$ vô tỉ, và cho $a_N > 0$ với $a_N \to 0$. Dựng một hàm liên tục $f : \mathbb{T} \to \mathbb{C}$ với $\int f \, dm = 0$ và $\limsup_N \frac{1}{a_N} \lvert A_N f(x) \rvert = \infty$ tại mỗi $x$, cho phép quay $R_\alpha$.
:::

::: exercise exr:bkh-wiener-wintner {level=4 source=wienerwintner1941}
Chứng minh @thm:bkh-wiener-wintner cho ánh xạ nhân đôi. Gợi ý: với $\lvert u_n \rvert \le 1$ và $1 \le H \le N$, trước hết hãy chứng minh rằng
$$ \Big\lvert \frac1N \sum_{n=0}^{N-1} u_n \Big\rvert^2 \le \frac{N + H}{N} \bigg( \frac1H + \frac2H \sum_{h=1}^{H-1} \Big\lvert \frac1N \sum_{n=0}^{N-h-1} u_{n+h} \overline{u_n} \Big\rvert \bigg) . $$
:::

::: exercise exr:bkh-fibonacci-run {level=2 compute=true}
Tính số mũ lớn nhất của các ma trận của @ex:bkh-fibonacci từ $10^7$ bước, với một hạt giống mà @sec:bkh-computing không dùng. Ước lượng sai số mà không dùng giá trị đã biết.
:::

::: exercise exr:bkh-lean {level=2 lean=true}
Chứng minh trong Lean với Mathlib rằng $\frac{a_n}{n}$ hội tụ nếu $a_n \ge 0$ và $a_{m+n} \le a_m + a_n$ với mọi $m, n$.
:::

## Cùng trao đổi

Một người bạn đã tung được mười mặt ngửa liên tiếp. “Các trung bình dần tới $\frac12$,” cô ấy nói, “nên bây giờ mặt sấp phải ra thường xuyên hơn.” Luật mạnh nói gì về các lần tung tiếp theo, và trung bình trở lại giá trị của nó bằng cách nào?
