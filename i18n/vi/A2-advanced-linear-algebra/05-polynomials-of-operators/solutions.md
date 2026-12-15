---
title: Lời giải
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/solutions.md
source_hash: "454020c5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:minp-polynomials
$x^4 - 1 = (x - 1)(x^3 + x^2 + x + 1) + 0$, nên thuật toán dừng sau một phép chia, và ước chung lớn nhất là $x^3 + x^2 + x + 1$. Trên $\mathbb{F}_2$, $x^3 + x + 1$ nhận giá trị $1$ tại $0$ và tại $1$. Nó có bậc $3$ và không có nghiệm, nên nó bất khả quy.
:::

::: answer chk:minp-evaluation
$A^2 = \begin{bmatrix} 1 & 3 \\ 0 & 4 \end{bmatrix}$, nên $A^2 - 3A = \begin{bmatrix} -2 & 0 \\ 0 & -2 \end{bmatrix}$. Ngoài ra $A(A - 3I) = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix} \begin{bmatrix} -2 & 1 \\ 0 & -1 \end{bmatrix} = \begin{bmatrix} -2 & 0 \\ 0 & -2 \end{bmatrix}$. Các trị riêng $1$ và $2$ của $A$ được đưa tới $p(1) = p(2) = -2$.
:::

::: answer chk:minp-minimal-polynomial
$P^2 = P$ và $P$ không phải là ma trận vô hướng, nên $m_P = x^2 - x$. Ma trận $\operatorname{diag}(1, -1, 1)$ bị triệt tiêu bởi $(x - 1)(x + 1)$ và không phải là ma trận vô hướng, nên đa thức tối tiểu của nó là $x^2 - 1$.
:::

::: answer chk:minp-cayley-hamilton
$\chi_A = x^2 - 3x + 1$, nên $A^2 - 3A + I = 0$ và $A(3I - A) = I$. Do đó $A^{-1} = 3I - A = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$, và kiểm tra được $AA^{-1} = I$.
:::

::: answer chk:minp-primary
Đẳng thức Bézout: $(x - 1) - (x - 2) = 1$. Với nhân tử $x - 1$, lấy $q = x - 2$ và $s = -1$: $E_1 = 2I - A = \begin{bmatrix} 1 & -1 \\ 0 & 0 \end{bmatrix}$, có ảnh là đường thẳng của $e_1$. Với $x - 2$: $E_2 = A - I = \begin{bmatrix} 0 & 1 \\ 0 & 1 \end{bmatrix}$, có ảnh là đường thẳng của $(1, 1)$. Đây là các đường thẳng riêng ứng với $1$ và $2$.
:::

::: answer chk:minp-diagonalizable
$\operatorname{diag}(2, 3)$: có, $m = (x - 2)(x - 3)$. Ma trận thứ hai: không, $m = (x - 2)^2$, vì nó không phải là $2I$. Phép hoán đổi: có, $m = x^2 - 1 = (x - 1)(x + 1)$. Một ma trận với $A^3 = A$: có, $m$ chia hết $x(x - 1)(x + 1)$, đa thức này có các nghiệm thực phân biệt.
:::

::: answer chk:minp-jordan-chevalley
$S = 3I$ và $N = A - 3I = \begin{bmatrix} 2 & 4 \\ -1 & -2 \end{bmatrix}$, với $N^2 = 0$. Ma trận không phải là $3I$, nên $m_A = (x - 3)^2$ và $N \neq 0$.
:::

## Bài tập

::: solution exr:minp-divide
1. $x^5 - 3x^3 + x + 2 = (x^3 - 2x)(x^2 - 1) + (2 - x)$.
2. $a = (x + 1) b + (2x^2 + 2x + 2)$, và $b = \tfrac{1}{2}(x - 1)(2x^2 + 2x + 2)$. Vậy $\gcd(a, b) = x^2 + x + 1$, và $x^2 + x + 1 = \tfrac{1}{2} a - \tfrac{1}{2}(x + 1) b$. Thật ra $a = (x^2 + 1)(x^2 + x + 1)$ và $b = (x - 1)(x^2 + x + 1)$.
3. $x^3 + x + 1 = (x^2 + x)(x + 1) + 1$ trên $\mathbb{F}_2$. Số dư là giá trị $1 + 1 + 1 = 1$ tại $x = 1$.
:::

