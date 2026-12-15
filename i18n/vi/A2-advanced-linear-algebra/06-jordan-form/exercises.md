---
title: Bài tập
source: content/A2-advanced-linear-algebra/06-jordan-form/exercises.md
source_hash: "67e0d62d"
translator: agent
reviewed_by: ""
---

::: exercise exr:jor-small {level=1}
Tìm dạng Jordan của mỗi ma trận trên $\mathbb{R}$, và một cơ sở Jordan cho ma trận đầu tiên.
$$ \begin{bmatrix} 1 & 1 \\ -1 & 3 \end{bmatrix}, \quad \begin{bmatrix} 4 & 0 \\ 0 & 4 \end{bmatrix}, \quad \begin{bmatrix} 0 & 1 \\ -2 & 3 \end{bmatrix}. $$
:::

::: exercise exr:jor-three-by-three {level=1}
Tìm dạng Jordan của mỗi ma trận từ hạng của các lũy thừa của $A - \lambda I$.
$$ \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}, \quad \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}, \quad \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & -3 & 3 \end{bmatrix}. $$
:::

::: exercise exr:jor-chain-basis {level=1}
Cho $N = \begin{bmatrix} 0 & 1 & 1 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$. Tìm một vectơ $v$ với $N^2 v \neq 0$, viết xích $N^2 v, Nv, v$, và kiểm tra rằng ma trận $S$ có các cột này cho $S^{-1} N S = J_3(0)$.
:::

::: exercise exr:jor-rank-data {level=2}
1. Một ma trận lũy linh cỡ $8 \times 8$ có $\operatorname{rank} N = 5$, $\operatorname{rank} N^2 = 2$ và $N^3 = 0$. Tìm các cỡ khối và biểu đồ điểm của nó.
2. Có bao nhiêu lớp đồng dạng của các ma trận phức cỡ $6 \times 6$ có $\chi = (x - 1)^4 (x + 1)^2$?
3. Có bao nhiêu lớp trong số đó có $m = (x - 1)^2 (x + 1)$?
:::

::: exercise exr:jor-exp {level=2}
Cho $A = \begin{bmatrix} 1 & 1 \\ -1 & 3 \end{bmatrix}$. Viết $A = 2I + N$, tính $e^{tA}$ bằng @thm:jor-exp-block, và giải $\mathbf{x}' = A\mathbf{x}$ với $\mathbf{x}(0) = (1, 0)$.
:::

::: exercise exr:jor-similar-pairs {level=2}
1. Hai ma trận $\begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 1 \\ 0 & 0 & 2 \end{bmatrix}$ và $\begin{bmatrix} 2 & 1 & 1 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ có đồng dạng không?
2. Chứng tỏ rằng mọi ma trận phức vuông $A$ đều đồng dạng với $A^{\mathsf{T}}$. Hãy dùng hạng của $(A - \lambda I)^k$, hoặc đảo ngược thứ tự của một cơ sở Jordan trong một khối.
:::

::: exercise exr:jor-commuting-block {level=2}
Cho $J = J_n(\lambda)$. Chứng tỏ rằng các ma trận $B$ với $BJ = JB$ là các đa thức của $J$: các ma trận tam giác trên có giá trị không đổi dọc theo mỗi đường chéo. Hãy bắt đầu với $BN = NB$ với $N = J - \lambda I$, và so sánh các phần tử.
:::

::: exercise exr:jor-power-limit {level=2}
Cho $J = J_2(0.9)$. Chứng tỏ rằng $J^m \to 0$, và phần tử $(1, 2)$ của $J^m$ là $m (0.9)^{m-1}$. Tìm giá trị lớn nhất của phần tử này với $m \geq 1$, và các giá trị của $m$ cho giá trị đó.
:::

::: exercise exr:jor-compute-structure {level=2 compute=true}
Cho
$$ A = \begin{bmatrix} 0 & 1 & 4 & 2 & -1 & 3 \\ 11 & -4 & 6 & 0 & -4 & 4 \\ 13 & -7 & -1 & -4 & -2 & -2 \\ -13 & 7 & 2 & 5 & 2 & 2 \\ -3 & 2 & 3 & 2 & 0 & 3 \\ -7 & 4 & -1 & 1 & 2 & 0 \end{bmatrix}. $$

1. Tìm $\chi_A$ bằng hàm `CharPoly` của `examples/A2/minpoly`, và các nghiệm hữu tỉ của nó.
2. Dùng @alg:jor-structure, hoặc hàm `Structure` của `examples/A2/jordan`, để tìm dạng Jordan của $A$. Cho biết các dãy hạng.
3. Tìm $m_A$ từ các cỡ khối, và kiểm tra lại bằng `MinPoly`.
:::

