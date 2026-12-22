---
title: Bài tập
source: content/A2-advanced-linear-algebra/10-forms/exercises.md
source_hash: "a659f328"
translator: agent
reviewed_by: ""
---

::: exercise exr:form-matrix-change {level=1}
Cho $B(x, y) = x_1y_1 + 3x_1y_2 + x_2y_1 + 2x_2y_2$ trên $\mathbb{R}^2$. Tìm ma trận $A$ của $B$ trong cơ sở chuẩn, và trong cơ sở $w_1 = (1, 1)$, $w_2 = (1, -1)$. $B$ có không suy biến không? Viết $B$ thành tổng của một dạng đối xứng và một dạng thay phiên.
:::

::: exercise exr:form-diagonalize {level=1}
Dùng phép khử đối xứng để tìm một cơ sở trực giao và ma trận chéo cho mỗi dạng toàn phương trên $\mathbb{Q}^3$. Cho biết ký số của mỗi dạng khi xem nó là một dạng thực.

1. $Q(x) = x_1^2 + 2x_1x_2 + 2x_2^2 + 4x_2x_3 + 5x_3^2$
2. $Q(x) = x_1x_2 + x_2x_3 + x_1x_3$
:::

::: exercise exr:form-classify {level=1}
Gọi tên mỗi đường cong hay mặt sau.

1. $x^2 - 4xy + 4y^2 = 1$ trong $\mathbb{R}^2$
2. $x^2 + 4xy + y^2 = 1$ trong $\mathbb{R}^2$
3. $x^2 + 2xy + y^2 + z^2 = 1$ trong $\mathbb{R}^3$
4. $xy + yz + zx = 1$ trong $\mathbb{R}^3$
:::

::: exercise exr:form-mixed-hessian {level=1}
Phân loại điểm tới hạn tại gốc tọa độ của $f(x, y) = x^2 + 3xy + y^2$ và của $g(x, y) = x^2 - xy + y^2$. Cả hai đều có hệ số dương của $x^2$ và $y^2$. Vì sao điều này không đủ để kết luận?
:::

::: exercise exr:form-hermitian-2 {level=1}
Tìm ký số của các dạng Hermite trên $\mathbb{C}^2$ có ma trận $\begin{pmatrix} 2 & 1 + i \\ 1 - i & 1 \end{pmatrix}$ và $\begin{pmatrix} 0 & i \\ -i & 0 \end{pmatrix}$. Dạng nào suy biến?
:::

::: exercise exr:form-perp-dim {level=2 lean=true}
Cho $B$ là một dạng đối xứng hay thay phiên không suy biến trên một không gian $V$ hữu hạn chiều, và cho $W$ là một không gian con. Chứng minh rằng $\dim W + \dim W^\perp = \dim V$ và $(W^\perp)^\perp = W$. Chứng tỏ rằng $V = W \oplus W^\perp$ đúng khi $B$ thu hẹp trên $W$ không suy biến.
:::

::: lean exr:form-perp-dim
:::

::: exercise exr:form-quadratic-polynomial {level=2}
Chứng minh rằng một ánh xạ $Q : F^n \to F$ là một dạng toàn phương theo nghĩa của @def:form-quadratic-field đúng khi $Q(x) = \sum_{i \le j} c_{ij}x_ix_j$ với các số $c_{ij}$ nào đó trong $F$. Chứng minh của bạn cũng phải đúng trong đặc số 2. Biểu diễn $c_{ij}$ qua $Q$ và $B_Q$.
:::

::: exercise exr:form-two-squares {level=2}
Cho $p$ là một số nguyên tố lẻ. Chứng tỏ rằng tập các bình phương $a^2$ trong $\mathbb{F}_p$ có $(p + 1)/2$ phần tử. Suy ra rằng với mọi $c$ trong $\mathbb{F}_p$ có $a$ và $b$ với $a^2 + b^2 = c$. Điều này có còn đúng trong $\mathbb{F}_2$ không?
:::

::: exercise exr:form-jacobi-minors {level=2}
Cho $A$ là một ma trận đối xứng thực $n \times n$ có các định thức con chính góc $D_1, \dots, D_n$ đều khác không, và đặt $D_0 = 1$. Chứng tỏ rằng @alg:form-inertia không cần sửa và các phần tử trụ của nó là $d_k = D_k/D_{k-1}$. Suy ra rằng $n_-$ là số lần đổi dấu trong $D_0, D_1, \dots, D_n$. Dùng điều này để tìm ký số của $\begin{pmatrix} 2 & 1 & 0 \\ 1 & -1 & 1 \\ 0 & 1 & 3 \end{pmatrix}$.
:::

