---
title: "Bổ đề Siegel với các cực tiểu liên tiếp"
source: content/T8-diophantine-approximation/07-siegels-lemma/02-dsie-siegel.md
source_hash: "c1609506"
translator: agent
reviewed_by: ""
---

Cận $(NA)^{M/(N-M)}$ của @lem:dgsc-siegel chỉ dùng cỡ của các hệ số. Với hệ của @ex:dgsc-two-equations, cận này là $7.348$, nhưng có một nghiệm cỡ $1$. Các nghiệm nguyên lập thành một dàn, và Chương 1 cho biết các vectơ ngắn của dàn dài bao nhiêu.

Trong mục này, $1 \leq M < N$, và $A$ là một ma trận số nguyên cỡ $M \times N$ có hạng $M$. Đặt $V = \{x \in \mathbb{R}^N : Ax = 0\}$, một không gian có số chiều $N - M$, và đặt $\Lambda = V \cap \mathbb{Z}^N$. Ta dùng độ dài $\lvert x\rvert_2 = (x_1^2 + \dots + x_N^2)^{1/2}$, và một phép đẳng cự $V \to \mathbb{R}^{N-M}$ chuyển khái niệm dàn sang $V$. Nếu các cột của một ma trận $B$ cỡ $N \times r$ là một cơ sở của một dàn trong một không gian $r$ chiều, thì đối thể tích của dàn là $\sqrt{\det(B^{\mathsf T}B)}$.

## Đối thể tích

Các *định thức con* của $A$ là các định thức cỡ $M \times M$ tạo bởi $M$ cột của nó. Không phải tất cả chúng đều bằng không.

