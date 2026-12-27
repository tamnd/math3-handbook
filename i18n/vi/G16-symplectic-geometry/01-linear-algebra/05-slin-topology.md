---
title: "Hình dạng của Sp(2n)"
source: content/G16-symplectic-geometry/01-linear-algebra/05-slin-topology.md
source_hash: "056f09ea"
translator: agent
reviewed_by: ""
---

Mỗi nghiệm của một hệ Hamilton đi kèm với một đường các ma trận symplectic: đạo hàm của dòng dọc theo nghiệm. Nếu đường này khép kín, ta có thể đếm số vòng quay của nó: ta giữ lại phần unita của mỗi ma trận và theo dõi định thức của phần đó.

## Dạng cực

::: theorem thm:slin-polar (Dạng cực của một ma trận symplectic) {lean="none: needs powers of positive matrices inside the symplectic group"}
Mỗi $P \in \operatorname{Sp}(2n)$ là $P = US$ với $U \in U(n)$ và một ma trận $S \in \operatorname{Sp}(2n)$ đối xứng và xác định dương. Các nhân tử là duy nhất. Ánh xạ
$$ (P, t) \mapsto P\,(P^{\mathsf T}P)^{-t/2} , \qquad 0 \le t \le 1 , $$ {#eq:slin-retraction}
là một phép co rút biến dạng của $\operatorname{Sp}(2n)$ lên $U(n)$ (@def:htpy-deformation-retraction).
:::

::: proof
Ma trận $M = P^{\mathsf T}P$ đối xứng, xác định dương và symplectic. Theo @eq:slin-matrix-tests, $M^{-1} = J_0^{-1}MJ_0$. Lấy lũy thừa $t$ của hai vế. Ma trận $J_0$ trực giao, nên $J_0^{-1}M^tJ_0$ là lũy thừa $t$ của vế phải, và $J_0^{-1}M^tJ_0 = M^{-t}$. Vậy $M^t$ là symplectic với mỗi số thực $t$. Đặt $S = M^{1/2}$ và $U = PS^{-1}$. Khi đó $U$ là symplectic, và $U^{\mathsf T}U = S^{-1}MS^{-1} = I$. Theo @prop:slin-unitary, $U \in U(n)$. Nếu $P = US$ theo bất kỳ cách nào như vậy, thì $P^{\mathsf T}P = S^2$, nên $S$ là căn bậc hai dương duy nhất và $U$ là duy nhất.

Ma trận @eq:slin-retraction là symplectic với mỗi $t$. Nó là $P$ khi $t = 0$ và là $U$ khi $t = 1$, và nó là $P$ với mọi $t$ nếu $P \in U(n)$. Còn phải thấy rằng $(M, t) \mapsto M^t = e^{t\log M}$ liên tục. Ánh xạ mũ từ các ma trận đối xứng đến các ma trận đối xứng xác định dương là một song ánh liên tục. Trên một tập các ma trận $M$ có các trị riêng nằm trong $[1/c, c]$, lôgarit có chuẩn nhiều nhất là $\log c$. Vậy nếu $M_k \to M$, thì các ma trận $\log M_k$ bị chặn, và mỗi điểm giới hạn $K$ có $e^K = M$. Vậy $\log M_k \to \log M$.
:::

Định lý này viết $\operatorname{Sp}(2n)$ thành tích của $U(n)$ và không gian các lôgarit $\log S$. Chúng là các ma trận đối xứng của $\mathfrak{sp}(2n)$, một không gian vectơ có số chiều $n(2n + 1) - n^2 = n(n + 1)$. Với $n = 1$, đây là một đường tròn nhân với một mặt phẳng, tức là một xuyến đặc mở (@fig:slin-polar).

::: figure fig:slin-polar {fig=g16-slin-polar width=0.95}
Nhóm $\operatorname{Sp}(2)$. (a) Một xuyến đặc mở: góc quay quanh xuyến ứng với $U$, và vị trí trong mặt cắt ngang ứng với $S$. Lõi tô màu là đường tròn $U(1)$, và mũi tên là đường @eq:slin-retraction của một ma trận. (b) Phép trượt $(q, p) \mapsto (q + p, p)$. Nó biến đường tròn đơn vị thành hình elip. Các mũi tên là ảnh của hai vectơ cơ sở qua $U$ và qua $P$.
:::

::: example ex:slin-shear-polar (Dạng cực của một phép trượt)
Cho $P = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. Khi đó
$$ P^{\mathsf T}P = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} , \qquad S = \frac{1}{\sqrt5}\begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix} , \qquad U = \frac{1}{\sqrt5}\begin{pmatrix} 2 & 1 \\ -1 & 2 \end{pmatrix} . $$
Vậy $U$ là phép quay theo chiều kim đồng hồ một góc $\arctan\frac12 = 26.57$ độ. Các trị riêng của $S$ là $1.618$ và $.618$, có tích là $1$.
:::

