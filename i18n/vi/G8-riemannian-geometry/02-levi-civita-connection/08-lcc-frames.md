---
title: "Khung, nhóm và toán tử"
source: content/G8-riemannian-geometry/02-levi-civita-connection/08-lcc-frames.md
source_hash: "bdfec358"
translator: agent
reviewed_by: ""
---

Trong một khung trực chuẩn, ma trận liên thông phản đối xứng, nên nó có ít phần tử hơn số các ký hiệu Christoffel.

## Phương trình thứ nhất của Cartan

Cho $e_1, \dots, e_n$ là một khung trực chuẩn trên một tập mở $U$, và gọi $\theta^1, \dots, \theta^n$ là khung đối ngẫu gồm các $1$-dạng. Như vậy $\theta^i(e_j) = 1$ với $i = j$, và bằng $0$ trong các trường hợp khác.

::: theorem thm:lcc-cartan-first (Phương trình cấu trúc thứ nhất)
Các dạng liên thông của liên thông Levi-Civita trong khung $(e_i)$ là các $1$-dạng $\omega^i_j$ duy nhất trên $U$ với
$$ d\theta^i = -\omega^i_j \wedge \theta^j , \qquad \omega^i_j = -\omega^j_i . $$ {#eq:lcc-cartan-first}
:::

::: proof
Các ma trận $\omega$ gồm các $1$-dạng trên $U$ tương ứng với các liên thông trên $TU$ theo @eq:lcc-connection-forms. Một liên thông như vậy là liên thông mêtric khi và chỉ khi $\omega$ phản đối xứng, theo @prop:lcc-metric. Với độ xoắn, @eq:lcc-local-formula cho $\theta^i(\nabla_X Y) = X(\theta^i(Y)) + \omega^i_j(X) \, \theta^j(Y)$. Vậy
$$ \theta^i(T(X, Y)) = X(\theta^i(Y)) - Y(\theta^i(X)) - \theta^i([X, Y]) + (\omega^i_j \wedge \theta^j)(X, Y) = (d\theta^i + \omega^i_j \wedge \theta^j)(X, Y) $$
theo @eq:dfm-invariant-formula. Vậy @eq:lcc-cartan-first nói rằng liên thông này vừa là liên thông mêtric vừa không có độ xoắn. Theo @thm:lcc-levi-civita, có đúng một liên thông như vậy.
:::

::: example ex:lcc-warped-frame (Các mêtric tròn xoay với một khung)
Với $g = dr^2 + f(r)^2 d\theta^2$, lấy $\theta^1 = dr$ và $\theta^2 = f \, d\theta$. Khi đó $d\theta^1 = 0$ và $d\theta^2 = f' \, dr \wedge d\theta$. Ta đoán các dạng phản đối xứng thỏa mãn phương trình. Cách chọn $\omega^2_1 = f' \, d\theta = -\omega^1_2$ là đúng: $-\omega^2_1 \wedge \theta^1 = -f' \, d\theta \wedge dr = d\theta^2$, và $-\omega^1_2 \wedge \theta^2 = f' f \, d\theta \wedge d\theta = 0$. Độ cong là $\Omega^2_1 = d\omega^2_1 = f'' \, dr \wedge d\theta = \frac{f''}{f} \, \theta^1 \wedge \theta^2$. Với $f = \sin r$, thừa số này là $-1$, như trong @eq:lcc-sphere-curvature. Với $f = \sinh r$ nó là $+1$, và với $f = r$ nó là $0$.
:::

## Nhóm Lie

::: proposition prop:lcc-biinvariant (Các mêtric song bất biến)
Cho $G$ là một nhóm Lie với một mêtric song bất biến. Với các trường bất biến trái, $\nabla_X Y = \frac{1}{2} [X, Y]$.
:::

::: proof
Với $X$, $Y$, $Z$ bất biến trái, hàm $\langle Y, Z \rangle$ là hằng, nên ba số hạng đầu của @eq:lcc-koszul triệt tiêu. Phép liên hợp bởi $\exp(tZ)$ là một phép đẳng cự cố định phần tử đơn vị. Đạo hàm của nó là $\operatorname{Ad}(\exp tZ)$, và ánh xạ này bảo toàn tích trong của đại số Lie. Lấy đạo hàm tại $t = 0$, ta được $\langle [Z, X], Y \rangle + \langle X, [Z, Y] \rangle = 0$. Vậy $\langle [Z, X], Y \rangle = \langle [Y, Z], X \rangle$, và hai số hạng cuối của @eq:lcc-koszul triệt tiêu nhau.
:::

Với các trường bất biến trái, @eq:lcc-curvature và đồng nhất thức Jacobi khi đó cho $R(X, Y) Z = -\frac{1}{4} [[X, Y], Z]$ (@exr:lcc-lie-group).

## Dạng Hesse

Cho $f$ là một hàm trơn trên một đa tạp Riemann. Gradient thỏa mãn $\langle \operatorname{grad} f, Y \rangle = Yf$ (@def:tlie-gradient).

::: definition def:lcc-hessian (Dạng Hesse)
**Dạng Hesse trên một đa tạp Riemann** của một hàm $f$ là dạng song tuyến tính
$$ \operatorname{Hess} f(X, Y) = \langle \nabla_X \operatorname{grad} f, Y \rangle = X(Yf) - (\nabla_X Y) f . $$ {#eq:lcc-hessian}
:::

Hai biểu thức này bằng nhau vì $\nabla$ là liên thông mêtric. Biểu thức thứ hai cho thấy dạng này đối xứng: hiệu của các giá trị tại $(X, Y)$ và $(Y, X)$ là $[X, Y] f - (\nabla_X Y - \nabla_Y X) f = -T(X, Y) f = 0$. Trong một bản đồ,
$$ \operatorname{Hess} f(\partial_i, \partial_j) = \partial_i \partial_j f - \Gamma^k_{ij} \, \partial_k f . $$ {#eq:lcc-hessian-chart}
Tại một điểm tới hạn của $f$, số hạng thứ hai bằng $0$, và dạng Hesse không phụ thuộc vào mêtric. @fig:lcc-hessian cho thấy bốn điểm tới hạn.

::: figure fig:lcc-hessian {fig=g8-lcc-hessian width=1.0}
Hàm độ cao trên một mặt xuyến dựng đứng, với bán kính của các đường tròn là $2$ và $1$. (a) Bốn điểm tới hạn, ở các độ cao $3$, $1$, $-1$ và $-3$. (b) Độ cao gần mỗi điểm tới hạn, vẽ bằng đồ thị của một nửa dạng Hesse. Các giá trị riêng của nó là $-1$ và $-\frac{1}{3}$ ở đỉnh, $-1$ và $1$ ở hai điểm yên ngựa, và $1$ và $\frac{1}{3}$ ở đáy.
:::

## Độ phân kỳ

::: proposition prop:lcc-divergence (Độ phân kỳ)
Cho $X$ là một trường vectơ trên một đa tạp Riemann $M$.

1. Nếu $M$ có định hướng, thì $\operatorname{div} X$ của @def:stk-divergence là vết của ánh xạ tuyến tính $v \mapsto \nabla_v X$. Trong mỗi bản đồ, với $G = \det(g_{ij})$,
$$ \operatorname{tr} \nabla X = \frac{1}{\sqrt{G}} \, \partial_i \big( \sqrt{G} \, X^i \big) . $$ {#eq:lcc-divergence}
2. Lấy $\operatorname{div} X = \operatorname{tr} \nabla X$ làm định nghĩa trên mọi $M$. Nếu $X$ có giá compact, thì $\int_M \operatorname{div} X \, dV_g = 0$ với mật độ $dV_g$ của Mục 1.8, kể cả khi $M$ không định hướng được.
:::

::: proof
Với phần 1, @eq:lcc-nabla-chart cho $\operatorname{tr} \nabla X = \partial_i X^i + \Gamma^i_{ij} X^j$. Trong @eq:lcc-christoffel với $k = i$, hai số hạng triệt tiêu nhau, và $\Gamma^i_{ij} = \frac{1}{2} g^{il} \, \partial_j g_{il} = \frac{1}{2} \, \partial_j \log G$, theo công thức đạo hàm của định thức. Đó là @eq:lcc-divergence. Trong một bản đồ có định hướng, $dV_g = \sqrt{G} \, dx^1 \wedge \dots \wedge dx^n$. Theo @thm:dfm-cartan, $\mathcal{L}_X dV_g = d(i_X dV_g) = \partial_i(\sqrt{G} \, X^i) \, dx^1 \wedge \dots \wedge dx^n$, tức là cùng hàm đó nhân với $dV_g$.

Với phần 2, phủ giá của $X$ bởi hữu hạn miền bản đồ, và lấy các hàm $\chi_\alpha$ của một phân hoạch đơn vị với $\sum_\alpha \chi_\alpha = 1$ trên giá đó (@thm:pou-partition-exists). Khi đó $\operatorname{div} X = \sum_\alpha \operatorname{div}(\chi_\alpha X)$, và mỗi trường $\chi_\alpha X$ có giá compact trong một bản đồ. Ở đó mật độ là $\sqrt{G} \, dx^1 \cdots dx^n$. Vậy tích phân của $\operatorname{div}(\chi_\alpha X)$ là tích phân của $\partial_i(\sqrt{G} \, \chi_\alpha X^i)$ trên $\mathbb{R}^n$. Tích phân này bằng $0$: hãy lấy tích phân số hạng thứ $i$ theo $x^i$ trước.
:::

Vậy $\Delta f = \operatorname{div} \operatorname{grad} f$ là vết của dạng Hesse, và $\int_M \Delta f \, dV_g = 0$ trên mỗi $M$ compact.

## Các trường Killing

::: proposition prop:lcc-killing (Phương trình Killing)
Một trường vectơ $X$ là một trường Killing khi và chỉ khi $\nabla X$ phản đối xứng, tức là
$$ \langle \nabla_Y X, Z \rangle + \langle Y, \nabla_Z X \rangle = 0 \qquad \text{với mọi } Y, Z . $$ {#eq:lcc-killing}
:::

::: proof
Quy tắc tích cho $(\mathcal{L}_X g)(Y, Z) = X \langle Y, Z \rangle - \langle [X, Y], Z \rangle - \langle Y, [X, Z] \rangle$. Dùng quy tắc mêtric cho số hạng đầu, và $\nabla_X Y - [X, Y] = \nabla_Y X$. Kết quả là vế trái của @eq:lcc-killing. Một trường Killing là một trường với $\mathcal{L}_X g = 0$ (@def:tlie-killing).
:::

Một trường Killing có độ phân kỳ bằng $0$, vì vết của một ánh xạ phản đối xứng bằng $0$.

::: check chk:lcc-frames
1. Tìm $\omega^2_1$ cho nửa mặt phẳng với $\theta^1 = dx/y$ và $\theta^2 = dy/y$.
2. Tính dạng Hesse của $f = r^2/2$ với mêtric $dr^2 + r^2 d\theta^2$ từ @eq:lcc-hessian-chart.
3. Vì sao một đa tạp Riemann compact không có hàm nào với $\Delta f = 1$?
:::
