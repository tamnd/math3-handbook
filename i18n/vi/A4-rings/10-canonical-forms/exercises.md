---
title: Bài tập
source: content/A4-rings/10-canonical-forms/exercises.md
source_hash: "3b5a4d97"
translator: agent
reviewed_by: ""
---

::: exercise exr:canf-rational-from-factors {level=1}
Một ma trận $A$ trên $\mathbb{Q}$ có các nhân tử bất biến $x + 1$, $(x + 1)(x - 2)$ và $(x + 1)(x - 2)^2$. Tìm cỡ của nó, $\chi_A$ và $m_A$, và viết ra dạng chính tắc hữu tỉ của nó.
:::

::: exercise exr:canf-jordan-from-divisors {level=1}
Một ma trận $A$ trên $\mathbb{C}$ có các ước sơ cấp $(x - 1)^3$, $x - 1$, $(x + 2)^2$, $x + 2$ và $x - i$. Viết ra dạng Jordan và các nhân tử bất biến của nó, và tìm $\chi_A$ và $m_A$.
:::

::: exercise exr:canf-similar-three {level=1}
Hai ma trận nào trong các ma trận sau trên $\mathbb{Q}$ đồng dạng? Dùng các nhân tử bất biến.
$$ A = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix}, \quad B = \begin{pmatrix} 2 & 0 & 1 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix}, \quad C = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 2 & 1 \\ 0 & 0 & 2 \end{pmatrix} . $$
:::

::: exercise exr:canf-cayley-check {level=1}
Cho $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$. Tìm $\chi_A$, kiểm tra rằng $\chi_A(A) = 0$, và tìm các nhân tử bất biến của $A$.
:::

::: exercise exr:canf-smith-three {level=2}
Cho
$$ A = \begin{pmatrix} 3 & 1 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & 2 \end{pmatrix} . $$
Đưa $xI - A$ về dạng chuẩn Smith trên $\mathbb{Q}[x]$ bằng các phép biến đổi hàng và cột. Sau đó viết ra dạng chính tắc hữu tỉ và dạng Jordan của $A$.
:::

::: exercise exr:canf-minpoly-from-smith {level=2}
Dạng chuẩn Smith của $xI - A$, với một ma trận $A$ cỡ $6 \times 6$ trên $\mathbb{Q}$, là $\operatorname{diag}(1, 1, 1, x, x(x - 1), x(x - 1)^2)$. Tìm $\chi_A$, $m_A$, dạng Jordan và hạng của $A$. $A$ có chéo hóa được không?
:::

::: exercise exr:canf-nilpotent-classes {level=2}
Liệt kê các lớp đồng dạng của các ma trận lũy linh cỡ $3 \times 3$, kèm các nhân tử bất biến và hạng của $N$ và $N^2$ cho mỗi lớp. Có bao nhiêu lớp ma trận lũy linh cỡ $5 \times 5$?
:::

::: exercise exr:canf-transpose {level=2}
Chứng minh rằng mỗi ma trận vuông $A$ trên một trường đồng dạng với ma trận chuyển vị $A^{\mathsf T}$ của nó, bằng @thm:canf-similarity. So sánh chứng minh của bạn với @exr:rcf-transpose.
:::

::: exercise exr:canf-f2-classes {level=2}
Liệt kê các lớp đồng dạng của các ma trận cỡ $2 \times 2$ trên trường có $2$ phần tử, với một ma trận trong mỗi lớp và kích thước của lớp. Lớp nào trong số đó là lớp liên hợp của $\mathrm{GL}_2$? So sánh với các lớp liên hợp của nhóm đối xứng $S_3$.
:::

::: exercise exr:canf-diagonalizable {level=2}
Quyết định ma trận nào sau đây chéo hóa được trên $\mathbb{Q}$, trên $\mathbb{R}$ và trên $\mathbb{C}$.

1. $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$.
2. $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
3. Một ma trận $A$ với $A^3 = A$.
4. Ma trận của hoán vị vòng $e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$ của $F^3$.

Với phần 3, điều gì thay đổi trên trường có $2$ phần tử?
:::

::: exercise exr:canf-presentation-dimension {level=3}
Bài tập này chứng minh bao hàm thứ hai của @thm:canf-presentation bằng cách đếm số chiều.

1. Đặt $K = (xI - A)F[x]^n$. Chứng minh rằng các lớp của các cột hằng sinh ra $F[x]^n / K$ trên $F$, nên số chiều của nó không quá $n$.
2. Suy ra toàn cấu $F[x]^n / K \to V_A$ cảm sinh bởi $\varepsilon$ là một đẳng cấu.
3. Tìm số chiều của $F[x]^n / K$ theo cách thứ hai, từ dạng chuẩn Smith của $xI - A$ và bậc của $\det(xI - A)$.
:::

::: exercise exr:canf-real-similar {level=3}
Chứng minh phần 2 của @prop:canf-field-extension cho $F = \mathbb{R}$ và $E = \mathbb{C}$ mà không dùng nhân tử bất biến. Cho $AS = SB$ với $S = U + iV$ khả nghịch và $U$, $V$ thực. Chứng minh rằng $A(U + tV) = (U + tV)B$ với mọi $t$ thực. Sau đó chứng minh rằng $\det(U + tV)$ là một đa thức theo $t$ khác $0$, và tìm một $t$ thực sao cho $U + tV$ khả nghịch.
:::