## Các vòng của ma trận unita

Một phép co rút biến dạng cảm sinh một đẳng cấu giữa các nhóm cơ bản (@lem:htpy-deformation-equivalence, @thm:fgrp-homotopy-invariance). Cho $\det \colon U(n) \to S^1$ là định thức phức.

::: theorem thm:slin-pi1 (Các vòng trong nhóm unita) {lean="none: Mathlib does not have the fundamental group of the unitary group"}
Cho $n \ge 1$. Nhóm $U(n)$ liên thông, và định thức cảm sinh một đẳng cấu $\pi_1(U(n), I) \to \pi_1(S^1, 1) \cong \mathbb{Z}$. Vậy $\operatorname{Sp}(2n)$ liên thông, và $\pi_1(\operatorname{Sp}(2n), I) \cong \mathbb{Z}$.
:::

::: proof
Theo @thm:spec-complex, một ma trận unita là $VDV^{-1}$ với $V$ unita và $D = \operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_n})$. Đường ứng với các góc $t\theta_j$ nối $I$ với nó. Vòng $\operatorname{diag}(e^{2\pi it}, 1, \dots, 1)$ có định thức $e^{2\pi it}$, nên đồng cấu là toàn ánh. Với $n = 1$ nó là ánh xạ đồng nhất. Cho $n \ge 2$, cho định lý đúng với $n - 1$, và cho $\gamma$ là một vòng tại $I$ sao cho $\det\gamma$ có bậc $0$. Ta chỉ ra rằng $\gamma$ đồng luân với một vòng hằng.

*Bước 1.* Theo @cor:sw-trigonometric, có một ma trận $\beta(t)$ gồm các đa thức lượng giác với $\lVert \beta(t) - \gamma(t) \rVert < 1$ với mọi $t$. Với $0 \le s \le 1$, ma trận $B = (1 - s)\gamma + s\beta$ có khoảng cách nhỏ hơn $1$ đến một ma trận unita, nên $Bx \ne 0$ với $x \ne 0$. Cho $\gamma_s(t) = B(B^*B)^{-1/2}$ là phần unita của nó. Khi đó $\gamma_s(0)^{-1}\gamma_s(t)$ là một phép đồng luân các vòng tại $I$ từ $\gamma$ đến một vòng. Vòng này trơn, vì căn bậc hai của ma trận đối xứng thực $B^*B$ cấp $2n$ là trơn (xem chứng minh của @prop:slin-polar-structure). Vậy ta có thể giả sử $\gamma$ trơn.

*Bước 2.* Cột thứ nhất $c(t)$ của $\gamma(t)$ là một vòng trơn tại $e_1$ trong mặt cầu $S^{2n-1}$, và $2n - 1 \ge 3$. Mỗi giá trị của $c$ là một giá trị tới hạn. Theo @thm:pou-sard, có một điểm $a$ của mặt cầu mà $c$ không đi qua.