::: solution exr:minp-small-matrices
1. $m = x - 3$, và $\chi = (x - 3)^2$.
2. $m = \chi = (x - 3)^2$.
3. $m = (x - 1)(x - 2)$, và $\chi = (x - 1)^2 (x - 2)$.
4. $m = x^2$, và $\chi = x^3$.
5. Ma trận $J$ toàn số một có $J^2 = 3J$, và nó không phải là ma trận vô hướng, nên $m = x^2 - 3x = x(x - 3)$, và $\chi = x^2 (x - 3)$.
:::

::: solution exr:minp-inverse
$\chi_A = x^3 - 3x^2 + 3x - 3$. Vậy $A(A^2 - 3A + 3I) = 3I$, và
$$ A^{-1} = \tfrac{1}{3}(A^2 - 3A + 3I) = \tfrac{1}{3} \begin{bmatrix} 1 & -2 & 2 \\ 1 & 1 & -1 \\ -1 & 2 & 1 \end{bmatrix}. $$
:::

::: solution exr:minp-irreducible
1. Trên $\mathbb{F}_2$: $x^2 + 1 = (x + 1)^2$ không bất khả quy. $x^2 + x + 1$ và $x^3 + x + 1$ không có nghiệm, và có bậc không quá $3$, nên chúng bất khả quy. $x^4 + 1 = (x + 1)^4$, vì phép bình phương có tính cộng tính trong đặc số $2$.
2. Một đa thức thực bậc $2$ phân tích được thì có một nhân tử bậc $1$, và do đó có một nghiệm thực. Một đa thức thực $p$ bậc $m \geq 3$ có một nghiệm phức $z$. Nếu $z$ thực, $x - z$ là một nhân tử thực của $p$. Nếu không, $\bar{z}$ cũng là một nghiệm, và $(x - z)(x - \bar{z}) = x^2 - 2 \operatorname{Re}(z) x + |z|^2$ là một nhân tử thực bậc $2 < m$.
:::

::: solution exr:minp-special
1. $P^2 - P = 0$, nên $m_P \mid x(x - 1)$. Nếu $m_P = x$ thì $P = 0$, và nếu $m_P = x - 1$ thì $P = I$. Vậy $m_P = x^2 - x$.
2. $m_N = x^j$ với một $j \leq n$ nào đó, theo định lý Cayley-Hamilton. Vì $N^{n-1} \neq 0$, $j = n$.
3. $n - 1$ cột đầu của $C$ cho $Ce_k = e_{k+1}$ với $k < n$, nên $C^k e_1 = e_{k+1}$. Các vectơ $e_1, Ce_1, \dots, C^{n-1} e_1$ độc lập, nên $\deg m_{C, e_1} = n$. Và $C^n e_1 = Ce_n = -a_0 e_1 - \dots - a_{n-1} e_n$, nên $p(C) e_1 = 0$ và $m_{C, e_1} = p$. Bây giờ $p = m_{C, e_1}$ chia hết $m_C$, đa thức này lại chia hết $\chi_C$, có bậc $n$. Cả ba đều chuẩn hóa và có bậc $n$, nên chúng bằng nhau.
:::

::: solution exr:minp-power
$m_A = (x - 2)^2$. Số dư của $x^{100}$ là $r = \alpha + \beta x$ với $r(2) = 2^{100}$ và $r'(2) = 100 \cdot 2^{99}$. Vậy $r = 100 \cdot 2^{99} x - 99 \cdot 2^{100}$, và $A^{100} = \begin{bmatrix} 2^{100} & 100 \cdot 2^{99} \\ 0 & 2^{100} \end{bmatrix}$.

$m_B = \chi_B = x^2 - 3x + 2 = (x - 1)(x - 2)$. Số dư thỏa $r(1) = 1$ và $r(2) = 2^{100}$, nên $r = (2^{100} - 1) x - (2^{100} - 2)$, và $B^{100} = (2^{100} - 1) B - (2^{100} - 2) I = \begin{bmatrix} 2 - 2^{100} & 2^{100} - 1 \\ 2 - 2^{101} & 2^{101} - 1 \end{bmatrix}$.
:::

