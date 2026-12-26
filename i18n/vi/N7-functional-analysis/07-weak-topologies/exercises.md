---
title: Bài tập
source: content/N7-functional-analysis/07-weak-topologies/exercises.md
source_hash: "a1c8a1be"
translator: agent
reviewed_by: ""
---

::: exercise exr:wtop-unit-vectors {level=1}
Cho $e_n$ là các vectơ đơn vị. @prop:wtop-orthonormal chỉ ra rằng $e_n \rightharpoonup 0$ trong $\ell^2$.

1. Cho $1 < p < \infty$. Chứng minh rằng $e_n \rightharpoonup 0$ trong $\ell^p$, nhờ @thm:bop-dual-ellp.
2. Chứng minh rằng $e_n \rightharpoonup 0$ trong $c_0$, nhờ $c_0^* = \ell^1$ (@sec:bop-dual).
3. Chứng minh rằng $(e_n)$ không hội tụ yếu trong $\ell^1$. Dùng phiếm hàm của $\ell^\infty = (\ell^1)^*$ (@thm:bop-dual-ell1) cho bởi $b = (1, -1, 1, -1, \ldots)$.
:::

::: exercise exr:wtop-operators {level=1}
Cho $X$ và $Y$ là các không gian định chuẩn, và cho $T \in B(X, Y)$.

1. Chứng minh rằng $T$ liên tục từ $X$ với tôpô yếu vào $Y$ với tôpô yếu. Tìm nghịch ảnh của một tập cơ sở $U(T x_0; g_1, \dots, g_n; \varepsilon)$ của $Y$.
2. Suy ra rằng $x_n \rightharpoonup x$ kéo theo $T x_n \rightharpoonup T x$.
3. Cho $T x = (x_2, x_3, \ldots)$ trên $\ell^2$. Tìm giới hạn yếu của $T^n x$ với $x \in \ell^2$, và của $T^n e_{n+1}$.
:::

::: exercise exr:wtop-dirac-sequence {level=1}
Ta làm việc trong $C[0, 1]^*$, không gian các độ đo Radon có dấu trên $[0, 1]$ (@thm:rmk-dual).

1. Cho $u$ thỏa mãn $|u(x) - u(y)| \le L |x - y|$. Chứng minh rằng $|\delta_{1/n}(u) - \delta_0(u)| \le L/n$. Với $u(x) = \sqrt{x}$, tìm $\delta_{1/n}(u) - \delta_0(u)$. Vậy $\delta_{1/n} \to \delta_0$ theo tôpô yếu-sao mà không có một tốc độ chung nào.
2. Cho $\eta_n = n (\delta_{1/n} - \delta_0)$. Chứng minh rằng $\eta_n(u) \to u'(0)$ với mỗi $u \in C^1[0, 1]$, và $(\eta_n)$ không hội tụ yếu-sao trong $C[0, 1]^*$.
3. Cho $\mu_n = \frac1n \sum_{j=1}^n \delta_{j/n}$, và cho $\lambda$ là độ đo Lebesgue trên $[0, 1]$. Chứng minh rằng $\lVert \mu_n - \lambda \rVert = 2$, mặc dù $\mu_n \to \lambda$ theo tôpô yếu-sao.
:::

::: exercise exr:wtop-plane-balls {level=1}
Vẽ các hình cầu đơn vị đóng của $\mathbb{R}^2$ với các chuẩn $\lVert \cdot \rVert_1$, $\lVert \cdot \rVert_2$ và $\lVert \cdot \rVert_\infty$, và tìm các điểm cực biên của chúng. Trong mỗi trường hợp, kiểm tra rằng hình cầu là bao lồi của các điểm cực biên của nó.
:::

::: exercise exr:wtop-norms {level=2}
1. Cho $H$ là một không gian Hilbert, và cho $x_n \rightharpoonup x$ và $\lVert x_n \rVert \to \lVert x \rVert$ trong $H$. Chứng minh rằng $\lVert x_n - x \rVert \to 0$. Khai triển $\lVert x_n - x \rVert^2$ bằng tích trong.
2. Trong $\ell^2$, cho $x_n = e_1 + t_n e_n$ với các số thực $t_n$. Tìm các điều kiện trên $(t_n)$ để $x_n \rightharpoonup e_1$, để $\lVert x_n \rVert \to 1$ và để $\lVert x_n - e_1 \rVert \to 0$. So sánh với phần 1.
3. Trong $c_0$, chứng minh rằng $x_n = e_1 + e_n$ hội tụ yếu tới $e_1$, $\lVert x_n \rVert = \lVert e_1 \rVert = 1$ với $n \ge 2$, và $x_n$ không hội tụ tới $e_1$ theo chuẩn.
:::

::: exercise exr:wtop-ball-c {level=2}
Cho $c$ là không gian các dãy thực hội tụ với chuẩn sup.