*Bước 3.* Với một vectơ đơn vị $x \ne a$ trong $\mathbb{C}^n$, cho
$$ T_xy = y - \frac{\langle y, a - x \rangle}{\langle a, a - x \rangle}\,(a - x) , $$ {#eq:slin-section}
với tích Hermite. Mẫu số $k = 1 - \langle a, x \rangle$ khác $0$, vì $x \ne a$. Ta có $T_xa = x$. Với $d = a - x$ và $|d|^2 = 2\operatorname{Re}k$, ta được
$$ |T_xy|^2 = |y|^2 - |\langle y, d \rangle|^2\Bigl( \frac{2\operatorname{Re}k}{|k|^2} - \frac{|d|^2}{|k|^2} \Bigr) = |y|^2 . $$
Vậy $T_x$ là unita, và nó phụ thuộc liên tục vào $x$. Khi đó $\sigma(x) = T_xT_{e_1}^{-1}$ là unita với cột thứ nhất $x$, và $\sigma(e_1) = I$.

*Bước 4.* Ma trận $\sigma(c(t))^{-1}\gamma(t)$ là unita và giữ cố định $e_1$. Vậy nó là một ma trận khối với các khối $1$ và $\gamma'(t)$, trong đó $\gamma'$ là một vòng tại $I$ trong $U(n - 1)$. Mặt cầu bỏ đi điểm $a$ đồng phôi với $\mathbb{R}^{2n-1}$, nên $c$ đồng luân với vòng hằng tại $e_1$ ở trong đó. Nếu $c_s$ là phép đồng luân này, thì $\sigma(c_s)$ nhân với ma trận khối là một phép đồng luân từ $\gamma$ đến ma trận khối. Định thức của $\gamma'$ cũng có bậc $0$. Theo giả thiết quy nạp, $\gamma'$ đồng luân với một vòng hằng, và $\gamma$ cũng vậy.

Phát biểu về $\operatorname{Sp}(2n)$ suy ra từ @thm:slin-polar.
:::

## Chỉ số của một vòng

::: definition def:slin-maslov-loop (Chỉ số Maslov của một vòng các ma trận) {lean="none: Mathlib has no Maslov index"}
Cho $P \colon [0, 1] \to \operatorname{Sp}(2n)$ là một vòng, và cho $P(t) = U(t)S(t)$ là dạng cực. **Chỉ số Maslov** $\mu(P)$ là bậc của vòng $t \mapsto \det U(t)$ trong $S^1$.
:::

Hai vòng trong $\operatorname{Sp}(2n)$ đồng luân qua các vòng khi và chỉ khi chúng có cùng chỉ số. Với các vòng tại $I$, đây là @thm:slin-pi1, và một đường từ $P(0)$ đến $I$ trong nhóm liên thông này dời một vòng bất kỳ thành một vòng tại $I$. Với tích từng điểm của hai vòng,
$$ \mu(PQ) = \mu(P) + \mu(Q) . $$ {#eq:slin-index-product}
Thật vậy, @eq:slin-retraction cho $P$ và cho $Q$ cho một phép đồng luân từ $PQ$ đến tích của các phần unita, và định thức có tính nhân.

Vòng $e^{2\pi it}$ trong $\operatorname{Sp}(2)$ có chỉ số $1$. Dòng của $\pi|z|^2$ với $0 \le t \le 1$ là vòng $e^{-2\pi it}I$, và chỉ số của nó là $-n$.

::: check chk:slin-topology
1. $S$ là ma trận nào nếu $P$ là unita? $U$ là ma trận nào nếu $P$ đối xứng và xác định dương?
2. Tìm chỉ số của vòng $\operatorname{diag}(e^{4\pi it}, e^{-2\pi it})$ trong $U(2) \subset \operatorname{Sp}(4)$.
3. Cho $P$ là một vòng và $A \in \operatorname{Sp}(2n)$. So sánh các chỉ số của $P$, $AP$ và $P^{-1}$.
4. Vì sao chứng minh của @thm:slin-pi1 cần $n \ge 2$ trong Bước 2?
:::
