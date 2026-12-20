---
title: Môđun của một toán tử
source: content/A4-rings/10-canonical-forms/01-canf-module.md
source_hash: "197a7374"
translator: agent
reviewed_by: ""
---

Cho $V$ là một không gian vectơ có số chiều hữu hạn $n$ trên một trường $F$, và $T$ là một toán tử trên $V$. Chương 8 đã biến $V$ thành một môđun trên $F[x]$ (@ex:modh-examples). Ta nhắc lại định nghĩa, rồi liệt kê những gì Chương 8 và 9 nói về môđun này.

::: definition def:canf-module-of-operator (Môđun của một toán tử)
[[module-of-operator|Môđun của toán tử]] $T$ là $F[x]$-môđun $V_T$ có các phần tử là các vectơ của $V$, phép cộng của $V$, và phép nhân
$$ f \cdot v = f(T)\,v \qquad (f \in F[x],\ v \in V) . $$
Với một ma trận $A$ cỡ $n \times n$ trên $F$, $V_A$ là môđun $V_T$ của $T(v) = Av$ trên $F^n$.
:::

::: lean def:canf-module-of-operator
:::

Các hằng số của $F[x]$ tác động như các vô hướng của $V$, nên một cơ sở của $V$ trên $F$ sinh ra $V_T$ trên $F[x]$. Vậy $V_T$ hữu hạn sinh. Môđun $V_T$ cũng ghi nhớ $T$, vì $x \cdot v = Tv$. Theo @ex:modh-homomorphisms, $V_A \cong V_B$ khi và chỉ khi $A$ và $B$ đồng dạng. Vậy các lớp ma trận sai khác đồng dạng chính là các lớp môđun $V_A$ sai khác đẳng cấu.

::: proposition prop:canf-submodules-invariant (Môđun con và môđun con cyclic)
Cho $T$ là một toán tử trên $V$, với $\dim V = n$.

1. Các môđun con của $V_T$ là các không gian con $T$-bất biến của $V$.
2. Môđun con cyclic $F[x]\,v$ của $V_T$ là không gian con cyclic $Z(v) = \operatorname{span}(v, Tv, T^2 v, \dots)$ của A2.
3. Mọi phần tử của $V_T$ là phần tử xoắn. Vậy $V_T$ là một môđun xoắn hữu hạn sinh trên $F[x]$, và hạng của nó là $0$.
:::

::: proof
1. Một môđun con là một nhóm con đóng với phép nhân với mỗi $f \in F[x]$. Đóng với các hằng số nghĩa là một không gian con, và đóng với $x$ nghĩa là $T$-bất biến. Khi đó nó đóng với mọi đa thức $f$, vì $f(T)$ là một tổ hợp của các lũy thừa của $T$.
2. $F[x]\,v = \{ f(T) v : f \in F[x] \}$, và đây là không gian sinh bởi các vectơ $T^k v$.
3. $n + 1$ vectơ $v, Tv, \dots, T^n v$ phụ thuộc, nên $\sum_{k=0}^{n} c_k T^k v = 0$ với một $c_k \neq 0$ nào đó. Khi đó $f = \sum c_k x^k$ là một đa thức khác không với $f \cdot v = 0$. Một môđun xoắn có hạng $0$, theo tính duy nhất của hạng trong @thm:snf-uniqueness.
:::

::: lean prop:canf-submodules-invariant
:::

Chứng minh của phần 3 không dùng định lý Cayley-Hamilton. @sec:canf-cayley-hamilton chứng minh lại định lý đó từ định lý cấu trúc, nên nó không được xuất hiện trong số các công cụ.

Linh hóa tử của một môđun là iđêan gồm các phần tử của vành triệt tiêu mọi phần tử (@sec:modh-torsion). Với $V_T$, đó là một người bạn cũ.

::: proposition prop:canf-annihilator-minpoly (Linh hóa tử là đa thức tối tiểu)
$\operatorname{Ann}(V_T) = (m_T)$, trong đó $m_T$ là đa thức tối tiểu của $T$. Với $v \in V$, $\operatorname{Ann}(v) = (m_{T,v})$.
:::

