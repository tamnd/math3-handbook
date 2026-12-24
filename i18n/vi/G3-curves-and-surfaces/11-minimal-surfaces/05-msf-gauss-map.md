---
title: "Ánh xạ Gauss của một mặt cực tiểu"
source: content/G3-curves-and-surfaces/11-minimal-surfaces/05-msf-gauss-map.md
source_hash: "37cd43e0"
translator: agent
reviewed_by: ""
---

Trên một mặt cực tiểu hai độ cong chính là hai số đối nhau. Mục này cho thấy điều gì suy ra cho ánh xạ Gauss: nó bảo toàn góc tại nơi $K \ne 0$, độ cong không bao giờ dương, và độ cong toàn phần của mặt Enneper là $-4\pi$.

## Ánh xạ Gauss bảo giác

Cho $S$ là một mặt cực tiểu với [[gauss-map|ánh xạ Gauss]] $N$. Tại mỗi điểm toán tử hình dạng $W_{\mathbf{p}} = -dN_{\mathbf{p}}$ là tự liên hợp (@thm:gmap-self-adjoint). Vậy $dN_{\mathbf{p}}$ tự liên hợp với các trị riêng $-k_1$ và $-k_2$, và $H = 0$ nói rằng $k_2 = -k_1$.

::: proposition prop:msf-nonpositive (Mặt cực tiểu có $K \le 0$)
Một mặt cực tiểu có $K = -k_1^2 \le 0$ tại mọi điểm, và $K = 0$ đúng tại các điểm dẹt của nó.
:::

::: proof
Từ $k_2 = -k_1$ ta được $K = k_1 k_2 = -k_1^2$. Giá trị này bằng $0$ khi và chỉ khi $k_1 = k_2 = 0$, đó chính là định nghĩa của một điểm dẹt.
:::

::: lean prop:msf-nonpositive
:::

