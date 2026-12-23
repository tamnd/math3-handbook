---
title: "Dạng điều hòa"
source: content/G8-riemannian-geometry/12-bochner-method/02-boch-harmonic.md
source_hash: "358580cc"
translator: agent
reviewed_by: ""
---

## Phương trình

::: definition def:boch-harmonic (Dạng điều hòa)
Một dạng $\omega$ với $\Delta_H\omega = 0$ là một **dạng điều hòa trên một đa tạp Riemann**. Không gian các $k$-dạng điều hòa của $M$ là $\mathcal{H}^k(M)$.
:::

Một hàm điều hòa theo nghĩa này là một hàm với $\Delta f = 0$.

::: proposition prop:boch-closed-coclosed (Đóng và đối đóng)
Cho $M$ compact. Khi đó $\Delta_H\omega = 0$ khi và chỉ khi $d\omega = 0$ và $\delta\omega = 0$.
:::

::: proof
Nếu $\Delta_H\omega = 0$, thì cả hai số hạng trong @eq:boch-energy đều bằng $0$. Chiều ngược lại là hiển nhiên.
:::

Nói riêng, một hàm điều hòa trên một đa tạp compact liên thông $M$ là hằng. Trên $\mathbb{R}$, hàm $x$ là điều hòa, nhưng $dx \ne 0$. Vậy ở đây $M$ phải compact.

::: proposition prop:boch-shortest (Dạng ngắn nhất của một lớp)
Cho $M$ compact, và cho $\omega$ là một $k$-dạng đóng.

1. Nếu $\omega$ điều hòa, thì $\|\omega + d\alpha\|^2 = \|\omega\|^2 + \|d\alpha\|^2$ với mỗi $\alpha \in \Omega^{k-1}(M)$. Vậy $\omega$ là dạng duy nhất trong lớp của nó có chuẩn $\|\cdot\|$ nhỏ nhất, và lớp này không có dạng điều hòa nào khác.
2. Nếu không có dạng nào trong lớp của nó có chuẩn nhỏ hơn, thì $\omega$ điều hòa.
:::

::: proof
1. Ta có $(\omega, d\alpha) = (\delta\omega, \alpha) = 0$. Điều này cho công thức, và $\|\omega + d\alpha\| > \|\omega\|$ nếu $d\alpha \ne 0$. Một dạng điều hòa thứ hai của lớp cũng sẽ là dạng ngắn nhất duy nhất.

2. Đặt $\alpha = \delta\omega$. Hàm $\|\omega + t \, d\alpha\|^2$ của $t$ có giá trị nhỏ nhất tại $t = 0$. Đạo hàm của nó tại đó là $2(\omega, d\alpha) = 2\|\delta\omega\|^2$. Vậy $\delta\omega = 0$.
:::

Trong không gian các dạng, một lớp là một không gian con afin, và dạng điều hòa là chân đường vuông góc hạ từ $0$ (@fig:boch-shortest). Từ “ngắn nhất” được hiểu theo tích phân. Tại từng điểm riêng lẻ, một dạng khác của lớp có thể ngắn hơn.

::: figure fig:boch-shortest {fig=g8-boch-shortest width=1.0}
Lớp của $dx$ trên mặt xuyến $\mathbb{R}^2/\mathbb{Z}^2$ với mêtric phẳng. (a) Các dạng $\omega_t = dx + t\eta$ với $\eta = d\big( \frac{\sqrt2}{2\pi} \sin 2\pi x \big)$ trong mặt phẳng của các dạng trực chuẩn $dx$ và $\eta$. Ở đây $\|\omega_t\|^2 = 1 + t^2$. (b) Độ dài $|\omega_t|$ tại các điểm $(x, y)$, với $t = 0$ và $t = 0.6$. Với $t = 0.6$, nó giảm xuống đến $0.151$, nhưng $\|\omega_t\| = 1.166$.
:::

## Định lý Hodge

::: theorem thm:boch-hodge (Hodge)
Cho $M$ là một đa tạp Riemann compact. Mỗi lớp trong $H^k(M)$ chứa đúng một dạng điều hòa. Vậy $\mathcal{H}^k(M) \cong H^k(M)$, và $\dim \mathcal{H}^k(M) = b_k(M)$.
:::

::: proof
*Không quá một.* Đây là @prop:boch-shortest.

*Ít nhất một.* Ta có thể xét riêng từng thành phần liên thông của $M$. Với $M$ có định hướng, ta phát biểu phần này mà không chứng minh [@demailly2012, Chapter VI, Theorem 3.17]. Khó khăn là tìm một dạng trơn có chuẩn nhỏ nhất.

