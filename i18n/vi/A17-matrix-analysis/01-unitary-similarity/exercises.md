---
title: Bài tập
source: content/A17-matrix-analysis/01-unitary-similarity/exercises.md
source_hash: "a9914d2d"
translator: agent
reviewed_by: ""
---

::: exercise exr:usim-schur-three {level=1}
Tìm $\lVert A \rVert_F^2$, $\sum_i |\lambda_i|^2$ và $\operatorname{dep}(A)$ với
$$ \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} , \qquad \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 4 \\ 0 & 0 & 1 \end{pmatrix} . $$
Ma trận nào trong số này chuẩn tắc?
:::

::: exercise exr:usim-range-triangle {level=1}
Tìm $W(A)$ và $w(A)$ với $A = \operatorname{diag}(0, 2, 1 + i)$, và tìm một vectơ đơn vị $x$ với $\langle x, Ax \rangle = 1$.
:::

::: exercise exr:usim-reverse {level=1}
Chỉ ra rằng $\begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix}$ và $\begin{pmatrix} 3 & 2 \\ 0 & 1 \end{pmatrix}$ đồng dạng unita.
:::

::: exercise exr:usim-halmos-diag {level=1}
Viết ra phép giãn Halmos của $A = \operatorname{diag}(\tfrac35, \tfrac{5}{13})$. Chỉ ra rằng một phép hoán vị các tọa độ biến nó thành tổng trực tiếp của hai phép phản xạ của mặt phẳng.
:::

::: exercise exr:usim-normal-product {level=2}
Cho $A$ và $B$ chuẩn tắc, và cho $AB$ chuẩn tắc. Chỉ ra rằng $BA$ chuẩn tắc. Gợi ý: chỉ ra rằng $\lVert BA \rVert_F = \lVert AB \rVert_F$, và dùng sự kiện $AB$ và $BA$ có cùng các trị riêng.
:::

::: exercise exr:usim-positive-commutator {level=2}
Cho $A^*A - AA^*$ nửa xác định dương. Chỉ ra rằng $A$ chuẩn tắc.
:::

::: exercise exr:usim-real-range {level=2}
Chỉ ra rằng $W(A) \subseteq \mathbb{R}$ khi và chỉ khi $A$ là ma trận Hermite.
:::

::: exercise exr:usim-square-zero {level=2}
Cho $A^2 = 0$. Chỉ ra rằng $w(A) = \tfrac12 \lVert A \rVert$. Gợi ý: viết một vectơ đơn vị dưới dạng $y + z$ với $z \in \ker A$ và $y \perp \ker A$.
:::

::: exercise exr:usim-radius-equal-norm {level=2}
Cho $w(A) = \lVert A \rVert$. Chỉ ra rằng $A$ có một trị riêng $\lambda$ với $|\lambda| = \lVert A \rVert$, nên $\rho(A) = \lVert A \rVert$.
:::

::: exercise exr:usim-crouzeix-two {level=2}
Dùng $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ và $p(z) = z$ để chỉ ra rằng không có hằng số $C < 2$ nào thỏa mãn @eq:usim-crouzeix.
:::

::: exercise exr:usim-shift-radius {level=3}
Cho $S_n \in M_n$ có các phần tử $1$ ngay phía trên đường chéo và $0$ ở mọi chỗ khác. Chỉ ra rằng $w(S_n) = \cos\bigl( \pi/(n + 1) \bigr)$. Gợi ý: một phép đồng dạng unita chéo biến $H_\theta$ thành $H_0$, và các trị riêng của $H_0$ là các số $\cos\bigl( k\pi/(n + 1) \bigr)$.
:::

::: exercise exr:usim-zero-diagonal-steps {level=3}
Bài tập này chứng minh @prop:usim-zero-diagonal mà không dùng @thm:usim-toeplitz-hausdorff. Cho $\operatorname{tr} A = 0$.

