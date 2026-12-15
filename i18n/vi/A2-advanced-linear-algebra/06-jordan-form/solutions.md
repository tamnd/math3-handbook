---
title: Lời giải
source: content/A2-advanced-linear-algebra/06-jordan-form/solutions.md
source_hash: "e51a01f9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jor-generalized
$A - 5I = E_{12}$ có hạng $1$ và $(A - 5I)^2 = 0$. Vậy $r_0 = 3$, $r_1 = 1$ và $r_2 = 0$. Không gian riêng là $\ker (A - 5I)$, mặt phẳng sinh bởi $e_1$ và $e_3$. Không gian riêng suy rộng là $\ker (A - 5I)^2 = F^3$.
:::

::: answer chk:jor-decomposition
$\chi_A = (x - 1)^2 (x - 4)$. $(A - I)^2 = \operatorname{diag}(0, 0, 9)$, nên $G_1$ là mặt phẳng sinh bởi $e_1$ và $e_2$. $A - 4I$ khả nghịch trên mặt phẳng đó và triệt tiêu $e_3$, nên $G_4$ là đường thẳng của $e_3$. Do đó $(1, 1, 1) = (1, 1, 0) + (0, 0, 1)$.
:::

::: answer chk:jor-nilpotent
Dãy hạng là $6, 3, 1, 0$. Theo @prop:jor-dot-rows các hàng của biểu đồ điểm có $6 - 3 = 3$, $3 - 1 = 2$ và $1 - 0 = 1$ điểm. Các cột có $3$, $2$ và $1$ điểm, nên các xích có độ dài $3$, $2$ và $1$.
:::

::: answer chk:jor-existence
$J_2(1) \oplus J_1(1) \oplus J_1(-2) \oplus J_1(-2)$. Nó là duy nhất nếu không kể thứ tự các khối. Với $\lambda = 1$ tổng các cỡ là $3$ và cỡ lớn nhất là $2$, nên các cỡ là $2, 1$. Với $\lambda = -2$ tổng các cỡ là $2$ và cỡ lớn nhất là $1$, nên các cỡ là $1, 1$.
:::

::: answer chk:jor-uniqueness
Có. Với cả hai ma trận $A - I$ có hạng $1$ và $(A - I)^2 = 0$, nên cả hai dãy hạng đều là $3, 1, 0$. Cả hai đều đồng dạng với $J_2(1) \oplus J_1(1)$ theo @thm:jor-similarity.
:::

::: answer chk:jor-computing
Theo @prop:jor-perturbation mỗi trị riêng có giá trị tuyệt đối $(10^{-8})^{1/4} = 10^{-2}$. Thay đổi đối với $N_4$ có độ lớn $10^{-8}$, còn các trị riêng rời khỏi $0$ một khoảng $10^{-2}$, gấp một triệu lần.
:::

::: answer chk:jor-functions
$J_2(\lambda)^{10} = \begin{bmatrix} \lambda^{10} & 10 \lambda^9 \\ 0 & \lambda^{10} \end{bmatrix}$ và $e^{t J_2(0)} = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$. Hệ không ổn định, vì trị riêng $0$ không có phần thực âm. Các nghiệm $(x_1(0) + t x_2(0), x_2(0))$ không bị chặn khi $x_2(0) \neq 0$.
:::

## Bài tập

::: solution exr:jor-small
1. $\chi = x^2 - 4x + 4 = (x - 2)^2$ và $A \neq 2I$, nên dạng Jordan là $J_2(2)$. Với $N = A - 2I = \begin{bmatrix} -1 & 1 \\ -1 & 1 \end{bmatrix}$ và $v = e_1$, xích là $Nv = (-1, -1)$, $v = (1, 0)$. Khi đó $S = \begin{bmatrix} -1 & 1 \\ -1 & 0 \end{bmatrix}$ cho $S^{-1} A S = J_2(2)$.
2. Ma trận đã là $J_1(4) \oplus J_1(4)$.
3. $\chi = x^2 - 3x + 2 = (x - 1)(x - 2)$ có các nghiệm phân biệt, nên dạng Jordan là $\operatorname{diag}(1, 2)$.
:::

