---
title: Bài tập
source: content/A17-matrix-analysis/07-psd-matrices/exercises.md
source_hash: "115f759d"
translator: agent
reviewed_by: ""
---

::: exercise exr:psdm-inertia {level=1}
Cho $M = \begin{pmatrix} 1 & 2 & 0 \\ 2 & 1 & 1 \\ 0 & 1 & 2 \end{pmatrix}$, được chia với khối góc $A = (1)$. Tính phần bù Schur $S$ của $A$ và $\det M$. Dùng @eq:psdm-factor để tìm số trị riêng dương và số trị riêng âm của $M$.
:::

::: exercise exr:psdm-four-pairs {level=1}
Với mỗi cặp, hãy quyết định $A \preceq B$, hay $B \preceq A$, hay không có điều nào. Khi $A \preceq B$, hãy quyết định thêm $A^2 \preceq B^2$ có đúng không.

1. $A = \operatorname{diag}(1, 2)$ và $B = \operatorname{diag}(2, 3)$.
2. $A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ và $B = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$.
3. $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ và $B = 3I$.
4. $A = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ và $B = 2I$.
:::

::: exercise exr:psdm-product-numbers {level=1}
Cho $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ và $B = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$. Tính $A \circ B$. Kiểm tra bất đẳng thức Hadamard cho $A \circ B$, bất đẳng thức Oppenheim @eq:psdm-oppenheim và @cor:psdm-oppenheim-det với các số này.
:::

::: exercise exr:psdm-parallel-numbers {level=1}
Cho $A = \operatorname{diag}(2, 3)$ và $B = \operatorname{diag}(2, 6)$. Tính $A : B$, $A \mathbin{\#} B$ và $(A + B)/2$, và kiểm tra các bất đẳng thức @eq:psdm-means cho các ma trận này. Những trung bình nào trong ba trung bình bằng nhau ở phần tử thứ nhất, và vì sao?
:::

::: exercise exr:psdm-commuting-squares {level=2}
Cho $0 \preceq A \preceq B$ với $AB = BA$. Chứng minh rằng $A^r \preceq B^r$ với mọi $r > 0$. Sau đó giải thích vì sao cặp @eq:psdm-pair không giao hoán, mà không tính $AB$.
:::

::: exercise exr:psdm-log-det {level=2}
Cho $A, B \in M_n$ là xác định dương, và cho $0 \le t \le 1$. Chứng minh rằng
$$ \log\det\bigl(tA + (1 - t)B\bigr) \ge t\log\det A + (1 - t)\log\det B . $$
Dùng các trị riêng $\mu_1, \dots, \mu_n$ của $B^{-1/2}AB^{-1/2}$ và tính lõm của hàm lôgarit. Sau đó cho một chứng minh thứ hai từ @thm:psdm-minkowski.
:::

::: exercise exr:psdm-block-inverse {level=2}
Cho ma trận $M$ của @eq:psdm-block là xác định dương, và cho $S$ là phần bù Schur của $A$.

1. Dùng @eq:psdm-factor để chứng minh rằng khối dưới bên phải cỡ $q$ của $M^{-1}$ là $S^{-1}$.
2. Suy ra rằng khối này lớn hơn hoặc bằng $C^{-1}$ theo thứ tự Loewner.
3. Kiểm tra phần 1 cho ma trận của @ex:psdm-elimination.
:::

::: exercise exr:psdm-hilbert-four {level=2}
Dùng @eq:psdm-cauchy-det để chứng minh rằng ma trận Hilbert $[1/(i + j - 1)]$ cỡ $4$ có định thức $1/6048000$.
:::

::: exercise exr:psdm-cp-rules {level=2}
Cho $\Psi, \Phi : M_n \to M_n$ là các ánh xạ tuyến tính.

1. Nếu $\Psi$ và $\Phi$ là dương hoàn toàn, chứng minh rằng $\Psi + \Phi$ và hợp thành $X \mapsto \Phi(\Psi(X))$ là dương hoàn toàn.
2. Cho $C \in M_n$, và cho $\Psi_C(X) = C \circ X$. Tính ma trận Choi của $\Psi_C$. Chứng minh rằng các điều sau là tương đương: $C \succeq 0$; $\Psi_C$ là dương; $\Psi_C$ là dương hoàn toàn.
:::

::: exercise exr:psdm-commuting-blocks {level=2}
Cho $A, C \in H_n$ và $B \in M_n$, và cho bốn ma trận $A$, $B$, $B^*$ và $C$ đôi một giao hoán.

1. Chứng minh rằng $\begin{pmatrix} A & B \\ B^* & C \end{pmatrix} \succeq 0$ khi và chỉ khi $A \succeq 0$, $C \succeq 0$ và $AC - B^*B \succeq 0$.
2. Cho $A = \operatorname{diag}(1, 4)$, $C = \operatorname{diag}(4, 1)$ và $B = \begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix}$. Chỉ ra rằng $AC - B^*B = 0$, nhưng ma trận khối không nửa xác định dương. Giả thiết nào của phần 1 không thỏa mãn?
:::

