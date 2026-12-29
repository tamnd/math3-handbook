---
title: "Bài tập"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/exercises.md
source_hash: "40875298"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, “ma trận” nghĩa là một ma trận Cartan suy rộng, và cách đánh số các đỉnh là cách đánh số của @sec:gcmx-classification.

::: exercise exr:gcmx-size-two {level=1}
Liệt kê mọi ma trận cỡ $2$ kiểu hữu hạn, kể cả ma trận phân tích được, và nêu tên kiểu của mỗi ma trận.
:::

::: exercise exr:gcmx-transpose-type {level=1}

1. Với một ma trận $A$ cỡ $2$, chỉ ra rằng $2I - A$ và $2I - A^T$ có cùng đa thức đặc trưng. Kết luận rằng $A$ và $A^T$ có cùng kiểu.
2. Với $G_2 = \begin{pmatrix} 2 & -3 \\ -1 & 2 \end{pmatrix}$, tìm một vectơ $w > 0$ với $G_2^T w > 0$.
:::

::: exercise exr:gcmx-marks-p3 {level=1}
Tìm các nhãn và các đối nhãn của $\begin{pmatrix} 2 & -4 \\ -1 & 2 \end{pmatrix}$ từ hạt nhân của $A$ và của $A^T$, không dùng @eq:gcmx-comarks. Sau đó kiểm tra @eq:gcmx-comarks và hàng $A_2^{(2)}$ của bảng trong @sec:gcmx-marks.
:::

::: exercise exr:gcmx-zero-entry {level=1}
Cho $A = \begin{pmatrix} 2 & 0 \\ -1 & 2 \end{pmatrix}$.

1. Điều kiện nào của @def:gcmx-generalized-cartan không đúng? Chỉ ra rằng không có $d_1, d_2$ dương nào thỏa mãn @eq:gcmx-sym.
2. Cho một đại số Lie chứa $e_1, e_2, f_1, f_2, h_1, h_2$ với $[e_i, f_j] = 0$ khi $i \ne j$, $[e_j, f_j] = h_j$, $[h_i, e_j] = a_{ij} e_j$, và hệ thức Serre $(\operatorname{ad} e_1)^{1 - a_{12}} e_2 = 0$. Chỉ ra rằng $e_1 = 0$. Đây là lý do vì sao điều kiện 3 là một phần của định nghĩa.
:::

::: exercise exr:gcmx-trees {level=2}

1. Chứng minh bằng quy nạp theo $n$, không dùng @prop:gcmx-cycles, rằng một ma trận có sơ đồ là một cây thì đối xứng hóa được. Hãy bỏ đi một lá.
2. Tìm $D$ với $d_0 = 1$ cho $C_\ell^{(1)}$, và so sánh @eq:gcmx-comarks với bảng trong @sec:gcmx-marks.
:::

::: exercise exr:gcmx-minors {level=2}
Cho $A$ không phân tích được. Chỉ ra rằng mọi định thức con chính của $A$ đều dương nếu $A$ có kiểu hữu hạn. Chỉ ra rằng mọi định thức con chính thực sự đều dương và $\det A = 0$ nếu $A$ có kiểu afin.
:::

::: exercise exr:gcmx-path {level=2}
Cho $A = A_n$. Khi đó $N = 2I - A$ là ma trận kề của đường đi có $n$ đỉnh. Chỉ ra rằng vectơ với các tọa độ $\sin(jk\pi/(n+1))$, $j = 1, \dots, n$, là một vectơ riêng của $N$ ứng với trị riêng $2\cos(k\pi/(n+1))$, với $k = 1, \dots, n$. Kết luận rằng nghiệm Perron là $2\cos(\pi/(n+1))$, và so sánh với @thm:gcmx-trichotomy.
:::

::: exercise exr:gcmx-det-tree {level=2}
Cho $T_{p,q,r}$ với $p, q, r \ge 1$ là cây có các cạnh đơn và ba nhánh gồm $p$, $q$ và $r$ đỉnh, mỗi nhánh tính cả đỉnh trung tâm. Chỉ ra rằng
$$ \det T_{p,q,r} = pq + qr + rp - pqr = pqr \Bigl( \frac{1}{p} + \frac{1}{q} + \frac{1}{r} - 1 \Bigr) . $$
Suy ra $\det E_n = 9 - n$ với mọi $n \ge 4$, và $\det D_n = 4$.
:::

