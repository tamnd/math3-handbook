---
title: Cayley-Hamilton và đa thức tối tiểu
source: content/A4-rings/10-canonical-forms/06-canf-cayley-hamilton.md
source_hash: "bd6e6eec"
translator: agent
reviewed_by: ""
---

Hai đa thức của A2, Chương 5, được đọc ra từ các nhân tử bất biến. Đa thức đặc trưng là tích của chúng, và đa thức tối tiểu là nhân tử cuối. Định lý Cayley-Hamilton suy ra ngay.

::: theorem thm:canf-cayley-hamilton (Cayley-Hamilton từ các nhân tử bất biến)
Cho $A$ là một ma trận cỡ $n \times n$ trên một trường $F$, với các nhân tử bất biến $d_1 \mid \dots \mid d_s$. Khi đó

1. $\chi_A = d_1 d_2 \cdots d_s$;
2. $m_A = d_s$;
3. $\chi_A(A) = 0$.
:::

::: proof
1. Cho $P(xI - A)Q = \operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ với $P$ và $Q$ khả nghịch trên $F[x]$. Định thức của $P$ và $Q$ là các phần tử khả nghịch của $F[x]$, tức là các hằng số khác không. Vậy $\chi_A = \det(xI - A)$ bằng một hằng số khác không nhân $d_1 \cdots d_s$. Cả hai đa thức đều đơn khởi, nên hằng số đó là $1$.

2. Theo @prop:canf-annihilator-minpoly, $\operatorname{Ann}(V_A) = (m_A)$. Theo @thm:canf-rational, $V_A$ là một môđun xoắn với các nhân tử bất biến $d_1, \dots, d_s$, nên $\operatorname{Ann}(V_A) = (d_s)$ theo @prop:snf-annihilator. Hai phần tử sinh đơn khởi của cùng một iđêan thì bằng nhau, nên $m_A = d_s$.

3. Theo phần 1 và 2, $m_A$ chia hết $\chi_A$. Vì $m_A(A) = 0$, nên cũng có $\chi_A(A) = 0$.
:::

Đây là định lý Cayley-Hamilton của A2 (@thm:minp-cayley-hamilton). Chứng minh không dùng định thức của một ma trận gồm các ma trận, và không dùng dạng tam giác. Nó dùng định lý cấu trúc, và sự kiện $\det(xI - A)$ là tích các phần tử trên đường chéo của dạng chuẩn Smith. @prop:snf-annihilator cũng cho một phần tử có linh hóa tử $(d_s)$, nên có một vectơ $v$ với $m_{A,v} = m_A$. Đây là vectơ của @exr:rcf-max-vector.

Các nhân tử bất biến cho nhiều hơn hai đa thức đó. Mỗi $d_i$ chia hết $d_s$, và $d_1$ không khả nghịch.

::: corollary cor:canf-char-min (Đa thức đặc trưng và đa thức tối tiểu)
Cho $A$ là một ma trận cỡ $n \times n$ trên $F$, với $s$ nhân tử bất biến. Khi đó
$$ m_A \mid \chi_A \mid m_A^{\,s}, \qquad s \leq n . $$
Vậy $\chi_A$ và $m_A$ có cùng các nhân tử bất khả quy, và $\chi_A = m_A$ khi và chỉ khi $s = 1$, tức là khi $V_A$ cyclic.
:::

::: proof
$m_A = d_s$ là một nhân tử của $\chi_A = d_1 \cdots d_s$. Mỗi $d_i$ chia hết $d_s$, nên tích chia hết $d_s^{\,s}$. Mỗi $d_i$ có bậc ít nhất $1$ và tổng các bậc là $n$, nên $s \leq n$. Một nhân tử bất khả quy của $\chi_A$ chia hết $m_A^{\,s}$, nên nó chia hết $m_A$. Cuối cùng $\chi_A = m_A$ khi và chỉ khi $d_1 \cdots d_{s-1} = 1$, tức là khi $s = 1$. Theo @thm:canf-rational, $s = 1$ nghĩa là $V_A \cong F[x]/(d_1)$, một môđun cyclic.
:::