Bây giờ, cho $M$ liên thông và không định hướng được, và cho $\pi \colon \tilde{M} \to M$ là phủ định hướng (@prop:stk-double-cover) với mêtric của @prop:rmet-covering-metric. Gọi $\sigma$ là phép đẳng cự của $\tilde{M}$ hoán đổi hai lá. Với một dạng đóng $\eta$ trên $M$, gọi $\tilde{\omega}$ là dạng điều hòa trong lớp của $\pi^*\eta$. Vì $\sigma^*\pi^*\eta = \pi^*\eta$, dạng điều hòa $\sigma^*\tilde{\omega}$ nằm trong cùng lớp đó. Vậy $\sigma^*\tilde{\omega} = \tilde{\omega}$, và $\tilde{\omega} = \pi^*\omega$ với một dạng $\omega$ trên $M$. Dạng này điều hòa, vì $\pi$ là một phép đẳng cự địa phương. Viết $\pi^*(\omega - \eta) = d\beta$. Khi đó ta cũng có $\pi^*(\omega - \eta) = d\big( \frac12 (\beta + \sigma^*\beta) \big)$, và trung bình này là $\pi^*\gamma$ với một dạng $\gamma$ trên $M$. Vậy $\omega - \eta = d\gamma$.
:::

Cuốn G15, đang được lên kế hoạch, sẽ chứng minh phần được phát biểu ở trên. Trong mỗi trường hợp, ta nói rõ có dùng phần đó hay không. Vế trái của $\dim \mathcal{H}^k = b_k$ chứa mêtric, còn vế phải thì không. Đây là nguồn gốc của mọi định lý về $b_k$ trong chương này.

## Ba trường hợp tính bằng tay

::: example ex:boch-torus (Các xuyến phẳng)
Cho $T = \mathbb{R}^n/\Lambda$ là một xuyến phẳng, và $x^i$ là các tọa độ của $\mathbb{R}^n$. Các dạng $dx^I = dx^{i_1} \wedge \dots \wedge dx^{i_k}$ là song song, nên mọi đạo hàm đều rơi vào các hệ số. Theo @lem:boch-d, @eq:boch-codifferential và quy tắc $i_{e_j}(dx^i \wedge \alpha) + dx^i \wedge i_{e_j}\alpha = \delta_{ij} \alpha$, ta có
$$ \Delta_H \Big( \sum_I f_I \, dx^I \Big) = -\sum_I (\Delta f_I) \, dx^I . $$ {#eq:boch-flat}
Do đó $\omega$ điều hòa khi và chỉ khi mỗi $f_I$ là hằng. Vậy $\dim \mathcal{H}^k(T) = \binom{n}{k}$. Ta có thể kiểm tra định lý Hodge trong hai trường hợp. Với $n = 2$, số này là $b_k(T)$ theo @prop:drc-torus. Với $k = 1$, nó là $n$, và $b_1(T) = \dim \operatorname{Hom}(\mathbb{Z}^n, \mathbb{R}) = n$ theo @prop:coh-h1-hom và @thm:drc-de-rham.
:::

::: example ex:boch-spheres (Các mặt cầu)
Cho $0 < k < n$. Theo @thm:drc-spheres, mỗi $k$-dạng đóng trên $S^n$ là khớp. Vậy một dạng điều hòa như vậy nằm trong lớp của $0$, và theo @prop:boch-shortest nó bằng $0$. Điều này đúng với mọi mêtric trên $S^n$. Với $k = 0$ và $k = n$, các dạng điều hòa là các hằng số và tích của chúng với dạng thể tích.
:::

::: example ex:boch-groups (Các nhóm compact)
Cho $G$ là một nhóm Lie compact với một [[bi-invariant-metric|mêtric song bất biến]], và cho $\omega$ là một $1$-dạng bất biến trái. Với các trường bất biến trái, $\nabla_X Y = \frac12 [X, Y]$ (@prop:lcc-biinvariant). Vậy $(\nabla_X \omega)(Y) = -\frac12 \omega([X, Y])$, và
$$ \delta\omega = \tfrac12 \sum_i \omega([e_i, e_i]) = 0 , \qquad d\omega(X, Y) = -\omega([X, Y]) . $$ {#eq:boch-left-invariant}
Do đó $\omega$ điều hòa khi và chỉ khi nó bằng $0$ trên mọi móc Lie. Trên mặt cầu đơn vị $S^3 = SU(2)$, lấy một khung trực chuẩn bất biến trái với $[e_1, e_2] = 2e_3$ và các đẳng thức có được bằng hoán vị vòng quanh. Mỗi vectơ là một móc Lie. Vậy, trừ $0$ ra, không $1$-dạng bất biến trái nào trên $S^3$ là đóng. Chẳng hạn $de^3 = -2 \, e^1 \wedge e^2$, và $\delta(e^1 \wedge e^2) = -2 \, e^3$, nên $\Delta_H e^3 = 4 \, e^3$. Các dạng này là các dạng riêng với trị riêng $4$ (@exr:boch-einstein-three).
:::

::: check chk:boch-harmonic
1. Tìm $1$-dạng điều hòa trên $\mathbb{R}/\mathbb{Z}$ với mêtric $a(x)^2 dx^2$, $a > 0$, trong lớp của $dx$.
2. Cho $\varphi$ là một phép đẳng cự của một đa tạp compact liên thông $M$, và $\omega$ là một dạng điều hòa. Dạng $\varphi^*\omega$ có điều hòa không? Khi nào thì $\varphi^*\omega = \omega$, nếu $\varphi$ có thể được nối với ánh xạ đồng nhất bằng một họ trơn các phép đẳng cự?
3. Chứng minh của @thm:boch-hodge dùng tính duy nhất ở đâu?
:::
