---
title: "Bài tập"
source: content/N6-measure/12-riesz-representation/exercises.md
source_hash: "a0cd85d2"
translator: agent
reviewed_by: ""
---

::: exercise exr:rmk-which-radon {level=1}
Độ đo Borel nào trong các độ đo sau trên $\mathbb{R}$ là độ đo Radon? (a) $\delta_0 + m$. (b) $\mu(E)$ là số các số nguyên trong $E$. (c) $\mu(E) = \int_{E \setminus \{0\}} x^{-2} \, dx$.
:::

::: exercise exr:rmk-urysohn-explicit {level=1}
Cho $K = [0, 1]$ và $V = (-\frac12, 2)$. Tính $f(x) = d(x, \mathbb{R} \setminus V)/(d(x, \mathbb{R} \setminus V) + d(x, K))$ trên mỗi mảnh của $\mathbb{R}$, và kiểm tra rằng $K \prec f \prec (-1, 3)$.
:::

::: exercise exr:rmk-not-positive {level=1}
Phiếm hàm tuyến tính nào trong các phiếm hàm sau trên $C_c(\mathbb{R})$ là dương? (a) $f(0) + f(1)$. (b) $\int_{-1}^{1} x f(x) \, dx$. (c) $\int_{\mathbb{R}} f \, dx - f(0)$.
:::

::: exercise exr:rmk-sum-measure {level=2}
Cho $\Lambda_1$ và $\Lambda_2$ là các phiếm hàm dương trên $C_c(X)$ với các độ đo Radon $\mu_1$ và $\mu_2$, và cho $c \ge 0$. Chứng tỏ rằng độ đo Radon của $\Lambda_1 + c \Lambda_2$ là $\mu_1 + c \mu_2$.
:::

::: exercise exr:rmk-compact-space {level=2}
Cho $X$ là một không gian Hausdorff compact và $\Lambda$ là một phiếm hàm dương trên $C_c(X)$. Chứng tỏ rằng $\lVert \Lambda \rVert = \Lambda 1$ với chuẩn đều, và rằng độ đo của nó có $\mu(X) = \Lambda 1$.
:::

::: exercise exr:rmk-haar-positive-reals {level=2}
Cho $f \in C_c((0, \infty))$ và $c > 0$. Dùng phép đổi biến $x = e^t$, chứng tỏ rằng $\int_0^\infty f(cx) \, dx/x = \int_0^\infty f(x) \, dx/x$. Chứng tỏ rằng độ đo Lebesgue trên $(0, \infty)$ không phải là một độ đo Haar của nhóm $(0, \infty)$ với phép nhân.
:::

::: exercise exr:rmk-weak-riemann {level=2}
Cho $\nu_n = \frac1n \sum_{k=0}^{n-1} \delta_{k/n}$ và $\rho_n = \frac1n \sum_{k=1}^{n} \delta_{(k - 1/2)/n}$ trên $[0, 1]$. Chứng tỏ rằng cả hai hội tụ yếu tới độ đo Lebesgue trên $[0, 1]$. Tính các sai số $|\int f \, d\nu_n - \frac13|$ và $|\int f \, d\rho_n - \frac13|$ với $f(x) = x^2$.
:::

::: exercise exr:rmk-dirac-limit {level=2}
Chứng tỏ rằng $\delta_{1/n}$ hội tụ yếu tới $\delta_0$ trên $\mathbb{R}$, mặc dù $\delta_{1/n}((0, \infty)) = 1$ với mọi $n$. Chứng tỏ rằng $\int f \, d\delta_n \to 0$ với mọi $f \in C_c(\mathbb{R})$, nhưng $\delta_n$ không hội tụ yếu tới một độ đo Radon hữu hạn nào.
:::

::: exercise exr:rmk-cc-dense-l1 {level=2}
Cho $\mu = \delta_0 + m$ trên $\mathbb{R}$ và $f = \mathbf{1}_{\mathbb{Q} \cap [0, 1]}$. Với $\varepsilon > 0$, tìm một $g \in C_c(\mathbb{R})$ với $\int |f - g| \, d\mu < \varepsilon$.
:::

