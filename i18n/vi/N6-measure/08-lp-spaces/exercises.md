---
title: Bài tập
source: content/N6-measure/08-lp-spaces/exercises.md
source_hash: "e0776c94"
translator: agent
reviewed_by: ""
---

::: exercise exr:lsp-indicator {level=1}
Cho $\mu(A) > 0$ và $c$ là một số. Tìm $\lVert c \mathbf{1}_A \rVert_p$ với $1 \le p \le \infty$. Với những $p$ nào thì $\mathbf{1}_A$ thuộc $L^p(\mu)$ khi $\mu(A) = \infty$?
:::

::: exercise exr:lsp-conjugate {level=1}
Tìm các số mũ liên hợp của $p = \frac32$, $2$ và $3$. Chứng minh rằng $(p - 1)(q - 1) = 1$ và $q = \frac{p}{p - 1}$ với các số mũ liên hợp $p, q \in (1, \infty)$.
:::

::: exercise exr:lsp-inverse-sqrt {level=1}
Cho $a > 0$. Với những $p \in [1, \infty]$ nào thì $x^{-a}$ thuộc $L^p(0, 1)$? Thuộc $L^p(1, \infty)$? Chứng minh rằng nó không thuộc $L^p(0, \infty)$ nào.
:::

::: exercise exr:lsp-decay {level=2}
Chứng minh rằng $(1 + |x|)^{-1}$ thuộc $L^p(\mathbb{R})$ đúng khi $1 < p \le \infty$. Cho $1 \le p < r < \infty$. Với các lũy thừa của hàm này và của $x^{-1} \mathbf{1}_{(0, 1)}$, chứng minh rằng không có không gian nào trong hai không gian $L^p(\mathbb{R})$ và $L^r(\mathbb{R})$ chứa không gian kia.
:::

::: exercise exr:lsp-ell-p {level=2}
Cho $1 \le p < r \le \infty$. Chứng minh rằng $(k^{-1/p})_{k \ge 1}$ thuộc $\ell^r$ nhưng không thuộc $\ell^p$, nên bao hàm của @prop:lsp-inclusions là thực sự.
:::

::: exercise exr:lsp-typewriter {level=1}
Cho $f_n$ là dãy máy đánh chữ của @fig:lsp-typewriter. Chứng minh rằng $f_n \to 0$ trong $L^p$ với $p < \infty$ và theo độ đo, nhưng không trong $L^\infty$. Tìm một dãy con hội tụ về $0$ hầu khắp nơi, như @prop:lsp-riesz-subsequence hứa hẹn.
:::

::: exercise exr:lsp-three-holder {level=2}
Cho $p, q, r \in (1, \infty)$ với $\frac1p + \frac1q + \frac1r = 1$. Chứng minh rằng $\int |f g h| \, d\mu \le \lVert f \rVert_p \lVert g \rVert_q \lVert h \rVert_r$.
:::

::: exercise exr:lsp-limit-infinity {level=2}
Cho $f \in L^r(\mu)$ với một $r < \infty$ nào đó. Chứng minh rằng $\lVert f \rVert_p \to \lVert f \rVert_\infty$ khi $p \to \infty$. Dùng tập $\{|f| > t\}$ với $t < \lVert f \rVert_\infty$ cho một cận dưới, và $|f|^p \le \lVert f \rVert_\infty^{p - r} |f|^r$ cho một cận trên.
:::

::: exercise exr:lsp-interpolation {level=2}
Cho $1 \le p_0 < p < p_1 < \infty$ và $\frac1p = \frac{\theta}{p_0} + \frac{1 - \theta}{p_1}$ với $0 < \theta < 1$. Chứng minh rằng $\lVert f \rVert_p \le \lVert f \rVert_{p_0}^\theta \lVert f \rVert_{p_1}^{1 - \theta}$.
:::

::: exercise exr:lsp-escape {level=1}
Cho $f_k = \mathbf{1}_{[k, k + 1]}$ trên $\mathbb{R}$. Chứng minh rằng $f_k \to 0$ tại mọi điểm, nhưng không theo độ đo và không trong $L^p$ nào. Điều kiện nào của phần 2 của @prop:lsp-modes không thỏa?
:::

::: exercise exr:lsp-nearest-step {level=2}
Cho $V_n \subseteq L^2(0, 1)$ là các hàm hằng trên mỗi khoảng $(\frac{j - 1}{n}, \frac{j}{n})$. Chứng minh rằng hình chiếu của $f$ lên $V_n$ (@thm:lsp-projection) nhận giá trị trung bình của $f$ trên mỗi khoảng. Tìm khoảng cách từ $f(x) = x$ đến $V_n$.
:::

