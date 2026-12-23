---
title: Ba phép phản xạ trong ba hình học
source: content/G2-classical-geometry/12-erlangen/05-erl-three-reflections.md
source_hash: "71f8ac6a"
translator: agent
reviewed_by: ""
---

Tập sách này đã chứng minh định lý ba phép phản xạ ba lần: cho mặt phẳng (@thm:ipl-three-reflections), cho mặt cầu (@thm:sph-three-reflections) và cho mặt phẳng hyperbolic (@thm:hyb-three-reflections). Ba chứng minh có cùng một dáng. Một phép phản xạ đưa ảnh của một điểm gốc trở về điểm đó, và phần còn lại là một phần tử của nhóm con ổn định $\mathrm{O}(2)$, cần thêm nhiều nhất hai phép phản xạ nữa. @sec:erl-homogeneous giải thích vì sao: ba mặt phẳng là $G / \mathrm{O}(2)$ với ba nhóm $G$ có cùng $\mathrm{O}(2)$. Trong mục này một chứng minh bao quát cả ba.

Cho $V$ là một không gian vectơ thực chiều $n$ với một dạng song tuyến tính đối xứng không suy biến $B$ (@def:form-nondegenerate). Nhóm $\mathrm{O}(B)$ là tập các ánh xạ tuyến tính $A$ của $V$ với $B(A x, A y) = B(x, y)$ với mọi $x$ và $y$. Một vectơ $v$ với $B(v, v) \ne 0$ là một **vectơ không đẳng hướng**.

::: definition def:erl-form-reflection (Phép phản xạ của một dạng)
Cho $v$ không đẳng hướng. Phép phản xạ của $B$ qua $v$ là ánh xạ tuyến tính
$$r_v(x) = x - 2 \frac{B(x, v)}{B(v, v)} v.$$
Một **phép phản xạ của một dạng** là một ánh xạ thuộc loại này.
:::

::: lean def:erl-form-reflection
:::

Ánh xạ $r_v$ biến $v$ thành $-v$ và giữ cố định mỗi vectơ của $v^{\perp} = \{x : B(x, v) = 0\}$. Vì $B(v, v) \ne 0$, mỗi $x$ bằng $\lambda v + x'$ với $\lambda = B(x, v) / B(v, v)$ và $x'$ thuộc $v^{\perp}$. Vậy $r_v r_v$ là ánh xạ đồng nhất, và $\det r_v = -1$. Khai triển $B(r_v x, r_v y)$: hai số hạng ở giữa cho $-4 B(x, v) B(y, v) / B(v, v)$, và số hạng cuối cho $+4 B(x, v) B(y, v) / B(v, v)$. Vậy $r_v$ thuộc $\mathrm{O}(B)$. Với tích vô hướng, $r_v$ là phép phản xạ Householder (@def:householder-reflection), và trên $S^2$ nó là phép phản xạ qua đường tròn lớn có cực $v / |v|$ (@def:sph-reflection). Với dạng Lorentz và một $v$ kiểu không gian, nó là phép phản xạ hyperbolic của @def:hyb-reflection.

::: algorithm alg:erl-form-reflection (Ma trận của một phép phản xạ của một dạng)
1. cho ma trận đối xứng $G$ của $B$ trong một cơ sở, và tọa độ $v$ của một vectơ, tính $w = G v$ và $q = v^{\mathsf T} w$
2. nếu $q = 0$, báo rằng $v$ đẳng hướng và không có phép phản xạ
3. trả về ma trận $I - \frac{2}{q} v w^{\mathsf T}$
:::

Ma trận của bước 3 biến $x$ thành $x - 2 (w^{\mathsf T} x / q) v$, và $w^{\mathsf T} x = B(x, v)$. Cả ba chứng minh trước đều dùng bổ đề sau, dưới ba dạng: @lem:ipl-bisector, @lem:sph-swap và @lem:hyb-swap.

::: lemma lem:erl-reflection-moves-vector (Phép phản xạ đưa một vectơ đến một vectơ khác)
Cho $x$ và $y$ là các vectơ với $B(x, x) = B(y, y)$ và $B(x - y, x - y) \ne 0$. Khi đó $r_{x - y}$ đổi chỗ $x$ và $y$.
:::

::: proof
Đặt $v = x - y$. Khi đó $B(v, v) = B(x, x) - 2 B(x, y) + B(y, y) = 2 B(x, x) - 2 B(x, y) = 2 B(x, v)$. Vậy $r_v(x) = x - v = y$. Vì $r_v r_v$ là ánh xạ đồng nhất, $r_v(y) = x$.
:::

::: lean lem:erl-reflection-moves-vector
:::

## Chứng minh chung

::: theorem thm:erl-three-reflections (Ba phép phản xạ trong ba hình học) {lean="none: chứng minh cần định lý Cartan và Dieudonné, mà Mathlib không có"}
Cho $B$ là một dạng song tuyến tính đối xứng không suy biến trên $\mathbb{R}^3$ có ký số $(3, 0)$ hoặc $(2, 1)$. Mỗi phần tử của $\mathrm{O}(B)$ là tích của nhiều nhất ba phép phản xạ của $B$.
:::