::: solution exr:minp-invertible
Viết $m_T = x g(x) + c$ với $c = m_T(0)$. Nếu $c \neq 0$, thì $T g(T) = -cI$, nên $T^{-1} = -\tfrac{1}{c} g(T)$, một đa thức bậc $\deg m_T - 1$. Nếu $c = 0$, thì $m_T = xg$ với $g(T) \neq 0$; lấy $v$ với $g(T) v \neq 0$. Khi đó $T(g(T) v) = 0$, nên $T$ có hạt nhân khác không. Một toán tử giao hoán với $T$ thì giao hoán với mọi đa thức của $T$, nên giao hoán với $T^{-1}$.
:::

::: solution exr:minp-same-factors
1. $p(S^{-1} A S) = S^{-1} p(A) S$ bằng $0$ đúng khi $p(A) = 0$.
2. Cho $N_1$ có các phần tử khác không duy nhất là $(N_1)_{12} = (N_1)_{34} = 1$, và $N_2$ có phần tử khác không duy nhất là $(N_2)_{12} = 1$. Cả hai đều có bình phương bằng $0$ và khác $0$, nên cả hai có $m = x^2$ và $\chi = x^4$. Chúng có hạng $2$ và $1$, nên không đồng dạng.
3. Cho $W$ là không gian sinh bởi dãy Krylov của một $v \neq 0$ nào đó. Theo phần 3 của @exr:minp-special, trong cơ sở $v, Tv, \dots$ thu hẹp $T|_W$ có một ma trận đồng hành, nên $\chi_{T|_W} = m_{T, v}$. Theo Chương 4, $\chi_T = \chi_{T|_W} \chi_{T/W}$. Một nhân tử bất khả quy $p$ của $\chi_T$ hoặc chia hết $m_{T,v}$, đa thức này chia hết $m_T$, hoặc chia hết $\chi_{T/W}$. Khi đó theo quy nạp theo số chiều, $p$ chia hết $m_{T/W}$, đa thức này chia hết $m_T$ vì $m_T$ triệt tiêu $T/W$.
:::

::: solution exr:minp-krylov-compute
1. $m_A = (x - 2)^3 = x^3 - 6x^2 + 12x - 8$, và $\chi_A = (x - 2)^4$.
2. $m_{A, e_1} = (x - 2)^3$, $m_{A, e_3} = x - 2$ và $m_{A, e_4} = x - 2$, vì $e_3$ và $e_4$ là các vectơ riêng. Bội chung nhỏ nhất là $(x - 2)^3$.
3. Không: $\gcd(m_A, m_A') = (x - 2)^2 \neq 1$, nên $m_A$ có một nghiệm lặp.
:::

::: solution exr:minp-lean
Mathlib viết $\chi_M$ là `M.charpoly`, và `Matrix.charpoly_fin_two` viết lại nó thành $x^2 - (\operatorname{tr} M) x + \det M$. Hãy viết lại định lý Cayley-Hamilton bằng bổ đề này, và thay $A$ vào đa thức:

```lean
open Matrix Polynomial

example (A : Matrix (Fin 2) (Fin 2) ℚ) :
    A ^ 2 - A.trace • A + A.det • (1 : Matrix (Fin 2) (Fin 2) ℚ) = 0 := by
  have h := aeval_self_charpoly A
  rw [charpoly_fin_two] at h
  simpa [Algebra.smul_def, trace_fin_two, sub_eq_add_neg, add_assoc] using h
```

Với ma trận ở phần mở đầu, `aeval_self_charpoly !![(1 : ℚ), 2; 3, 4]` là một số hạng có kiểu `aeval A A.charpoly = 0`.
:::

::: solution exr:minp-derivative
1. $D$ hạ bậc đi một, nên $D^{n+1} = 0$ và $D^n x^n = n! \neq 0$: $m_D = x^{n+1}$. Phép dịch $S p(x) = p(x + 1)$ có $(S - I) p = p(x + 1) - p(x)$, cũng hạ bậc đi một. Vậy $m_S = (x - 1)^{n+1}$.
2. $D^p x^k = k(k - 1) \cdots (k - p + 1) x^{k - p}$, và tích của $p$ số nguyên liên tiếp chia hết cho $p$. Vậy $D^p = 0$ trên $\mathbb{F}_p$. Và $D^{p-1} x^{p-1} = (p - 1)! \neq 0$ trong $\mathbb{F}_p$. Vậy $m_D = x^p$.
:::

::: hint exr:minp-primary-proof
Dùng $sf + tg = 1$ như trong @lem:minp-coprime-kernels. Với $\ker f(T) = \operatorname{im} g(T)$: nếu $v = g(T) w$, thì $f(T) v = m_T(T) w = 0$; nếu $f(T) v = 0$, thì $v = g(T) t(T) v$. Với đa thức tối tiểu, lập luận như trong phần 2 của chứng minh @thm:minp-primary-decomposition.
:::

::: hint exr:minp-block-lcm
$p(A)$ là ma trận chéo khối với các khối $p(B)$ và $p(C)$, nên $p(A) = 0$ đúng khi $m_B$ và $m_C$ chia hết $p$. Với trường hợp tam giác, $m_B(A) m_C(A)$ là tích của một ma trận có khối trên bên trái bằng không và một ma trận có khối dưới bên phải bằng không, cả hai đều tam giác khối. Để có ví dụ, lấy $B = C = [0]$ và $X = [1]$: $m_B = m_C = x$, nhưng $m_A = x^2$.
:::

::: hint exr:minp-roots-of-unity
1. $m_A$ chia hết $x^k - 1$, và $\gcd(x^k - 1, k x^{k-1}) = 1$ trên $\mathbb{C}$. 2. Một phép quay góc $120^\circ$. 3. Trên $\mathbb{F}_3$, $x^3 - 1 = (x - 1)^3$; lấy $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, với $A^3 = \begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix} = I$.
:::

