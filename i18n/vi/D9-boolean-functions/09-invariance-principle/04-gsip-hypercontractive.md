---
title: "Tính siêu co từ các đồng xu"
source: content/D9-boolean-functions/09-invariance-principle/04-gsip-hypercontractive.md
source_hash: "f37509ac"
translator: agent
reviewed_by: ""
---

Chương 6 đã chứng minh rằng $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$ trên hình lập phương với $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$, với một cận không phụ thuộc vào số bit. Mục này chuyển bất đẳng thức đó sang không gian Gauss. Con đường qua hình lập phương bắt nguồn từ Gross [@gross1975], như các ghi chú của [@odonnell2014, Chapter 9] kể lại. Một biến Gauss chuẩn tắc là giới hạn theo phân phối của $(x_1 + \dots + x_m)/\sqrt{m}$ với các dấu có phân phối đều $x_l$, và qua giới hạn này, toán tử $T_\rho$ trên $m$ dấu trở thành $U_\rho$.

::: theorem thm:gsip-hypercontractive (Tính siêu co trong không gian Gauss) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $1 < p \le q < \infty$ và $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$. Với mọi $f \in L^p(\gamma_n)$,
$$ \lVert U_\rho f \rVert_q \le \lVert f \rVert_p . $$ {#eq:gsip-hypercontractive}
:::

Đây là **tính siêu co Gauss**. Khi $p = q$, miền của $\rho$ là $0 \le \rho \le 1$, và khẳng định là phần 1 của @prop:gsip-noise. Cận này cũng đúng với $-1 \le \rho < 0$ khi $\lvert \rho \rvert \le \sqrt{(p - 1)/(q - 1)}$, vì $U_\rho f(z) = U_{\lvert \rho \rvert} f(-z)$ và phép $z \mapsto -z$ giữ nguyên $\gamma_n$. Khi $p < q$, không thể mở rộng miền của $\rho$. @exr:gsip-sharp chỉ ra điều này bằng các hàm $e^{a z}$.

::: proof
*Bước 1: $f$ liên tục bị chặn.* Đặt $h = U_\rho f$. Theo phần 4 của @prop:gsip-noise, $h$ bị chặn và liên tục. Nếu $\lVert h \rVert_q = 0$ thì không có gì phải chứng minh, nên giả sử $\lVert h \rVert_q > 0$. Đặt $q' = q/(q - 1)$ và $g = \operatorname{sgn}(h) \lvert h \rvert^{q - 1}$. Vì $q > 1$, hàm $g$ bị chặn và liên tục, $\lvert g \rvert^{q'} = \lvert h \rvert^q$ và $h g = \lvert h \rvert^q$. Vậy $\lVert g \rVert_{q'} = \lVert h \rVert_q^{q - 1}$, và theo phần 2 của @prop:gsip-noise, với một cặp $(G, G')$ tương quan với hệ số $\rho$, ta có $\lVert h \rVert_q^q = \mathbb{E}[h(G) g(G)] = \mathbb{E}[g(G) f(G')]$. Bây giờ ta chuyển sang hình lập phương. Cho $m \ge 1$, và đánh chỉ số $N = n m$ bit thành $x_{i, l}$ với $i \in [n]$ và $l \in [m]$. Định nghĩa $S : \{-1, 1\}^N \to \mathbb{R}^n$ bởi $S_i(x) = m^{-1/2} \sum_{l = 1}^m x_{i, l}$, và đặt $f_m = f \circ S$ và $g_m = g \circ S$. Cho $(x, y)$ là một cặp tương quan với hệ số $\rho$ trên $\{-1, 1\}^N$. Lấy $r = p - 1$ và $s = q' - 1 = 1/(q - 1)$. Khi đó $r s = (p - 1)/(q - 1) \ge \rho^2$, và phần 2 của @thm:hypc-main cho
$$ \mathbb{E}[g_m(x) f_m(y)] \le \lVert g_m \rVert_{q'} \, \lVert f_m \rVert_p . $$ {#eq:gsip-hc-cube}
Cho $m \to \infty$. Theo @def:nstb-correlated, các vectơ $V_l = (x_{1, l}, \dots, x_{n, l}, y_{1, l}, \dots, y_{n, l})$ với $l = 1, \dots, m$ độc lập và có cùng phân phối trong $\mathbb{R}^{2n}$. Chúng có trung bình $0$, và $\mathbb{E}[x_{i, l} x_{j, l}] = \mathbb{E}[y_{i, l} y_{j, l}] = \delta_{i j}$ và $\mathbb{E}[x_{i, l} y_{j, l}] = \rho \, \delta_{i j}$. Đây là ma trận hiệp phương sai của @def:gsip-correlated. Vectơ $(S(x), S(y))$ bằng $m^{-1/2} \sum_l V_l$, nên định lý giới hạn trung tâm trong $\mathbb{R}^{2n}$ (@thm:lind-multivariate) cho $(S(x), S(y)) \Rightarrow (G, G')$. Các hàm $(u, v) \mapsto g(u) f(v)$, $\lvert g(u) \rvert^{q'}$ và $\lvert f(v) \rvert^p$ bị chặn và liên tục trên $\mathbb{R}^{2n}$. Theo @def:wconv-weak,
$$ \mathbb{E}[g_m(x) f_m(y)] \to \mathbb{E}[g(G) f(G')] , \quad \lVert g_m \rVert_{q'} \to \lVert g \rVert_{q'} , \quad \lVert f_m \rVert_p \to \lVert f \rVert_p . $$
Vậy @eq:gsip-hc-cube cho $\lVert h \rVert_q^q \le \lVert g \rVert_{q'} \lVert f \rVert_p = \lVert h \rVert_q^{q - 1} \lVert f \rVert_p$. Chia cho $\lVert h \rVert_q^{q - 1}$.

*Bước 2: mọi $f \in L^p(\gamma_n)$.* Theo @lem:gsip-dense, có các hàm liên tục bị chặn $f_k$ với $\lVert f_k - f \rVert_p \to 0$. Theo phần 1 của @prop:gsip-noise và tính tuyến tính, $\lVert U_\rho f_k - U_\rho f \rVert_p \le \lVert f_k - f \rVert_p \to 0$. Theo @thm:lsp-riesz-fischer, một dãy con của $(U_\rho f_k)$ hội tụ tới $U_\rho f$ hầu khắp nơi. Áp dụng bổ đề Fatou (@thm:mct-fatou) dọc theo dãy con đó và dùng Bước 1, ta được
$$ \mathbb{E}\big[ \lvert U_\rho f(G) \rvert^q \big] \le \liminf_k \mathbb{E}\big[ \lvert U_\rho f_k(G) \rvert^q \big] \le \liminf_k \lVert f_k \rVert_p^q = \lVert f \rVert_p^q . $$
Đẳng thức cuối cùng đúng vì $\big\lvert \lVert f_k \rVert_p - \lVert f \rVert_p \big\rvert \le \lVert f_k - f \rVert_p$ theo bất đẳng thức Minkowski.
:::

Chứng minh dùng dạng hai hàm của @thm:hypc-main, vì $T_\rho f_m(x)$ không phải là một hàm của $S(x)$. Việc lấy tích trong với $g$ biến chuẩn thành trung bình của một hàm liên tục bị chặn của $(S(x), S(y))$.

## Các đa thức bậc thấp

Trên hình lập phương, tính siêu co chặn các chuẩn của một hàm bậc thấp (@prop:hypc-norms). Cùng chứng minh đó dùng được trong không gian Gauss, và bây giờ cho mọi đa thức, đa tuyến tính hay không. Cho $q \ge 2$ và cho $f \in L^2(\gamma_n)$ có $\hat{f}(\alpha) = 0$ khi $\lvert \alpha \rvert > k$. Đặt $\rho = 1/\sqrt{q - 1}$ và $g = \sum_{\lvert \alpha \rvert \le k} \rho^{-\lvert \alpha \rvert} \hat{f}(\alpha) h_\alpha$. Khi đó $U_\rho g = f$ theo @prop:gsip-eigen, và $\lVert g \rVert_2^2 \le \rho^{-2k} \lVert f \rVert_2^2$. Với $p = 2$, @thm:gsip-hypercontractive cho
$$ \lVert f \rVert_q \le (q - 1)^{k/2} \, \lVert f \rVert_2 , \qquad \text{nên} \qquad \mathbb{E}[f(G)^4] \le 9^k \, \mathbb{E}[f(G)^2]^2 . $$ {#eq:gsip-gauss-bonami}
Ví dụ, $h_2$ có $\mathbb{E}[h_2^4] = \frac{1}{4} \mathbb{E}[(Z^2 - 1)^4] = \frac{1}{4}(105 - 60 + 18 - 4 + 1) = 15$, nhỏ hơn cận $81$. Với các đa thức đa tuyến tính của các biến Gauss, @eq:gsip-gauss-bonami cũng là phần 2 của @prop:hypc-biased, vì $\mathbb{E}[Z^3] = 0$ và $\mathbb{E}[Z^4] = 3 \le 9$.

::: check chk:gsip-hypercontractive

1. Chứng minh của @thm:gsip-hypercontractive dùng $q > 1$ ở đâu, và dùng $p > 1$ ở đâu?
2. Lấy $p = 2$, $q = 4$ và $f = h_1$. So sánh hai vế của @eq:gsip-hypercontractive với $\rho = 1/\sqrt{3}$.
3. Vì sao Bước 2 của chứng minh không cần $U_\rho f$ liên tục?
:::