::: exercise exr:rmk-cc-not-dense-linf {level=2}
Chứng tỏ rằng $\lVert \mathbf{1}_{[0, \infty)} - g \rVert_\infty \ge \frac12$ trong $L^\infty(m)$ với mọi hàm liên tục $g : \mathbb{R} \to \mathbb{R}$. Vậy $C_c(\mathbb{R})$ không trù mật trong $L^\infty(m)$.
:::

::: exercise exr:rmk-dual-signed {level=2}
Cho $\Lambda f = f(0) - f(1)$ trên $C_0(\mathbb{R})$. Tìm độ đo có dấu $\nu$ của @thm:rmk-dual, biến phân toàn phần $|\nu|$ của nó, và $\lVert \Lambda \rVert$.
:::

::: exercise exr:rmk-support {level=3}
Cho $\mu$ là một độ đo Radon trên $X$, và cho $S$ là tập các điểm $x$ sao cho mọi tập mở chứa $x$ đều có độ đo dương. Chứng tỏ rằng $S$ đóng và $\mu(X \setminus S) = 0$. Tìm $S$ với $m$, $\delta_x$ và các độ đo $\mu_n$ của @prop:rmk-riemann-sums.
:::

::: exercise exr:rmk-lusin {level=3}
Chứng minh @prop:rmk-lusin. Trước hết cho $0 \le f < 1$ bằng không ở ngoài một tập compact, và viết $f = \sum_{k \ge 1} 2^{-k} \mathbf{1}_{T_k}$ với các tập Borel $T_k$.
:::

::: exercise exr:rmk-weak-cdf {level=3}
Cho $\mu_n$ và $\mu$ là các độ đo xác suất Borel trên $\mathbb{R}$ với $F_n(x) = \mu_n((-\infty, x])$ và $F(x) = \mu((-\infty, x])$. Chứng tỏ rằng nếu $\mu_n$ hội tụ yếu tới $\mu$, thì $F_n(x) \to F(x)$ tại mọi điểm $x$ mà $F$ liên tục.
:::

::: exercise exr:rmk-riesz1909 {level=4 source=riesz1909}
Riesz đã viết các phiếm hàm trên $C[a, b]$ dưới dạng các tích phân Stieltjes. Cho $\Lambda$ là một phiếm hàm dương trên $C[a, b]$, cho $\alpha$ là hàm tăng của nó theo @prop:bv-riesz-positive, và cho $\mu$ là độ đo Radon của nó theo @thm:rmk-riesz. Chứng tỏ rằng $\alpha(t) = \mu([a, t])$ với $a < t < b$ và $\alpha(b) = \mu([a, b])$. Hàm $\alpha$ cho thấy một khối lượng điểm tại $a$ như thế nào?
:::

::: exercise exr:rmk-haar1933 {level=4 source=haar1933}
Haar đã đếm các bản tịnh tiến. Với một tập compact $K \subseteq \mathbb{R}$ và $V_N = (0, 1/N)$, cho $(K : V_N)$ là số nhỏ nhất các bản tịnh tiến $x + V_N$ phủ $K$. Chứng tỏ rằng $([0, a] : V_N) = \lfloor aN \rfloor + 1$ với $a > 0$. Chứng tỏ rằng $(K : V_N)/([0, 1] : V_N) \to m(K)$ khi $K$ là hợp của hữu hạn khoảng đóng rời nhau.
:::

::: exercise exr:rmk-compute {level=2 compute=true}
Chạy @alg:rmk-measure với $\Lambda f = \int_0^3 x f(x) \, dx + f(1)$ trên $[a, b] = [1, 2]$ với $h = 2^{-k}$, $k = 2, \dots, 12$. Tìm các giới hạn của các cận và giải thích chúng. Thuật toán cho gì với $\Lambda f = f(1)$?
:::

::: exercise exr:rmk-lean {level=2 lean=true}
Trong Mathlib, `RealRMK.rieszMeasure` là độ đo của @thm:rmk-riesz. Kiểm tra bằng Lean rằng một độ đo Dirac là hữu hạn trên các tập compact, tức là điều kiện thứ nhất của @def:rmk-radon.
:::
