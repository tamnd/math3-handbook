---
title: Bài tập
source: content/A6-modules/08-tensor-algebras/exercises.md
source_hash: "fd66b477"
translator: agent
reviewed_by: ""
---

::: exercise exr:talg-dimensions {level=1}
Cho $k$ là một trường.

1. Tìm số chiều của $T^3(k^2)$, $S^3(k^2)$ và $\Lambda^3(k^2)$.
2. Với $V = k^n$, chứng minh rằng $\dim S^2(V) + \dim \Lambda^2(V) = \dim T^2(V)$.
:::

::: exercise exr:talg-wedge {level=1}
Trong $\Lambda(\mathbb{Z}^2)$, hãy tính $(e_1 + e_2) \wedge (e_1 - e_2)$ và $(e_1 + 2e_2) \wedge (3e_1 + 4e_2)$. So sánh các hệ số với các định thức.
:::

::: exercise exr:talg-fitting-z4 {level=1}
Tìm các iđêan Fitting của các nhóm $\mathbb{Z}/4$, $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ và $\mathbb{Z}$ trên $\mathbb{Z}$. Iđêan nào phân biệt được hai nhóm đầu tiên?
:::

::: exercise exr:talg-wedge-z2z2 {level=2}
Cho $M = \mathbb{Z}/2 \oplus \mathbb{Z}/2$ trên $\mathbb{Z}$, với các phần tử sinh $e_1$ và $e_2$.

1. Chứng minh rằng $\Lambda^2(M)$ được sinh bởi $e_1 \wedge e_2$, và $\Lambda^k(M) = 0$ với $k \geq 3$.
2. Dùng ánh xạ $((a, b), (c, d)) \mapsto ad - bc$ modulo $2$ để chứng minh rằng $\Lambda^2(M) \cong \mathbb{Z}/2$.
3. Chứng minh theo cách tương tự rằng $\Lambda^2(\mathbb{Z}/4 \oplus \mathbb{Z}/6) \cong \mathbb{Z}/2$.
:::

::: exercise exr:talg-sym-sum {level=2}
Cho $M$ và $N$ là các môđun. Dùng tính chất phổ dụng của @thm:talg-polynomials và phần 3 của @thm:tnsm-algebra để chứng minh rằng $S(M) \otimes S(N) \cong S(M \oplus N)$ như các đại số. Điều này cho ta gì khi $M = N = R$?
:::

::: exercise exr:talg-det-z6 {level=2}
Cho $A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{bmatrix}$ trên $\mathbb{Z}/6$.

1. Tìm $\det A$ và $\operatorname{adj}(A)$. Ma trận $A$ có khả nghịch không?
2. Dùng @eq:talg-adjugate để tìm $v \neq 0$ trong $(\mathbb{Z}/6)^3$ với $Av = 0$.
3. Ma trận $A$ có khả nghịch trên $\mathbb{Z}/5$ không? Trên $\mathbb{Z}/9$ thì sao?
:::

::: exercise exr:talg-clifford-split {level=2}
1. Chứng minh rằng $\operatorname{Cl}(\mathbb{R}, x^2) \cong \mathbb{R}[x]/(x^2 - 1)$.
2. Chứng minh rằng $e \mapsto (1, -1)$ cho một đẳng cấu $\operatorname{Cl}(\mathbb{R}, x^2) \cong \mathbb{R} \times \mathbb{R}$. Tìm hai phần tử lũy đẳng $u \neq 0, 1$ với $u^2 = u$.
:::

::: exercise exr:talg-presented-symmetric {level=2}
Cho $M$ có ma trận trình bày $A = (a_{ij})$ với $n$ hàng và $k$ cột. Gọi $J$ là iđêan của $R[x_1, \dots, x_n]$ sinh bởi $k$ dạng tuyến tính $\ell_j = \sum_i a_{ij} x_i$. Chứng minh rằng $S(M) \cong R[x_1, \dots, x_n]/J$. Dùng kết quả này để tìm lại $S(\mathbb{Z}/2)$, và tìm $S(\mathbb{Z} \oplus \mathbb{Z}/3)$.
:::

::: exercise exr:talg-fitting-generators {level=2}
Cho $R = \mathbb{Z}[x]$ và $I = (2, x)$, xem như một $R$-môđun với các phần tử sinh $2$ và $x$.

1. Chứng minh rằng các quan hệ là các bội của $(-x, 2)$.
2. Tìm các iđêan Fitting của $I$, và suy ra rằng $I$ không phải là iđêan chính.
3. Tìm các iđêan Fitting của $R/I \cong \mathbb{Z}/2$ như một $R$-môđun.
:::

::: exercise exr:talg-cayley-hamilton-two {level=2}
1. Với $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ trên một vành giao hoán, hãy kiểm tra $A^2 - (a + d)A + (ad - bc)I = 0$ bằng tay.
2. Cho $A$ là ma trận $n \times n$ với $\det A$ là một phần tử khả nghịch. Dùng @thm:talg-cayley-hamilton để viết $A^{-1}$ dưới dạng một đa thức theo $A$.
:::

::: exercise exr:talg-even-clifford {level=2}
Cho $e_1, \dots, e_n$ là một cơ sở trực giao của $(V, q)$, với $n \geq 1$. Phần chẵn $\operatorname{Cl}^0(V, q)$ là không gian sinh bởi các $e_S$ với $|S|$ chẵn.

