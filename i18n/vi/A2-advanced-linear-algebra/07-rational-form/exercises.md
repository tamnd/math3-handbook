---
title: Bài tập
source: content/A2-advanced-linear-algebra/07-rational-form/exercises.md
source_hash: "080570b0"
translator: agent
reviewed_by: ""
---

::: exercise exr:rcf-companion {level=1}
Viết ma trận đồng hành của mỗi đa thức, và kiểm tra rằng đa thức đặc trưng của nó là chính đa thức đó: $x^2 - 3x + 2$, $x^3 + 1$ và $(x - 1)^3$.
:::

::: exercise exr:rcf-three-by-three {level=1}
Tìm các nhân tử bất biến và dạng chính tắc hữu tỉ của mỗi ma trận trên $\mathbb{Q}$.
$$ \begin{bmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}, \quad \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}, \quad \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix}. $$
:::

::: exercise exr:rcf-cyclic-vector {level=1}
Cho $A$ là ma trận thứ ba của @exr:rcf-three-by-three. Chứng tỏ rằng $e_1$ không phải là một vectơ cyclic của $A$, và $v = (0, 1, 1)$ là một vectơ cyclic. Tìm $S$ với $S^{-1} A S = C(\chi_A)$.
:::

::: exercise exr:rcf-smith-forms {level=2}
Tìm dạng Smith của mỗi ma trận trên $\mathbb{Q}[x]$, bằng @alg:rcf-smith và bằng các ước chung lớn nhất của các định thức con.
$$ \begin{bmatrix} x & x^2 \\ x^3 & x^5 \end{bmatrix}, \qquad \begin{bmatrix} x & 1 & 0 \\ 0 & x & 1 \\ 1 & 0 & x \end{bmatrix}. $$
:::

::: exercise exr:rcf-similar-pairs {level=2}
Những ma trận nào sau đây đồng dạng trên $\mathbb{Q}$?
$$ A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}, \quad B = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \quad C = \begin{bmatrix} 2 & 1 \\ -1 & 0 \end{bmatrix}, \quad D = \begin{bmatrix} 0 & -1 \\ 1 & 2 \end{bmatrix}. $$
:::

::: exercise exr:rcf-dictionary {level=2}
Phát biểu mỗi khẳng định về một toán tử $T$ trên $V$ bằng ngôn ngữ của môđun $V_T$.

1. $T$ có một vectơ riêng với trị riêng $\lambda$.
2. $V = W_1 \oplus W_2$, với $W_1$ và $W_2$ bất biến dưới $T$.
3. $T$ lũy linh.
4. Toán tử $S$ trên $V$ giao hoán với $T$.
:::

::: exercise exr:rcf-min-char {level=2}
Một ma trận $A$ trên $\mathbb{Q}$ có các nhân tử bất biến $x + 1$, $(x + 1)(x - 2)$ và $(x + 1)(x - 2)^2$. Tìm cỡ của nó, $\chi_A$, $m_A$, các ước sơ cấp và dạng Jordan của nó.
:::

::: exercise exr:rcf-count-classes {level=2}
1. Có bao nhiêu lớp đồng dạng các ma trận cỡ $4 \times 4$ trên $\mathbb{Q}$ có $\chi = (x^2 + 1)^2$? Cho dạng chính tắc hữu tỉ của mỗi lớp.
2. Câu hỏi tương tự với $\chi = x^2 (x - 1)^2$.
:::

::: exercise exr:rcf-compute-similar {level=2 compute=true}
Cho
$$ A = \begin{bmatrix} 0 & -1 & 1 & 1 \\ 0 & 1 & 0 & 0 \\ 0 & -1 & 1 & -1 \\ 1 & 1 & -1 & 0 \end{bmatrix}, \quad B = \begin{bmatrix} -4 & -7 & -5 & 3 \\ 0 & 1 & 0 & 0 \\ 2 & 3 & 3 & -1 \\ -1 & -1 & -1 & 2 \end{bmatrix}, \quad C = \begin{bmatrix} 3 & -2 & -1 & 0 \\ 7 & -4 & 6 & -8 \\ -4 & 2 & -9 & 10 \\ -6 & 3 & -10 & 12 \end{bmatrix}. $$