::: theorem thm:msf-gauss-map-conformal (Ánh xạ Gauss là bảo giác)
Cho $S$ là một mặt cực tiểu. Khi đó với mọi $\mathbf{a}, \mathbf{b} \in T_{\mathbf{p}}S$
$$ \langle dN_{\mathbf{p}}(\mathbf{a}), dN_{\mathbf{p}}(\mathbf{b}) \rangle = -K(\mathbf{p}) \, \langle \mathbf{a}, \mathbf{b} \rangle . $$ {#eq:msf-gauss-conformal}
Vậy gần mỗi điểm có $K \ne 0$ ánh xạ Gauss là một ánh xạ bảo giác từ $S$ vào mặt cầu đơn vị, với $\mu^2 = -K$ trong @def:ffm-conformal.
:::

::: proof
Cho $\mathbf{e}_1$, $\mathbf{e}_2$ là một cơ sở trực chuẩn gồm các phương chính, với $dN_{\mathbf{p}}(\mathbf{e}_1) = -k_1\mathbf{e}_1$ và $dN_{\mathbf{p}}(\mathbf{e}_2) = k_1\mathbf{e}_2$. Với $\mathbf{a} = a_1\mathbf{e}_1 + a_2\mathbf{e}_2$ và $\mathbf{b} = b_1\mathbf{e}_1 + b_2\mathbf{e}_2$,
$$ \langle dN_{\mathbf{p}}(\mathbf{a}), dN_{\mathbf{p}}(\mathbf{b}) \rangle = \langle -k_1 a_1\mathbf{e}_1 + k_1 a_2\mathbf{e}_2, \ -k_1 b_1\mathbf{e}_1 + k_1 b_2\mathbf{e}_2 \rangle = k_1^2 (a_1 b_1 + a_2 b_2) . $$
Theo @prop:msf-nonpositive, $k_1^2 = -K$. Tại nơi $K \ne 0$, vi phân $dN_{\mathbf{p}}$ khả nghịch, nên $N$ là một vi phôi địa phương ở đó theo @thm:rsf-inverse-function, và @eq:msf-gauss-conformal là điều kiện của @def:ffm-conformal.
:::

::: lean thm:msf-gauss-map-conformal
:::

Một phần đảo lại cũng đúng. Nếu $\lvert dN_{\mathbf{p}}(\mathbf{a}) \rvert = \mu \lvert \mathbf{a} \rvert$ với $\mu > 0$ cho mọi $\mathbf{a}$, thì $k_1^2 = k_2^2 = \mu^2$, nên $k_2 = -k_1$ hoặc $k_2 = k_1$. Một mặt có ánh xạ Gauss bảo giác thì là cực tiểu hoặc chỉ có các điểm rốn, và mặt cầu là một mặt thuộc loại thứ hai.

## Độ cong từ dữ liệu

Với mặt của dữ liệu Weierstrass, @eq:msf-normal nói rằng $N = \boldsymbol{\sigma} \circ g$, trong đó $\boldsymbol{\sigma}$ là bản đồ chiếu nổi @eq:rsf-stereo-inverse. Điều này cho $K$ ở dạng đóng.

::: proposition prop:msf-curvature-data (Độ cong của mặt của dữ liệu)
Tại các điểm chính quy của mặt của dữ liệu Weierstrass $(f, g)$,
$$ K = -\bigg( \frac{4 \, \lvert g' \rvert}{\lvert f \rvert \, (1 + \lvert g \rvert^2)^2} \bigg)^2 . $$ {#eq:msf-curvature}
:::

::: proof
Viết $g = a + ib$ như một ánh xạ $(u, v) \mapsto (a, b)$ của mặt phẳng. Theo @eq:msf-polynomial, $a_u + ib_u = g'$ và $a_v + ib_v = ig'$. Vậy ma trận các đạo hàm riêng của ánh xạ này bằng $\lvert g' \rvert$ nhân một phép quay, và nó thay đổi mọi độ dài theo hệ số $\lvert g' \rvert$. Theo @eq:rsf-stereo-metric, $\boldsymbol{\sigma}$ thay đổi độ dài theo hệ số $2/(1 + \lvert g \rvert^2)$. Vậy $(N \circ \mathbf{x})_u$ có độ dài $2\lvert g' \rvert/(1 + \lvert g \rvert^2)$, còn $\mathbf{x}_u$ có độ dài $\lambda = \frac12 \lvert f \rvert (1 + \lvert g \rvert^2)$. Theo @eq:msf-gauss-conformal với $\mathbf{a} = \mathbf{b} = \mathbf{x}_u$,
$$ -K = \frac{\lVert dN(\mathbf{x}_u) \rVert^2}{\lVert \mathbf{x}_u \rVert^2} = \frac{4\lvert g' \rvert^2}{(1 + \lvert g \rvert^2)^2} \cdot \frac{4}{\lvert f \rvert^2 (1 + \lvert g \rvert^2)^2} . $$
Đây là @eq:msf-curvature.
:::

Vậy các điểm dẹt của mặt là các không điểm của $g'$. Với dữ liệu $(f, z)$ không có điểm nào như vậy, và ánh xạ Gauss là một đối một, vì $\boldsymbol{\sigma}$ và $z \mapsto z$ là một đối một.

## Độ cong toàn phần của mặt Enneper

::: proposition prop:msf-enneper-total (Độ cong toàn phần của mặt Enneper)
Cho $D_R$ là đĩa $u^2 + v^2 \le R^2$ trong bản đồ của @ex:msf-enneper-data. Khi đó
$$ \iint_{D_R} K \, dA = -\frac{4\pi R^2}{1 + R^2} , $$
và giá trị này tiến tới $-4\pi$ khi $R \to \infty$. Ánh xạ Gauss ánh xạ $D_R$ một đối một lên một chỏm cầu có diện tích $4\pi R^2/(1 + R^2)$, và toàn bộ mặt lên mặt cầu bỏ đi cực bắc của nó.
:::

::: proof
Với $f = 1$, $g = z$ và $r^2 = u^2 + v^2$, @eq:msf-curvature cho $K = -16/(1 + r^2)^4$, và $dA = \lambda^2 \, du \, dv$ với $\lambda^2 = (1 + r^2)^2/4$. Trong tọa độ cực
$$ \iint_{D_R} K \, dA = -\int_0^{2\pi} \!\! \int_0^R \frac{4 r}{(1 + r^2)^2} \, dr \, d\theta = -8\pi \Big[ -\frac{1}{2(1 + r^2)} \Big]_0^R = -\frac{4\pi R^2}{1 + R^2} . $$
Theo @eq:msf-normal, $N$ ánh xạ đường tròn $r = R$ lên đường tròn ở độ cao $(R^2 - 1)/(R^2 + 1)$ trên mặt cầu, và đĩa $D_R$ lên chỏm cầu bên dưới nó. Theo @ex:ffm-cap chỏm cầu này có diện tích $2\pi \big( 1 + (R^2 - 1)/(R^2 + 1) \big) = 4\pi R^2/(1 + R^2)$.
:::

Vậy độ cong toàn phần của đĩa bằng âm diện tích ảnh Gauss của nó, như @thm:gcv-area-ratio dự đoán cho một ánh xạ Gauss đảo ngược định hướng. Một mảnh của mặt và ảnh của nó được vẽ trong @fig:msf-gauss-map. Toàn bộ mặt Enneper có độ cong toàn phần $-4\pi$, bằng âm diện tích của mặt cầu. Năm 1964 Osserman chứng minh rằng một mặt cực tiểu đầy đủ có độ cong toàn phần hữu hạn thì có độ cong toàn phần $-4\pi m$ với một số nguyên $m \ge 0$. Ông cũng chứng minh rằng ánh xạ Gauss của nó, đọc trong một bản đồ chiếu nổi, là một hàm hữu tỉ bậc $m$ [@osserman1964].

::: figure fig:msf-gauss-map {fig=g3-msf-gauss-map width=1.0}
Trái: mặt Enneper với $r \le 1.2$ trong bản đồ của @ex:msf-enneper-data, cùng các đường tròn $r = 0.4$, $0.8$, $1.2$ và sáu tia. Phải: ảnh qua ánh xạ Gauss, một chỏm của mặt cầu. Các đường tròn và các tia đi tới các vĩ tuyến và các kinh tuyến, và chúng vẫn cắt nhau theo góc vuông.
:::

::: check chk:msf-gauss-map
1. Tìm $K$ tại gốc tọa độ của mặt Enneper trong bản đồ của @ex:msf-enneper-data.
2. Vì sao ánh xạ Gauss của một mặt đinh ốc không là một đối một?
3. Với $R$ nào thì đĩa $D_R$ của mặt Enneper có độ cong toàn phần $-2\pi$?
:::