1. Chứng minh rằng $\operatorname{Cl}^0(V, q)$ là một đại số con có số chiều $2^{n-1}$.
2. Chứng minh rằng $\operatorname{Cl}^0(\mathbb{R}^2, -x^2 - y^2) \cong \mathbb{C}$.
:::

::: exercise exr:talg-compute {level=2 compute=true}
Dùng `Mul` và `Fitting` của `examples/A6/algebras`, hoặc một chương trình của riêng bạn theo @alg:talg-clifford và @alg:talg-fitting.

1. In bảng $8 \times 8$ của các tích $e_S e_T$ trong $\operatorname{Cl}(\mathbb{R}^3, -x^2 - y^2 - z^2)$.
2. Đặt $w = e_{123}$. Kiểm tra rằng $w$ giao hoán với mỗi $e_S$, rằng $w^2 = 1$, và rằng $u = (1 + w)/2$ thỏa mãn $u^2 = u$.
3. Tìm các iđêan Fitting của nhóm có ma trận trình bày $\begin{bmatrix} 6 & 4 & 0 \\ 2 & 0 & 8 \end{bmatrix}$, và viết nhóm đó dưới dạng Smith.
:::

::: exercise exr:talg-lean {level=2 lean=true}
Trong Mathlib, `ExteriorAlgebra.ι R` là ánh xạ $M \to \Lambda(M)$, và `ExteriorAlgebra.ι_sq_zero` nói rằng `ι R m * ι R m = 0`. Chứng minh @eq:talg-anticommute với $M = \mathbb{Q}^3$. Hãy khai triển bình phương của $u + v$ như trong bài.

```lean
example (u v : Fin 3 → ℚ) :
    ExteriorAlgebra.ι ℚ u * ExteriorAlgebra.ι ℚ v =
      -(ExteriorAlgebra.ι ℚ v * ExteriorAlgebra.ι ℚ u) := by
  sorry
```
:::

::: exercise exr:talg-annihilator-power {level=3}
Cho $M$ được sinh bởi $n$ phần tử.

1. Chứng minh rằng $\operatorname{Ann}(M)^n \subseteq \operatorname{Fitt}_0(M) \subseteq \operatorname{Ann}(M)$.
2. Kiểm tra cả hai bao hàm thức với $M = \mathbb{Z}/2 \oplus \mathbb{Z}/2$, với $n = 2$. Bao hàm thức nào là đẳng thức?
3. Suy ra rằng $\operatorname{Fitt}_0(M)$ và $\operatorname{Ann}(M)$ nằm trong cùng những iđêan nguyên tố của $R$.
:::

::: exercise exr:talg-block-det {level=3}
Cho $A$ là ma trận $p \times p$, $B$ là ma trận $p \times s$ và $D$ là ma trận $s \times s$ trên một vành giao hoán. Chứng minh rằng
$$ \det \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} = \det A \det D $$
theo hai cách: bằng phép chuyển từ $\mathbb{Q}$ trong chứng minh của @prop:talg-adjugate, và bằng @eq:talg-det-top.
:::

::: exercise exr:talg-wedge-rank {level=3}
Cho $R \neq 0$ là một vành giao hoán.

1. Dùng $\Lambda^n$ và @thm:talg-exterior-basis để chứng minh rằng $R^m \cong R^n$ kéo theo $m = n$. So sánh với @cor:lmod-ibn-commutative.
2. Cho $R^m \to R^n$ là một ánh xạ tuyến tính toàn ánh. Chứng minh rằng $\Lambda^n$ của nó là toàn ánh, và suy ra $m \geq n$.
:::

::: exercise exr:talg-clifford1878 {level=4 source=clifford1878}
Clifford tìm ra cấu trúc của các đại số của $-x_1^2 - \dots - x_n^2$ [@clifford1878]. Cho $C = \operatorname{Cl}(\mathbb{R}^3, -x^2 - y^2 - z^2)$ và $w = e_{123}$.

1. Chứng minh rằng $w$ nằm trong tâm và $w^2 = 1$, và rằng $u_\pm = (1 \pm w)/2$ là các lũy đẳng nằm trong tâm với $u_+ + u_- = 1$ và $u_+ u_- = 0$.
2. Chứng minh rằng $i = e_{23}$, $j = e_3 e_1$ và $k = e_{12}$ thỏa mãn @eq:rng-hamilton-rules, nên phần chẵn $C^0$ đẳng cấu với $\mathbb{H}$.
3. Chứng minh rằng $x \mapsto (xu_+, xu_-)$ cho $C \cong Cu_+ \times Cu_-$, và $Cu_\pm \cong \mathbb{H}$. Vậy $C \cong \mathbb{H} \times \mathbb{H}$.
:::

::: exercise exr:talg-fitting1936 {level=4 source=fitting1936}
Các bất biến của Fitting xác định hoàn toàn một môđun trên một miền iđêan chính, nhưng không như vậy trên các vành lớn hơn [@fitting1936]. Cho $R = k[x, y]$ với $k$ là một trường.

1. Chứng minh rằng $R \oplus R/(x, y)$ có ma trận trình bày $\begin{bmatrix} 0 & 0 \\ x & y \end{bmatrix}$, và tìm các iđêan Fitting của nó.
2. So sánh với iđêan $(x, y)$ của @ex:talg-fitting-xy, và chứng minh rằng hai môđun này không đẳng cấu.
3. Trên một miền iđêan chính, chứng minh rằng hai môđun hữu hạn sinh có cùng các iđêan Fitting thì đẳng cấu.
:::