::: solution exr:jor-three-by-three
1. $A - 2I = E_{12}$ có hạng $1$ và bình phương bằng $0$. Dãy hạng $3, 1, 0$ cho $J_2(2) \oplus J_1(2)$.
2. $A - I$ có hạng $2$, $(A - I)^2 = E_{13}$ có hạng $1$, và $(A - I)^3 = 0$. Một khối: $J_3(1)$.
3. Đây là ma trận đồng hành của $x^3 - 3x^2 + 3x - 1 = (x - 1)^3$. Hai hàng đầu của $A - I$ độc lập, và hàng thứ ba bằng $-1$ lần hàng thứ nhất cộng $2$ lần hàng thứ hai. Vậy $\operatorname{rank}(A - I) = 2$, và có một khối: $J_3(1)$.
:::

::: solution exr:jor-chain-basis
Lấy $v = e_3$. Khi đó $Nv = (1, 1, 0)$ và $N^2 v = (1, 0, 0) \neq 0$. Với $S = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$, $N$ đưa cột thứ nhất về $0$, cột thứ hai tới cột thứ nhất và cột thứ ba tới cột thứ hai. Tức là $NS = S J_3(0)$.
:::

::: solution exr:jor-rank-data
1. Dãy hạng là $8, 5, 2, 0$. Các hàng của biểu đồ điểm có $3$, $3$ và $2$ điểm, nên các cột có $3$, $3$ và $2$ điểm: $J_3(0) \oplus J_3(0) \oplus J_2(0)$.
2. Một lớp là một cách chọn một phân hoạch của $4$ cho $\lambda = 1$ và một phân hoạch của $2$ cho $\lambda = -1$. Có $5 \cdot 2 = 10$ lớp.
3. Các phân hoạch của $4$ có phần lớn nhất bằng $2$ là $2 + 2$ và $2 + 1 + 1$. Phân hoạch của $2$ có phần lớn nhất bằng $1$ là $1 + 1$. Vậy có $2$ lớp.
:::

::: solution exr:jor-exp
$N = A - 2I = \begin{bmatrix} -1 & 1 \\ -1 & 1 \end{bmatrix}$ có $N^2 = 0$, và $2I$ giao hoán với $N$. Vậy $e^{tA} = e^{2t}(I + tN) = e^{2t} \begin{bmatrix} 1 - t & t \\ -t & 1 + t \end{bmatrix}$. Nghiệm là cột thứ nhất: $\mathbf{x}(t) = e^{2t} (1 - t, -t)$.
:::

::: solution exr:jor-similar-pairs
1. Không. Ma trận thứ nhất là $J_3(2)$. Với ma trận thứ hai, $A - 2I$ có hạng $1$, nên nó có hai khối: $J_2(2) \oplus J_1(2)$.
2. $\chi_{A^{\mathsf{T}}} = \chi_A$, và $(A^{\mathsf{T}} - \lambda I)^k = ((A - \lambda I)^k)^{\mathsf{T}}$ có cùng hạng với $(A - \lambda I)^k$. Theo @thm:jor-similarity, $A^{\mathsf{T}}$ đồng dạng với $A$. Trong một khối, cơ sở đảo ngược $e_k, \dots, e_1$ biến $J_k(\lambda)$ thành $J_k(\lambda)^{\mathsf{T}}$.
:::

::: solution exr:jor-commuting-block
$BJ = JB$ đúng khi $BN = NB$. Vì $N e_j = e_{j-1}$, phần tử $(i, j)$ của $NB$ là $b_{i+1, j}$, và của $BN$ là $b_{i, j-1}$, với $b_{n+1, j} = 0$ và $b_{i, 0} = 0$. Vậy $b_{i+1, j} = b_{i, j-1}$: $B$ không đổi dọc theo mỗi đường chéo. Với $j = 1$ điều này cho $b_{i+1, 1} = 0$, nên các đường chéo phía dưới đường chéo chính bằng $0$. Khi đó $B = c_0 I + c_1 N + \dots + c_{n-1} N^{n-1}$, một đa thức của $N = J - \lambda I$ và do đó của $J$. Mọi đa thức của $J$ đều giao hoán với $J$.
:::

::: solution exr:jor-power-limit
Theo @prop:jor-power, $J^m = \begin{bmatrix} 0.9^m & m (0.9)^{m-1} \\ 0 & 0.9^m \end{bmatrix}$, và $m (0.9)^{m-1} \to 0$, nên $J^m \to 0$. Đặt $a_m = m (0.9)^{m-1}$. Khi đó $a_{m+1} / a_m = 0.9 (m + 1)/m$, không nhỏ hơn $1$ đúng khi $m \leq 9$. Vậy $a_m$ tăng đến $m = 9$, $a_{10} = a_9$, rồi $a_m$ giảm. Giá trị lớn nhất là $a_9 = a_{10} = 9 (0.9)^8 \approx 3.87$.
:::