1. Chứng minh rằng các điểm cực biên của $\overline{B}_c$ là các dãy $x$ với $x_k \in \{ -1, 1 \}$ với mọi $k$ và không đổi kể từ một chỉ số nào đó. Suy ra rằng $c$ không đẳng cấu đẳng cự với $c_0$, mặc dù hai không gian này đẳng cấu với nhau (@prop:bsp-c-c0).
2. Tìm các điểm cực biên của $\overline{B}_{\ell^\infty}$.
3. Chứng minh rằng các điểm cực biên của $\overline{B}_{\ell^1}$ là các vectơ $\pm e_n$. Chứng minh rằng $\overline{B}_{\ell^1}$ là bao đóng theo chuẩn của bao lồi của chúng, và so sánh với @thm:wtop-krein-milman cho $\ell^1 = c_0^*$.
:::

::: exercise exr:wtop-not-norm {level=2}
Cho $\nu_n$ là độ đo trên $[0, 1]$ với mật độ $\sin(2 \pi n x)$, nên $\nu_n(u) = \int_0^1 u(x) \sin(2 \pi n x) \, dx$ với $u \in C[0, 1]$.

1. Chứng minh rằng $\nu_n(u) \to 0$ với mỗi $u \in C^1[0, 1]$. Hãy tích phân từng phần.
2. Chứng minh rằng $\lVert \nu_n \rVert = \int_0^1 |\sin(2 \pi n x)| \, dx = \frac{2}{\pi}$, nhờ @prop:radn-density-parts.
3. Suy ra rằng $\nu_n \to 0$ theo tôpô yếu-sao trong $C[0, 1]^*$, và $(\nu_n)$ không hội tụ theo chuẩn.
:::

::: exercise exr:wtop-sphere-l2 {level=2}
Cho $S$ là mặt cầu đơn vị của không gian.

1. Chứng minh @prop:wtop-sphere-dense. Trước hết chứng minh rằng $\overline{B}_X$ đóng yếu, nhờ @thm:hahn-norming. Với $\lVert x_0 \rVert < 1$ và một tập cơ sở $U = U(x_0; f_1, \dots, f_n; \varepsilon)$, lấy $y \ne 0$ với $f_i(y) = 0$ với mọi $i$, và xét $\lVert x_0 + t y \rVert$ với $t > 0$.
2. Trong $\ell^2$, cho $\lVert x \rVert < 1$. Tìm $t_n > 0$ với $\lVert x + t_n e_n \rVert = 1$, và chứng minh rằng $x + t_n e_n \rightharpoonup x$. Vậy mỗi điểm của hình cầu là giới hạn yếu của một dãy trong $S$.
3. Trong $\ell^1$, cho $x_n \in S$ và $x_n \rightharpoonup x$. Chứng minh rằng $\lVert x \rVert = 1$, nhờ định lý Schur của Mục 7.2. So sánh với phần 1. Điều này nói gì về các dãy và bao đóng yếu?
:::

::: exercise exr:wtop-direct-nearest {level=2}
1. Trên $\mathbb{R}^2$ với $\lVert \cdot \rVert_\infty$, tìm mọi điểm của đường thẳng $x_1 = 1$ gần $0$ nhất. Vậy điểm gần nhất không nhất thiết duy nhất.
2. Trong $L^1[0, 1]$, cho $A = \{ f : \int_0^1 t f(t) \, dt = 1 \}$. Chứng minh rằng $A$ đóng và lồi, khoảng cách từ $0$ tới $A$ bằng $1$, và không có điểm nào của $A$ có chuẩn $1$.
3. Trong $\ell^1$, cho $A = \{ x : \sum_k (1 - 2^{-k}) x_k = 1 \}$. Chứng minh lại rằng khoảng cách từ $0$ tới $A$ bằng $1$ và không đạt được. So sánh phần 2 và 3 với @prop:wtop-direct-method và @prop:refl-no-nearest.
:::