::: exercise exr:lsp-mollify-error {level=2}
Cho $\varphi$ là một hàm làm trơn chẵn trên $\mathbb{R}$ và $0 < \varepsilon \le \frac12$. Chứng minh rằng $\lVert \mathbf{1}_{[0, 1]} * \varphi_\varepsilon - \mathbf{1}_{[0, 1]} \rVert_1 = 2 \varepsilon \int |y| \varphi(y) \, dy$.
:::

::: exercise exr:lsp-compute {level=2 compute=true}
Với $p = \frac32, 2, 3, 6$, lấy ngẫu nhiên $10\,000$ cặp vectơ $a, b \in \mathbb{R}^{10}$ với các thành phần chuẩn. Tìm các giá trị lớn nhất của các tỉ số $H = \frac{\lVert a b \rVert_1}{\lVert a \rVert_p \lVert b \rVert_q}$ và $M = \frac{\lVert a + b \rVert_p}{\lVert a \rVert_p + \lVert b \rVert_p}$. Sau đó tìm hai vectơ với $H = 1$ và hai vectơ với $M = 1$.
:::

::: exercise exr:lsp-lean {level=2 lean=true}
Trong Lean với Mathlib, chuẩn $L^p$ của $f$ là `eLpNorm f p μ`, với giá trị trong $[0, \infty]$. Chứng minh bất đẳng thức Minkowski (@thm:lsp-minkowski) dưới dạng `eLpNorm (f + g) p μ ≤ eLpNorm f p μ + eLpNorm g p μ` với `1 ≤ p`, bằng `MeasureTheory.eLpNorm_add_le`.
:::

::: exercise exr:lsp-dominated-measure {level=3}
Cho $1 \le p < \infty$, $f_k \to f$ theo độ đo và $|f_k| \le g$ với $g \in L^p(\mu)$. Chứng minh rằng $f_k \to f$ trong $L^p$. Dùng @prop:lsp-riesz-subsequence cho một dãy con.
:::

::: exercise exr:lsp-clarkson {level=3}
Cho $2 \le p < \infty$.

1. Với các số thực $a$ và $b$, chứng minh rằng $|a + b|^p + |a - b|^p \le 2^{p - 1} (|a|^p + |b|^p)$. So sánh với chuẩn $\ell^2$ của $(a + b, a - b)$.
2. Suy ra rằng $\big\lVert \frac{f + g}{2} \big\rVert_p^p + \big\lVert \frac{f - g}{2} \big\rVert_p^p \le \frac12 \big( \lVert f \rVert_p^p + \lVert g \rVert_p^p \big)$.
3. Cho $\lVert f \rVert_p = \lVert g \rVert_p = 1$ và $\lVert f - g \rVert_p \ge \delta$. Chứng minh rằng $\lVert \frac{f + g}{2} \rVert_p^p \le 1 - (\delta / 2)^p$.
:::

::: exercise exr:lsp-riesz-dual {level=4}
Cho $1 < p \le 2$, cho $q$ là số mũ liên hợp của $p$, và cho $\Lambda$ tuyến tính trên $L^p[0, 1]$ với $|\Lambda f| \le C \lVert f \rVert_p$. Chứng minh rằng có $g \in L^q[0, 1]$ với $\lVert g \rVert_q \le C$ và $\Lambda f = \int f g$ với mọi $f \in L^p$ [@riesz1910].

1. Dùng $L^2 \subseteq L^p$ và @prop:lsp-l2-functional để tìm $g \in L^2$.
2. Thử $\Lambda$ trên $f = |g|^{q - 1} \operatorname{sign}(g) \mathbf{1}_{\{|g| \le N\}}$.
3. Mở rộng công thức từ các hàm bị chặn lên toàn bộ $L^p$.
:::

::: exercise exr:lsp-kr-converse {level=4}
Cho $1 \le p < \infty$ và cho $\mathcal{F} \subseteq L^p(\mathbb{R}^n)$ hoàn toàn bị chặn. Chứng minh rằng $\mathcal{F}$ có ba tính chất của @thm:lsp-kolmogorov-riesz. Dùng một $\delta$-lưới hữu hạn, và @prop:lsp-translation cùng hội tụ bị chặn cho mỗi điểm của nó [@hancheolsen2010].
:::
