---
title: "Tóm tắt"
source: content/G12-lie-groups/12-lattices/summary.md
source_hash: "e194c22f"
translator: agent
reviewed_by: ""
---

- Một dàn trong $G$ là một nhóm con rời rạc $\Gamma$ mà $G/\Gamma$ có một độ đo bất biến hữu hạn $\ne 0$ (@def:mahl-lattice). Một nhóm có dàn là đơn modula (@prop:mahl-unimodular).
- Một tập Borel gặp mọi lớp kề có thể tích ít nhất là $\operatorname{covol}(\Gamma)$ (@lem:mahl-count).
- $SL(2, \mathbb{Z})$ là một dàn trong $SL(2, \mathbb{R})$ với miền $\mathcal{F}$ có diện tích $\frac\pi3$, và nó không đối compact (@thm:mahl-modular).
- Mọi dàn trong $\mathbb{R}^n$ có một cơ sở trong tập Siegel (@thm:mahl-siegel). Tập Siegel có thể tích hữu hạn, nên $SL(n, \mathbb{Z})$ là một dàn trong $SL(n, \mathbb{R})$ (@thm:mahl-finite-volume).
- Một tập các dàn đơn modula có bao đóng compact khi và chỉ khi độ dài các vectơ khác không của chúng có một cận dưới dương chung (@thm:mahl-mahler).
- Trung bình của $\sum_{v \ne 0} f(v)$ trên mọi dàn đơn modula là $\int f$, và với các vectơ nguyên thủy nó là $\int f/\zeta(n)$ (@thm:mahl-siegel-formula). Với $n = 2$ và $r \le 1$, một vectơ ngắn hơn $r$ xuất hiện với xác suất $3r^2/\pi$ (@eq:mahl-short).
- Nếu một dạng toàn phương nguyên không có không điểm trong $\mathbb{Z}^n$ ngoài $0$ thì các điểm nguyên của nhóm của dạng đó lập thành một dàn đối compact trong nhóm này (@thm:mahl-anisotropic).
- $\alpha$ xấp xỉ kém khi và chỉ khi quỹ đạo $g_t\Lambda_\alpha$, $t \ge 0$, bị chặn trong $X_2$ (@thm:mahl-dani).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{covol}(\Gamma)$ | đối thể tích của một nhóm con rời rạc | @sec:mahl-lattices |
| $K$ | nhóm $SO(n)$ | @sec:mahl-modular |
| $A$ | các ma trận đường chéo dương có định thức $1$ | @sec:mahl-modular |
| $N$ | các ma trận tam giác trên có $1$ trên đường chéo | @sec:mahl-modular |
| $a_i$ | các phần tử đường chéo của $a$ trong $g = kan$ | @sec:mahl-modular |
| $t_i$ | các thương $a_i/a_{i + 1}$ | @sec:mahl-modular |
| $\rho(a)$ | mật độ $\prod_{i < j} a_i/a_j$ | @sec:mahl-modular |
| $\tau(g)$ | hình dạng $v_2/v_1 = x + iy$ của một cơ sở của mặt phẳng | @sec:mahl-modular |
| $\mathcal{F}$ | miền modula | @sec:mahl-modular |
| $\mathfrak{S}$ | tập Siegel | @sec:mahl-siegel |
| $X_n$ | không gian $SL(n, \mathbb{R})/SL(n, \mathbb{Z})$ các dàn | @sec:mahl-criterion |
| $\ell(\Lambda)$ | độ dài của một vectơ khác không ngắn nhất | @sec:mahl-criterion |
| $\lambda_1$ | độ đo xác suất bất biến trên $X_n$ | @sec:mahl-criterion |
| $\zeta(n)$ | $\sum_{m \ge 1} m^{-n}$ | @sec:mahl-mean-value |
| $H$ | nhóm của một dạng toàn phương $Q$ | @sec:mahl-cocompact |
| $H_{\mathbb{Z}}$ | các điểm nguyên của $H$ | @sec:mahl-cocompact |
| $\lVert x \rVert$, $c(\alpha)$ | khoảng cách đến số nguyên gần nhất, và $\inf_q q\,\lVert q\alpha \rVert$ | @sec:mahl-dani |
| $\Lambda_\alpha$ | dàn các vectơ $(q\alpha - p, q)$ | @sec:mahl-dani |
| $g_t$ | ma trận $\operatorname{diag}(e^t, e^{-t})$ | @sec:mahl-dani |