::: proof
Một đa thức $f$ nằm trong $\operatorname{Ann}(V_T)$ khi và chỉ khi $f(T) v = 0$ với mọi $v$, tức là khi $f(T) = 0$. Theo @thm:minp-minimal-polynomial, các $f$ này là các bội của $m_T$. Tương tự, $f \cdot v = 0$ khi và chỉ khi $m_{T,v} \mid f$.
:::

::: lean prop:canf-annihilator-minpoly
:::

Vậy đa thức tối tiểu của A2 là linh hóa tử của Chương 8, và đa thức tối tiểu của một vectơ là linh hóa tử của một phần tử. Theo @prop:modh-cyclic, môđun con cyclic $F[x]\,v$ đẳng cấu với $F[x]/(m_{T,v})$. Số chiều của $F[x]/(f)$ trên $F$ là $\deg f$, theo phép chia có dư. Vậy $\dim Z(v) = \deg m_{T,v}$, như trong @thm:rcf-cyclic-companion.

::: example ex:canf-module (Một vectơ cyclic và một vectơ không cyclic)
Cho
$$ A = \begin{pmatrix} 0 & 0 & 1 \\ -2 & 3 & 0 \\ -2 & 2 & 1 \end{pmatrix} $$
là ma trận của @fig:canf-opening, tác động trên $\mathbb{Q}^3$.

1. Với $v = e_3$, $Av = (1, 0, 1)$ và $A^2 v = (1, -2, -1)$. Ba vectơ này độc lập: định thức của ma trận có các cột này là $-2$. Vậy $Z(e_3) = \mathbb{Q}^3$, và $e_3$ sinh ra $V_A$. Khi đó $V_A \cong \mathbb{Q}[x]/(m_{A,e_3})$ là một môđun cyclic. Vectơ tiếp theo là $A^3 v = (-1, -8, -7) = 4A^2 v - 5Av + 2v$, nên $m_{A,e_3} = x^3 - 4x^2 + 5x - 2 = (x - 1)^2 (x - 2)$.
2. Với $u = e_1$, $Au = (0, -2, -2)$ và $A^2 u = (-2, -6, -6) = 3Au - 2u$. Vậy $m_{A,e_1} = x^2 - 3x + 2 = (x - 1)(x - 2)$, và $Z(e_1)$ là một mặt phẳng. Nó là một môđun con của $V_A$ đẳng cấu với $\mathbb{Q}[x]/((x - 1)(x - 2))$.

Vì $V_A$ cyclic với linh hóa tử $((x - 1)^2(x - 2))$, nên $m_A = (x - 1)^2 (x - 2)$. @fig:canf-cyclic-vectors vẽ hai dãy này.
:::

::: figure fig:canf-cyclic-vectors {fig=a4-canf-cyclic-vectors width=0.95}
Các vectơ $v$, $Av$ và $A^2 v$ với ma trận $A$ của @ex:canf-module. Bên trái: $u = e_1$, có ba vectơ nằm trên một mặt phẳng, không gian con cyclic $Z(e_1)$. Bên phải: $v = e_3$, có ba vectơ sinh ra $\mathbb{Q}^3$. Trong cơ sở $v, Av, A^2 v$, ma trận của $A$ là ma trận đồng hành của $(x - 1)^2(x - 2)$.
:::

::: check chk:canf-module
1. Cho $A = \operatorname{diag}(1, 2)$. $V_A$ có cyclic không? Tìm $\operatorname{Ann}(V_A)$ và $\operatorname{Ann}(e_1)$.
2. Cho $A = I_2$. Chứng minh rằng $V_A \cong F[x]/(x - 1) \oplus F[x]/(x - 1)$, và $V_A$ không cyclic.
3. Những không gian con nào của $\mathbb{R}^2$ là môđun con của $V_A$ với $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$?
:::
