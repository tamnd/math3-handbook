---
title: "Phương trình Jacobi"
source: content/G8-riemannian-geometry/05-jacobi-fields/02-jac-equation.md
source_hash: "f74827d0"
translator: agent
reviewed_by: ""
---

## Hai đạo hàm dọc theo một mặt

Cho $f(s, t)$ là một ánh xạ trơn từ một tập mở của mặt phẳng vào $M$, và cho $V(s, t) \in T_{f(s, t)}M$ phụ thuộc trơn vào $s, t$. Ta viết $D_s$ và $D_t$ cho các đạo hàm hiệp biến dọc theo các đường cong $s \mapsto f(s, t)$ và $t \mapsto f(s, t)$. Theo @eq:lcc-symmetry, $D_s \partial_t f = D_t \partial_s f$. Với các đạo hàm cấp hai thì thứ tự có ảnh hưởng.

::: lemma lem:jac-commute (Đổi thứ tự $D_s$ và $D_t$)
$$ D_s D_t V - D_t D_s V = R(\partial_s f, \partial_t f) V . $$ {#eq:jac-commute}
:::

::: proof
Trường $V$ là một lát cắt của phân thớ $f^*TM$, và $D_s, D_t$ là các đạo hàm của liên thông $f^*\nabla$ (phần 5 của @prop:lcc-induced) theo các hướng $\partial_s, \partial_t$. Vế trái là độ cong của $f^*\nabla$ trên $\partial_s, \partial_t$, vì $[\partial_s, \partial_t] = 0$. Gọi $\omega$ là ma trận các dạng liên thông của $\nabla$ trong một khung địa phương. Khi đó $f^*\nabla$ có ma trận $f^*\omega$, và theo @thm:lcc-structure, nó có ma trận độ cong
$$ d(f^*\omega) + f^*\omega \wedge f^*\omega = f^*(d\omega + \omega \wedge \omega) = f^*\Omega . $$
Giá trị của ma trận này trên $\partial_s, \partial_t$ là $\Omega(\partial_s f, \partial_t f)$, tức là ma trận của $R(\partial_s f, \partial_t f)$.
:::

## Phương trình

Cho $\gamma \colon I \to M$ là một đường trắc địa. Với một trường $J$ dọc theo $\gamma$, ta viết $J' = D_t J$ và $J'' = D_t D_t J$. Đặt
$$ R_\gamma X = R(X, \gamma') \gamma' . $$ {#eq:jac-r-gamma}
Tại mỗi $t$, đây là một ánh xạ tuyến tính của $T_{\gamma(t)}M$ với $R_\gamma \gamma' = 0$. Nó đối xứng: theo phần 3 và phần 1 của @prop:rcur-symmetries
$$ \langle R_\gamma X, Y \rangle = R(X, \gamma', \gamma', Y) = R(\gamma', Y, X, \gamma') = R(Y, \gamma', \gamma', X) = \langle X, R_\gamma Y \rangle . $$ {#eq:jac-symmetric}

::: definition def:jac-field (Trường Jacobi)
Một **trường Jacobi** dọc theo đường trắc địa $\gamma$ là một trường vectơ trơn $J$ dọc theo $\gamma$ với
$$ J'' + R(J, \gamma') \gamma' = 0 . $$ {#eq:jac-equation}
Đây là **phương trình Jacobi dọc theo một đường trắc địa Riemann**.
:::

*Dấu.* Cho $M$ có độ cong hằng $k$, và cho $|\gamma'| = 1$, $J \perp \gamma'$. Theo @eq:rcur-constant, $R(J, \gamma')\gamma' = k \big( \langle \gamma', \gamma' \rangle J - \langle J, \gamma' \rangle \gamma' \big) = kJ$. Phương trình là $J'' = -kJ$. Trên mặt cầu đơn vị, nó có các nghiệm $\sin$ và $\cos$, như trong @eq:jac-surface.

::: theorem thm:jac-equation (Trường biến phân là trường Jacobi)
Cho $\gamma \colon [a, b] \to M$ là một đường trắc địa.

1. Cho $f \colon (-\delta, \delta) \times [a, b] \to M$ trơn với $f(0, t) = \gamma(t)$, và giả sử mỗi đường cong $t \mapsto f(s, t)$ là một đường trắc địa. Khi đó $J(t) = \partial_s f(0, t)$ là một trường Jacobi.
2. Với $u, w \in T_{\gamma(a)}M$, có đúng một trường Jacobi với $J(a) = u$ và $J'(a) = w$. Các trường Jacobi dọc theo $\gamma$ tạo thành một không gian vectơ có số chiều $2n$.
3. Mỗi trường Jacobi dọc theo $\gamma$ là trường $\partial_s f(0, \cdot)$ của một họ như trong phần 1.
:::

::: proof
1. Ta đổi thứ tự các đạo hàm, trước hết bằng @eq:lcc-symmetry rồi bằng @eq:jac-commute với $V = \partial_t f$:
$$ D_t D_t \partial_s f = D_t D_s \partial_t f = D_s D_t \partial_t f - R(\partial_s f, \partial_t f) \partial_t f . $$
Các đường cong theo $t$ là đường trắc địa, nên $D_t \partial_t f = 0$. Tại $s = 0$, phương trình trở thành $J'' = -R(J, \gamma')\gamma'$.

2. Cho $E_1, \dots, E_n$ là các trường song song dọc theo $\gamma$, trực chuẩn tại $a$ và do đó tại mỗi $t$. Viết $J = J^i E_i$. Khi đó $J'' = (J^i)'' E_i$, và @eq:jac-equation là hệ tuyến tính
$$ (J^i)'' + r_{ij}(t) J^j = 0 , \qquad r_{ij} = \langle R_\gamma E_j, E_i \rangle , $$ {#eq:jac-system}
với các hệ số trơn trên $[a, b]$. Xét như một hệ cấp một cho $(J^i, (J^i)')$, nó tuyến tính, nên nó là Lipschitz với cùng một hằng số trên toàn bộ $[a, b]$. Theo @thm:cmap-picard-lindelof, với mỗi cặp giá trị ban đầu có đúng một nghiệm trên $[a, b]$. Tổng và bội của các nghiệm cũng là nghiệm. Vậy $J \mapsto (J(a), J'(a))$ là một đẳng cấu tuyến tính lên $T_{\gamma(a)}M \times T_{\gamma(a)}M$.

3. Cho $J$ là một trường Jacobi, và cho $\sigma(s)$ là một đường cong trơn với $\sigma(0) = \gamma(a)$ và $\sigma'(0) = J(a)$. Gọi $W(s) \in T_{\sigma(s)}M$ là vectơ có được khi vận chuyển song song $\gamma'(a) + s J'(a)$ dọc theo $\sigma$ từ $0$ đến $s$. Nó trơn theo $s$, với $W(0) = \gamma'(a)$ và $D_s W(0) = J'(a)$. Như trong @fig:jac-variation, ta đặt
$$ f(s, t) = \gamma_{W(s)}(t - a) . $$ {#eq:jac-family}
Theo phần 2 của @thm:rgeo-geodesic-flow, các cặp $(t, v)$ mà với chúng $\gamma_v(t)$ tồn tại tạo thành một tập mở, và $\gamma_v(t)$ trơn trên tập đó. Tập này chứa tập compact gồm mọi $(t - a, W(0))$ với $a \le t \le b$. Vậy nó chứa $(t - a, W(s))$ với mọi $t \in [a, b]$ nếu $|s|$ nhỏ, và $f$ xác định và trơn ở đó.

Theo phần 1, $\partial_s f(0, \cdot)$ là một trường Jacobi. Giá trị của nó tại $a$ là $\sigma'(0) = J(a)$. Đạo hàm của nó tại đó là $D_t \partial_s f = D_s \partial_t f = D_s W(0) = J'(a)$. Theo phần 2, nó là $J$.
:::

::: figure fig:jac-variation {fig=g8-jac-variation width=1.0}
Một họ đường trắc địa trên mặt $z = \frac{1}{4}(x^2 - y^2)$ xuất phát từ một đường cong $\sigma$, như trong @eq:jac-family. Đường cong đậm là $\gamma$. Các mũi tên là $J = \partial_s f$, nhân với $0.4$.
:::

## Phần tiếp xúc

Với một trường Jacobi, $\langle J, \gamma' \rangle'' = \langle J'', \gamma' \rangle = -\langle R_\gamma J, \gamma' \rangle = -\langle J, R_\gamma \gamma' \rangle = 0$. Vậy
$$ \langle J, \gamma' \rangle = \alpha + \beta t , \qquad \alpha, \beta \in \mathbb{R} . $$ {#eq:jac-tangential}
Với $|\gamma'| = 1$, bản thân trường $(\alpha + \beta t)\gamma'$ là một trường Jacobi, vì đạo hàm cấp hai của nó và $R_\gamma \gamma'$ đều triệt tiêu. Phần còn lại $J - (\alpha + \beta t) \gamma'$ là một trường Jacobi vuông góc với $\gamma'$. Phần tiếp xúc đến từ họ $\gamma(t + s(\alpha + \beta t))$, tức là một phép dời tham số cùng một phép đổi tốc độ. Chỉ có phần vuông góc chịu ảnh hưởng của độ cong.

::: lemma lem:jac-wronskian (Một hằng số cho hai trường Jacobi)
Nếu $J$ và $V$ là các trường Jacobi dọc theo cùng một đường trắc địa, thì $\langle J', V \rangle - \langle J, V' \rangle$ là hằng số.
:::

Đạo hàm là $\langle J'', V \rangle - \langle J, V'' \rangle$, và nó triệt tiêu vì $R_\gamma$ đối xứng (@exr:jac-wronskian). Với $n = 2$ và các trường $J = xE$, $V = yE$, trong đó $E \perp \gamma'$ là một trường song song đơn vị, đại lượng này là định thức Wronski $x'y - xy'$.

::: check chk:jac-equation
1. Trên mặt cầu đơn vị, cho $E$ song song dọc theo một đường trắc địa có tốc độ đơn vị, với $|E| = 1$ và $E \perp \gamma'$. Tìm trường Jacobi với $J(0) = E(0)$ và $J'(0) = 0$. Nó đến từ họ đường tròn lớn nào?
2. Những trường Jacobi nào dọc theo $\gamma$ có $J(a) = 0$ và $J'(a) = \gamma'(a)$?
3. Với quy ước dấu ngược lại cho $R$, @eq:jac-equation sẽ trở thành gì?
:::