::: exercise exr:form-parabola {level=2}
Xét đường cônic $x^2 - 2xy + y^2 - 2x - 2y = 0$. Chứng tỏ rằng nó không có tâm, tức là $Ax_0 = -b$ không có nghiệm. Sau đó dùng các tọa độ $u = (x - y)/\sqrt2$ và $v = (x + y)/\sqrt2$ để chứng tỏ rằng nó là một parabol. Tổng quát hơn, chứng tỏ rằng một đường cônic có ma trận $A$ với ký số $(1, 0)$ và không có tâm là một parabol.
:::

::: exercise exr:form-symplectic-4 {level=2 compute=true}
Cho $B$ là dạng thay phiên trên $F^4$ có ma trận $A = \begin{pmatrix} 0 & 1 & 0 & 1 \\ -1 & 0 & 1 & 0 \\ 0 & -1 & 0 & 1 \\ -1 & 0 & -1 & 0 \end{pmatrix}$. Tìm một cơ sở symplectic bằng @alg:form-symplectic-basis với $F = \mathbb{Q}$ và với $F = \mathbb{F}_2$, và kiểm tra cả hai bằng `SymplecticBasis`. Tính Pfaffian, và giải thích vì sao hạng bằng 4 trên $\mathbb{Q}$ nhưng bằng 2 trên $\mathbb{F}_2$.
:::

::: exercise exr:form-count-conic {level=2 compute=true}
Viết một chương trình đếm số nghiệm của $x^2 + y^2 = 1$ và của $x^2 + y^2 = 0$ trong $\mathbb{F}_p^2$ với các số nguyên tố lẻ $p < 100$. So sánh số đếm thứ nhất với $p - (-1)^{(p-1)/2}$, và giải thích số đếm thứ hai bằng các đường thẳng đẳng hướng của @fig:form-finite-conic.
:::

::: exercise exr:form-signature-stable {level=3}
Cho $A$ là một ma trận đối xứng thực $n \times n$ với $\det A \neq 0$. Chứng minh rằng có một $\varepsilon > 0$ sao cho mọi ma trận đối xứng thực $A'$ với $\lVert A' - A \rVert < \varepsilon$ có cùng ký số với $A$. Chỉ ra bằng một ví dụ rằng điều này không đúng khi $\det A = 0$.
:::

::: exercise exr:form-odd-skew {level=3 lean=true}
Cho $F$ là một trường với $1 + 1 \neq 0$, và cho $A$ là một ma trận $n \times n$ trên $F$ với $A^{\mathsf T} = -A$ và $n$ lẻ. Chứng minh rằng $\det A = 0$ mà không dùng @thm:form-symplectic-basis. Chỉ ra rằng khẳng định này không đúng trên $\mathbb{F}_2$, và giải thích vì sao @thm:form-symplectic-basis vẫn cho $\det A = 0$ ở đó với $A$ thay phiên.
:::

::: lean exr:form-odd-skew
:::

::: exercise exr:form-trace-signature {level=3}
Trên các ma trận thực $n \times n$, cho $B(X, Y) = \operatorname{tr}(XY)$. Chứng tỏ rằng $B$ đối xứng và không suy biến, và ký số của nó là $(n(n + 1)/2, n(n - 1)/2)$. So sánh với dạng $\operatorname{tr}(X^{\mathsf T}Y)$.
:::

::: exercise exr:form-hermitian-real-part {level=3}
Cho $H$ là một dạng Hermite có ký số $(n_+, n_-)$ trên một không gian phức $V$ có số chiều $n$, và cho $S = \operatorname{Re}H$ và $\omega = \operatorname{Im}H$ là các dạng trên $V$ xem như một không gian thực. Chứng minh rằng $S$ có ký số $(2n_+, 2n_-)$, rằng $\omega$ thay phiên, và rằng $\omega$ không suy biến đúng khi $H$ không suy biến.
:::

::: exercise exr:form-witt-cancellation {level=4 source=witt1937}
Cho $F$ là một trường với $1 + 1 \neq 0$. Với một dạng toàn phương không suy biến $Q$ trên $V$ và một vectơ $v$ với $Q(v) \neq 0$, phép phản xạ là $s_v(x) = x - \frac{2B(v, x)}{Q(v)}v$. Chứng tỏ rằng $s_v$ giữ nguyên $Q$. Sau đó chứng minh định lý giản ước Witt: nếu $Q_1 \perp Q$ tương đương với $Q_2 \perp Q$, và ba dạng $Q_1$, $Q_2$ và $Q$ đều không suy biến, thì $Q_1$ tương đương với $Q_2$. Ở đây $\perp$ là tổng của các dạng trên một tổng trực tiếp các không gian, với hai phần trực giao với nhau.
:::

::: exercise exr:form-finite-field {level=4 source=serre1973}
Cho $q$ lẻ và cho $F$ là trường có $q$ phần tử. Chứng minh rằng hai dạng toàn phương không suy biến trên $F^n$ tương đương đúng khi các định thức của chúng sai khác một thừa số là bình phương khác không. Vậy với mỗi $n \ge 1$ có đúng hai lớp.
:::