1. Chỉ ra rằng $f(U) = \sum_i |(U^*AU)_{ii}|^2$ có giá trị nhỏ nhất trên tập các ma trận unita $U \in M_n$.
2. Cho $C = \begin{pmatrix} \alpha & \beta \\ \gamma & \delta \end{pmatrix}$ với $\alpha \ne \delta$. Dùng @prop:usim-ellipse để tìm một ma trận unita $V \in M_2$ sao cho $V^*CV$ có đường chéo $\tfrac12(\alpha + \delta), \tfrac12(\alpha + \delta)$, và chỉ ra rằng điều này làm giảm $|\alpha|^2 + |\delta|^2$.
3. Suy ra rằng tại một điểm cực tiểu, mọi phần tử trên đường chéo bằng nhau, nên chúng bằng $0$.
:::

::: exercise exr:usim-jacobson {level=3}
Cho $C = XY - YX$ giao hoán với $X$. Chỉ ra rằng $\operatorname{tr} C^k = 0$ với mọi $k \ge 1$, và suy ra rằng $C$ lũy linh.
:::

::: exercise exr:usim-von-neumann-fails {level=3}
Cho $A = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$.

1. Chỉ ra rằng $w(A) = 1$, nên $W(A)$ nằm trong hình tròn đơn vị đóng, và rằng @thm:usim-von-neumann sai với $A$.
2. Cho $C$ là một ma trận co và $S$ khả nghịch. Chỉ ra rằng $\lVert p(SCS^{-1}) \rVert \le \lVert S \rVert \lVert S^{-1} \rVert \max_{|z| \le 1} |p(z)|$, và viết $A$ dưới dạng này với $\lVert S \rVert \lVert S^{-1} \rVert = 2$.
:::

::: exercise exr:usim-corner {level=4 source=donoghue1957}
Một điểm $\lambda$ của $W(A)$ là một điểm góc nếu $W(A)$ có hai đường thẳng tựa đi qua $\lambda$ với hai góc khác nhau. Chỉ ra rằng một điểm góc là một trị riêng.

1. Đưa về trường hợp $\lambda = 0$, và lấy một vectơ đơn vị $x$ với $\langle x, Ax \rangle = 0$.
2. Cho $Ax \ne 0$. Chỉ ra rằng $Ax \notin \operatorname{span}(x)$. Lấy một vectơ đơn vị $y \perp x$ với $Ax \in \operatorname{span}(x, y)$, và gọi $B$ là ma trận nén của $A$ lên $\operatorname{span}(x, y)$. Chỉ ra rằng $0$ là một điểm góc của $W(B)$.
3. Dùng @prop:usim-ellipse: một hình elip đặc không có điểm góc, nên $W(B)$ là một đoạn thẳng có một đầu mút là $0$ và $B$ chuẩn tắc. Suy ra $Ax = 0$, một mâu thuẫn.
:::

::: exercise exr:usim-lean-triangular {level=2 lean=true}
Cho $A = \begin{pmatrix} a & b \\ 0 & d \end{pmatrix}$ là một ma trận phức với $A^*A = AA^*$. Chứng minh rằng $b = 0$.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao hai ma trận của @fig:usim-opening giống nhau sai khác một phép đổi cơ sở, nhưng không giống nhau sai khác một phép quay của mặt phẳng.
- Miền giá trị số nhìn thấy độ lệch khỏi tính chuẩn tắc và các trị riêng. Hãy thảo luận xem nó nhìn thấy điều nào trong hai điều đó ở @fig:usim-ellipse.
- Dự án nhỏ: với `examples/A17/numrange`, vẽ $W(A)$ cho các ma trận ngẫu nhiên cỡ $3 \times 3$, tính $\lVert A^k \rVert$ và $\max_{z \in W(A)} |z|^k$ với $k = 1, 2, 3$, và xem tỉ số lớn nhất mà bạn tìm được.
