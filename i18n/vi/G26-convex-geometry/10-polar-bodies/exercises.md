---
title: "Bài tập"
source: content/G26-convex-geometry/10-polar-bodies/exercises.md
source_hash: "2621efbc"
translator: agent
reviewed_by: ""
---

::: exercise exr:plbd-polygon-polars {level=1}
Hãy tìm đa giác cực và tích $\operatorname{vol}(K) \operatorname{vol}(K^\circ)$ cho bốn đa giác sau: hình thoi $\operatorname{conv}\{ (\pm 2, 0), (0, \pm 1) \}$, tam giác có các đỉnh $(1, 0)$, $(0, 1)$, $(-1, -1)$, hình chữ nhật $[-1, 3] \times [-1, 1]$, và hình lục giác có các đỉnh $\pm(1, 0)$, $\pm(0, 1)$, $\pm(1, 1)$. Trong những trường hợp nào thì tích này bằng $\mathcal{P}(K)$?
:::

::: exercise exr:plbd-intersection {level=1}
Cho $K$ và $L$ là các vật thể lồi có $0$ là điểm trong. Chứng minh rằng $(\operatorname{conv}(K \cup L))^\circ = K^\circ \cap L^\circ$ và $(K \cap L)^\circ = \operatorname{conv}(K^\circ \cup L^\circ)$.
:::

::: exercise exr:plbd-ellipse-point {level=1}
Cho $|c| < 1$, và cho $D = B + c e_1$ là hình tròn có tâm $(c, 0)$ trong mặt phẳng. Chứng minh rằng $D^\circ$ là hình elip
$$ (1 - c^2) \Big( y_1 + \frac{c}{1 - c^2} \Big)^2 + y_2^2 \le \frac{1}{1 - c^2} , $$
có diện tích $\pi (1 - c^2)^{-3/2}$. Sau đó, cho $E$ là hình elip $x_1^2/a^2 + x_2^2/b^2 \le 1$, và chứng minh rằng $\operatorname{vol}(E) \, \Phi_E(z) = \pi^2 (1 - z_1^2/a^2 - z_2^2/b^2)^{-3/2}$ với $z \in \operatorname{int} E$.
:::

::: exercise exr:plbd-rectangle {level=1}
Cho $R = [0, a] \times [0, b]$ và $z = (s, t) \in \operatorname{int} R$. Chứng minh rằng $\Phi_R(z) = ab/(2 s (a - s) t (b - t))$. Suy ra rằng $s(R)$ là tâm của $R$ và $\mathcal{P}(R) = 8$.
:::

::: exercise exr:plbd-translate {level=2}
Cho $K$ là một vật thể lồi với $0 \in \operatorname{int} K$, và cho $z \in \operatorname{int} K$.

1. Chứng minh rằng $\langle z, y \rangle < 1$ với $y \in K^\circ$, và ánh xạ $F(y) = y/(1 - \langle z, y \rangle)$ là một song ánh từ $K^\circ$ lên $(K - z)^\circ$.
2. Chứng minh rằng $\Phi_K(z) = \int_{K^\circ} (1 - \langle z, y \rangle)^{-n-1} \, dy$.
3. Suy ra phần 4 của @thm:plbd-santalo-point tại $z = 0$.
:::

::: exercise exr:plbd-quadrilateral {level=2 compute=true}
Cho $Q$ là tứ giác có các đỉnh $(0, 0)$, $(2, 0)$, $(2, 1)$, $(0, 2)$. Tìm các đỉnh của $(Q - z)^\circ$ với $z \in \operatorname{int} Q$. Sau đó dùng `Santalo`, `PolarMoment` và `Product` của gói Go để tìm $s(Q)$ và $\mathcal{P}(Q)$, và so sánh $s(Q)$ với trọng tâm của $Q$.
:::

::: exercise exr:plbd-gauge-integral {level=2}
Cho $K \subseteq \mathbb{R}^k$ và $L \subseteq \mathbb{R}^l$ là các vật thể lồi có $0$ là điểm trong.

1. Chứng minh rằng $\int_{\mathbb{R}^k} \varphi(\|x\|_K) \, dx = k \operatorname{vol}(K) \int_0^\infty \varphi(r) r^{k-1} \, dr$ với mỗi hàm đo được $\varphi \ge 0$, và $\int e^{-\|x\|_K} \, dx = k! \operatorname{vol}(K)$.
2. Chứng minh rằng $\|(x, y)\|_{K \oplus L} = \|x\|_K + \|y\|_L$.
3. Suy ra $\operatorname{vol}(K \oplus L) = \frac{k! \, l!}{(k + l)!} \operatorname{vol}(K) \operatorname{vol}(L)$.
:::

::: exercise exr:plbd-firey {level=2}
Cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$ có $0$ là điểm trong. Chứng minh rằng
$$ \operatorname{vol}((K + L)^\circ)^{-1/n} \ge \operatorname{vol}(K^\circ)^{-1/n} + \operatorname{vol}(L^\circ)^{-1/n} . $$
Dùng phần 4 của @prop:plbd-radial và bất đẳng thức Hölder với các số mũ $(n + 1)/n$ và $n + 1$.
:::

::: exercise exr:plbd-interval {level=2 lean=true}
Cho $a < 0 < b$. Chứng minh rằng tập cực của $[a, b]$ trong $\mathbb{R}$ là $[1/a, 1/b]$. Sau đó chứng minh điều này trong Lean, trong đó tập cực được viết là tập các $y$ sao cho $x y \le 1$ với mọi $x \in [a, b]$.
:::