::: solution exr:jor-compute-structure
1. $\chi_A = x^6 - 6x^4 + 4x^3 + 9x^2 - 12x + 4 = (x - 1)^4 (x + 2)^2$. Các nghiệm hữu tỉ là $1$ và $-2$.
2. Với $\lambda = 1$ dãy hạng là $6, 4, 3, 2, 2$, nên có $2$ khối, $1$ khối cỡ ít nhất $2$, và $1$ khối cỡ ít nhất $3$: các cỡ $3, 1$. Với $\lambda = -2$ dãy là $6, 5, 4, 4$: một khối cỡ $2$. Dạng Jordan là $J_3(1) \oplus J_1(1) \oplus J_2(-2)$.
3. $m_A = (x - 1)^3 (x + 2)^2 = x^5 + x^4 - 5x^3 - x^2 + 8x - 4$.
:::

::: solution exr:jor-lean
Chứng minh hai phần riêng rẽ. Với $N^3 = 0$, so sánh hai ma trận từng phần tử một. Với $N^2 \neq 0$, giả sử $N^2 = 0$ và đọc phần tử $(0, 2)$, phần tử này bằng $1$:

```lean
open Matrix

def N3 : Matrix (Fin 3) (Fin 3) ℚ := !![0, 1, 0; 0, 0, 1; 0, 0, 0]

example : N3 ^ 3 = 0 ∧ N3 ^ 2 ≠ 0 := by
  refine ⟨?_, ?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [N3, pow_succ, Matrix.mul_apply, Fin.sum_univ_three]
  · intro h
    have := congrFun (congrFun h 0) 2
    simp [N3, pow_succ, Matrix.mul_apply, Fin.sum_univ_three] at this
```

Lean đếm các hàng và các cột từ $0$, nên phần tử $(0, 2)$ là phần tử $(1, 3)$ của sách.
:::

::: solution exr:jor-resonance
Theo @thm:jor-real, $C_2(0, 1)$ có các trị riêng $i$ và $-i$, mỗi trị riêng có một khối Jordan cỡ $2$. Viết $\mathbf{x} = (\mathbf{u}, \mathbf{w})$ với $\mathbf{u}, \mathbf{w}$ thuộc $\mathbb{R}^2$, và đặt $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. Hệ là $\mathbf{w}' = R \mathbf{w}$ và $\mathbf{u}' = R\mathbf{u} + \mathbf{w}$. Với $\mathbf{w}(0) = e_1$ và $\mathbf{u}(0) = 0$, nghiệm là $\mathbf{w}(t) = (\cos t, \sin t)$ và $\mathbf{u}(t) = t (\cos t, \sin t)$. Vậy $|\mathbf{u}(t)| = t$, không bị chặn. Trong @fig:jor-real-blocks nhân tử $e^{at}$ với $a < 0$ chặn sự tăng này lại. Với $a = 0$ đường xoắn ốc lớn ra mãi.
:::

::: hint exr:jor-nilpotent-partitions
Các lớp là các phân hoạch của $6$ với các phần không quá $3$, theo @cor:jor-nilpotent-classes. Có $7$ phân hoạch như vậy. Với các cỡ $k_i$, $\operatorname{rank} N = 6 - (\text{số khối})$ và $\operatorname{rank} N^2 = \sum_i \max(k_i - 2, 0)$. Các cặp là: $3 + 3$: $(4, 2)$. $3 + 2 + 1$: $(3, 1)$. $3 + 1 + 1 + 1$: $(2, 1)$. $2 + 2 + 2$: $(3, 0)$. $2 + 2 + 1 + 1$: $(2, 0)$. $2 + 1 + 1 + 1 + 1$: $(1, 0)$. $1 + \dots + 1$: $(0, 0)$.
:::

