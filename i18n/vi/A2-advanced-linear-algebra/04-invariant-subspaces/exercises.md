---
title: Bài tập
source: content/A2-advanced-linear-algebra/04-invariant-subspaces/exercises.md
source_hash: "6b8783ba"
translator: agent
reviewed_by: ""
---

::: exercise exr:inv-direct-test {level=1}
Xét xem mỗi tổng sau có trực tiếp không. Nếu không, hãy tìm một vectơ khác không tách được theo hai cách.

1. Các đường thẳng của $\mathbb{R}^3$ qua $(1, 0, 0)$, $(0, 1, 0)$ và $(1, 1, 1)$.
2. Trong $\mathbb{R}^4$, không gian con $U$ gồm các vectơ có $x_1 = x_2$ và không gian con $W = \operatorname{span}((1, 0, 0, 0), (0, 0, 1, 1))$.
3. Trong $\mathcal{P}_2$, các đường thẳng qua $1$, qua $x$ và qua $1 + x + x^2$.
4. Trong không gian các ma trận thực cỡ $2 \times 2$, các ma trận đối xứng và các ma trận có $A^{\mathsf T} = -A$.
:::

::: exercise exr:inv-projection-along {level=1}
1. Tìm ma trận của phép chiếu $\mathbb{R}^2$ lên đường thẳng qua $(1, 2)$ dọc theo đường thẳng qua $(1, -1)$. Kiểm tra rằng $P^2 = P$.
2. Tìm ma trận của phép chiếu $\mathbb{R}^3$ lên mặt phẳng $x + y + z = 0$ dọc theo đường thẳng qua $(1, 0, 0)$.
:::

::: exercise exr:inv-diagonal-invariant {level=1}
Cho $D = \operatorname{diag}(1, 2, 3)$ tác động trên $\mathbb{R}^3$.

1. Chứng tỏ rằng bao tuyến tính của mỗi tập con của $\{e_1, e_2, e_3\}$ bất biến dưới $D$. Có bao nhiêu không gian con như vậy?
2. Tìm mọi đường thẳng bất biến của $D$.
3. Mặt phẳng $x = y$ có bất biến dưới $D$ không?
4. Dùng @lem:inv-restriction-diagonalizable để chứng tỏ rằng $D$ không có không gian con bất biến nào khác ngoài các không gian con của phần 1.
:::

::: exercise exr:inv-check-invariant {level=1}
Cho $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$. Những không gian con nào sau đây bất biến dưới $A$: $\operatorname{span}(e_1)$, $\operatorname{span}(e_2)$, $\operatorname{span}(e_1, e_2)$, $\operatorname{span}(e_3)$, $\operatorname{span}(e_1 + e_3)$? Với mỗi không gian con bất biến, hãy cho ma trận của thu hẹp.
:::

::: exercise exr:inv-rotation {level=2}
Cho $R$ là phép quay của $\mathbb{R}^3$ quanh trục $z$, ký hiệu $L$, một góc $\theta$ với $0 < \theta < \pi$.

1. Chứng tỏ rằng trị riêng thực duy nhất của $R$ là $1$, với không gian riêng $L$.
2. Chứng minh rằng các không gian con bất biến duy nhất của $R$ là $\{0\}$, $L$, mặt phẳng $L^\perp$ và $\mathbb{R}^3$. Với một mặt phẳng $U \neq L^\perp$, hãy xét $U \cap L^\perp$.
3. Điều gì thay đổi khi $\theta = \pi$?
:::

::: exercise exr:inv-derivative {level=2}
Cho $D$ là phép lấy đạo hàm trên $\mathcal{P}_n$. Chứng minh rằng các không gian con bất biến của $D$ là $\{0\}$ và $\mathcal{P}_0, \mathcal{P}_1, \dots, \mathcal{P}_n$. Hãy bắt đầu từ một đa thức có bậc lớn nhất trong một không gian con bất biến $U$.
:::

::: exercise exr:inv-shift {level=2}
Cho $L$ là phép dịch trái $L(a_0, a_1, a_2, \dots) = (a_1, a_2, a_3, \dots)$ trên không gian các dãy số thực.

1. Chứng tỏ rằng mỗi số thực $\lambda$ là một trị riêng của $L$, và tìm các vectơ riêng của nó.
2. Chứng tỏ rằng các dãy có $a_{k+2} = a_{k+1} + a_k$ với mọi $k$ tạo thành một không gian con bất biến $U$ có số chiều $2$.
3. Tìm ma trận của $L|_U$ trong cơ sở $f = (1, 0, 1, 1, 2, \dots)$, $g = (0, 1, 1, 2, 3, \dots)$, và các trị riêng của nó.
:::

::: exercise exr:inv-quotient-matrix {level=2}
1. Cho $A = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 4 & 5 \\ 0 & 6 & 7 \end{bmatrix}$ và $U = \operatorname{span}(e_1)$. Tìm ma trận của $A/U$ trong cơ sở $e_2 + U$, $e_3 + U$, và phân tích đa thức đặc trưng của $A$ thành nhân tử.
2. Cho $A = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$ và $U = \operatorname{span}((1, 1, 1))$. Chứng tỏ rằng $U$ bất biến, tìm ma trận của $A/U$ trong cơ sở $e_2 + U$, $e_3 + U$, và tìm các trị riêng của $A$.
:::

::: exercise exr:inv-projection-eigen {level=2}
Cho $P$ là một phép chiếu trên một không gian $V$ có số chiều $n$.