::: exercise exr:wtop-mazur {level=3}
1. Suy ra phần 2 của @thm:wtop-mazur từ phần 1. Trước hết chứng minh rằng $\overline{\operatorname{conv}} \{ x_n, x_{n+1}, \ldots \}$ đóng yếu và chứa $x_m$ với $m \ge n$.
2. Cho các $u_n \in C[0, 1]$ có một cận chung, và cho $u_n(t) \to 0$ với mỗi $t$. Chứng minh rằng $u_n \rightharpoonup 0$, nhờ @thm:rmk-dual và định lý hội tụ bị trội cho $|\nu|$.
3. Cho $u_n$ là hàm có đồ thị là một hình lều chiều cao $1$ trên $[\frac{1}{n+1}, \frac1n]$, và bằng $0$ ở những chỗ khác. Tìm các tổ hợp lồi của các $u_n$ dần tới $0$ theo chuẩn, như phần 2 của @thm:wtop-mazur hứa hẹn.
4. Cho $\varphi \colon X \to (-\infty, \infty]$ lồi, và cho mỗi tập $\{ \varphi \le c \}$ với $c \in \mathbb{R}$ đóng theo chuẩn. Chứng minh rằng $x_n \rightharpoonup x$ kéo theo $\varphi(x) \le \liminf_n \varphi(x_n)$. Áp dụng điều này cho $\varphi(x) = \sum_k k x_k^2$ trên $\ell^2$: chứng minh rằng $\varphi$ là cận trên đúng của các tổng riêng của nó, nên mỗi tập $\{ \varphi \le c \}$ đóng, và $\varphi$ không liên tục tại $0$, với $x_n = e_n / \sqrt{n}$. Suy ra rằng $x_n \rightharpoonup x$ và $\varphi(x_n) \le C$ kéo theo $\varphi(x) \le C$.
:::

::: exercise exr:wtop-polar-compact {level=3}
1. Cho $X$ là một không gian định chuẩn, và cho $U$ là một lân cận của $0$ theo chuẩn, với $\{ \lVert x \rVert < r \} \subseteq U$. Chứng minh rằng $U^\circ \subseteq \frac1r \overline{B}_{X^*}$, và $U^\circ$ đóng yếu-sao. Suy ra rằng nó compact yếu-sao.
2. Cho $X$ là một không gian Banach, và cho $C \subseteq X^*$ compact yếu-sao. Chứng minh rằng $C$ bị chặn. Áp dụng @thm:baire-uniform-boundedness cho các phiếm hàm $f \in C$, và dùng việc $f \mapsto f(x)$ liên tục trên $C$ với mỗi $x$.
3. Cho $X$ vô hạn chiều, và cho $x_1, \dots, x_n \in X$. Chứng minh rằng tập cực của $\{ x_1, \dots, x_n \}$ chứa một không gian con khác $\{ 0 \}$, nên nó không compact yếu-sao.
4. Cho $X$ là một không gian Banach. Chứng minh rằng $\overline{B}_{X^*}$ compact yếu đúng khi $X$ phản xạ, nhờ @thm:wtop-reflexive-ball và @thm:refl-dual-reflexive.
:::

::: exercise exr:wtop-sequential {level=3}
Chứng minh @prop:wtop-sequential.

1. Chứng minh rằng $d$ là một mêtric trên $\overline{B}_{X^*}$. Để có $d(f, g) = 0 \Rightarrow f = g$, hãy dùng việc các $x_k$ trù mật trong $\overline{B}_X$.
2. Chứng minh rằng ánh xạ đồng nhất từ $\overline{B}_{X^*}$ với tôpô yếu-sao vào $\overline{B}_{X^*}$ với mêtric $d$ là liên tục. Suy ra phần 1 nhờ @thm:tcpt-homeomorphism.
3. Suy ra phần 2 nhờ @thm:cpt-sequential-equivalence.
:::

::: exercise exr:wtop-minkowski {level=3}
1. Cho $A$ là một tập con lồi compact của $\mathbb{R}^n$. Chứng minh rằng $A$ là bao lồi của $\operatorname{ext} A$, không cần lấy bao đóng, bằng quy nạp theo $n$. Với một điểm biên $p$ của $A$, lấy các điểm $q_j \notin A$ với $q_j \to p$, và tách mỗi $q_j$ khỏi $A$ bằng một phiếm hàm có chuẩn $1$ (@thm:hahn-separation-strict). Lấy một giới hạn $\psi$ của một dãy con của các phiếm hàm này. Khi đó $\psi(p) = \max_A \psi$, và $A_\psi = \{ a \in A : \psi(a) = \psi(p) \}$ nằm trong một siêu phẳng. Với một điểm trong, hãy dùng một đường thẳng đi qua nó.
2. Trong $\mathbb{R}^3$, cho $A$ là bao lồi của đường tròn $(x - 1)^2 + y^2 = 1$, $z = 0$ và đoạn thẳng từ $(0, 0, -1)$ tới $(0, 0, 1)$. Chứng minh rằng $\operatorname{ext} A$ không đóng.
3. Cho $A$ là một tập lồi compact trong $X$ với tôpô yếu, hoặc trong $X^*$ với tôpô yếu-sao. Cho $F \subseteq A$ đóng, và cho $A$ là bao đóng của $\operatorname{conv} F$. Chứng minh chiều đảo của Milman: $\operatorname{ext} A \subseteq F$. Với $u \in \operatorname{ext} A \setminus F$, lấy một lân cận lồi đóng $V$ của $0$ với $u \notin F + V$, và phủ $F$ bởi hữu hạn tập $x_i + V$ với $x_i \in F$. Chứng minh rằng $A$ là bao lồi của các tập lồi compact $A_i$, tức là các bao đóng của $\operatorname{conv}(F \cap (x_i + V))$.
:::

