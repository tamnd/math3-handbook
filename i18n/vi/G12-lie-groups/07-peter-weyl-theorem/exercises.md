---
title: "Bài tập"
source: content/G12-lie-groups/07-peter-weyl-theorem/exercises.md
source_hash: "c8020cfb"
translator: agent
reviewed_by: ""
---

::: exercise exr:pewe-circle {level=1}
Viết @thm:pewe-peter-weyl, @thm:pewe-plancherel và @cor:pewe-class-functions với $G = U(1)$ thành các mệnh đề về các hàm có chu kỳ $2\pi$.
:::

::: exercise exr:pewe-su2-entries {level=1}
Trên $SU(2)$, viết $a = \cos\eta \, e^{i\xi}$ và $b = \sin\eta \, e^{i\zeta}$ với $0 \le \eta \le \frac\pi2$. Khi đó $\mu_G$ là $\frac1{4\pi^2}\sin 2\eta \, d\eta \, d\xi \, d\zeta$. Kiểm tra @eq:pewe-orthogonality cho bốn phần tử $a$, $-\bar b$, $b$, $\bar a$ bằng các tích phân này.
:::

::: exercise exr:pewe-tensor {level=1}
Chứng minh rằng $\mathcal{M}(V \otimes W)$ là không gian sinh bởi các tích $\varphi\psi$ với $\varphi \in \mathcal{M}(V)$ và $\psi \in \mathcal{M}(W)$. Tìm một cơ sở của $\mathcal{M}(\mathbb{C}^2 \otimes \mathbb{C}^2)$ với $SU(2)$.
:::

::: exercise exr:pewe-character-convolution {level=1}
Cho $V, V' \in \widehat G$. Tính $\chi_V * \chi_{V'}$. Tìm mọi $f$ trong không gian sinh bởi các đặc trưng với $f * f = f$.
:::

::: exercise exr:pewe-abelian {level=2}
Cho mọi biểu diễn bất khả quy của nhóm compact $G$ có số chiều $1$. Chứng minh rằng $G$ là nhóm abel.
:::

::: exercise exr:pewe-finite {level=2}
Cho $G$ là một nhóm hữu hạn với $N$ phần tử và $c$ lớp liên hợp. Chứng minh rằng $\sum_{V \in \widehat G} d_V^2 = N$ và $\widehat G$ có $c$ phần tử. Tìm các $d_V$ với nhóm các hoán vị của ba vật.
:::

::: exercise exr:pewe-cp2 {level=2}
Cho $H \cong U(2)$ là nhóm con của $SU(3)$ giữ bất biến đường thẳng $\mathbb{C}\mathbf{e}_3$, nên $\mathbb{CP}^2 = SU(3)/H$. Cho $\mathcal{P}_k$ là không gian các đa thức trên $\mathbb{C}^3$ thuần nhất bậc $k$ theo $z$ và bậc $k$ theo $\bar z$, và $\mathcal{H}_k$ là không gian con gồm các $p \in \mathcal{P}_k$ có $\sum_i \frac{\partial^2p}{\partial z_i\partial\bar z_i} = 0$.

1. Chứng minh rằng $\mathcal{P}_k = \mathcal{H}_k \oplus |z|^2\mathcal{P}_{k-1}$ và $\dim\mathcal{H}_k = (k + 1)^3$.
2. Chứng minh rằng $\dim\mathcal{P}_k^H = k + 1$.
3. Suy ra $L^2(\mathbb{CP}^2)$ là tổng trực giao của các không gian $\mathcal{H}_k$, và mỗi không gian này bất khả quy.
:::

::: exercise exr:pewe-random-angle {level=2}
Ở mỗi bước, trục có phân phối đều, và góc độc lập với trục, có mật độ $w$ trên $[0, \pi]$. Tìm các nhân tử $r_l$. Chúng là gì với một góc có phân phối đều? So sánh cận trên với @ex:pewe-quarter. Với $w$ nào thì mọi $r_l$ với $l \ge 1$ bằng $0$?
:::

::: exercise exr:pewe-countable {level=2}
Cho $G$ là một nhóm Lie compact. Dùng một biểu diễn trung thành để tìm một tập hàm đếm được và trù mật trong $C(G)$. Suy ra $L^2(G)$ có một hệ trực chuẩn đầy đủ đếm được.
:::

::: exercise exr:pewe-infinite-torus {level=2}
Cho $G$ là tích của vô hạn đếm được đường tròn. Tìm $\widehat G$, và chứng minh rằng $G$ không có biểu diễn trung thành nào.
:::

::: exercise exr:pewe-even {level=2}
Cho $\rho \colon SU(2) \to SO(3)$ là phủ kép. Chứng minh rằng $\varphi \mapsto \varphi \circ \rho$ là một song ánh từ $\mathcal{R}(SO(3))$ đến tập mọi $\psi \in \mathcal{R}(SU(2))$ với $\psi(-g) = \psi(g)$, tức là các hàm chẵn trên $S^3$. Những $V_m$ nào xuất hiện trong các hàm lẻ?
:::