::: exercise exr:canf-classes-three {level=3}
Cho $F$ là một trường hữu hạn có $q$ phần tử. Chứng minh rằng có $q^3 + q^2 + q$ lớp đồng dạng của các ma trận cỡ $3 \times 3$ trên $F$, và $\mathrm{GL}_3(F)$ có $q^3 - q$ lớp liên hợp. Kiểm tra số đếm thứ nhất với @exr:rcf-f2-classes.
:::

::: exercise exr:canf-commuting {level=3}
Cho $A$ là một ma trận cỡ $n \times n$ trên $F$.

1. Chứng minh rằng một ma trận $S$ cỡ $n \times n$ giao hoán với $A$ khi và chỉ khi $v \mapsto Sv$ là một đồng cấu $F[x]$-môđun $V_A \to V_A$.
2. Cho $V_A$ cyclic, $V_A \cong F[x]/(d)$. Chứng minh rằng mỗi đồng cấu $F[x]/(d) \to F[x]/(d)$ là phép nhân với một lớp $\bar g$ nào đó. Suy ra các ma trận giao hoán với $A$ là các đa thức $g(A)$, và chúng tạo thành một không gian có số chiều $n$.
3. Với $A$ tổng quát có các nhân tử bất biến $d_1, \dots, d_s$, chứng minh rằng các ma trận giao hoán với $A$ tạo thành một không gian có số chiều $\sum_{i, j} \deg \gcd(d_i, d_j)$. Dùng sự kiện $\operatorname{Hom}(F[x]/(a), F[x]/(b)) \cong F[x]/(\gcd(a, b))$, như với các nhóm cyclic trong @prop:modh-hom-cyclic.
:::

::: exercise exr:canf-weierstrass {level=4 source=weierstrass1868}
Weierstrass phân loại các cặp dạng toàn phương, tức là các chùm $xB - A$ gồm các ma trận đối xứng, theo các ước sơ cấp của $xB - A$ trên $F[x]$ [@weierstrass1868]. Hai chùm $xB - A$ và $xB' - A'$ gồm các ma trận cỡ $n \times n$ trên $F$ là *tương đương chặt* nếu $P(xB - A)Q = xB' - A'$ với các ma trận hằng khả nghịch $P$ và $Q$.

1. Cho $B$ và $B'$ khả nghịch. Chứng minh rằng $xB - A$ tương đương chặt với $xI - B^{-1}A$.
2. Chứng minh định lý của Weierstrass cho các chùm như vậy: $xB - A$ và $xB' - A'$ tương đương chặt khi và chỉ khi chúng có cùng dạng chuẩn Smith trên $F[x]$.
3. Tìm tên mà bài báo đặt cho các ước sơ cấp, và điều kiện trên định thức của chùm mà bài báo cần thay cho “$B$ khả nghịch”.
:::

::: exercise exr:canf-frobenius {level=4 source=frobenius1879}
Frobenius đọc các nhân tử bất biến của $xI - A$ từ các ước chung lớn nhất của các định thức con của nó [@frobenius1879]. Nhân tử cuối cho đa thức tối tiểu. Cho $\Delta_{n-1}$ là ước chung lớn nhất đơn khởi của các định thức con cỡ $(n - 1) \times (n - 1)$ của $xI - A$.

1. Chứng minh rằng $m_A = \chi_A / \Delta_{n-1}$, bằng @prop:snf-minors và @thm:canf-cayley-hamilton.
2. Các phần tử của ma trận phụ hợp $\operatorname{adj}(xI - A)$ là các định thức con này, sai khác dấu. Vậy $\operatorname{adj}(xI - A) = \Delta_{n-1} C(x)$ với một ma trận $C(x)$ trên $F[x]$. Chứng minh rằng $(xI - A) C(x) = m_A(x) I$.
3. Kiểm tra cả hai phần cho ma trận $A$ của @ex:canf-ranks.
:::

::: exercise exr:canf-compute {level=2 compute=true}
Dùng gói `examples/A4/canonical`.

1. Tìm các nhân tử bất biến và dạng chính tắc hữu tỉ của ma trận $A$ của @ex:canf-ranks, và của $A + A^{\mathsf T}$.
2. Dựng $J = J_3(1) \oplus J_2(1) \oplus J_1(-2)$, và che nó thành $SJS^{-1}$ với một ma trận nguyên khả nghịch ngẫu nhiên $S$. Kiểm tra rằng `Jordan` tìm lại được các khối của $J$.
3. Lấy $10^4$ ma trận ngẫu nhiên cỡ $3 \times 3$ với các phần tử từ $-2$ đến $2$. Đếm số lần $V_A$ cyclic, tức là số lần $A$ có một nhân tử bất biến, và số lần `Jordan` báo rằng $\chi_A$ tách trên $\mathbb{Q}$.
:::

## Cùng trao đổi

- A2 đã cho ba chứng minh: một cho dạng hữu tỉ, một cho dạng Jordan và một cho Cayley-Hamilton. Chương này cho một định lý và đọc ra cả ba từ nó. Thảo luận với một người bạn xem mỗi cách tiếp cận dạy điều gì mà cách kia che khuất.
- Dạng Jordan cần các giá trị riêng, còn dạng hữu tỉ thì không. Trao đổi với một người bạn xem bạn sẽ tính dạng nào bằng số học chính xác, và dạng nào bằng dấu phẩy động, nơi một thay đổi nhỏ của $A$ có thể thay đổi các khối.
- Một dự án nhỏ: với $q = 2, 3, 5$, liệt kê mọi ma trận cỡ $2 \times 2$ trên trường có $q$ phần tử, xếp chúng vào các lớp theo các nhân tử bất biến, và so sánh kích thước các lớp với @prop:canf-classes-gl2.