::: exercise exr:wtop-not-metrizable {level=3}
Cho $X$ là một không gian định chuẩn vô hạn chiều. Chứng minh rằng tôpô yếu của $X$ không khả mêtric.

1. Cho $f, f_1, \dots, f_n \in X^*$, và cho $f = 0$ trên giao các hạt nhân của các $f_i$. Chứng minh rằng $f$ là một tổ hợp tuyến tính của các $f_i$.
2. Giả sử có một mêtric cho tôpô yếu. Mỗi hình cầu tâm $0$ bán kính $\frac1m$ chứa một tập cơ sở $U(0; f_{m, 1}, \dots, f_{m, k_m}; \varepsilon_m)$. Chứng minh rằng mỗi $f \in X^*$ là một tổ hợp tuyến tính của các $f_{m, i}$.
3. Vậy $X^*$ là hợp của đếm được không gian con hữu hạn chiều. Chứng minh rằng điều này sai, nhờ @prop:bop-dual-complete và @thm:baire-category.
:::

::: exercise exr:wtop-alaoglu-1940 {level=4 source=alaoglu1940}
Alaoglu đã chứng minh @thm:wtop-alaoglu năm 1940. Hãy chứng minh lại nó bằng siêu lọc, không dùng định lý Tychonoff.

1. Cho $\mathcal{U}$ là một siêu lọc trên $\overline{B}_{X^*}$, và cho $x \in X$. Chứng minh rằng ảnh của $\mathcal{U}$ qua $h \mapsto h(x)$ hội tụ tới đúng một điểm của $[-\lVert x \rVert, \lVert x \rVert]$, nhờ @prop:fil-image-ultrafilter và @thm:fil-compact-ultrafilters. Gọi điểm này là $f(x)$.
2. Chứng minh rằng $f$ tuyến tính với $\lVert f \rVert \le 1$. Với $\varepsilon > 0$, tìm một $g \in \overline{B}_{X^*}$ với $|g(z) - f(z)| < \varepsilon$ với $z = x$, $y$ và $x + y$.
3. Chứng minh rằng $\mathcal{U}$ hội tụ tới $f$ theo tôpô yếu-sao, và suy ra @thm:wtop-alaoglu.
:::

::: exercise exr:wtop-de-branges-1959 {level=4 source=debranges1959}
Phương pháp của de Branges tìm bao đóng của một đại số không tách điểm. Cho $K$ là một không gian Hausdorff compact, cho $\mathcal{A}$ là một đại số con của $C(K)$ chứa các hàm hằng, và cho $u \in C(K)$ có $u(s) = u(t)$ với mọi $s, t$ mà $h(s) = h(t)$ với mỗi $h \in \mathcal{A}$.

1. Cho $W$ là tập trong chứng minh của @thm:wtop-de-branges, và cho $\mu$ là một điểm cực biên của $W$ khác $0$. Chứng minh rằng $|\mu|$ tập trung trên một tập $P$ mà trên đó mỗi $h \in \mathcal{A}$ là hằng, và suy ra rằng $\int u \, d\mu = 0$.
2. Chứng minh rằng $\int u \, d\nu = 0$ với mỗi $\nu \in W$, nhờ @thm:wtop-krein-milman.
3. Suy ra rằng $u$ nằm trong bao đóng của $\mathcal{A}$, và mô tả bao đóng của $\mathcal{A}$. Chứng minh rằng điều này lại cho @thm:wtop-de-branges.
:::

::: exercise exr:wtop-empirical-compute {level=2 compute=true}
Dùng @alg:wtop-empirical với $x_0 = 0$.

1. Với $\theta = \sqrt2$, tính $c_1, \dots, c_5$ với $n = 10^2$, $10^3$ và $10^4$, và so sánh chúng với cận @eq:wtop-geometric.
2. Cận đó cũng đúng cho các tổng với $\sin(2 \pi k x)$. Suy ra rằng mọi giới hạn yếu-sao của các độ đo thực nghiệm đều là độ đo Lebesgue, nhờ @thm:sw-stone-weierstrass cho các đa thức lượng giác trên đường tròn.
3. Tính $c_1, \dots, c_5$ với $\theta = \frac25$ và $n = 10^3$. Tìm giới hạn yếu-sao của các độ đo thực nghiệm trong trường hợp này.
:::

::: exercise exr:wtop-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `E` là một không gian định chuẩn thực. Chứng minh rằng hình cầu đơn vị đóng của đối ngẫu là compact theo tôpô yếu-sao, như trong @thm:wtop-alaoglu. Dùng `WeakDual.isCompact_closedBall (𝕜 := ℝ) 0 1`.
:::

::: lean exr:wtop-lean
:::
