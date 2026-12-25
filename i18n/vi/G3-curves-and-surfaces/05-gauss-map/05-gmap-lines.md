---
title: "Đường cong chính và đường tiệm cận"
source: content/G3-curves-and-surfaces/05-gauss-map/05-gmap-lines.md
source_hash: "1f42ac58"
translator: agent
reviewed_by: ""
---

Tại mỗi điểm, toán tử hình dạng chỉ ra các phương chính của nó và, ở nơi độ cong pháp tuyến đổi dấu, các phương có $k_n = 0$. Các đường cong đi theo những phương này từ điểm này sang điểm khác tạo thành các lưới trên mặt. Định thức của $W_{\mathbf{p}}$ chia các điểm thành bốn loại, và conic Dupin biểu diễn mỗi loại bằng một hình trong mặt phẳng tiếp xúc.

## Đường cong chính

::: definition def:gmap-line-of-curvature (Đường cong chính)
Một đường cong chính quy liên thông trên $S$ là một **đường cong chính** khi tiếp tuyến của nó tại mỗi điểm là một phương chính.
:::

::: lean def:gmap-line-of-curvature
:::

Mỗi đường cong trên một mặt phẳng hay một mặt cầu là một đường cong chính, vì mọi phương ở đó đều là phương chính. Trên mặt trụ, các đường cong chính là các đường sinh và các vĩ tuyến, và @exr:gmap-revolution-lines chứng tỏ rằng các kinh tuyến và các vĩ tuyến của mỗi mặt tròn xoay là các đường cong chính. Rodrigues tìm ra một tiêu chuẩn không nhắc đến các phương chính.

::: theorem thm:gmap-rodrigues (Rodrigues)
Một đường cong chính quy $\boldsymbol{\alpha}$ trên $S$ là một đường cong chính khi và chỉ khi
$$ (\mathbf{N} \circ \boldsymbol{\alpha})'(t) = \lambda(t)\, \boldsymbol{\alpha}'(t) $$
với một hàm $\lambda$ nào đó. Khi đó $-\lambda(t)$ là độ cong chính theo phương $\boldsymbol{\alpha}'(t)$.
:::

::: lean thm:gmap-rodrigues
:::

Chứng minh là @exr:gmap-rodrigues-proof. Dọc theo một đường cong chính, các đường pháp tuyến của mặt tại các điểm gần nhau cắt nhau đến cấp một (@exr:gmap-rodrigues-proof). Gần một điểm không phải là điểm rốn, hai phương chính là các trường trơn gồm các đường thẳng trực giao. Vậy mặt mang hai họ đường cong chính cắt nhau theo góc vuông, như trên ellipsoid của @fig:gmap-lines-curvature. Tại một điểm rốn, các họ gặp nhau theo một dạng kỳ dị.

::: figure fig:gmap-lines-curvature {fig=g3-gmap-lines-curvature width=0.62}
Các đường cong chính của ellipsoid với các bán trục $1.5$, $1.1$ và $0.7$. Chúng là các đường cong mà trên đó một tọa độ ellipsoid không đổi. Hai họ cắt nhau theo góc vuông, và chúng vòng quanh bốn điểm rốn, được đánh dấu bằng chấm, trong mặt phẳng chứa trục dài nhất và trục ngắn nhất.
:::

## Phương tiệm cận và đường tiệm cận

::: definition def:gmap-asymptotic (Phương tiệm cận và đường tiệm cận)
Một vectơ đơn vị $\mathbf{T} \in T_{\mathbf{p}}S$ là một **phương tiệm cận** của $S$ tại $\mathbf{p}$ khi $II_{\mathbf{p}}(\mathbf{T}) = 0$. Một đường cong chính quy liên thông trên $S$ là một **đường tiệm cận** khi tiếp tuyến của nó tại mỗi điểm là một phương tiệm cận.
:::

::: lean def:gmap-asymptotic
:::

::: proposition prop:gmap-asymptotic (Các phương tiệm cận)
Cho $k_1 \ge k_2$ là các độ cong chính tại $\mathbf{p}$ với các phương chính $\mathbf{e}_1$, $\mathbf{e}_2$.

1. Nếu $k_1 k_2 > 0$ thì không có phương tiệm cận nào tại $\mathbf{p}$. Nếu $k_1 k_2 < 0$ thì có hai đường thẳng gồm các phương tiệm cận, lập với $\mathbf{e}_1$ các góc $\pm\theta_0$ với $\tan^2\theta_0 = -k_1/k_2$, và các phương chính là phân giác của các góc giữa chúng. Nếu đúng một trong hai số $k_1$, $k_2$ bằng $0$, phương chính tương ứng là đường tiệm cận duy nhất, và nếu $k_1 = k_2 = 0$ thì mọi phương đều là phương tiệm cận.
2. Một đường cong chính quy trên $S$ là một đường tiệm cận khi và chỉ khi $\langle \boldsymbol{\alpha}'', \mathbf{N} \rangle = 0$ tại mỗi điểm. Ở nơi độ cong của nó khác $0$, điều này nói rằng mặt phẳng mật tiếp của nó là mặt phẳng tiếp xúc của $S$. Mỗi đoạn thẳng nằm trên $S$ là một đường tiệm cận.
:::

