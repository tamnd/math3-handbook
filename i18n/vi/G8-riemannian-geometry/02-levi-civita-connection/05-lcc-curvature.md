---
title: "Độ cong của một liên thông"
source: content/G8-riemannian-geometry/02-levi-civita-connection/05-lcc-curvature.md
source_hash: "6c001233"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{R}^n$, các đạo hàm theo hai hướng tọa độ giao hoán với nhau. Với một liên thông, sự không giao hoán được đo bằng một tensor. Bạn có thể thấy nó khi mang một vectơ đi quanh một vòng nhỏ, như trong @fig:lcc-loop.

::: figure fig:lcc-loop {fig=g8-lcc-loop width=1.0}
Phép vận chuyển quanh các hình vuông nhỏ trên mặt cầu đơn vị. (a) Hình vuông với các cạnh $s = t = 0.4$ trong các tọa độ $\varphi$ và $\theta$ gần $\varphi = 60^\circ$. Một vectơ đi dọc theo $\partial_\varphi$ trước rồi dọc theo $\partial_\theta$, và trở về sau khi đã quay. (b) Góc quay chia cho $st$, với các hình vuông ngày càng nhỏ. Thương này tiến đến $\sin 60^\circ = 0.866$, tức là diện tích của hình bình hành dựng trên $\partial_\varphi$ và $\partial_\theta$.
:::

