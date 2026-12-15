---
title: Lời giải
source: content/A2-advanced-linear-algebra/07-rational-form/solutions.md
source_hash: "52ef5af6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rcf-module
$A^2 = 0$, nên $(x^2 + 3x + 5) \cdot (a, b) = (3A + 5I)(a, b) = (5a + 3b, 5b)$. Các đa thức triệt tiêu mọi vectơ là các bội của $m_A = x^2$. Các môđun con là các không gian con bất biến (@prop:rcf-dictionary): $\{0\}$, đường thẳng của $e_1$ và $\mathbb{Q}^2$. Một đường thẳng bất biến là một đường thẳng riêng, và đường thẳng riêng duy nhất là $\ker A$.
:::

::: answer chk:rcf-cyclic
1. $C = \begin{bmatrix} 0 & 0 & -5 \\ 1 & 0 & 2 \\ 0 & 1 & 0 \end{bmatrix}$. Hàng $1$ cộng $x$ lần hàng $2$ cộng $x^2$ lần hàng $3$ của $xI - C$ là $(0, 0, x^3 - 2x + 5)$. Định thức con của các hàng $2, 3$ và các cột $1, 2$ là $\det \begin{bmatrix} -1 & x \\ 0 & -1 \end{bmatrix} = 1$, nên $\chi_C = x^3 - 2x + 5$.
2. Không: $e_1$ là một vectơ riêng, nên $Z(e_1)$ là một đường thẳng. Không có vectơ nào xyclic, vì $m_A = (x - 1)(x - 2)$ có bậc $2$, nên $\dim Z(v) = \deg m_{A,v} \leq 2$ với mọi $v$.
:::

::: answer chk:rcf-smith
Với $\operatorname{diag}(x, x + 1)$: $D_1 = \gcd(x, x + 1) = 1$ và $D_2 = x(x + 1)$, nên dạng Smith là $\operatorname{diag}(1, x^2 + x)$. Với $\operatorname{diag}(x - 1, x - 1)$: $D_1 = x - 1$ và $D_2 = (x - 1)^2$, nên ma trận đã ở dạng Smith.
:::

::: answer chk:rcf-invariant-factors
Tích của ba nhân tử là $\chi_A$, nên $d_3 = (x - 3)^3 (x^2 + 1)^2 / \big((x - 3) \cdot (x - 3)(x^2 + 1)\big) = (x - 3)(x^2 + 1)$. Tổng các bậc là $1 + 3 + 3 = 7$, và $m_A = d_3 = (x - 3)(x^2 + 1)$.
:::

::: answer chk:rcf-rational-form
$xI - A = \operatorname{diag}(x - 1, x - 1, x - 2)$ cho $D_1 = 1$, $D_2 = x - 1$ và $D_3 = (x - 1)^2 (x - 2)$. Các nhân tử bất biến là $x - 1$ và $(x - 1)(x - 2) = x^2 - 3x + 2$, và dạng chính tắc hữu tỉ là $[1] \oplus \begin{bmatrix} 0 & -2 \\ 1 & 3 \end{bmatrix}$. Nó không xyclic, vì nó có hai nhân tử bất biến.
:::

::: answer chk:rcf-elementary-divisors
Các số mũ của $x$ là $2, 2, 1$, còn $x - 1$ và $x^2 - 2$ xuất hiện một lần. Vậy $d_3 = x^2 (x - 1)(x^2 - 2)$, $d_2 = x^2$ và $d_1 = x$, và cỡ là $5 + 2 + 1 = 8$. Trên $\mathbb{R}$, $x^2 - 2 = (x - \sqrt{2})(x + \sqrt{2})$, và dạng Jordan là $J_1(0) \oplus J_2(0) \oplus J_2(0) \oplus J_1(1) \oplus J_1(\sqrt{2}) \oplus J_1(-\sqrt{2})$.
:::

::: answer chk:rcf-field
1. Có. Chúng đồng dạng trên $\mathbb{C}$, nên chúng đồng dạng trên $\mathbb{Q}$ theo @thm:rcf-field-independent.
2. Trên $\mathbb{R}$, có: $\chi = x^2 - 2$ có hai nghiệm thực $\pm\sqrt{2}$, nên ma trận chéo hóa được trên $\mathbb{R}$. Trên $\mathbb{Q}$, không: một ma trận chéo trên $\mathbb{Q}$ có các trị riêng hữu tỉ, mà $\pm\sqrt{2}$ không hữu tỉ.
:::

## Bài tập

::: solution exr:rcf-companion
$C(x^2 - 3x + 2) = \begin{bmatrix} 0 & -2 \\ 1 & 3 \end{bmatrix}$, có vết $3$ và định thức $2$. $C(x^3 + 1) = \begin{bmatrix} 0 & 0 & -1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$. Vì $(x - 1)^3 = x^3 - 3x^2 + 3x - 1$, $C((x - 1)^3) = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & -3 \\ 0 & 1 & 3 \end{bmatrix}$. Trong mỗi trường hợp, phép biến đổi hàng trong chứng minh của @thm:rcf-cyclic-companion cho $\chi$.
:::