1. Chứng tỏ rằng mỗi trị riêng của $P$ là $0$ hoặc $1$.
2. Chứng tỏ rằng $P$ chéo hóa được, với một ma trận chéo $\operatorname{diag}(1, \dots, 1, 0, \dots, 0)$.
3. Trên $\mathbb{R}$, chứng tỏ rằng vết của $P$ bằng hạng của nó.
:::

::: exercise exr:inv-compute-oblique {level=2 compute=true}
Cho $U = \operatorname{span}((1, 0, 1, 0), (0, 1, 0, 1))$ và $W = \operatorname{span}((1, 1, 0, 0), (0, 0, 1, -1))$ trong $\mathbb{R}^4$.

1. Dùng @alg:inv-oblique-projection, hoặc hàm `Oblique` của `examples/A2/proj`, để tìm phép chiếu $P$ lên $U$ dọc theo $W$. Kiểm tra rằng $P^2 = P$, rằng $P$ bằng $0$ trên $W$, và rằng vết của $P$ bằng $2$.
2. $P$ có phải là một phép chiếu trực giao không?
3. Thay vectơ thứ hai của $W$ bằng $(0, 0, 1, 1)$. Thuật toán báo gì, và vì sao?
:::

::: exercise exr:inv-lean-kernel {level=2 lean=true}
Cho $S$ và $T$ là các toán tử trên $V$ với $ST = TS$. Chứng minh rằng $\ker T$ và $\operatorname{im} T$ bất biến dưới $S$. Hãy cho một ví dụ về các toán tử $S$ và $T$ trên $\mathbb{R}^2$ không giao hoán và $\ker T$ không bất biến dưới $S$.
:::

::: lean exr:inv-lean-kernel
:::

::: exercise exr:inv-projection-family {level=3}
Cho $P_1, \dots, P_k$ là các toán tử trên $V$ với $P_i P_j = 0$ khi $i \neq j$ và $P_1 + \dots + P_k = I$. Chứng minh rằng mỗi $P_j$ là một phép chiếu, rằng $V = \operatorname{im} P_1 \oplus \dots \oplus \operatorname{im} P_k$, và rằng $P_j$ là phép chiếu lên $\operatorname{im} P_j$ dọc theo tổng của các ảnh còn lại. Đây là chiều đảo của @prop:inv-projection-family, và với $k = 2$ nó là @thm:inv-projection-correspondence.
:::

::: exercise exr:inv-real-odd {level=3}
1. Chứng minh rằng mỗi toán tử trên một không gian thực có số chiều lẻ đều có một vectơ riêng.
2. Cho $A = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$. Tìm một vectơ riêng phức ứng với trị riêng $\omega = e^{2\pi i/3}$, và dùng chứng minh của @prop:inv-real-invariant để tìm một mặt phẳng bất biến của $A$. Đó là mặt phẳng nào?
:::

::: exercise exr:inv-quotient-diagonalizable {level=3}
Cho $T$ chéo hóa được trên một không gian hữu hạn chiều $V$, và cho $U$ bất biến dưới $T$.

1. Chứng minh rằng $U$ có một phần bù $W$ cũng bất biến dưới $T$.
2. Chứng minh rằng $T/U$ chéo hóa được.
3. Chỉ ra bằng một ví dụ rằng cả hai phần đều sai với một toán tử tam giác hóa được nhưng không chéo hóa được.
:::

::: exercise exr:inv-triangularize-3 {level=3}
Cho $A = \begin{bmatrix} 1 & 1 & 0 \\ -1 & 3 & 0 \\ 1 & -1 & 2 \end{bmatrix}$. Chứng tỏ rằng $2$ là trị riêng duy nhất, tìm không gian riêng của nó, và chứng tỏ rằng $A$ không chéo hóa được. Sau đó tìm một $Q$ khả nghịch sao cho $Q^{-1} A Q$ là tam giác trên.
:::

::: exercise exr:inv-commuting-projections {level=3}
Cho $P$ và $Q$ là các phép chiếu trên $V$ với $PQ = QP$. Chứng minh rằng $PQ$ là một phép chiếu có ảnh $\operatorname{im} P \cap \operatorname{im} Q$ và hạt nhân $\ker P + \ker Q$. Chỉ ra bằng một ví dụ trong $\mathbb{R}^2$ rằng $PQ$ không nhất thiết là một phép chiếu khi $PQ \neq QP$.
:::

::: exercise exr:inv-common-eigenvector-family {level=4 source=axler2024}
Cho $\mathcal{F}$ là một tập các toán tử trên một không gian phức $V \neq \{0\}$ hữu hạn chiều, có thể là một tập vô hạn, với $ST = TS$ cho mọi $S, T$ thuộc $\mathcal{F}$. Chứng minh rằng mọi toán tử của $\mathcal{F}$ có một vectơ riêng chung. Suy ra rằng có một cơ sở của $V$ làm cho mọi toán tử đó đều tam giác trên.
:::

::: exercise exr:inv-nilpotent-chain {level=4 source=roman2008}
Cho $S$ là phép dịch của @ex:inv-shift trên $F^n$, và cho $V_j$ là không gian con gồm các vectơ có $n - j$ phần tử đầu bằng $0$, để $\dim V_j = j$. Chứng minh rằng $V_0, V_1, \dots, V_n$ là các không gian con bất biến duy nhất của $S$. Vậy các không gian con bất biến tạo thành một xích, và với hai không gian bất kỳ trong chúng, một không gian chứa không gian kia. Chỉ ra rằng toán tử $\operatorname{diag}(0, 0, 1)$ trên $F^3$ có hai không gian con bất biến mà không không gian nào chứa không gian kia.
:::