::: proposition prop:dsie-kernel-lattice (Dàn các nghiệm) {lean="none: the pinned Mathlib has the covolume of a lattice that spans the space, and no Cauchy-Binet formula"}
Gọi $D$ là ước chung lớn nhất của các định thức con của $A$. Khi đó $\Lambda$ là một dàn trong $V$, và
$$ \operatorname{covol}(\Lambda) = \frac{\sqrt{\det(AA^{\mathsf T})}}D . $$ {#eq:dsie-covolume}
Số $\det(AA^{\mathsf T})$ là tổng các bình phương của các định thức con.
:::

::: proof
Câu cuối là công thức Cauchy-Binet (A2, @cor:wedge-cauchy-binet) cho $A$ và $A^{\mathsf T}$.

Theo @thm:fab-smith (A3), có các ma trận số nguyên $P$ và $Q$ với định thức $\pm1$ sao cho $PAQ = (\Delta \mid 0)$. Ở đây, $\Delta$ là một ma trận chéo cỡ $M \times M$ với các phần tử $d_1, \dots, d_M > 0$. Theo @prop:fab-smith-minors, $d_1 \cdots d_M = D$. Gọi $Q_2$ là ma trận gồm $N - M$ cột cuối của $Q$, và gọi $A'$ là ma trận gồm $M$ hàng đầu của $Q^{-1}$.

*Một cơ sở của $\Lambda$.* Với $x \in \mathbb{Z}^N$, đặt $z = Q^{-1}x \in \mathbb{Z}^N$. Khi đó $PAx = (\Delta \mid 0)z$. Vậy $Ax = 0$ khi và chỉ khi $z_1 = \dots = z_M = 0$, và điều này có nghĩa là $x$ là một tổ hợp nguyên của các cột của $Q_2$. Vì vậy, các cột này là một cơ sở của $\Lambda$. Chúng là $N - M$ vectơ độc lập, nên $\Lambda$ là một dàn trong $V$.

*Hai định thức.* Ta có $A = P^{-1}(\Delta \mid 0)Q^{-1} = P^{-1}\Delta A'$. Do đó
$$ \det(AA^{\mathsf T}) = \det(\Delta)^2\det(A'A'^{\mathsf T}) = D^2\det(A'A'^{\mathsf T}) . $$ {#eq:dsie-divide}
Còn phải chứng tỏ rằng $\det(A'A'^{\mathsf T}) = \det(Q_2^{\mathsf T}Q_2)$, vì vế phải là $\operatorname{covol}(\Lambda)^2$. Đặt $T = (A'^{\mathsf T} \mid Q_2)$, một ma trận cỡ $N \times N$, và gọi $A''$ là ma trận gồm $N - M$ hàng cuối của $Q^{-1}$. Từ $Q^{-1}Q = I$, ta đọc được $A'Q_2 = 0$ và $A''Q_2 = I$. Vậy
$$ Q^{-1}T = \begin{pmatrix} A'A'^{\mathsf T} & 0 \\ A''A'^{\mathsf T} & I \end{pmatrix}, \qquad T^{\mathsf T}T = \begin{pmatrix} A'A'^{\mathsf T} & 0 \\ 0 & Q_2^{\mathsf T}Q_2 \end{pmatrix} . $$
Ma trận thứ nhất cho $\det(T) = \pm\det(A'A'^{\mathsf T})$. Ma trận thứ hai cho $\det(T)^2 = \det(A'A'^{\mathsf T})\det(Q_2^{\mathsf T}Q_2)$. Vì $\det(A'A'^{\mathsf T}) \neq 0$ theo @eq:dsie-divide, hai định thức đó bằng nhau.
:::

Vì sao $D$ xuất hiện? Các phương trình $x + 2y + 3z = 0$ và $2x + 4y + 6z = 0$ có cùng các nghiệm. Hàng thứ hai có độ dài $\sqrt{56}$ và $D = 2$, và thương là $\sqrt{14}$ cho cả hai phương trình. Trong @fig:dsie-kernel, ô của dàn này có diện tích $\sqrt{14} = 3.741\ldots$.

::: figure fig:dsie-kernel {fig=t8-dsie-kernel width=0.8}
Các nghiệm nguyên của $x + 2y + 3z = 0$ trong mặt phẳng của chúng, vẽ không biến dạng. Các vectơ $(1, 1, -1)$ và $(2, -1, 0)$ là một cơ sở. Ô được tô có diện tích $\sqrt{3 \cdot 5 - 1} = \sqrt{14}$.
:::

## Nhiều nghiệm ngắn

Gọi $V_r$ là thể tích của hình cầu đơn vị trong $\mathbb{R}^r$, và đặt
$$ c(N) = \max_{1 \leq r < N}\frac{2^r}{V_r} . $$ {#eq:dsie-cn}
Chẳng hạn, $c(3) = \frac4\pi$ và $c(4) = \frac6\pi$.

::: theorem thm:dsie-siegel (Bổ đề Siegel cho mọi nghiệm) {lean="none: Mathlib has only the bound for one solution, Int.Matrix.exists_ne_zero_int_vec_norm_le"}
Cho $A$ là một ma trận số nguyên cỡ $M \times N$ có hạng $M < N$, và gọi $D$ là ước chung lớn nhất của các định thức con của nó. Hệ $Ax = 0$ có $N - M$ nghiệm độc lập tuyến tính $x_1, \dots, x_{N-M} \in \mathbb{Z}^N$ với
$$ \prod_{i=1}^{N-M}\lvert x_i\rvert_2 \leq c(N)\,\frac{\sqrt{\det(AA^{\mathsf T})}}D . $$ {#eq:dsie-siegel}
Vì $\lvert x\rvert_\infty \leq \lvert x\rvert_2$, cùng cận đó đúng cho tích của các $\lvert x_i\rvert_\infty$.
:::

::: proof
Đặt $r = N - M$, và đồng nhất $V$ với $\mathbb{R}^r$ bằng một phép đẳng cự. Gọi $K$ là hình cầu đơn vị. Thể tích của nó là $V_r$. Theo @prop:dgeo-minima-attained, có các vectơ độc lập $x_1, \dots, x_r \in \Lambda$ với $\lvert x_i\rvert_2 = \lambda_i$, là các cực tiểu liên tiếp của $K$. Hình cầu là một ellipsoid, nên phần 2 của @thm:dgeo-second-theorem cho $\lambda_1 \cdots \lambda_rV_r \leq 2^r\operatorname{covol}(\Lambda)$. Bây giờ dùng @eq:dsie-covolume và $2^r/V_r \leq c(N)$.
:::

Hằng số $c(N)$ chỉ phụ thuộc vào $N$. Vectơ $x_i$ nhỏ nhất không quá trung bình nhân của tất cả chúng, nên có một nghiệm $x \neq 0$ với
$$ \lvert x\rvert_\infty \leq \Bigl(c(N)\sqrt{\det(AA^{\mathsf T})}/D\Bigr)^{1/(N-M)} . $$ {#eq:dsie-one-solution}
Nếu mọi hệ số có giá trị tuyệt đối không quá $a$, thì $\sqrt{\det(AA^{\mathsf T})} \leq (\sqrt N\,a)^M$, vì căn này không quá tích các độ dài của $M$ hàng, và mỗi độ dài không quá $\sqrt N\,a$. Vậy với $a$ lớn, cận này có cùng lũy thừa của $a$ như bổ đề đơn giản. Cái lợi nằm ở các nghiệm khác, và ở các hệ có đối thể tích nhỏ.

::: pitfall pit:dsie-not-a-basis (Các nghiệm độc lập không nhất thiết là một cơ sở)
Các vectơ $x_i$ sinh ra không gian $V$, nhưng chúng không nhất thiết sinh ra dàn $\Lambda$. Trong @ex:dgeo-not-a-basis, không có cơ sở nào đạt các cực tiểu. Với một cơ sở, ta cần một hằng số lớn hơn.
:::

::: example ex:dsie-kernel-six (Hệ của Mục 5.3)
Cho $A$ có các hàng $(3, -7, 2, 9, -4, 1)$ và $(5, 1, -8, 2, 6, -3)$. Khi đó
$$ AA^{\mathsf T} = \begin{pmatrix} 160 & -17 \\ -17 & 139 \end{pmatrix}, \qquad \det(AA^{\mathsf T}) = 21951 . $$
Hai trong $15$ định thức con là $38$, từ các cột $1, 2$, và $-39$, từ các cột $1, 4$. Vậy $D = 1$, và đối thể tích là $\sqrt{21951} = 148.158\ldots$. Bốn nghiệm sau độc lập:
$$ \begin{aligned} b_1 &= (1, 1, 0, 0, -1, 0) , & b_2 &= (1, 0, 1, 0, 2, 3) , \\ b_3 &= (2, -2, 2, -2, 1, -2) , & b_4 &= (0, 2, 3, 2, 2, -2) . \end{aligned} $$
Ma trận các tích vô hướng của chúng có định thức $21951$. Vậy $b_1, \dots, b_4$ là một cơ sở của $\Lambda$. Các độ dài $\sqrt3$, $\sqrt{15}$, $\sqrt{21}$ và $5$ của chúng là bốn cực tiểu. Tích của chúng là $153.704\ldots$. Các nghiệm sinh ra một không gian có số chiều $r = 4$, nên chứng minh của @thm:dsie-siegel cho phép thừa số $\frac{2^4}{V_4} = \frac{32}{\pi^2}$ và tích đến $\frac{32}{\pi^2}\sqrt{21951} = 480.371\ldots$. Theo chuẩn sup, tích là $1 \cdot 3 \cdot 2 \cdot 3 = 18$.
:::

Hàm `Kernel` trong `examples/T8/auxiliary` tìm các cơ sở như vậy bằng thuật toán Euclid, lần lượt từng phương trình.

## Dạng chặt nhất

Với chuẩn sup, có thể thay hằng số $c(N)$ bằng $1$.

::: theorem thm:dsie-bombieri-vaaler (Bombieri và Vaaler) {lean="none: the pinned Mathlib has no volumes of slices of a cube and no successive minima"}
Cho $A$ là một ma trận số nguyên cỡ $M \times N$ có hạng $M < N$, và gọi $D$ là ước chung lớn nhất của các định thức con của nó. Hệ $Ax = 0$ có $N - M$ nghiệm độc lập tuyến tính $x_i \in \mathbb{Z}^N$ với
$$ \prod_{i=1}^{N-M}\lvert x_i\rvert_\infty \leq \frac{\sqrt{\det(AA^{\mathsf T})}}D . $$ {#eq:dsie-bombieri-vaaler}
:::

Đây là **định lý Bombieri-Vaaler** trên $\mathbb{Q}$ [@bombierivaaler1983]. Ta phát biểu nó mà không chứng minh, và không chứng minh nào về sau dùng đến nó. Chứng minh của nó lấy hình lập phương thay cho hình cầu: lát cắt của hình lập phương $\lvert x\rvert_\infty \leq 1$ bởi $V$ có thể tích ít nhất $2^{N-M}$. Hằng số $1$ là tốt nhất, như phương trình $x_N = 0$ cho thấy.

Định lý này cũng đúng trên một trường số $K$ bậc $d$. Gọi các $\lvert\cdot\rvert_v$ là các giá trị tuyệt đối chuẩn hóa của $K$, như trong @def:dbak-height. Với $x \in K^N$, $x \neq 0$, đặt $H(x) = \prod_v\max_j\lvert x_j\rvert_v^{1/d}$. Cỡ của ma trận là
$$ H_2(A) = \Bigl(\prod_{v \nmid \infty}\max_J\lvert\det A_J\rvert_v \cdot \prod_{\sigma}\det\bigl(\sigma(A)\,\overline{\sigma(A)}^{\mathsf T}\bigr)^{1/2}\Bigr)^{1/d} . $$
Ở đây, $A_J$ chạy qua các phần cỡ $M \times M$ của $A$, và $\sigma$ chạy qua các phép nhúng của $K$ vào $\mathbb{C}$. Khi đó $Ax = 0$ có $N - M$ nghiệm độc lập trong $\mathcal{O}_K^N$ với
$$ \prod_{i=1}^{N-M}H(x_i) \leq \lvert d_K\rvert^{(N-M)/(2d)}H_2(A) , $$ {#eq:dsie-bv-field}
trong đó $d_K$ là biệt thức của $K$ [@bombierigubler2006, Section 2.9]. Với $K = \mathbb{Q}$, đây là @eq:dsie-bombieri-vaaler. Biệt thức thay cho hằng số $c_K$ của @cor:dgsc-siegel-number-field. @exr:dsie-quadratic-siegel chứng minh một cận yếu hơn thuộc loại này cho các trường bậc hai thực.

::: check chk:dsie-siegel
1. Tìm đối thể tích của dàn các nghiệm nguyên của $6x + 10y + 15z = 0$, và của $6x + 10y = 0$ trong $\mathbb{Z}^2$.
2. Tính $c(5)$, và cho biết $r$ nào cho giá trị lớn nhất.
3. Vì sao @thm:dsie-siegel cần giả thiết rằng $A$ có hạng $M$?
:::