::: hint exr:minp-field-extension
Thuật toán Krylov trên $I, A, A^2, \dots$ thực hiện biến đổi hàng, và quan hệ phụ thuộc đầu tiên cùng các hệ số của nó không phụ thuộc vào việc ta xem các phần tử là hữu tỉ hay phức. Hạng không đổi khi trường được mở rộng.
:::

::: hint exr:minp-semisimple-real
1. Một nhân tử bất khả quy thực bậc $2$ có hai nghiệm liên hợp phân biệt, và các nhân tử bất khả quy thực phân biệt không có nghiệm phức chung. 2. Nếu $m_T$ bất khả quy, mỗi $v$ khác không cùng với $Tv, T^2 v, \dots$ sinh ra một không gian con trên đó $m_{T, v} = m_T$. Hãy dựng phần bù từ các không gian con như vậy. Với trường hợp tổng quát, áp dụng điều này trên mỗi thành phần nguyên sơ.
:::

::: hint exr:minp-ch-ring
Các hệ số của $B(x) = \operatorname{adj}(xI - A)$ nằm trong $R$, và $M \operatorname{adj} M = \det(M) I$ đúng trên mọi vành giao hoán, vì hai vế là cùng những đa thức của các phần tử. Khi đó tổng triệt tiêu dần vẫn đúng y nguyên. Lang phát biểu định lý cho ma trận trên một vành giao hoán bất kỳ [@lang2002].
:::

::: hint exr:minp-nilpotent-count
1. Một ma trận cỡ $2 \times 2$ là lũy linh đúng khi $\operatorname{tr} A = \det A = 0$, theo định lý Cayley-Hamilton. Với $A = \begin{bmatrix} a & b \\ c & -a \end{bmatrix}$, điều kiện là $bc = -a^2$. Với $a = 0$ có $2q - 1$ cặp $(b, c)$; với mỗi giá trị trong $q - 1$ giá trị $a \neq 0$, $b$ là một giá trị bất kỳ trong $q - 1$ giá trị và $c$ được xác định. Tổng cộng là $2q - 1 + (q - 1)^2 = q^2$. Trên $\mathbb{F}_2$ đó là $0$, $E_{12}$, $E_{21}$ và $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$. 2. Có tất cả $q^{n^2}$ ma trận.
:::