1. Tìm $\chi$ của mỗi ma trận bằng `CharPoly` của `examples/A2/minpoly`.
2. Tìm các nhân tử bất biến của mỗi ma trận bằng `InvariantFactors` của `examples/A2/smith`, và xét xem những cặp nào đồng dạng trên $\mathbb{Q}$ bằng `Similar`.
3. Vì sao không ma trận nào trong ba ma trận có dạng Jordan trên $\mathbb{Q}$? Những ma trận nào đồng dạng trên $\mathbb{R}$?
:::

::: exercise exr:rcf-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng ma trận đồng hành của $x^2 + a_1 x + a_0$ có đa thức đặc trưng này: với `a₀ a₁ : ℚ`, ma trận `!![0, -a₀; 1, -a₁]` có `charpoly = X ^ 2 + C a₁ * X + C a₀`. Dùng công thức cho đa thức đặc trưng của một ma trận cỡ $2 \times 2$.
:::

::: lean exr:rcf-lean
:::

::: exercise exr:rcf-transpose {level=3}
Chứng minh rằng mọi ma trận vuông $A$ trên một trường đồng dạng với ma trận chuyển vị $A^{\mathsf T}$ của nó.
:::

::: exercise exr:rcf-f2-classes {level=3}
Chứng tỏ rằng có đúng $14$ lớp đồng dạng các ma trận cỡ $3 \times 3$ trên $\mathbb{F}_2$.
:::

::: exercise exr:rcf-commutant {level=3}
Cho $T$ cyclic. Chứng minh rằng mọi toán tử $S$ với $ST = TS$ là một đa thức theo $T$. Tìm một toán tử $T$ không cyclic mà với nó điều này sai.
:::

::: exercise exr:rcf-max-vector {level=3}
Chứng minh không dùng dạng Smith rằng mọi $T$ có một vectơ $v$ với $m_{T,v} = m_T$. Suy ra trực tiếp @cor:rcf-cyclic-test: nếu $m_T = \chi_T$ thì $T$ cyclic.
:::

::: exercise exr:rcf-cancellation {level=3}
Cho $A$, $B$ và $C$ là các ma trận vuông, với $A$ và $B$ cùng cỡ. Chứng minh rằng nếu $A \oplus C \sim B \oplus C$ thì $A \sim B$.
:::

::: exercise exr:rcf-frobenius {level=4 source=frobenius1879}
Frobenius đã chứng minh rằng $xI - A \approx xI - B$ cho $A \sim B$ bằng đại số ma trận và không dùng môđun. Giả sử $P(x)(xI - A) = (xI - B)Q(x)$, với $P$ và $Q$ khả nghịch trên $F[x]$. Chia bên trái và bên phải cho các ma trận chuẩn hóa bậc $1$, dưới dạng $P(x) = (xI - B)P_1(x) + S$ và $Q(x) = Q_1(x)(xI - A) + R$, với $S$ và $R$ là hằng. Chứng tỏ rằng $S = R$ và $BS = SA$. Sau đó chứng tỏ rằng $S$ khả nghịch, nên $B = SAS^{-1}$.
:::

::: exercise exr:rcf-smith-integers {level=4 source=smith1861}
Thuật toán của @thm:rcf-smith-form chạy được trên $\mathbb{Z}$, với phép chia có dư các số nguyên thay cho phép chia đa thức.

1. Tìm dạng Smith của $M = \begin{bmatrix} 2 & 4 \\ 6 & 8 \end{bmatrix}$ trên $\mathbb{Z}$, và kiểm tra nó bằng các ước chung lớn nhất của các định thức con.
2. Chứng tỏ rằng nhóm $\mathbb{Z}^2 / M\mathbb{Z}^2$ đẳng cấu với $\mathbb{Z}/2 \oplus \mathbb{Z}/4$, và nó có $|\det M|$ phần tử.
:::