::: definition def:lcc-curvature (Độ cong)
Cho $\nabla$ là một liên thông trên $E$. **Độ cong của một liên thông** là ánh xạ biến các trường vectơ $X$, $Y$ và một lát cắt $s$ thành
$$ R(X, Y) s = \nabla_X \nabla_Y s - \nabla_Y \nabla_X s - \nabla_{[X, Y]} s . $$ {#eq:lcc-curvature}
:::

Ánh xạ $R$ tuyến tính trên các hàm theo mỗi đối số. Trong $R(X, Y)(fs)$, các đạo hàm của $f$ cộng lại thành $\big( X(Yf) - Y(Xf) - [X, Y]f \big) s = 0$, và các số hạng hỗn hợp triệt tiêu nhau. Trong $R(fX, Y) s$, số hạng $(Yf) \nabla_X s$ xuất hiện một lần từ $\nabla_Y$ và một lần từ móc Lie, với dấu ngược nhau. Vậy $R$ là một tensor, và nó phản đối xứng theo $X$ và $Y$. Nó là một $2$-dạng trên $M$ với giá trị trong $\operatorname{End} E$. Tại $p$, ánh xạ $R(u, v) \colon E_p \to E_p$ chỉ phụ thuộc vào $u, v \in T_pM$.

Trong một khung, có các $2$-dạng $\Omega^i_j$ với $R(X, Y) s_j = \Omega^i_j(X, Y) \, s_i$. Tích $\omega \wedge \omega$ là tích ma trận với $\wedge$ dùng cho các phần tử.

::: theorem thm:lcc-structure (Phương trình cấu trúc)
Trong một khung với ma trận $\omega$ gồm các dạng liên thông, ma trận $\Omega$ gồm các dạng độ cong là
$$ \Omega = d\omega + \omega \wedge \omega , \qquad \Omega^i_j = d\omega^i_j + \omega^i_k \wedge \omega^k_j . $$ {#eq:lcc-structure}
Trong khung $s'_j = a^i_j s_i$, ma trận đó là $\Omega' = a^{-1} \, \Omega \, a$.
:::

::: proof
Lấy đạo hàm của $\nabla_Y s_j = \omega^k_j(Y) \, s_k$ dọc theo $X$, đổi chỗ $X$ và $Y$, rồi trừ. Sau đó trừ đi $\nabla_{[X, Y]} s_j = \omega^i_j([X, Y]) \, s_i$. Hệ số của $s_i$ có hai phần. Phần $X(\omega^i_j(Y)) - Y(\omega^i_j(X)) - \omega^i_j([X, Y])$ là $d\omega^i_j(X, Y)$, theo @eq:dfm-invariant-formula. Phần $\omega^i_k(X) \, \omega^k_j(Y) - \omega^i_k(Y) \, \omega^k_j(X)$ là $(\omega^i_k \wedge \omega^k_j)(X, Y)$. Khẳng định cuối đúng vì $R(X, Y)$ là một ánh xạ tuyến tính của thớ, và $\Omega(X, Y)$ là ma trận của nó.
:::

Với một phân thớ đường, $\omega \wedge \omega = 0$ và $a$ giao hoán với $\Omega$. Vậy $\Omega = d\omega$ là cùng một $2$-dạng trong mọi khung, xác định trên toàn bộ $M$.

::: example ex:lcc-sphere-curvature (Mặt cầu)
Từ @eq:lcc-sphere-forms, $\Omega^2_1 = d(\cos\varphi \, d\theta) = -\sin\varphi \, d\varphi \wedge d\theta$, vì các số hạng khác có một thừa số $\omega^1_1$ hoặc $\omega^2_2$, đều bằng $0$. Trên cặp trực chuẩn $e_1, e_2$, giá trị này là $-1$. Vậy
$$ R(e_1, e_2) e_1 = -e_2 , \qquad R(e_1, e_2) e_2 = e_1 , \qquad \langle R(e_1, e_2) e_2, e_1 \rangle = 1 . $$ {#eq:lcc-sphere-curvature}
Số cuối cùng là độ cong Gauss của mặt cầu đơn vị.
:::

::: example ex:lcc-tautological-curvature (Phân thớ đường tự nhiên)
Từ @eq:lcc-tautological-form, với $z = x + iy$ và $d\bar{z} \wedge dz = 2i \, dx \wedge dy$,
$$ \Omega = d\omega = \frac{d\bar{z} \wedge dz}{(1 + |z|^2)^2} = \frac{2i \, dx \wedge dy}{(1 + |z|^2)^2} , \qquad \int_{\mathbb{C}P^1} \Omega = 2i \int_0^\infty \frac{2\pi \rho \, d\rho}{(1 + \rho^2)^2} = 2\pi i . $$ {#eq:lcc-tautological-integral}
Tích phân này dùng định hướng $dx \wedge dy$ của $\mathbb{C}P^1$. Mục 2.6 cho thấy rằng mỗi liên thông trên phân thớ này đều cho cùng một số.
:::

Hình vẽ gợi ý rằng $R$ đo phép vận chuyển quanh các vòng nhỏ. Cho $X$ và $Y$ là các trường tọa độ. Phép vận chuyển quanh hình vuông với các cạnh $s$ và $t$, đi theo $X$ trước rồi theo $Y$, là $1 - st \, R(X, Y)$, sai khác các số hạng cấp ba theo $(s, t)$ (@exr:lcc-small-square). Với một phân thớ đường, có một khẳng định chính xác. Nếu đĩa $D$ nằm trong miền xác định của một khung, thì phép vận chuyển một vòng quanh biên của nó, theo chiều dương, là phép nhân với $e^{-\int_{\partial D} \omega} = e^{-\int_D \Omega}$, theo @eq:lcc-parallel-equation và định lý Stokes.

## Khi nào có khung song song

::: definition def:lcc-flat (Liên thông phẳng)
Một **liên thông phẳng** là một liên thông có độ cong bằng $0$. Với một mặt có mêtric của nó, G3 gọi trường hợp này là “mặt dẹt”.
:::

::: theorem thm:lcc-flat (Độ cong bằng 0 và các khung song song)
Một liên thông $\nabla$ trên $E \to M$ là phẳng khi và chỉ khi mỗi điểm của $M$ có một lân cận mà trên đó $E$ có một khung song song.
:::

Theo các thành phần, một lát cắt song song $s = y^j s_j$ là nghiệm của $dy = -\omega y$. Ta dùng định lý Frobenius trên không gian toàn phần.

::: proof
Nếu $s_1, \dots, s_r$ là một khung song song, thì ở đó $\omega = 0$ và $\Omega = 0$.

Giả sử $R = 0$. Lấy một miền bản đồ $U$ có một khung, để $E|_U = U \times \mathbb{R}^r$ với các tọa độ $y^1, \dots, y^r$ trên các thớ. Trên $U \times \mathbb{R}^r$, xét các $1$-dạng
$$ \eta^i = dy^i + \omega^i_j \, y^j . $$ {#eq:lcc-eta}
Hạt nhân chung $H$ của chúng tại mỗi điểm có số chiều $n$ và chỉ cắt phương của thớ tại $0$. Ta chứng minh rằng $H$ đối hợp. Dưới dạng ma trận, $\eta = dy + \omega y$, nên
$$ d\eta = d\omega \, y - \omega \wedge dy = d\omega \, y - \omega \wedge (\eta - \omega y) = \Omega \, y - \omega \wedge \eta . $$ {#eq:lcc-d-eta}
Cho $V$ và $W$ là các trường vectơ trong $H$. Theo @eq:dfm-invariant-formula, $\eta([V, W]) = -d\eta(V, W)$, vì $\eta(V) = \eta(W) = 0$. Với $\Omega = 0$ và @eq:lcc-d-eta, giá trị này bằng $0$, nên $[V, W]$ nằm trong $H$.

Theo @thm:frb-frobenius, qua mỗi điểm $(p, v)$ có một đa tạp tích phân của $H$ với số chiều $n$. Không gian tiếp xúc của nó tại $(p, v)$ chỉ cắt phương của thớ tại $0$, nên phép chiếu của nó lên $U$ là một vi phôi địa phương tại $(p, v)$. Gần điểm này, nó là đồ thị của một ánh xạ $y$ từ một lân cận của $p$ vào $\mathbb{R}^r$ với $y(p) = v$. Các dạng $\eta$ triệt tiêu trên đồ thị, nên $dy + \omega y = 0$, và $y$ là một lát cắt song song. Với một cơ sở $v_1, \dots, v_r$ của $\mathbb{R}^r$, điều này cho một khung song song gần $p$.
:::

Với các phân thớ phức, chứng minh trên vẫn dùng được khi ta lấy các tọa độ thực trên các thớ.

::: pitfall pit:lcc-local-only
Định lý này chỉ có tính địa phương. Lấy phân thớ đường phức tầm thường trên đường tròn với $\nabla = d + ia \, d\theta$, trong đó $a$ là số thực. Một $2$-dạng trên đường tròn bằng $0$, nên $\nabla$ phẳng. Nhưng các lát cắt song song của nó là các bội của $e^{-ia\theta}$, và một hàm như vậy chỉ khép lại quanh đường tròn nếu $a$ là số nguyên.
:::

::: check chk:lcc-curvature
1. Tính độ cong của $\nabla = d + A$ trên $\mathbb{R}^2 \times \mathbb{R}^2$, trong đó phần tử khác không duy nhất của $A$ là $A^1_2 = x \, dy$.
2. Cho $\nabla$ là một liên thông mêtric trên một phân thớ thực. Chứng minh rằng $\Omega$ phản đối xứng trong mỗi khung trực chuẩn.
3. Một phân thớ đường thực có một mêtric. Chứng minh rằng mỗi liên thông mêtric trên nó đều phẳng.
:::