::: proof
Theo @thm:form-real-classification có một cơ sở $e_1, e_2, e_3$ trong đó $B$ có ma trận $J = \operatorname{diag}(1, 1, \varepsilon)$, với $\varepsilon = 1$ hoặc $\varepsilon = -1$. Trên mặt phẳng $e_3^{\perp}$, sinh bởi $e_1$ và $e_2$, $B$ là tích vô hướng trong cả hai trường hợp. Cho $A$ thuộc $\mathrm{O}(B)$, và đặt $w = A e_3$, nên $B(w, w) = B(e_3, e_3) = \varepsilon$.

Bước 1. Nếu $w \ne e_3$, thì $v = w - e_3$ không đẳng hướng. Thật vậy $B(v, v) = 2 \varepsilon - 2 B(w, e_3)$. Với $\varepsilon = 1$ dạng là tích vô hướng, và bất đẳng thức Cauchy-Schwarz cho $B(w, e_3)^2 \le 1$. Với $\varepsilon = -1$ vectơ $e_3$ có kiểu thời gian, và @thm:hyb-reverse-cauchy-schwarz cho $B(w, e_3)^2 \ge 1$. Trong cả hai trường hợp dấu bằng chỉ xảy ra khi $w = \pm e_3$. Nếu $B(v, v) = 0$, thì $B(w, e_3) = \varepsilon$, nên dấu bằng xảy ra, $w = \pm e_3$, và $w = -e_3$ sẽ cho $B(w, e_3) = -\varepsilon$. Vậy $w = e_3$, điều ta đã loại trừ. Theo @lem:erl-reflection-moves-vector, $r_v(w) = e_3$, và $A_1 = r_v A$ giữ cố định $e_3$. Nếu $w = e_3$, đặt $A_1 = A$.

Bước 2. Với $y$ thuộc $e_3^{\perp}$, $B(A_1 y, e_3) = B(A_1 y, A_1 e_3) = B(y, e_3) = 0$. Vậy $A_1$ biến mặt phẳng $e_3^{\perp}$ thành chính nó và giữ nguyên tích vô hướng trên đó. Trong cơ sở $e_1, e_2, e_3$ ma trận của nó là $\operatorname{diag}(Q, 1)$ với $Q$ thuộc $\mathrm{O}(2)$, vì cột thứ ba của nó là $e_3$ và $B(A_1 e_i, e_3) = 0$ với $i = 1, 2$.

Bước 3. Theo @prop:ipl-o2, $Q$ là một phép phản xạ $S_\varphi$ hoặc một phép quay $R_\theta = S_{\theta/2} S_0$. Với một vectơ đơn vị $u$ của $e_3^{\perp}$, phép phản xạ $r_u$ của $B$ có ma trận $\operatorname{diag}(H_u, 1)$, trong đó $H_u$ là phép phản xạ Householder của $\mathbb{R}^2$, và mỗi $S_\varphi$ là một $H_u$ như vậy. Vậy $A_1$ là tích của nhiều nhất hai phép phản xạ $r_u$, và $A = r_v A_1$ là tích của nhiều nhất ba phép phản xạ.
:::

Chứng minh cho nhiều hơn thế. Nếu $A$ giữ cố định $e_3$, thì chỉ cần nhiều nhất hai phép phản xạ, và số phép phản xạ là chẵn khi và chỉ khi $\det A = 1$.

**Mặt cầu.** Với $\varepsilon = 1$, $\mathrm{O}(B) = \mathrm{O}(3)$ là nhóm đẳng cự của $S^2$ (@thm:sph-isometries), và định lý chính là @thm:sph-three-reflections. Bước 1 là phép phản xạ qua đường tròn lớn chia đôi $e_3$ và $w$.

**Mặt phẳng hyperbolic.** Với $\varepsilon = -1$, $B$ là dạng Lorentz. Cho $A$ thuộc $\mathrm{O}^+(2,1)$. Khi đó $w$ thuộc $\mathbf{H}^2$, $B(v, v) = 2 (\cosh d(w, e_3) - 1) > 0$, và $v$ có kiểu không gian. Các vectơ $u$ của bước 3 cũng có kiểu không gian. Vậy mọi phép phản xạ đều là phép phản xạ hyperbolic, và định lý chính là @thm:hyb-three-reflections. Với $A$ nằm ngoài $\mathrm{O}^+(2,1)$, vectơ $w$ nằm trên tầng dưới, $v$ có kiểu thời gian, và $r_v$ đổi chỗ hai tầng.

