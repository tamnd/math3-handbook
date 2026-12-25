---
title: Ba loại chuyển động
source: content/G2-classical-geometry/10-hyperboloid/04-hyb-classification.md
source_hash: "2d24e1d1"
translator: agent
reviewed_by: ""
---

Một phép quay của mặt cầu giữ cố định một trục. Một ma trận $A$ của $\mathrm{O}^+(2,1)$ với $\det A = 1$ cũng giữ cố định một vectơ. Có ba loại vectơ, nên có ba loại chuyển động. Trong mục này ta phân loại chúng và chỉ ra rằng vết cho biết loại. Các ma trận với $\det A = -1$, chẳng hạn các phép phản xạ, đảo ngược hướng, và ta để chúng sang một bên.

::: lemma lem:hyb-fixed-vector (Một vectơ cố định) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $A$ thuộc $\mathrm{O}^+(2,1)$ với $\det A = 1$. Khi đó $A m = m$ với một $m \ne 0$ nào đó. Nếu $A \ne I$, các vectơ cố định bởi $A$ tạo thành một đường thẳng qua $0$.
:::

::: proof
Vì $A^{-1} = J A^{\mathsf{T}} J$ và các ma trận có cỡ $3 \times 3$,
$$\det(I - A) = \det A \, \det(A^{-1} - I) = \det(A^{\mathsf{T}} - I) = -\det(I - A).$$
Vậy $\det(I - A) = 0$. Bây giờ giả sử các vectơ cố định tạo thành một mặt phẳng $W$, cho $m$ sinh ra $W^{\perp}$, và cho $v$ nằm ngoài $W$. Với $w$ trong $W$, $\langle A v - v, w \rangle = \langle A v, A w \rangle - \langle v, w \rangle = 0$, nên $A v = v + c m$. Nếu $m$ nằm ngoài $W$, lấy $v = m$: khi đó $A m = (1 + c) m$, và $\det A = 1$ cho $c = 0$. Nếu $m$ nằm trong $W$, thì $m$ có kiểu ánh sáng, $\langle v, m \rangle \ne 0$, và $\langle A v, A v \rangle = \langle v, v \rangle$ cho $2 c \langle v, m \rangle = 0$. Trong cả hai trường hợp, $c = 0$ và $A = I$.
:::

::: definition def:hyb-elliptic (Phép đẳng cự eliptic)
Cho $A \ne I$ thuộc $\mathrm{O}^+(2,1)$ với $\det A = 1$. Phép đẳng cự $A$ là một **phép đẳng cự eliptic** nếu các vectơ cố định của nó có kiểu thời gian.
:::

::: lean def:hyb-elliptic
:::

::: definition def:hyb-parabolic (Phép đẳng cự parabolic)
Một phép đẳng cự $A$ như trong @def:hyb-elliptic là một **phép đẳng cự parabolic** nếu các vectơ cố định của nó có kiểu ánh sáng.
:::

::: lean def:hyb-parabolic
:::

::: definition def:hyb-translation (Phép tịnh tiến hyperbolic)
Một phép đẳng cự $A$ như trong @def:hyb-elliptic là một **phép tịnh tiến hyperbolic** nếu các vectơ cố định của nó có kiểu không gian.
:::

::: lean def:hyb-translation
:::

Một phép đẳng cự eliptic giữ cố định một điểm của $\mathbf{H}^2$, còn hai loại kia không giữ cố định điểm nào. Một phép tịnh tiến giữ cố định $m$ thì biến đường thẳng $L_m$, trục của nó, thành chính nó. Các ma trận mẫu là $R_\theta$, giữ cố định $e_3$, $B_t$, giữ cố định $e_2$ và dời trục $x_2 = 0$ của nó một đoạn $t$, và
$$P_s = \begin{pmatrix} 1 - s^2/2 & -s & -s^2/2 \\ s & 1 & s \\ s^2/2 & s & 1 + s^2/2 \end{pmatrix}.$$
Một phép kiểm tra trực tiếp cho thấy $P_s$ thuộc $\mathrm{O}^+(2,1)$, $P_s P_t = P_{s + t}$, và $P_s$ giữ cố định vectơ kiểu ánh sáng $(-1, 0, 1)$.

::: theorem thm:hyb-classification (Phân loại theo vết) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A \ne I$ thuộc $\mathrm{O}^+(2,1)$ với $\det A = 1$.

1. $A$ là eliptic khi và chỉ khi $\operatorname{tr} A < 3$. Khi đó $A$ liên hợp trong $\mathrm{O}^+(2,1)$ với $R_\theta$ với một $\theta$ trong $(0, 2\pi)$, và $\operatorname{tr} A = 1 + 2 \cos \theta$.
2. $A$ là parabolic khi và chỉ khi $\operatorname{tr} A = 3$. Khi đó $A$ liên hợp với $P_s$ với một $s \ne 0$ nào đó.
3. $A$ là một phép tịnh tiến khi và chỉ khi $\operatorname{tr} A > 3$. Khi đó $A$ liên hợp với $B_t$ với một $t > 0$, và $\operatorname{tr} A = 1 + 2 \cosh t$.
:::

::: proof
Phép liên hợp giữ nguyên vết, và các vết $1 + 2 \cos \theta$, $3$ và $1 + 2 \cosh t$ nằm trong các tập rời nhau $[-1, 3)$, $\{3\}$ và $(3, \infty)$. Theo @lem:hyb-fixed-vector, mỗi $A$ có đúng một loại. Vậy chỉ cần chứng minh các khẳng định về liên hợp. Ta chứng minh khẳng định eliptic, còn các khẳng định khác là @exr:hyb-classification-proof. Chuẩn hóa vectơ cố định thành một điểm $p$ của $\mathbf{H}^2$, và lấy $G$ với $G e_3 = p$ (@lem:hyb-transitive). Khi đó $G^{-1} A G$ giữ cố định $e_3$, nên nó là $\operatorname{diag}(Q, 1)$ với $\det Q = 1$. Vậy $Q$ là một phép quay một góc $\theta \ne 0$ nào đó.
:::

@fig:hyb-types cho thấy ba loại di chuyển các điểm như thế nào. Các quỹ đạo dưới họ $P_s$ được gọi là các đường horocycle, và các quỹ đạo dưới $B_t$ là các đường cách trục một khoảng cố định.

::: figure fig:hyb-types {fig=g2-hyb-types width=0.95}
Các quỹ đạo vẽ bằng phép chiếu xuyên tâm $x \mapsto (x_1 / x_3, x_2 / x_3)$ vào đĩa đơn vị. (a) Các phép quay $R_\theta$: các đường tròn quanh tâm. (b) Các ánh xạ $P_s$: các đường horocycle, tất cả đều tiếp xúc với biên tại ảnh của $(-1, 0, 1)$. (c) Các phép tịnh tiến $B_t$: trục và các đường cách trục một khoảng cố định, tất cả đều kết thúc tại ảnh của $(\pm 1, 0, 1)$.
:::

::: check chk:hyb-classification
1. Tìm vết của $B_t$ với $t = \ln 2$. Nó thuộc loại nào?
2. Tính tích của các phép phản xạ có pháp vectơ $e_1$ và $e_2$. Nó thuộc loại nào, và nó giữ cố định điểm nào?
3. Tìm vết của $P_1$ và một vectơ mà nó giữ cố định.
:::