::: solution exr:rcf-three-by-three
1. $xI - 2I = (x - 2) I$ có $D_j = (x - 2)^j$. Các nhân tử bất biến là $x - 2$ ba lần, và dạng chính tắc là chính $2I$.
2. Ma trận $P$ ánh xạ $e_1 \to e_2 \to e_3 \to e_1$, nên $e_1$ là một vectơ xyclic với $m_{P, e_1} = x^3 - 1$. Nhân tử bất biến duy nhất là $x^3 - 1$, và $C(x^3 - 1) = P$.
3. $m = \chi = (x - 1)^2 (x - 2) = x^3 - 4x^2 + 5x - 2$, nên có một nhân tử bất biến, và dạng chính tắc là $\begin{bmatrix} 0 & 0 & 2 \\ 1 & 0 & -5 \\ 0 & 1 & 4 \end{bmatrix}$.
:::

::: solution exr:rcf-cyclic-vector
$Ae_1 = e_1$, nên $Z(e_1)$ là một đường thẳng. Với $v = (0, 1, 1)$: $Av = (1, 1, 2)$ và $A^2 v = (2, 1, 4)$. Ma trận $S$ có ba cột này có $\det S = -1$, nên chúng là một cơ sở và $v$ xyclic. Theo @thm:rcf-cyclic-companion, $S^{-1} A S = C(x^3 - 4x^2 + 5x - 2)$.
:::

::: solution exr:rcf-smith-forms
1. Phần tử trụ $x$ chia hết các phần tử khác. Trừ $x^2$ lần hàng $1$ khỏi hàng $2$, và $x$ lần cột $1$ khỏi cột $2$. Kết quả là $\operatorname{diag}(x, x^5 - x^4)$, và $x$ chia hết $x^4(x - 1)$. Để kiểm tra, $D_1 = x$ và $D_2 = x^6 - x^5$.
2. $D_1 = 1$. Định thức con của các hàng $1, 2$ và các cột $2, 3$ là $\det \begin{bmatrix} 1 & 0 \\ x & 1 \end{bmatrix} = 1$, nên $D_2 = 1$. Khai triển theo hàng $1$ cho $D_3 = x \cdot x^2 - 1 \cdot (0 - 1) = x^3 + 1$. Dạng Smith là $\operatorname{diag}(1, 1, x^3 + 1)$.
:::

::: solution exr:rcf-similar-pairs
Cả bốn đều có $\chi = (x - 1)^2$. $B = I$ có các nhân tử bất biến $x - 1, x - 1$. $A$, $C$ và $D$ không phải là ma trận vô hướng, nên $m = (x - 1)^2 = \chi$, và mỗi ma trận có một nhân tử bất biến là $(x - 1)^2$. Vậy $A$, $C$ và $D$ đồng dạng với nhau, và không ma trận nào trong số đó đồng dạng với $B$.
:::

::: solution exr:rcf-dictionary
1. Có $v \neq 0$ trong $V_T$ với $(x - \lambda) \cdot v = 0$.
2. $V_T$ là tổng trực tiếp của các môđun con $W_1$ và $W_2$.
3. Một lũy thừa $x^k$ nào đó triệt tiêu mọi phần tử của $V_T$.
4. $S$ là một ánh xạ môđun $V_T \to V_T$ (phần 2 của @prop:rcf-dictionary).
:::

::: solution exr:rcf-min-char
Cỡ là $1 + 2 + 3 = 6$. $\chi_A = (x + 1)^3 (x - 2)^3$ và $m_A = (x + 1)(x - 2)^2$. Các ước sơ cấp là $x + 1$ ba lần, $x - 2$ và $(x - 2)^2$. Dạng Jordan là $J_1(-1) \oplus J_1(-1) \oplus J_1(-1) \oplus J_1(2) \oplus J_2(2)$.
:::

::: solution exr:rcf-count-classes
1. Hai. Vì $x^2 + 1$ bất khả quy trên $\mathbb{Q}$, các danh sách là đa thức duy nhất $(x^2 + 1)^2$, với dạng chính tắc $C(x^4 + 2x^2 + 1)$ (ma trận $B$ ở phần mở đầu), và $x^2 + 1, x^2 + 1$, với dạng chính tắc $C(x^2 + 1) \oplus C(x^2 + 1)$ (ma trận $A$).
2. Bốn. Các ước sơ cấp ứng với $x$ là $x^2$ hoặc $x, x$, và ứng với $x - 1$ là $(x - 1)^2$ hoặc $x - 1, x - 1$. Bốn danh sách nhân tử bất biến là $x^2 (x - 1)^2$; $x$ và $x(x - 1)^2$; $x - 1$ và $x^2 (x - 1)$; và $x(x - 1)$ hai lần.
:::