::: exercise exr:pewe-limit {level=3}
Cho $G$ là một nhóm compact. Chứng minh rằng có các nhóm con chuẩn tắc đóng $N_1 \supseteq N_2 \supseteq \cdots$ sao cho mỗi $G/N_j$ đẳng cấu với một nhóm Lie compact và $\bigcap_j N_j = \{e\}$. Chứng minh rằng $g \mapsto (gN_1, gN_2, \dots)$ là một đẳng cấu từ $G$ lên nhóm mọi dãy $(x_j)$ với $x_j \in G/N_j$ mà $x_{j+1}$ được đưa đến $x_j$ với mọi $j$.
:::

::: exercise exr:pewe-uniform {level=3}
Một dãy $x_1, x_2, \dots$ trong một nhóm compact $G$ là phân bố đều nếu $\frac1N\sum_{n \le N} f(x_n) \to \int_G f \, dg$ với mỗi $f \in C(G)$. Chứng minh rằng điều này đúng khi và chỉ khi $\frac1N\sum_{n \le N} \varphi(x_n) \to 0$ với mỗi hệ số ma trận $\varphi$ của mỗi biểu diễn bất khả quy không tầm thường. Với $x \in U(1)$ nào thì $x, x^2, x^3, \dots$ phân bố đều?
:::

::: exercise exr:pewe-dense {level=3}
1. Chứng minh rằng các lũy thừa của một phần tử của $SU(2)$ không bao giờ trù mật trong $SU(2)$.
2. Cho $a = \frac15(3 + 4i)$ và $b = \frac15(3 + 4j)$ là các quaternion đơn vị. Chứng minh rằng $(3 + 4i)^n - (3 + 4i)$ có các tọa độ chia hết cho $5$ với $n \ge 1$, nên $a^n \ne 1$. Chứng minh rằng các tích của các lũy thừa của $a$ và $b$ trù mật trong $SU(2)$.
:::

::: exercise exr:pewe-tannaka {level=4 source=tannaka1939}
Các biểu diễn của một nhóm compact $G$ xác định $G$. Với mỗi biểu diễn $V$ của $G$, cho một ánh xạ tuyến tính $u_V \colon V \to V$ sao cho

- $Su_V = u_{V'}S$ với mỗi $G$-ánh xạ $S \colon V \to V'$,
- $u_{V \otimes V'} = u_V \otimes u_{V'}$, $u_{\overline V} = \overline{u_V}$, và $u_{\mathbb{C}} = 1$ với biểu diễn tầm thường.

Chứng minh rằng có đúng một $g \in G$ với $u_V = g|_V$ với mọi $V$. Bắt đầu với một $V$: nếu $u_V$ không thuộc ảnh $\rho(G)$ của $G$ thì hãy tách $\rho(G)$ khỏi $\rho(G)u_V$ bằng một đa thức của các phần tử ma trận và các liên hợp của chúng.
:::

::: exercise exr:pewe-planes {level=4 source=rosenthal1994}
Trong $\mathbb{R}^n$, chọn một mặt phẳng ngẫu nhiên với phân phối đều và xoay một góc cố định $\theta \in (0, \pi]$ trong mặt phẳng này, mỗi chiều với xác suất $\frac12$. Lặp lại một cách độc lập. Cho $T_m$ là vết của tích sau $m$ bước, và $a = 1 - \cos\theta$.

1. Chứng minh rằng trung bình của $T_m$ là $n(1 - \frac{2a}n)^m$.
2. Tìm trung bình của $T_m^2$ từ các phần $\mathbb{C}$, $\Lambda^2$ và phần các ma trận đối xứng có vết $0$ của $\mathbb{C}^n \otimes \mathbb{C}^n$.
3. Cho $c > 0$ và cho $m$ là phần nguyên của $\frac{n(\log n - c)}{2a}$. Chứng minh rằng khi $n \to \infty$, giới hạn dưới của khoảng cách $d_{TV}$ từ phân phối đến $\mu_{SO(n)}$ ít nhất là $1 - 8e^{-2c}$. Vậy cần khoảng $\frac{n\log n}{2(1 - \cos\theta)}$ bước.
:::

::: exercise exr:pewe-sixty {level=2 compute=true}
Cho mỗi phép xoay có góc $60^\circ$. Tính $12$ nhân tử $r_l$ đầu tiên, và cận trên $\frac12\sqrt{B_n}$ với $n = 1, \dots, 10$. Theo cận trên, sau bao nhiêu lần xoay thì khoảng cách nhiều nhất là $0.05$? So sánh với các phép xoay góc $90^\circ$.
:::

::: exercise exr:pewe-lean {level=1 lean=true}
Cho $G$ là một nhóm hữu hạn với một biểu diễn $\rho$ trên một không gian phức $V$ mà trong đó chỉ $0$ được mọi $g$ giữ cố định. Chứng minh trong Lean rằng $\sum_g f(\rho(g)v) = 0$ với mỗi dạng tuyến tính $f$ và mỗi $v \in V$.
:::

::: lean exr:pewe-lean
:::
