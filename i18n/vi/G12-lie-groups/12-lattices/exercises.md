---
title: "Bài tập"
source: content/G12-lie-groups/12-lattices/exercises.md
source_hash: "6974744f"
translator: agent
reviewed_by: ""
---

::: exercise exr:mahl-points {level=1}
Tìm điểm của $\mathcal{F}$ cho các dàn có các cơ sở (a) $(1, 0)$, $(0, 1)$; (b) $(3, 1)$, $(1, 2)$; (c) $(3, 0)$, $(1, 1)$; (d) $(2, 0)$, $(1, \sqrt3)$. (Hình dạng của một dàn không phụ thuộc vào đối thể tích của nó.)
:::

::: exercise exr:mahl-reduce {level=1}
Rút gọn cơ sở $(13, 5)$, $(8, 3)$ bằng @alg:mahl-reduce. Đó là dàn nào, và làm thế nào để thấy điều này mà không cần thuật toán?
:::

::: exercise exr:mahl-not-lattice {level=1}
Cho $\Gamma \subset SL(2, \mathbb{R})$ là nhóm các ma trận $\begin{pmatrix} 1 & m \\ 0 & 1 \end{pmatrix}$ với $m \in \mathbb{Z}$. Chứng minh rằng $\Gamma$ rời rạc, nhưng không là dàn trong $SL(2, \mathbb{R})$.
:::

::: exercise exr:mahl-hexagonal {level=1}
Cho $\tau \in \mathcal{F}$.

1. Chứng minh rằng dàn $\mathbb{Z} + \mathbb{Z}\tau$ có $2$, $4$ hoặc $6$ vectơ ngắn nhất, và tìm khi nào mỗi trường hợp xảy ra.
2. Chứng minh rằng một phần tử của $SL(2, \mathbb{Z})$ khác $\pm I$ chỉ có thể giữ cố định $\tau$ khi $\tau = i$ hoặc $\tau$ là một đỉnh của $\mathcal{F}$.
3. Các dàn trong $X_2$ có $\ell$ lớn nhất có bao nhiêu vectơ ngắn nhất?
:::

::: exercise exr:mahl-cocompact {level=2}
Cho $\Gamma$ là một nhóm con rời rạc của một nhóm Lie $G$ sao cho $G/\Gamma$ compact. Chứng minh rằng $G$ đơn modula và $\Gamma$ là một dàn trong $G$. (Lấy $u \ge 0$ trong $C_c(G)$ sao cho $\sum_\gamma u(g\gamma) = 1$ với mọi $g$. Với một độ đo Haar phải $\nu$, chứng minh rằng $\int u \, d\nu$ là cùng một số với mọi $u$ như vậy.)
:::

::: exercise exr:mahl-finite-index {level=2}
Cho $G$ là một nhóm Lie đơn modula có tôpô với một cơ sở đếm được, cho $\Gamma$ là một nhóm con rời rạc, và cho $\Gamma' \subseteq \Gamma$ là một nhóm con có chỉ số hữu hạn $m$. Chứng minh rằng $\operatorname{covol}(\Gamma') = m\operatorname{covol}(\Gamma)$. Vậy $\Gamma'$ là một dàn khi và chỉ khi $\Gamma$ là một dàn.
:::

::: exercise exr:mahl-unipotent {level=2}
Cho $N$ là nhóm các ma trận thực tam giác trên $n \times n$ có $1$ trên đường chéo. Chứng minh rằng các ma trận trong $N$ có phần tử nguyên lập thành một dàn đối compact trong $N$.
:::