**Mặt phẳng Euclid.** Mặt phẳng không phải là một mặt bậc hai của một dạng không suy biến, nhưng chứng minh vẫn áp dụng được qua bản đồ afin. Với $\varepsilon = \pm 1$, $J^2 = I$, và với đối vectơ $m = J v$ ta có $B(x, v) = m \cdot x$ và $B(v, v) = m^{\mathsf T} J m$. Vậy
$$r_v(x) = x - 2 \frac{m \cdot x}{m^{\mathsf T} J m} \, J m,$$
là phép phản xạ giữ cố định mặt phẳng $m \cdot x = 0$. Công thức này cũng có nghĩa khi $\varepsilon = 0$, với $J = \operatorname{diag}(1, 1, 0)$, miễn là $m_1^2 + m_2^2 \ne 0$. Trên bản đồ $x = (u, 1)$ nó cho
$$(u, 1) \mapsto \Big( u - 2 \frac{m_1 u_1 + m_2 u_2 + m_3}{m_1^2 + m_2^2} (m_1, m_2), \ 1 \Big),$$
là phép phản xạ của $\mathbb{R}^2$ qua đường thẳng $m_1 u_1 + m_2 u_2 + m_3 = 0$ (@def:ipl-reflection). Đối vectơ của bước 1 là $m = J(w - e_3) = (w_1, w_2, \varepsilon (w_3 - 1))$. Trên $S^2$ và $\mathbf{H}^2$ ta có $w_1^2 + w_2^2 = \varepsilon (1 - w_3^2)$, nên với $w_3 \ne -1$
$$m = \Big( w_1, \ w_2, \ -\frac{w_1^2 + w_2^2}{1 + w_3} \Big). \qquad (\ast)$$
Với $\varepsilon = 0$, một phép đẳng cự $u \mapsto Q u + t$ có ma trận với các hàng $(Q, t)$ và $(0, 1)$, và $w = (t, 1)$. Khi đó $(\ast)$ cho $m = (t, -|t|^2/2)$, mà đường thẳng $t \cdot u = |t|^2 / 2$ của nó là đường trung trực của $0$ và $t$. Bước 2 và bước 3 không đổi, vì các phép phản xạ qua các đường thẳng đi qua điểm gốc có $m_3 = 0$ và không thấy $\varepsilon$. Vậy cùng ba bước đó chứng minh @thm:ipl-three-reflections, và công thức $(\ast)$ cho gương thứ nhất là một công thức chung cho ba mặt phẳng.

::: example ex:erl-milestone (Một phép đẳng cự trong ba mặt phẳng)
Cho $S$ là phép phản xạ qua đường thẳng $x_2 = 0$, $R$ là phép quay một góc $1$ quanh điểm gốc, và $T$ là phép tịnh tiến một khoảng $1$ dọc theo đường thẳng $x_2 = 0$. Vậy $T$ là phép quay quanh $e_2$ biến $e_3$ thành $(\sin 1, 0, \cos 1)$ trên $S^2$, phép tịnh tiến theo $(1, 0)$ trong $\mathrm{E}^2$, và phép tịnh tiến hyperbolic $B_1$ của @def:hyb-translation trên $\mathbf{H}^2$. Đặt $f = T R S$ trong mỗi mặt phẳng, nên $w = (\sin 1, 0, \cos 1)$, $(1, 0, 1)$ hoặc $(\sinh 1, 0, \cosh 1)$. Công thức $(\ast)$ cho gương thứ nhất
$$m_1 = (0.8415, 0, -0.4597), \qquad (1, 0, -0.5), \qquad (1.1752, 0, -0.5431).$$
Khi đó $A_1 = r_{m_1} f$ là phép quay một góc $\pi - 1$ quanh $e_3$, nên hai gương còn lại như nhau trong cả ba mặt phẳng: $m_2 = (-\cos \tfrac12, \sin \tfrac12, 0)$ và $m_3 = (0, 1, 0)$. @fig:erl-three-reflections vẽ chúng.
:::

::: figure fig:erl-three-reflections {fig=g2-erl-three-reflections width=1.0}
Phép đẳng cự $f = T R S$ của @ex:erl-milestone trên $S^2$, trong $\mathrm{E}^2$ và trong $\mathbf{H}^2$ (vẽ trong mô hình Klein), với tam giác $T_0$ và ảnh $f(T_0)$ của nó. Gương thứ nhất $m_1$ nằm ở giữa điểm gốc $o$ và $f(o)$. Các gương $m_2$ và $m_3$ đi qua $o$ và có cùng phương trình trong ba hình.
:::

::: check chk:erl-three-reflections
1. Với tích vô hướng trên $\mathbb{R}^3$ và $v = (1, 1, 0)$, hãy viết ma trận của $r_v$.
2. Với dạng Lorentz, có phép phản xạ $r_v$ nào với $v = (1, 0, 1)$ không?
3. Trong @ex:erl-milestone, kiểm tra rằng $m_1 = (1, 0, -\tfrac12)$ là đường thẳng $u_1 = \tfrac12$ trong $\mathrm{E}^2$, và đường thẳng của $m_1$ trong $\mathbf{H}^2$ là dây cung $u_1 = \tanh \tfrac12$ của mô hình Klein.
:::