::: exercise exr:gcmx-star {level=2}
Cho $p, q, r \ge 2$, và đặt $s = 1/p + 1/q + 1/r$. Chỉ ra rằng $T_{p,q,r}$ có kiểu hữu hạn, kiểu afin hoặc kiểu bất định khi $s > 1$, $s = 1$ hoặc $s < 1$.
:::

::: exercise exr:gcmx-dl-marks {level=2}
Kiểm tra quy tắc điều hòa cho các nhãn $1, 1, 2, \dots, 2, 1, 1$ của $D_\ell^{(1)}$, kể cả với $\ell = 4$. Chỉ ra rằng tổng của chúng là $2\ell - 2$, và so sánh với số Coxeter của $D_\ell$ trong @prop:wgrp-coxeter-table.
:::

::: exercise exr:gcmx-ade {level=2}
Cho $G$ là một đồ thị liên thông với $n$ đỉnh, không có khuyên và không có cạnh bội, và cho $M$ là ma trận kề của nó.

1. Chỉ ra rằng nghiệm Perron của $M$ nhỏ hơn $2$ khi và chỉ khi $G$ là $A_n$, $D_n$, $E_6$, $E_7$ hoặc $E_8$.
2. Những đồ thị nào có nghiệm Perron bằng $2$?
:::

::: exercise exr:gcmx-count-three {level=2 compute=true}
Viết một chương trình liệt kê các ma trận hyperbolic cỡ $3$, sai khác một phép đánh số lại các đỉnh. Trước hết chỉ ra rằng các phần tử ít nhất bằng $-4$. Đếm tất cả các ma trận ấy và các ma trận compact trong số đó, và so sánh với [@carbone2010].
:::

::: exercise exr:gcmx-signature {level=3}
Cho $A = DB$ đối xứng hóa được và hyperbolic, với $D$ dương. Chỉ ra rằng $B$ có đúng một trị riêng âm và không có trị riêng $0$. Dùng các siêu phẳng $x_i = 0$.
:::

::: exercise exr:gcmx-e10-lattice {level=3}
Cho $L = \mathbb{Z}^{10}$ với dạng $(x, y) = x^T E_{10} y$, và cho $\alpha_i$ là các vectơ của cơ sở chính tắc.

1. Chỉ ra rằng $(x, x)$ chẵn với mỗi $x \in L$, và mỗi ánh xạ tuyến tính $L \to \mathbb{Z}$ là $x \mapsto (x, y)$ với đúng một $y \in L$.
2. Cho $\delta$ có các nhãn của $E_9 = E_8^{(1)}$ trên các đỉnh $1, \dots, 9$ và $\delta_{10} = 0$. Tính $(\delta, \delta)$, $(\delta, \alpha_{10})$ và $(\delta, \alpha_i)$ với $i \le 9$.
3. Chỉ ra rằng $L$ là tổng trực giao của phần sinh bởi $\alpha_1, \dots, \alpha_8$ và phần sinh bởi $\delta, \alpha_{10}$, với các ma trận $E_8$ và $\begin{pmatrix} 0 & -1 \\ -1 & 2 \end{pmatrix}$.
:::

::: exercise exr:gcmx-rank-bound {level=4 source=carbone2010}
Chỉ ra rằng không sơ đồ hyperbolic nào có nhiều hơn $10$ đỉnh.
:::

::: exercise exr:gcmx-lean {level=2 lean=true}
Mathlib có các ma trận `CartanMatrix.E n` và bổ đề `CartanMatrix.E_det`, cho định thức của chúng. Chứng minh trong Lean rằng $\det E_8 = 1$ và $\det E_{10} = -1$.

```lean
import Mathlib.LinearAlgebra.Matrix.Cartan.Basic
import Mathlib.Tactic

example : (CartanMatrix.E 8).det = 1 ∧ (CartanMatrix.E 10).det = -1 := by
  sorry
```
:::

## Cùng trao đổi

- Dùng @fig:gcmx-opening để giải thích cho một người bạn vì sao nón của $P_4$ không gặp góc phần tư dương. Điều gì thay đổi khi một phần tử chuyển từ $-2$ sang $-3$?
- A9 tìm ra danh sách hữu hạn từ các hệ nghiệm, và chương này tìm ra nó từ các nghiệm Perron. Hãy trao đổi xem mỗi chứng minh cần gì và mỗi chứng minh cho gì.
- Hầu hết các ma trận cỡ $3$ có kiểu bất định. Hãy trao đổi vì sao một lý thuyết về các đại số của tất cả các ma trận này là khó, và vì sao các ma trận hyperbolic là một phép thử đầu tiên tốt.