::: proof
Phần 1 là @eq:gmap-euler: $k_1\cos^2\theta + k_2\sin^2\theta = 0$ vô nghiệm khi $k_1$ và $k_2$ cùng dấu, và trong trường hợp còn lại nó có nghĩa là $\tan^2\theta = -k_1/k_2$. Với phần 2, độ cong pháp tuyến của đường cong là $II(\mathbf{T})$ theo @eq:gmap-kn-second, và với tham số độ dài cung nó bằng $\langle \boldsymbol{\alpha}'', \mathbf{N} \rangle = \kappa\cos\theta$. Ở nơi $\kappa \ne 0$, nó triệt tiêu khi và chỉ khi pháp tuyến chính $\mathbf{n}$ nằm trong $T_{\mathbf{p}}S$, tức là khi mặt phẳng của $\mathbf{T}$ và $\mathbf{n}$ là $T_{\mathbf{p}}S$. Một đoạn thẳng có $\boldsymbol{\alpha}'' = \mathbf{0}$.
:::

::: lean prop:gmap-asymptotic
:::

Vậy các đường sinh của mặt yên ngựa $z = xy$, của paraboloid hyperbolic và của hyperboloid một tầng (@prop:rsf-hyperboloid-ruled) là các đường tiệm cận. Trên $z = xy$, bản đồ $(x, y, xy)$ có $\mathbf{x}_{xx} = \mathbf{x}_{yy} = \mathbf{0}$, nên $e = g = 0$ tại mọi điểm, và các đường tiệm cận chính là hai họ đường sinh. @fig:gmap-asymptotic cho thấy chúng, và bên cạnh là các đường tiệm cận của nửa trong của một mặt xuyến, vốn không thẳng.

::: figure fig:gmap-asymptotic {fig=g3-gmap-asymptotic width=1.0}
Bên trái: mặt yên ngựa $z = xy$ và các đường tiệm cận của nó, các đường thẳng $x = \text{const}$ và $y = \text{const}$. Bên phải: mặt xuyến với $A = 2$ và $R = 0.8$ và các đường tiệm cận của nửa trong của nó, là nghiệm của $du/dv = \pm\sqrt{R/(-\cos v\,(A + R\cos v))}$. Chúng chạy giữa đường tròn trên cùng và đường tròn dưới cùng và tiếp xúc với hai đường tròn này. Nửa ngoài không có phương tiệm cận nào.
:::

## Bốn loại điểm

Định thức của $W_{\mathbf{p}}$ là $k_1 k_2$. Khi định hướng thay đổi, $W_{\mathbf{p}}$ đổi dấu, còn định thức của một ma trận $2 \times 2$ thì không. Vậy dấu của $k_1 k_2$ là của riêng mặt.

::: definition def:gmap-point-types (Điểm eliptic, hyperbolic, parabolic và dẹt)
Một điểm $\mathbf{p}$ của $S$ là một **điểm eliptic** khi $\det W_{\mathbf{p}} > 0$, một **điểm hyperbolic** khi $\det W_{\mathbf{p}} < 0$, một **điểm parabolic** khi $\det W_{\mathbf{p}} = 0$ và $W_{\mathbf{p}} \ne 0$, và một **điểm dẹt** khi $W_{\mathbf{p}} = 0$.
:::

::: lean def:gmap-point-types
:::

Mọi điểm của một mặt cầu là điểm eliptic, và đỉnh của paraboloid cũng vậy. Gốc tọa độ của mặt yên ngựa $z = xy$ là điểm hyperbolic. Mọi điểm của một mặt trụ là điểm parabolic, và mọi điểm của một mặt phẳng là điểm dẹt. Theo @prop:gmap-height, một điểm dẹt là điểm mà tại đó mặt trùng với mặt phẳng tiếp xúc của nó đến cấp hai. Một điểm dẹt không nhất thiết nằm trên một mặt phẳng: mặt yên ngựa khỉ $z = x^3 - 3xy^2$ của @fig:gmap-monkey có mọi đạo hàm cấp hai bằng $0$ tại gốc tọa độ. Ma trận Hesse của nó tại $(r\cos\phi, r\sin\phi)$ có định thức $-36 r^2$, nên mọi điểm khác của nó đều là điểm hyperbolic.

::: figure fig:gmap-monkey {fig=g3-gmap-monkey width=0.9}
Mặt yên ngựa khỉ $z = x^3 - 3xy^2 = r^3\cos 3\phi$, với một điểm dẹt tại gốc tọa độ. Bên trái: mặt cùng với ba đường thẳng qua gốc tọa độ mà trên đó $z = 0$. Bên phải: các đường mức $z = \pm 0.1, \pm 0.3, \pm 0.6$ của nó (nét liền với $z > 0$, nét đứt với $z < 0$), trong sáu hình quạt có dấu xen kẽ.
:::