::: exercise exr:psdm-square-roots {level=2}
Tìm mọi ma trận $X \in M_2$ với $X^2 = \operatorname{diag}(1, 4)$. Những ma trận nào trong số đó là ma trận Hermite, và ma trận nào là nửa xác định dương? Sau đó chỉ ra rằng $X^2 = I$ có vô số nghiệm Hermite trong $M_2$.
:::

::: exercise exr:psdm-lean-schur {level=2 lean=true}
Chứng minh trong Lean, với Mathlib, rằng tích Schur của hai ma trận phức nửa xác định dương là nửa xác định dương. Mathlib có định lý này dưới tên `Matrix.PosSemidef.hadamard`, nên không dùng tên đó. Làm theo @rem:psdm-schur-kronecker: tích Kronecker là nửa xác định dương, và $A \circ B$ là ma trận con chính của nó trên các cặp $(i, i)$.
:::

::: exercise exr:psdm-gcd {level=3}
Cho $G = [\gcd(i, j)]_{i, j = 1}^n$, và cho $\varphi$ là hàm phi Euler (@def:euler-phi).

1. Chứng minh đẳng thức Gauss $\sum_{d \mid m} \varphi(d) = m$ với mọi $m \ge 1$.
2. Cho $E$ là ma trận cỡ $n \times n$ với $e_{id} = 1$ khi $d$ chia hết $i$ và $e_{id} = 0$ trong các trường hợp khác. Chứng minh rằng $G = E\,\operatorname{diag}(\varphi(1), \dots, \varphi(n))\,E^{\mathsf T}$.
3. Suy ra rằng $G$ là xác định dương với $\det G = \varphi(1)\varphi(2) \cdots \varphi(n)$, và tính $\det G$ với $n = 8$.
:::

::: exercise exr:psdm-koteljanskii {level=3}
Cho $M \in M_n$ là xác định dương, và cho $S, T \subseteq \{1, \dots, n\}$. Chứng minh bất đẳng thức Koteljanskii
$$ \det M[S \cup T] \, \det M[S \cap T] \le \det M[S] \, \det M[T] , $$
trong đó định thức của ma trận rỗng là $1$. Chỉ ra rằng trường hợp $S \cap T = \varnothing$ là phần 1 của @thm:psdm-fischer.
:::

::: exercise exr:psdm-fiedler {level=3}
Cho $A \in M_n$ là xác định dương.

1. Chứng minh bất đẳng thức Fiedler $A \circ A^{-1} \succeq I$. Bắt đầu từ tích Schur của $\begin{pmatrix} A & I \\ I & A^{-1} \end{pmatrix}$ và $\begin{pmatrix} A^{-1} & I \\ I & A \end{pmatrix}$.
2. Chứng minh rằng $A \circ (A^{-1})^{\mathsf T} \succeq I$. Viết $x^*\bigl(A \circ (A^{-1})^{\mathsf T}\bigr)x$ thành $\lVert A^{1/2}D_xA^{-1/2} \rVert_F^2$, và dùng bất đẳng thức Schur của Chương 1 (@thm:usim-schur-inequality).
3. Chỉ ra rằng $1$ là một trị riêng của $A \circ (A^{-1})^{\mathsf T}$.
:::

