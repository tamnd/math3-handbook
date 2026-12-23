---
title: "Mặt cầu và hình cầu"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/04-psv-sphere.md
source_hash: "00532b19"
translator: agent
reviewed_by: ""
---

## Các đa thức điều hòa trên mặt cầu

Cho $S$ là mặt cầu đơn vị trong $\mathbb{R}^3$ và $r = |x|$. Trong mặt phẳng, các hàm $r^m \cos m\theta$ và $r^m \sin m\theta$ là các đa thức điều hòa thuần nhất. Ta tìm những hàm họ hàng của chúng trong không gian. Cho $\mathcal{P}_l$ là không gian các đa thức thuần nhất bậc $l$ theo $x_1, x_2, x_3$, kể cả $0$, và cho $\mathcal{H}_l$ là không gian con gồm các đa thức điều hòa.

::: definition def:psv-spherical-harmonic (Hàm điều hòa cầu)
Một **hàm điều hòa cầu** bậc $l$ là thu hẹp lên $S$ của một đa thức $p \in \mathcal{H}_l$.
:::

::: lean def:psv-spherical-harmonic
:::

Vì $p(x) = r^l p(x/r)$ nên đa thức và thu hẹp của nó xác định lẫn nhau. Với $l = 2$, có năm hàm độc lập (@ex:plp-degree-two).

::: proposition prop:psv-dimension (Số chiều, trị riêng, tính trực giao) {lean="none: Mathlib has no spaces of spherical harmonics with their dimension and the eigenvalue of the Laplacian on the sphere"}
Cho $l \ge 0$ là một số nguyên, và đặt $\mathcal{P}_{-1} = \mathcal{P}_{-2} = 0$.

1. Mỗi $p \in \mathcal{P}_l$ có đúng một cách viết $p = q + r^2 s$ với $q \in \mathcal{H}_l$ và $s \in \mathcal{P}_{l-2}$. Số chiều của $\mathcal{H}_l$ là $2l + 1$.
2. Cho $p \in \mathcal{H}_l$. Hàm $Y(x) = p(x/r)$, hằng trên các tia, thỏa mãn $-\Delta Y = l(l+1) \, Y$ trên $S$.
3. Các hàm điều hòa cầu có bậc khác nhau thì trực giao trong $L^2(S)$.
:::

@exr:psv-dimension yêu cầu chứng minh mệnh đề này.

::: theorem thm:psv-spherical-harmonics (Tính đầy đủ trên mặt cầu) {lean="none: Mathlib has no completeness of spherical harmonics in L2 of the sphere"}
1. Với mỗi hàm liên tục $g$ trên $S$ và mỗi $\varepsilon > 0$, có một tổng hữu hạn $Y$ các hàm điều hòa cầu với $|g - Y| < \varepsilon$ trên $S$.
2. Với mỗi bậc $l = 0, 1, 2, \dots$, chọn một cơ sở trực chuẩn của các hàm điều hòa cầu bậc đó. Tất cả các hàm này gộp lại lập thành một hệ trực chuẩn đầy đủ của $L^2(S)$.
:::

::: proof
*Phần 1.* Theo @cor:sw-several-variables, hệ quả của định lý Stone-Weierstrass, có một đa thức $p$ với $|g - p| < \varepsilon$ trên $S$. Tách $p$ thành các phần thuần nhất. Phần 1 của @prop:psv-dimension, dùng đi dùng lại, viết một phần bậc $l$ thành $q_l + r^2 q_{l-2} + r^4 q_{l-4} + \cdots$ với $q_i \in \mathcal{H}_i$. Trên $S$ ta có $r = 1$, nên ở đó phần này bằng $q_l + q_{l-2} + \cdots$, một tổng các hàm điều hòa cầu.

*Phần 2.* Hệ này trực chuẩn theo phần 3 của @prop:psv-dimension. Theo phần 1, nó đầy đủ nếu các hàm liên tục trù mật trong $L^2(S)$. Cho $f \in L^2(S)$ và đặt $F(x) = f(x/r)$ trên vỏ cầu $1 < r < 2$. Khi đó $F$ bình phương khả tích. Theo @thm:lsp-dense, có một hàm liên tục $h$ với
$$ \varepsilon > \int_{1 < r < 2} |F - h|^2 \, dx = \int_1^2 r^2 \int_S |f(\omega) - h(r\omega)|^2 \, dS(\omega) \, dr . $$
Vậy với một $r \in (1, 2)$ nào đó, tích phân bên trong nhỏ hơn $\varepsilon$, và $h(r\omega)$ là một hàm liên tục gần $f$.
:::

## Phương trình Legendre từ hình cầu