::: exercise exr:mahl-short {level=2}
Chứng minh lại @eq:mahl-short từ diện tích của một phần của $\mathcal{F}$. Rồi chứng minh với $1 \le r \le (4/3)^{1/4}$ rằng
$$ \lambda_1(\ell < r) = \frac6\pi\Big( \arcsin x_0 + r^2\big( \tfrac12 - x_0 \big) \Big) , \qquad x_0 = \sqrt{1 - r^{-4}} . $$ {#eq:mahl-short-long}
:::

::: exercise exr:mahl-bounded-basis {level=2}
Chứng minh rằng một tập $M \subseteq X_n$ có bao đóng compact khi và chỉ khi có một số $R$ sao cho mỗi $\Lambda \in M$ có một cơ sở mà mọi vectơ có độ dài nhiều nhất là $R$.
:::

::: exercise exr:mahl-forms {level=2}
1. Cho $p$ là một số nguyên tố có số dư $3$ khi chia cho $4$. Chứng minh rằng $x^2 + y^2 = pz^2$ không có nghiệm nguyên nào khác $(0, 0, 0)$.
2. Tìm một nghiệm của $x^2 + y^2 = 5z^2$ với $z = 1$. @thm:mahl-anisotropic nói gì với các dạng $x^2 + y^2 - 7z^2$ và $x^2 + y^2 - 5z^2$?
:::

::: exercise exr:mahl-quadratic {level=2}
Cho $\alpha$ là một nghiệm vô tỉ của $aX^2 - bX + c$ với các số nguyên $a \ne 0$, $b$, $c$, và cho $\alpha'$ là nghiệm kia. Cho $Q(m, q) = am^2 + bmq + cq^2$.

1. Chứng minh rằng $Q(m, q) = a(m + q\alpha)(m + q\alpha')$, và nó $\ne 0$ với các số nguyên $(m, q) \ne (0, 0)$.
2. Tìm một ma trận $M = \begin{pmatrix} 1 & 0 \\ \beta & 1 \end{pmatrix}\begin{pmatrix} 1 & \alpha \\ 0 & 1 \end{pmatrix}$ sao cho $M^{-1}g_tM$ bảo toàn $Q$ với mọi $t$.
3. Từ @thm:mahl-anisotropic suy ra rằng $\alpha$ xấp xỉ kém.
:::

::: exercise exr:mahl-sol {level=3}
Cho $G = \mathbb{R}^2 \rtimes \mathbb{R}$ với tích $(v, s)(w, t) = (v + g_sw, s + t)$, trong đó $g_s = \operatorname{diag}(e^s, e^{-s})$. Cho $S = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. Chọn $P$ và $T > 0$ với $PSP^{-1} = g_T$, và chứng minh rằng $\Gamma = \{ (Pm, kT) : m \in \mathbb{Z}^2, k \in \mathbb{Z} \}$ là một dàn đối compact trong $G$. So sánh với @ex:mahl-axb-none.
:::

::: exercise exr:mahl-cusp-measure {level=3}
Cho $n \ge 2$. Chứng minh rằng có các số $0 < c < C$ với $cr^n \le \lambda_1(\ell < r) \le Cr^n$ khi $0 < r \le 1$. Suy ra $X_n$ không compact. (Trước hết chứng minh rằng $a_1^n = \prod_i t_i^{n - i}$. Với cận dưới, dùng phần của $\mathfrak{S}$ có $\frac12 \le t_i \le 1$ với $i \ge 2$.)
:::

::: exercise exr:mahl-free {level=3}
Cho $U = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ và $L = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$, và cho $F$ là nhóm mà chúng sinh ra.

1. Chứng minh rằng $F$ là một nhóm tự do với các phần tử sinh tự do $U$ và $L$. (Hãy xét các tập $|x| > |y|$ và $|x| < |y|$ trong mặt phẳng.)
2. Chứng minh rằng $F$ là tập các ma trận trong $SL(2, \mathbb{Z})$ có các phần tử chẵn ngoài đường chéo và có các phần tử đường chéo với số dư $1$ khi chia cho $4$.
3. Suy ra $F$ là một dàn trong $SL(2, \mathbb{R})$.
:::

::: exercise exr:mahl-density {level=4 source=siegel1945b}
Cho $n \ge 2$. Dùng @thm:mahl-siegel-formula và tiêu chuẩn Mahler để chỉ ra rằng có một dàn trong $\mathbb{R}^n$ cho một cách xếp các quả cầu bằng nhau quanh các điểm của nó với mật độ ít nhất là $2\zeta(n)/2^n$. Với $n = 2$, so sánh với dàn lục giác.
:::

::: exercise exr:mahl-matrix {level=4 source=dani1985}
Cho $A$ là một ma trận thực $m \times n$. Nó được gọi là xấp xỉ kém nếu có $c > 0$ sao cho $|Aq + p|^m|q|^n \ge c$ với mọi $q \in \mathbb{Z}^n \setminus \{0\}$ và $p \in \mathbb{Z}^m$. Cho
$$ \Lambda_A = \begin{pmatrix} I & A \\ 0 & I \end{pmatrix}\mathbb{Z}^{m + n} , \qquad g_t = \begin{pmatrix} e^{t/m}I & 0 \\ 0 & e^{-t/n}I \end{pmatrix} . $$ {#eq:mahl-matrix-flow}
Chứng minh rằng $\{ g_t\Lambda_A : t \ge 0 \}$ có bao đóng compact trong $X_{m + n}$ khi và chỉ khi $A$ xấp xỉ kém.
:::

::: exercise exr:mahl-law {level=2 compute=true}
Lấy $100000$ dàn ngẫu nhiên bằng @alg:mahl-sample. So sánh tỉ lệ có $\ell < r$ với xác suất chính xác khi $r = 0.5$, $1$, $1.02$ và $1.05$.
:::

::: exercise exr:mahl-lean {level=1 lean=true}
Chứng minh trong Lean rằng các số nguyên với $x^2 + y^2 = 3z^2$ đều bằng $0$.
:::

::: lean exr:mahl-lean
:::