Phần cuối là phép kiểm tra cyclic của A2 (@cor:rcf-cyclic-test). Các ước sơ cấp của $A$ cũng cho thấy khi nào $A$ chéo hóa được.

::: proposition prop:canf-diagonalizable (Các ma trận chéo hóa được)
Một ma trận $A$ cỡ $n \times n$ trên $F$ chéo hóa được trên $F$ khi và chỉ khi $m_A$ là tích của các nhân tử phân biệt $x - \lambda$ với $\lambda \in F$.
:::

::: proof
Cho $A$ đồng dạng với $\operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Khi đó $V_A \cong \bigoplus_i F[x]/(x - \lambda_i)$, nên các ước sơ cấp của $A$ là các $x - \lambda_i$ (@thm:snf-uniqueness). Số mũ của $x - \lambda$ trong $d_s$ là số mũ lớn nhất trong số các ước sơ cấp là lũy thừa của $x - \lambda$, theo @thm:snf-elementary, phần 2. Vậy mỗi số mũ trong $m_A = d_s$ bằng $1$.

Ngược lại, cho $m_A = (x - \lambda_1) \cdots (x - \lambda_k)$ với các $\lambda_j$ phân biệt. Mỗi ước sơ cấp là một lũy thừa của một nhân tử bất khả quy của một $d_i$ nào đó, và $d_i \mid m_A$. Vậy mỗi ước sơ cấp là một $x - \lambda_j$ nào đó với số mũ $1$. Theo @thm:snf-elementary, $V_A$ là một tổng trực tiếp của các môđun $F[x]/(x - \lambda_j)$, mỗi môđun có số chiều $1$ với $x$ tác động như $\lambda_j$. Lấy một vectơ cơ sở từ mỗi hạng tử, ta được một cơ sở gồm các vectơ riêng.
:::

Đây là @thm:minp-diagonalizable của A2, nay chỉ là thêm một cách đọc các ước sơ cấp. Trong ngôn ngữ dạng Jordan, $A$ chéo hóa được khi và chỉ khi $\chi_A$ tách và mỗi khối Jordan có cỡ $1$.

::: example ex:canf-cayley-hamilton (Đọc ra các đa thức)
1. Ma trận $B$ của @ex:canf-rational có các nhân tử bất biến $x - 1$ và $(x - 1)(x^2 + 1)$. Vậy $\chi_B = (x - 1)^2 (x^2 + 1)$ và $m_B = (x - 1)(x^2 + 1)$. Trên $\mathbb{Q}$ và $\mathbb{R}$, $m_B$ có nhân tử bất khả quy $x^2 + 1$, nên $B$ không chéo hóa được. Trên $\mathbb{C}$, $m_B = (x - 1)(x - i)(x + i)$ có các nghiệm phân biệt, nên $B$ chéo hóa được trên đó.
2. Ma trận $A$ của @ex:canf-module có một nhân tử bất biến duy nhất $(x - 1)^2(x - 2)$. Vậy $\chi_A = m_A$, và $V_A$ cyclic, như $e_3$ đã cho thấy. Nhân tử $(x - 1)^2$ làm cho $A$ không chéo hóa được trên bất kỳ trường nào.
3. Ma trận của @ex:canf-ranks có $s = 2$ và $\chi = (x - 2)^3(x + 1)$, chia hết $m^2 = (x - 2)^4(x + 1)^2$.
:::

::: check chk:canf-cayley-hamilton
1. Một ma trận cỡ $6 \times 6$ có $m_A = (x - 1)^2$. Liệt kê các danh sách nhân tử bất biến có thể có.
2. Một ma trận cỡ $3 \times 3$ có thể có $\chi_A = x^3$ và $m_A = x^3 - x$ không?
3. Dùng @prop:canf-diagonalizable để chứng minh rằng một ma trận với $A^2 = A$ chéo hóa được.
:::