Những hàm điều hòa cầu nào chỉ phụ thuộc vào độ cao? Cho $c = x_3/r$ là côsin của góc với trục. Ta có $\Delta r = \frac2r$, $|\nabla c|^2 = \frac{1 - c^2}{r^2}$, $\Delta c = -\frac{2c}{r^2}$ và $\nabla r \cdot \nabla c = 0$. Vậy với một hàm của $r$ và $c$
$$ \Delta u = u_{rr} + \frac2r u_r + \frac{1}{r^2} \big( (1 - c^2) u_c \big)_c . $$ {#eq:psv-axial}
Tích $u = r^l P(c)$ điều hòa khi và chỉ khi $\big( (1 - c^2) P' \big)' + l(l+1) P = 0$. Đây là phương trình Legendre @eq:frob-legendre với $\lambda = l(l+1)$. Nghiệm đa thức của nó có giá trị $1$ tại $c = 1$ là đa thức Legendre $P_l$ (@def:frob-legendre-poly).

::: lemma lem:psv-legendre (Khai triển của thế vị) {lean="none: Mathlib has no Legendre polynomials as coefficients of the generating function of the potential"}
Cho $y \in S$, $0 < r = |x| < 1$ và $c = \frac{x \cdot y}{r}$. Khi đó $|P_l(c)| \le 1$ với mọi $l$, và
$$ \frac{1}{|x - y|} = \sum_{l=0}^\infty r^l P_l(c) , \qquad \frac{1 - r^2}{|x - y|^3} = \sum_{l=0}^\infty (2l + 1) \, r^l P_l(c) . $$ {#eq:psv-generating}
Với $y$ cố định, hàm $r^l P_l(c)$ của $x$ là một đa thức trong $\mathcal{H}_l$.
:::

::: proof
Ta có $|x - y|^{-1} = \big( 1 - (2 x \cdot y - r^2) \big)^{-1/2}$. Khi $|x| < \sqrt2 - 1$, chuỗi nhị thức hội tụ tuyệt đối, kể cả sau khi khai triển hết mọi tích. Gom các số hạng cùng bậc theo $x$. Phần bậc $l$ là một đa thức $p_l(x) = r^l Q_l(c)$ với một đa thức $Q_l$, vì nó chỉ chứa các tích $(2x \cdot y)^i r^{2j}$ với $i + 2j = l$. Hàm $|x - y|^{-1}$ điều hòa khi $x \ne y$. Một chuỗi lũy thừa có thể lấy đạo hàm từng số hạng, và $\Delta p_l$ thuần nhất bậc $l - 2$. Vậy $\Delta p_l = 0$ với mỗi $l$. Theo @eq:psv-axial, với $y$ làm trục, $Q_l$ giải phương trình Legendre. Với $x = ry$, chuỗi bằng $\frac{1}{1 - r} = \sum r^l$, nên $Q_l(1) = 1$, và $Q_l = P_l$.

Để có cận, đặt $c = \cos\varphi$. Khi đó $|x - y|^2 = (1 - r e^{i\varphi})(1 - r e^{-i\varphi})$. Chuỗi $(1 - z)^{-1/2} = \sum \alpha_j z^j$ có các hệ số dương và hội tụ khi $|z| < 1$. Nhân hai chuỗi với nhau:
$$ \frac{1}{|x - y|} = \sum_{l=0}^\infty r^l \sum_{j + k = l} \alpha_j \alpha_k \cos (j - k)\varphi \qquad (r < 1) . $$
Vậy tổng bên trong bằng $P_l(\cos\varphi)$. Giá trị tuyệt đối của nó lớn nhất khi $\varphi = 0$, và tại đó nó bằng $P_l(1) = 1$. Điều này chứng minh cận, và chứng minh chuỗi thứ nhất với mọi $r < 1$. Với chuỗi thứ hai, áp dụng $1 + 2r \frac{\partial}{\partial r}$ cho cả hai vế. Với $w = 1 - 2rc + r^2$, vế trái trở thành $w^{-1/2} + 2r(c - r) w^{-3/2} = (1 - r^2) w^{-3/2}$.
:::

Toàn bộ $2l + 1$ hàm điều hòa là $r^{l-m} P_l^{(m)}(c)$ nhân với phần thực hoặc phần ảo của $(x_1 + i x_2)^m$, với $0 \le m \le l$. Để kiểm tra rằng chúng điều hòa, hãy lấy đạo hàm phương trình Legendre $m$ lần. @fig:psv-harmonics cho thấy các hàm này khi $l \le 3$.

::: figure fig:psv-harmonics {fig=n9-psv-harmonics width=0.85}
Các hàm điều hòa cầu $P_l^{(m)}(x_3) \, \mathrm{Re} \, (x_1 + i x_2)^m$ với $l = 0, 1, 2, 3$ (các hàng) và $m = 0, \dots, l$ (các cột). Phần sẫm màu là dương, phần sáng màu là âm. Tập nút gồm $l - m$ đường tròn có độ cao không đổi và $m$ đường tròn đi qua hai cực.
:::

## Chuỗi Laplace

::: proposition prop:psv-laplace-series (Chuỗi Laplace) {lean="none: needs the completeness of spherical harmonics on the sphere, which Mathlib does not have"}
Cho $g$ bị chặn và đo được trên $S$, và cho $u$ là tích phân Poisson @eq:pgn-poisson-general của nó trên hình cầu đơn vị. Khi đó
$$ u(r\omega) = \sum_{l=0}^\infty r^l Y_l(\omega) , \qquad Y_l(\omega) = \frac{2l+1}{4\pi} \int_S P_l(\omega \cdot y) \, g(y) \, dS(y) \qquad (\omega \in S, \ r < 1) , $$ {#eq:psv-laplace-series}
và sự hội tụ là đều khi $r \le \rho$, với mỗi $\rho < 1$. Ở đây $Y_l$ là hình chiếu trực giao của $g$ lên các hàm điều hòa cầu bậc $l$. Nếu $g(y) = G(y_3)$ chỉ phụ thuộc vào độ cao thì $Y_l(\omega) = a_l P_l(\omega_3)$ với $a_l = \frac{2l+1}{2} \int_{-1}^1 G P_l \, dt$.
:::

::: proof
Nhân bằng $\frac{1}{4\pi}$ nhân chuỗi thứ hai trong @eq:psv-generating. Các số hạng của nó không vượt quá $(2l+1) \rho^l$, nên có thể lấy tích phân từng số hạng, và sự hội tụ là đều. Theo bổ đề, $r^l Y_l(\omega)$ là một tích phân của các đa thức trong $\mathcal{H}_l$ có hệ số liên tục theo $y$. Vậy nó nằm trong $\mathcal{H}_l$, và $Y_l$ là một hàm điều hòa cầu bậc $l$.

Bây giờ cho $g$ là một hàm điều hòa cầu bậc $k$ đến từ $p \in \mathcal{H}_k$. Theo @thm:pgn-dirichlet-ball, tích phân Poisson của nó là $p$, nên $r^k g(\omega) = \sum_l r^l Y_l(\omega)$ với mọi $r < 1$. Do đó $Y_k = g$ và $Y_l = 0$ khi $l \ne k$. Với $g$ tổng quát và một hàm điều hòa $Z$ bậc $l$, nhân $P_l(\omega \cdot y)$ đối xứng, nên $\int_S Y_l Z \, dS = \int_S g Z \, dS$. Vậy $g - Y_l$ trực giao với mọi hàm điều hòa bậc $l$.

Nếu $g$ chỉ phụ thuộc vào độ cao thì $Y_l$ cũng vậy, vì nhân không thay đổi khi $\omega$ và $y$ quay quanh trục. Cho $r^l Y_l$ đến từ $p \in \mathcal{H}_l$. Khi đó $Y_l = Q(c)$ với $Q(c) = p(\sqrt{1 - c^2}, 0, c)$. Một phép quay nửa vòng không làm thay đổi $p$, nên chỉ có các lũy thừa chẵn của căn thức xuất hiện, và $Q$ là một đa thức. Theo @eq:psv-axial, nó là một bội $a_l P_l$. Một dải của $S$ giữa các độ cao $t$ và $t + dt$ có diện tích $2\pi \, dt$. Vậy phép chiếu cho $\int_{-1}^1 G P_l \, dt = a_l \int_{-1}^1 P_l^2 \, dt = \frac{2 a_l}{2l+1}$ theo @eq:frob-legendre-norm.
:::

::: example ex:psv-hemisphere (Nửa trên nóng viết thành chuỗi)
Cho $g = 1$ trên nửa trên của $S$ và bằng $0$ trên nửa dưới. Khi đó $a_l = \frac{2l+1}{2} \int_0^1 P_l \, dt$, và
$$ u = \frac12 + \frac34 \, r P_1(c) - \frac{7}{16} \, r^3 P_3(c) + \frac{11}{32} \, r^5 P_5(c) - \frac{75}{256} \, r^7 P_7(c) + \cdots . $$ {#eq:psv-hemisphere}
Trên trục, tại độ cao $\frac12$, mọi $P_l$ đều bằng $1$. Các tổng riêng là $0.5$, $0.875$, $0.8203$, $0.8311$, $0.8288$, và giá trị đúng của @ex:pgn-hemisphere là $0.8292$. Trên chính mặt cầu không có thừa số $r^l$, và @fig:psv-laplace-series cho thấy các tổng ở đó vẫn dao động. Chúng hội tụ về $g$ trong $L^2(S)$, nhưng không hội tụ đều, vì $g$ có một bước nhảy.
:::

::: figure fig:psv-laplace-series {fig=n9-psv-laplace-series width=0.9}
Các tổng riêng của @eq:psv-hemisphere đến các bậc $l = 1$, $3$ và $15$ theo góc $\varphi$ với trục, $0 \le \varphi \le \pi$. (a) Trên mặt cầu, $r = 1$, cùng với dữ kiện $g$. (b) Tại $r = \frac12$, nơi các tổng với $l = 3$ và $l = 15$ gần như trùng nhau.
:::

::: check chk:psv-sphere
1. Có bao nhiêu hàm điều hòa cầu độc lập có bậc không quá $3$?
2. Viết $x_3^2$ trên $S$ thành một tổng các hàm điều hòa cầu.
3. Nhiệt độ trên mặt cầu đơn vị là $x_1 x_2$. Tìm nhiệt độ tại một điểm $x$ của hình cầu.
4. Vì sao @eq:psv-hemisphere không chứa $P_l$ nào với bậc chẵn $l \ge 2$?
:::