::: exercise exr:jor-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `N3 : Matrix (Fin 3) (Fin 3) ℚ` là khối lũy linh $J_3(0)$, viết là `!![0, 1, 0; 0, 0, 1; 0, 0, 0]`. Chứng minh rằng `N3 ^ 3 = 0 ∧ N3 ^ 2 ≠ 0`. Điều này nói rằng chỉ số lũy linh của $J_3(0)$ là $3$.
:::

::: exercise exr:jor-resonance {level=2}
Cho $A = C_2(0, 1)$, khối Jordan thực của @def:jor-real-form với $a = 0$ và $b = 1$. Tìm các trị riêng của $A$, và chứng tỏ rằng nghiệm của $\mathbf{x}' = A\mathbf{x}$ với $\mathbf{x}(0) = e_3$ không bị chặn. So sánh với @fig:jor-real-blocks.
:::

::: exercise exr:jor-nilpotent-partitions {level=3}
Tìm số lớp đồng dạng của các ma trận lũy linh $N$ cỡ $6 \times 6$ với $N^3 = 0$. Với mỗi lớp, cho biết hạng của $N$ và của $N^2$.
:::

::: exercise exr:jor-bounded {level=3}
Cho $A$ là một ma trận phức vuông. Chứng tỏ rằng mọi nghiệm của $\mathbf{x}' = A\mathbf{x}$ bị chặn với $t \geq 0$ đúng khi mọi trị riêng có $\operatorname{Re} \lambda \leq 0$, và mỗi trị riêng có $\operatorname{Re} \lambda = 0$ chỉ có các khối cỡ $1$. Phát biểu và chứng minh kết quả tương tự cho $\mathbf{u}_{k+1} = A \mathbf{u}_k$.
:::

::: exercise exr:jor-exp-form {level=3}
Chứng tỏ rằng $e^{J_k(\lambda)}$ đồng dạng với $J_k(e^{\lambda})$. Tìm dạng Jordan của $e^A$ từ dạng Jordan của $A$.
:::

::: exercise exr:jor-cyclic {level=3}
Giả sử $\chi_T$ tách thành các nhân tử bậc nhất. Chứng tỏ rằng $m_T = \chi_T$ đúng khi mỗi trị riêng của $T$ có một khối Jordan. Chứng tỏ rằng điều này cũng xảy ra đúng khi mỗi không gian riêng của $T$ có số chiều $1$.
:::

::: exercise exr:jor-square-block {level=3}
1. Chứng tỏ rằng $J_k(0)^2$ có hai khối Jordan, cỡ $\lceil k/2 \rceil$ và $\lfloor k/2 \rfloor$, với $k \geq 2$. Hãy xét xích $e_k, N e_k, N^2 e_k, \dots$ và tách nó thành các bước chẵn và các bước lẻ.
2. Chứng tỏ rằng $J_k(\lambda)^2$ đồng dạng với $J_k(\lambda^2)$ với $\lambda \neq 0$.
:::

::: exercise exr:jor-sqrt-nilpotent {level=4 source=hornjohnson1991}
Chứng tỏ rằng một ma trận lũy linh có căn bậc hai đúng khi các cỡ khối của nó, sau khi thêm các số không nếu cần, có thể ghép thành từng cặp mà hai cỡ trong mỗi cặp hơn kém nhau nhiều nhất $1$. Hãy dùng @exr:jor-square-block. Ma trận nào trong $J_2(0)$, $J_2(0) \oplus J_1(0)$ và $J_3(0) \oplus J_1(0)$ có căn bậc hai?
:::

::: exercise exr:jor-dispute {level=4 source=brechenmacher2007}
Với một ma trận vuông $A$ cỡ $n$, gọi $D_j$ là ước chung lớn nhất chuẩn hóa của các định thức con cấp $j \times j$ của $xI - A$, với $D_0 = 1$.

1. Với $A = J_k(\lambda)$, chứng tỏ rằng $D_k = (x - \lambda)^k$ và $D_j = 1$ với $j < k$.
2. Với $A = J_2(\lambda) \oplus J_1(\lambda)$ và $A = \lambda I_3$, tìm $D_1, D_2, D_3$.
3. Chứng tỏ rằng các ma trận đồng dạng có cùng các $D_j$. Khi đó các thương $D_j / D_{j-1}$, các nhân tử bất biến của Weierstrass, cho một phép kiểm tra đồng dạng không cần đến trị riêng. Chương 7 chứng minh rằng phép kiểm tra này là đầy đủ.
:::