::: hint exr:jor-bounded
Viết $A = SJS^{-1}$. Khi đó $e^{tA} = S e^{tJ} S^{-1}$, và mọi nghiệm bị chặn đúng khi $e^{tA}$ bị chặn. Theo @thm:jor-exp-block các phần tử của $e^{t J_k(\lambda)}$ là $t^j e^{\lambda t} / j!$ với $j < k$. Mỗi phần tử bị chặn với $t \geq 0$ đúng khi $\operatorname{Re} \lambda < 0$, hoặc $\operatorname{Re} \lambda = 0$ và $k = 1$. Với phép lặp, hãy dùng @prop:jor-power: điều kiện là $|\lambda| \leq 1$, với các khối cỡ $1$ khi $|\lambda| = 1$.
:::

::: hint exr:jor-exp-form
$e^{J_k(\lambda)} = e^{\lambda} e^{N}$, và $e^N - I = N U$ với $U = I + N/2! + N^2/3! + \dots$ khả nghịch và giao hoán với $N$. Vậy $(e^N - I)^j$ có cùng hạng $k - j$ với $N^j$, và $e^{J_k(\lambda)} - e^{\lambda} I$ có dãy hạng của một khối. Với $A = S J S^{-1}$, $e^A = S e^J S^{-1}$ đồng dạng với tổng các khối $J_{k_i}(e^{\lambda_i})$. Hai trị riêng của $A$ có thể có cùng hàm mũ, và khi đó các khối của chúng thuộc về một trị riêng của $e^A$.
:::

::: hint exr:jor-cyclic
Theo @thm:jor-existence, số mũ của $x - \lambda$ trong $m_T$ là cỡ khối lớn nhất ứng với $\lambda$, còn trong $\chi_T$ nó là tổng các cỡ khối ứng với $\lambda$. Hai số bằng nhau đúng khi chỉ có một khối. Số khối ứng với $\lambda$ là $\dim \ker(T - \lambda)$.
:::

::: hint exr:jor-square-block
1. $N^2 e_j = e_{j-2}$. Các vectơ $e_1, e_3, e_5, \dots$ tạo thành một xích của $N^2$, và $e_2, e_4, \dots$ tạo thành một xích khác. Chúng có $\lceil k/2 \rceil$ và $\lfloor k/2 \rfloor$ vectơ. 2. $J^2 - \lambda^2 I = N (2\lambda I + N)$, và $2\lambda I + N$ khả nghịch và giao hoán với $N$. Vậy dãy hạng của $J^2 - \lambda^2 I$ là dãy hạng của $N$.
:::

::: hint exr:jor-sqrt-nilpotent
Nếu $B^2 = N$ với $N$ lũy linh, thì $B$ lũy linh. Giả sử $B$ có các cỡ khối $k_i$. Theo @exr:jor-square-block, $B^2$ có các khối $\lceil k_i/2 \rceil$ và $\lfloor k_i/2 \rfloor$, một cặp hơn kém nhau nhiều nhất $1$. Ngược lại, một cặp cỡ $a$ và $a$ hoặc $a + 1$ và $a$ là bình phương của $J_{2a}(0)$ hoặc $J_{2a+1}(0)$. $J_2(0)$ không có căn bậc hai. $J_2(0) \oplus J_1(0)$ là bình phương của $J_3(0)$. $J_3(0) \oplus J_1(0)$ không có căn bậc hai. Horn và Johnson đưa ra tiêu chuẩn này và hơn thế nữa [@hornjohnson1991, Section 6.4].
:::

::: hint exr:jor-dispute
1. $xI - J_k(\lambda)$ là ma trận tam giác trên với định thức $(x - \lambda)^k$. Bỏ cột thứ nhất và hàng cuối cùng: định thức con là ma trận tam giác với $-1$ trên đường chéo, nên $D_{k-1} = 1$, và $D_j$ chia hết $D_{j+1}$. 2. Với $J_2(\lambda) \oplus J_1(\lambda)$: $D_1 = 1$, $D_2 = x - \lambda$, $D_3 = (x - \lambda)^3$. Với $\lambda I_3$: $D_j = (x - \lambda)^j$. 3. Các định thức con của $P M Q$ là tổng các tích của các định thức con của $P$, $M$ và $Q$ (công thức Cauchy-Binet). Vậy $D_j(M)$ chia hết $D_j(PMQ)$, và điều ngược lại đúng với $P^{-1}$ và $Q^{-1}$. Phép kiểm tra này là gốc rễ của cuộc tranh luận năm 1874 giữa Jordan và Kronecker [@brechenmacher2007].
:::