::: exercise exr:plbd-cube-sections {level=2}
Cho $C = [-1, 1]^3$ và $E = \{ x : x_1 + x_2 + x_3 = 0 \}$. Dùng @prop:plbd-sections để tìm vật thể cực của $C \cap E$ trong $E$. Chứng minh rằng $C \cap E$ và vật thể cực của nó là các lục giác đều có diện tích lần lượt là $3\sqrt3$ và $\sqrt3$, và so sánh tích của hai diện tích này với @eq:plbd-polygons.
:::

::: exercise exr:plbd-boundary-bound {level=2}
Cho $n \ge 2$, cho $K$ là một vật thể lồi có điểm trong và có đường kính $D$, và cho $z \in \operatorname{int} K$ có khoảng cách $\delta$ đến $\partial K$. Chứng minh rằng $\Phi_K(z) \ge \kappa_{n-1}/(n D^{n-1} \delta)$. Điều này cho một chứng minh thứ hai của phần 2 của @thm:plbd-santalo-point.
:::

::: exercise exr:plbd-lp-gamma {level=2}
Với $1 < p < \infty$, gọi $B_p^n$ là tập các $x \in \mathbb{R}^n$ có $\sum_i |x_i|^p \le 1$, và cho $1/p + 1/q = 1$. Chứng minh rằng $(B_p^n)^\circ = B_q^n$ và
$$ \operatorname{vol}(B_p^n) = \Big( \frac{2 \Gamma(1/p)}{p} \Big)^n \frac{p}{n \, \Gamma(n/p)} . $$
:::

::: exercise exr:plbd-john {level=2}
Cho $K = -K$ là một vật thể lồi trong $\mathbb{R}^n$ có điểm trong. Dùng ellipsoid John của Chương 9 (@thm:jhne-ellipsoid, @eq:jhne-affine, @thm:jhne-bounds) để chứng minh rằng $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge n^{-n/2} \kappa_n^2$.
:::

::: exercise exr:plbd-hanner-counts {level=3}
Chứng minh rằng, sai khác một ánh xạ tuyến tính khả nghịch, số đa diện Hanner trong các số chiều $1$, $2$, $3$ và $4$ lần lượt là đúng $1$, $1$, $2$ và $4$. Chứng minh rằng bốn đa diện trong $\mathbb{R}^4$ có $16$, $12$, $10$ và $8$ điểm cực biên. Một điểm cực biên của $H$ là một điểm của $H$ không phải là trung điểm của hai điểm khác nhau của $H$.
:::

::: exercise exr:plbd-meyer-plane {level=3}
Cho $K \subseteq \mathbb{R}^2$ là một vật thể không điều kiện có điểm trong. Chứng minh rằng $\operatorname{vol}(K) \operatorname{vol}(K^\circ) = 8$ khi và chỉ khi $K$ là một hình chữ nhật $[-\alpha, \alpha] \times [-\beta, \beta]$ hoặc một hình thoi $\operatorname{conv}\{ (\pm \alpha, 0), (0, \pm \beta) \}$. Dùng các trường hợp dấu bằng xảy ra trong chứng minh của @thm:plbd-unconditional.
:::

::: exercise exr:plbd-functional-line {level=3}
Cho $\varphi, \psi : \mathbb{R} \to [0, \infty)$ là các hàm chẵn và liên tục, với $\varphi(x) \psi(y) \le e^{-xy}$ với mọi $x, y$ thỏa mãn $xy > 0$. Chứng minh rằng $\int \varphi \int \psi \le 2\pi$, và $\varphi = \psi = e^{-x^2/2}$ cho dấu bằng. Đặt $x = e^s$, và chứng minh trường hợp cần dùng của bất đẳng thức Prékopa và Leindler trong @sec:brmk-stability.
:::

::: exercise exr:plbd-hexagon-path {level=3}
Cho $v_k = (\cos(k\pi/3), \sin(k\pi/3))$, và gọi $P_t$ là hình lục giác có các đỉnh $w_t, v_1, v_2, -w_t, v_4, v_5$, trong đó $w_t = v_0 + t(v_1 - v_5)$.

1. Chứng minh rằng $P_t$ lồi với $|t| \le \frac12$, diện tích của nó là $\frac32 \sqrt3$, và $P_{\pm 1/2}$ là một hình bình hành.
2. Chứng minh rằng $\operatorname{vol}(P_t^\circ) = \frac{8}{\sqrt3} - \frac{2}{\sqrt3 \, (1 - t^2)}$.
3. Suy ra $\mathcal{P}(P_t) = 12 - 3/(1 - t^2)$, và so sánh với @thm:plbd-plane.
:::

::: exercise exr:plbd-rotation {level=4}
Cho $m \ge 3$, và cho $K \subseteq \mathbb{R}^2$ là một vật thể lồi có điểm trong và thỏa mãn $RK = K$, trong đó $R$ là phép quay góc $2\pi/m$. Chứng minh rằng $\mathcal{P}(K) \ge m^2 \sin^2(\pi/m)$, là giá trị của đa giác đều $m$ cạnh trong @eq:plbd-polygons. Dùng các nón $C$ có góc $2\pi/m$ và một cận dưới cho $\operatorname{vol}(K \cap C) \operatorname{vol}(K^\circ \cap C)$.
:::

## Cùng trao đổi

1. Phép đối xứng hóa Steiner làm tăng tích thể tích. Vì sao điều này làm cho các cận dưới của Mahler khó hơn nhiều so với cận trên?
2. Phép lấy tập cực biến thiết diện thành hình chiếu và biến tích thành bao lồi. Qua phép lấy tập cực, những khẳng định nào của chương này trở thành những khẳng định khác của chương này?
3. Trong mặt phẳng, ta bỏ đi từng đỉnh một và tích giảm xuống. Điều gì ngăn cản cùng phương pháp đó trong không gian?