Bốn loại điểm đi kèm với bốn hình ảnh của dạng cơ bản thứ hai.

## Chỉ đồ Dupin

::: definition def:gmap-dupin (Chỉ đồ Dupin)
**Chỉ đồ Dupin** của $S$ tại $\mathbf{p}$ là tập các $\mathbf{w} \in T_{\mathbf{p}}S$ với $II_{\mathbf{p}}(\mathbf{w}) = \pm 1$.
:::

::: lean def:gmap-dupin
:::

::: proposition prop:gmap-dupin (Hình dạng của chỉ đồ) {lean="none: thư viện này chỉ có điểm phẳng và các khoảng cách trên các tia, chưa có các hình dạng của phần 1 đến phần 3"}
Viết $\mathbf{w} = \xi\,\mathbf{e}_1 + \eta\,\mathbf{e}_2$ theo các phương chính. Khi đó chỉ đồ là tập $k_1\xi^2 + k_2\eta^2 = \pm 1$, và:

1. tại một điểm eliptic, nó là một đường elip với các bán trục $1/\sqrt{\lvert k_1 \rvert}$ và $1/\sqrt{\lvert k_2 \rvert}$ dọc theo các phương chính;
2. tại một điểm hyperbolic, nó là một cặp đường hypebol liên hợp, có các tiệm cận chung là các phương tiệm cận;
3. tại một điểm parabolic, nó là một cặp đường thẳng song song, song song với phương tiệm cận;
4. tại một điểm dẹt, nó là tập rỗng.

Với một vectơ đơn vị $\mathbf{T}$ có $k_n(\mathbf{T}) \ne 0$, chỉ đồ cắt tia của $\mathbf{T}$ tại khoảng cách $1/\sqrt{\lvert k_n(\mathbf{T}) \rvert}$ tính từ $\mathbf{0}$, và tia không cắt nó khi $k_n(\mathbf{T}) = 0$.
:::

::: proof
Theo @thm:gmap-euler, $II(\xi\mathbf{e}_1 + \eta\mathbf{e}_2) = k_1\xi^2 + k_2\eta^2$. Tại một điểm eliptic, $k_1$ và $k_2$ cùng dấu, nên một trong hai phương trình vô nghiệm và phương trình kia là một đường elip. Tại một điểm hyperbolic, hai phương trình cho các đường hypebol với các tiệm cận $k_1\xi^2 + k_2\eta^2 = 0$, tức các phương tiệm cận của @prop:gmap-asymptotic. Tại một điểm parabolic, chẳng hạn $k_2 = 0 \ne k_1$, tập này là $\xi = \pm 1/\sqrt{\lvert k_1 \rvert}$. Tại một điểm dẹt, $II = 0$. Cuối cùng $II(r\mathbf{T}) = r^2 k_n(\mathbf{T})$, bằng $\pm 1$ khi $r = 1/\sqrt{\lvert k_n(\mathbf{T}) \rvert}$.
:::

Chỉ đồ có một ý nghĩa trực tiếp. Theo @eq:gmap-height, một mặt phẳng song song với $T_{\mathbf{p}}S$ ở độ cao nhỏ $\varepsilon$ cắt $S$ gần $\mathbf{p}$ theo một đường cong gần với tập $\frac12 II_{\mathbf{p}}(\mathbf{w}) = \varepsilon$. Đây là chỉ đồ được co giãn với hệ số $\sqrt{2\lvert\varepsilon\rvert}$, phần ứng với $+1$ khi $\varepsilon > 0$ và phần ứng với $-1$ khi $\varepsilon < 0$. Vậy chỉ đồ là hình dạng của các lát mỏng của mặt song song với mặt phẳng tiếp xúc của nó, như trong @fig:gmap-dupin.

::: figure fig:gmap-dupin {fig=g3-gmap-dupin width=1.0}
Chỉ đồ Dupin $k_1\xi^2 + k_2\eta^2 = \pm 1$ trong tọa độ chính. (a) Một điểm eliptic với $k_1 = 2$, $k_2 = 1$. (b) Một điểm hyperbolic với $k_1 = 1$, $k_2 = -2$, với các phương tiệm cận vẽ nét đứt. (c) Một điểm parabolic với $k_1 = 1$, $k_2 = 0$. (d) Điểm dẹt của mặt yên ngựa khỉ, nơi chỉ đồ là tập rỗng và các đường cong bậc ba $x^3 - 3xy^2 = \pm 1$ mô tả các lát cắt thay cho nó.
:::

::: check chk:gmap-lines
1. Tìm các phương tiệm cận tại một điểm với $k_1 = 3$ và $k_2 = -1$.
2. Phân loại các điểm của đồ thị $z = x^2 + y^3$.
:::