::: solution exr:rcf-compute-similar
1. Cả ba đều có $\chi = x^4 - 2x^3 - x^2 + 4x - 2 = (x - 1)^2 (x^2 - 2)$.
2. $A$ và $B$ có các nhân tử bất biến $x - 1$ và $x^3 - x^2 - 2x + 2 = (x - 1)(x^2 - 2)$. $C$ có một nhân tử bất biến là $\chi$, nên nó xyclic. Vậy $A \sim B$, và $C$ không đồng dạng với ma trận nào trong hai ma trận kia.
3. $x^2 - 2$ không có nghiệm hữu tỉ, nên $\chi$ không tách thành các nhân tử bậc nhất trên $\mathbb{Q}$. Trên $\mathbb{R}$ đúng các cặp đó đồng dạng, theo @thm:rcf-field-independent. Các dạng Jordan trên $\mathbb{R}$ là $\operatorname{diag}(1, 1, \sqrt{2}, -\sqrt{2})$ cho $A$ và $B$, và $J_2(1) \oplus \operatorname{diag}(\sqrt{2}, -\sqrt{2})$ cho $C$.
:::

::: solution exr:rcf-lean
Viết lại bằng công thức $\chi_M = x^2 - (\operatorname{tr} M) x + \det M$ cho một ma trận cỡ $2 \times 2$, rồi tính vết và định thức:

```lean
open Polynomial Matrix

example (a₀ a₁ : ℚ) :
    (!![0, -a₀; 1, -a₁] : Matrix (Fin 2) (Fin 2) ℚ).charpoly = X ^ 2 + C a₁ * X + C a₀ := by
  rw [Matrix.charpoly_fin_two]
  simp [Matrix.trace_fin_two, Matrix.det_fin_two]
```

Vết là $-a_1$ và định thức là $0 \cdot (-a_1) - (-a_0) \cdot 1 = a_0$.
:::

::: hint exr:rcf-transpose
$xI - A^{\mathsf T} = (xI - A)^{\mathsf T}$. Nếu $P(xI - A)Q = D$ là ma trận chéo, hãy chuyển vị đẳng thức này. Chuyển vị của một ma trận sơ cấp là ma trận sơ cấp, và $D^{\mathsf T} = D$.
:::

::: hint exr:rcf-f2-classes
Đếm các danh sách nhân tử bất biến trên $\mathbb{F}_2$ có tổng các bậc bằng $3$. Một nhân tử bậc $3$: $8$ đa thức bậc ba chuẩn hóa. Một nhân tử $d_1$ bậc $1$ chia hết $d_2$ bậc $2$: $2 \cdot 2 = 4$. Ba nhân tử bằng nhau bậc $1$: $2$.
:::

::: hint exr:rcf-commutant
Cho $v$ xyclic. Khi đó $Sv = p(T)v$ với một $p$ nào đó. Chứng tỏ rằng $S T^k v = p(T) T^k v$ với mọi $k$. Với phần thứ hai, lấy $T = I$ trên $F^2$.
:::

::: hint exr:rcf-max-vector
Phân tích $m_T = q_1^{e_1} \cdots q_r^{e_r}$. Vì $(m_T / q_j)(T) \neq 0$, có một $u_j$ với $(m_T / q_j)(T) u_j \neq 0$. Chứng tỏ rằng $w_j = (m_T / q_j^{e_j})(T) u_j$ có $m_{T, w_j} = q_j^{e_j}$. Sau đó chứng tỏ rằng $w = w_1 + \dots + w_r$ có $m_{T,w} = m_T$, nhờ @lem:minp-coprime-kernels.
:::

::: hint exr:rcf-cancellation
Theo @thm:rcf-elementary-form, các ước sơ cấp của một ma trận chéo khối là các ước sơ cấp của các khối, gộp lại. Bỏ các ước sơ cấp của $C$ khỏi cả hai danh sách.
:::

::: hint exr:rcf-frobenius
Sau hai phép chia, $(xI - B)(P_1 - Q_1)(xI - A) = (xI - B)R - S(xI - A)$. Vế phải có bậc nhiều nhất $1$ theo $x$. Vậy $P_1 = Q_1$, và các hệ số của $x$ và $1$ cho $R = S$ và $BS = SA$. Với một đa thức ma trận $W(x) = \sum_k W_k x^k$, cho $W_\ell(B) = \sum_k B^k W_k$; khi đó $S = P_\ell(B)$. Làm tương tự cho $P(x)^{-1}$, với $A$ và $B$ đổi vai trò, để có $S'$. Lấy giá trị tại $B$ của $I = P(x) P(x)^{-1}$, và dùng $B^k S = S A^k$, để có $S S' = I$.
:::

::: hint exr:rcf-smith-integers
1. Trừ $3$ lần hàng $1$ khỏi hàng $2$, rồi $2$ lần cột $1$ khỏi cột $2$, và đổi một dấu: $\operatorname{diag}(2, 4)$. Các ước chung lớn nhất là $D_1 = 2$ và $D_2 = |\det M| = 8$.
2. Nếu $PMQ = D$ với $P$ và $Q$ khả nghịch trên $\mathbb{Z}$, thì $v \mapsto Pv$ ánh xạ $M \mathbb{Z}^2$ lên $D \mathbb{Z}^2 = 2\mathbb{Z} \oplus 4\mathbb{Z}$, như trong chứng minh của @thm:rcf-rational-form.
:::