::: exercise exr:psdm-reduction {level=3}
Với một số thực $c$, cho $\Psi_c : M_2 \to M_2$ là ánh xạ $\Psi_c(X) = (\operatorname{tr} X)I - cX$.

1. Chứng minh rằng $\Psi_c$ là dương khi và chỉ khi $c \le 1$.
2. Tính ma trận Choi của $\Psi_c$ và các trị riêng của nó. Chứng minh rằng $\Psi_c$ là dương hoàn toàn khi và chỉ khi $c \le \tfrac12$.
3. Với $\tfrac12 < c \le 1$, tìm một ma trận nửa xác định dương trong $M_4$ có ảnh qua $[X_{ij}] \mapsto [\Psi_c(X_{ij})]$ không nửa xác định dương.
:::

::: exercise exr:psdm-riccati {level=3}
Cho $A, B \in M_n$ là xác định dương, và đặt $G = A \mathbin{\#} B$.

1. Chứng minh rằng $G$ là nghiệm xác định dương duy nhất $X$ của $XA^{-1}X = B$. Đây là một phương trình Riccati, tức là một phương trình bậc hai với một ma trận ẩn.
2. Suy ra rằng $(A \mathbin{\#} B)^{-1} = A^{-1} \mathbin{\#} B^{-1}$.
3. Suy ra phần 2 của @thm:psdm-geometric-mean một lần nữa từ phần 1.
:::

::: exercise exr:psdm-distance-powers {level=4 source=beltonguillotkhareputinar2019}
Cho $p_1, \dots, p_n \in \mathbb{R}^k$ và $0 < r \le 2$. Chứng minh rằng ma trận $[\lvert p_i - p_j \rvert^r]$ là xác định âm có điều kiện. Với $0 < r < 2$, dùng công thức
$$ s^r = \frac{1}{c_r}\int_0^\infty \bigl(1 - e^{-us^2}\bigr)u^{-1 - r/2} \, du , \qquad c_r = \int_0^\infty \bigl(1 - e^{-v}\bigr)v^{-1 - r/2} \, dv , $$
với $s \ge 0$, và @thm:psdm-schoenberg. Suy ra rằng các số $\lvert p_i - p_j \rvert^{r/2}$ là các khoảng cách của $n$ điểm trong $\mathbb{R}^{n - 1}$. Tìm các điểm như vậy cho $0, 1, 2 \in \mathbb{R}$ và $r = 1$.
:::

## Cùng trao đổi

- Với @fig:psdm-opening, hãy giải thích cho một người bạn vì sao $A \preceq B$ có thể đúng trong khi $A^2 \preceq B^2$ sai. Hình ảnh nào của thứ tự, nón hay các hình elip, làm cho điều này dễ thấy hơn?
- Định lý khối của Mục 7.2 chứng minh quy tắc cho nghịch đảo, cận chuẩn cho các tích Schur, dạng ma trận lớn nhất của trung bình nhân và bất đẳng thức Kadison. Chọn hai trong các chứng minh này và giải thích ma trận khối làm gì trong mỗi chứng minh.
- Dự án nhỏ: với `examples/A17/psd`, thử các ma trận ngẫu nhiên cỡ $2 \times 2$ và $3 \times 3$ có các phần tử nguyên nhỏ. Đếm xem $0 \preceq A \preceq B$ cho $A^2 \preceq B^2$ thường xuyên đến mức nào. Sau đó thử các ánh xạ $\Psi_c$ của @exr:psdm-reduction trên ma trận Choi với vài giá trị của $c$.
