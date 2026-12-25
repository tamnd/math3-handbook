---
title: Đường horocycle và các phép lát
source: content/G2-classical-geometry/11-disc-half-plane/06-pdh-tilings.md
source_hash: "ab2ac421"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng Euclid, các đường tròn có bán kính lớn trông giống các đường thẳng, và các đường cong cách một đường thẳng một khoảng cố định là các đường thẳng. Trong mặt phẳng hyperbolic không điều nào đúng. Mỗi điều cho một loại đường cong mới, và mỗi loại là một đường tròn Euclid trong các mô hình.

## Đường horocycle và đường cách đều

::: definition def:pdh-horocycle (Đường horocycle) {lean="none: định nghĩa dùng đường cong liên thông cắt các đường thẳng theo góc vuông, mà thư viện này chưa định nghĩa"}
Cho $p$ là một điểm lý tưởng. Một **đường horocycle** tâm $p$ là một đường cong liên thông cắt mỗi đường thẳng có đầu mút $p$ theo góc vuông.
:::

Trong $\mathbb{U}$ với $p = \infty$, các đường thẳng có đầu mút $p$ là các nửa đường thẳng thẳng đứng, nên một đường horocycle có tiếp tuyến nằm ngang tại mỗi điểm và là một đường thẳng $\operatorname{Im} z = c$. Một phép đẳng cự Möbius đưa $\infty$ đến một điểm thực $p$ biến đường thẳng này thành một đường tròn qua $p$ tiếp xúc với trục thực tại đó. Trong $\mathbb{D}$ các đường horocycle là các đường tròn nằm trong $\mathbb{D}$ tiếp xúc với đường tròn đơn vị, như trong @fig:pdh-horocycles. Đường tròn có điểm thấp nhất $i$ và bán kính Euclid $\rho$ là một đường tròn hyperbolic, và khi $\rho$ tăng nó tiến tới đường horocycle $\operatorname{Im} z = 1$. Vậy một đường horocycle là một đường tròn có tâm ở vô cực. Các phép đẳng cự parabolic $z \mapsto z + t$ (@def:hyb-parabolic) di chuyển mỗi đường horocycle $\operatorname{Im} z = c$ dọc theo chính nó, như các phép quay quanh một điểm di chuyển mỗi đường tròn quanh điểm đó dọc theo chính nó. Cung của $\operatorname{Im} z = c$ từ $x_1 + ic$ đến $x_2 + ic$ có độ dài $|x_2 - x_1|/c$, nên hai đường thẳng có đầu mút $\infty$ tiến lại gần nhau khi chúng đi lên, và khoảng cách giữa chúng tiến tới $0$, như trong @def:hyb-limiting-parallel.

::: definition def:pdh-equidistant (Đường cách đều) {lean="none: định nghĩa dùng khoảng cách từ một điểm tới một đường thẳng, mà thư viện này chưa định nghĩa"}
Cho $\ell$ là một đường thẳng và $h > 0$. Một **đường cách đều** của $\ell$ là tập các điểm ở một phía của $\ell$ có khoảng cách đến $\ell$ bằng $h$. Khoảng cách từ $z$ đến $\ell$ là khoảng cách nhỏ nhất từ $z$ đến một điểm của $\ell$.
:::

Lấy $\ell$ là trục ảo của $\mathbb{U}$, và $z = s e^{i\varphi}$ với $0 < \varphi < \pi/2$. Phép đẳng cự $z \mapsto z/s$ giữ nguyên $\ell$, nên ta có thể lấy $s = 1$. Với một điểm $iy$ của $\ell$,
$$\cosh d(e^{i\varphi}, iy) = 1 + \frac{\cos^2 \varphi + (y - \sin \varphi)^2}{2 y \sin \varphi} = \frac{1 + y^2}{2 y \sin \varphi} \ \ge\ \frac{1}{\sin \varphi},$$
với dấu bằng tại $y = 1$. Vậy khoảng cách từ $s e^{i\varphi}$ đến $\ell$ là $h$ với $\cosh h = 1/\sin \varphi$, và các đường cách đều của $\ell$ là các tia $\arg z = \varphi$ xuất phát từ $0$. Chúng có cùng các đầu mút với $\ell$ nhưng không phải là đường thẳng, vì chúng không cắt trục thực theo góc vuông. Trong $\mathbb{D}$ các đường cách đều của một đường kính là các cung tròn đi qua hai đầu mút của nó.

::: figure fig:pdh-horocycles {fig=g2-pdh-horocycles width=0.5}
Các đường horocycle tâm $1$ (các đường tròn tiếp xúc với đường tròn đơn vị tại $1$) và các đường cách đều của đường kính từ $-i$ đến $i$ (màu nhấn), là các cung đi qua $\pm i$.
:::

## Tam giác lý tưởng

::: definition def:pdh-ideal-triangle (Tam giác lý tưởng)
Một **tam giác lý tưởng** có ba điểm lý tưởng làm các đỉnh và ba đường thẳng nối chúng làm các cạnh. @fig:pdh-ideal cho thấy một tam giác như vậy trong $\mathbb{U}$.
:::

::: lean def:pdh-ideal-triangle
:::

::: proposition prop:pdh-ideal-area (Các tam giác lý tưởng) {lean="none: chứng minh cần diện tích của tam giác bằng độ hụt của nó, mà thư viện này chưa phát biểu"}
Mọi tam giác lý tưởng đều bằng nhau, và mỗi tam giác có diện tích $\pi$.
:::

::: proof
Cho $p$, $q$, $r$ là các đỉnh trong $\mathbb{U}$. Ánh xạ $T(z) = (z, q; p, r)$ trong chứng minh của @prop:pdh-three-points biến $p$, $q$, $r$ thành $0$, $1$, $\infty$, và theo @lem:pmap-cross-ratio-coordinates nó là $z \mapsto (az + b)/(cz + d)$ với $a$, $b$, $c$, $d$ thực. Nếu $ad - bc > 0$, $T$ là một phép đẳng cự. Nếu $ad - bc < 0$, ánh xạ $z \mapsto T(\overline{z})$ là một phép đẳng cự (@thm:pdh-half-plane-isometries), và nó trùng với $T$ trên đường thẳng thực. Trong cả hai trường hợp có một phép đẳng cự biến tam giác thành tam giác lý tưởng có các đỉnh $0$, $1$, $\infty$. Diện tích của tam giác đó là $\pi$ theo @thm:pdh-area-defect.
:::

::: figure fig:pdh-ideal {fig=g2-pdh-ideal width=0.62}
Tam giác lý tưởng có các đỉnh $-1$, $1$ và $\infty$ trong $\mathbb{U}$ (phần tô bóng). Nó vươn ra vô cực, nhưng diện tích của nó là $\int_{-1}^{1} dx / \sqrt{1 - x^2} = \pi$.
:::

Một tam giác lý tưởng không có góc nào để làm nhỏ thêm, nên $\pi$ là diện tích lớn nhất của một tam giác.

## Lát đều

::: definition def:pdh-regular-tiling (Lát đều) {lean="none: định nghĩa dùng các đa giác lồi lát mặt phẳng hyperbolic, mà thư viện này chưa định nghĩa"}
Một **lát đều** $\{p, q\}$ của mặt phẳng hyperbolic là một họ các đa giác lồi bằng nhau phủ kín mặt phẳng. Mỗi đa giác có $p$ cạnh bằng nhau và $p$ góc bằng nhau, hai đa giác bất kỳ hoặc không có điểm chung, hoặc chung một đỉnh, hoặc chung một cạnh, và tại mỗi đỉnh có $q$ đa giác gặp nhau.
:::

::: theorem thm:pdh-tilings (Các lát đều) {lean="none: phát biểu dùng lát đều, mà thư viện này chưa định nghĩa"}
Với $p, q \ge 3$, mặt phẳng hyperbolic có một lát đều $\{p, q\}$ khi và chỉ khi
$$\frac{1}{p} + \frac{1}{q} < \frac{1}{2}.$$
Các viên lát của nó có diện tích $(p - 2)\pi - 2\pi p / q$, và khoảng cách $R$ từ tâm của một viên lát đến các đỉnh của nó thỏa $\cosh R = \cot(\pi/p) \cot(\pi/q)$.
:::

::: proof
$q$ góc tại một đỉnh bằng nhau và có tổng $2\pi$, nên mỗi góc của một viên lát bằng $2\pi/q$. Cắt một viên lát thành $p - 2$ tam giác bằng các đường chéo xuất phát từ một đỉnh. Các góc của các tam giác hợp thành các góc của viên lát, nên theo @thm:pdh-area-defect
$$\operatorname{area} = (p - 2)\pi - p \cdot \frac{2\pi}{q},$$
và giá trị này dương khi và chỉ khi $1/p + 1/q < 1/2$.

Ngược lại, cho $1/p + 1/q < 1/2$. Khi đó $\pi/p + \pi/q < \pi/2$, nên $\tan(\pi/p) \tan(\pi/q) < 1$, và có một $R > 0$ với $\cosh R = \cot(\pi/p) \cot(\pi/q)$. Đặt $p$ điểm $V_k = \tanh(R/2) e^{2\pi i k/p}$ trong $\mathbb{D}$, cách $0$ một khoảng $R$, và nối chúng theo thứ tự bằng các đoạn thẳng. Gọi $M$ là trung điểm của $V_0 V_1$. Phép phản xạ qua đường thẳng $OM$ hoán đổi $V_0$ và $V_1$, nên tam giác $O M V_0$ vuông tại $M$, và góc của nó tại $O$ là $\pi/p$. Gọi $\theta$ là góc của nó tại $V_0$. Định lý côsin cho các góc (@thm:hyb-dual-law-cosines), với góc vuông đối diện cạnh $O V_0$, cho
$$0 = -\cos \frac{\pi}{p} \cos \theta + \sin \frac{\pi}{p} \sin \theta \cosh R,$$
nên $\cot \theta = \tan(\pi/p) \cosh R = \cot(\pi/q)$, và $\theta = \pi/q$. Vậy đa giác có các góc $2\pi/q$. Các phép quay quanh $0$ một góc $2\pi/p$ và các phép phản xạ qua các cạnh của nó sinh ra một nhóm các phép đẳng cự. Định lý đa giác của Poincaré [@poincare1882; @ratcliffe2019] chứng tỏ rằng các ảnh của đa giác dưới nhóm này phủ kín $\mathbb{D}$ và chỉ gặp nhau ở các cạnh và các đỉnh. Ở đây ta không chứng minh định lý đó. @fig:pdh-opening cho thấy trường hợp $\{7, 3\}$.
:::

Với $\{7, 3\}$ công thức cho $\cosh R = \cot(\pi/7) \cot(\pi/3) \approx 1.199$, nên $R \approx 0.621$ và các đỉnh nằm trên $|z| = \tanh(R/2) \approx 0.301$. Mỗi viên lát có diện tích $5\pi - 14\pi/3 = \pi/3$. Trong mặt phẳng, cùng phép đếm góc cho $1/p + 1/q = 1/2$ và ba phép lát $\{3, 6\}$, $\{4, 4\}$ và $\{6, 3\}$.

## Phép lát modula {#sec:pdh-complex link=N5}

Giải tích phức dùng nửa mặt phẳng cùng với một nhóm các ánh xạ có hệ số nguyên. Cho $\Delta$ là tam giác của $\mathbb{U}$ có các đỉnh $i$, $\omega = e^{i\pi/3}$ và $\infty$. Các cạnh của nó nằm trên các đường thẳng $\operatorname{Re} z = 0$, $\operatorname{Re} z = 1/2$ và $|z| = 1$, và các góc của nó là $\pi/2$ tại $i$, $\pi/3$ tại $\omega$ và $0$ tại $\infty$. Theo @thm:pdh-area-defect diện tích của nó là $\pi - \pi/2 - \pi/3 = \pi/6$. Các phép phản xạ qua các cạnh của nó là
$$s_1(z) = -\overline{z}, \qquad s_2(z) = 1 - \overline{z}, \qquad s_3(z) = 1/\overline{z}.$$
Các tích $s_2 s_1(z) = z + 1$ và $s_3 s_1(z) = -1/z$ có ma trận nguyên với định thức $1$, và chúng sinh ra tác động của nhóm modula của @def:ell-modular-group, tác động lên $\mathbb{U}$ bằng các ánh xạ Möbius (@def:conf-mobius). Các ảnh của $\Delta$ dưới nhóm sinh bởi $s_1$, $s_2$, $s_3$ lát kín $\mathbb{U}$, như trong @fig:pdh-modular. Hợp của $\Delta$ và $s_1(\Delta)$ là miền cơ bản của @prop:ell-fundamental-domain, có diện tích $\pi/3$.

::: figure fig:pdh-modular {fig=g2-pdh-modular width=0.9}
Phép lát $\mathbb{U}$ bởi tam giác $\Delta$ có các góc $\pi/2$, $\pi/3$ và $0$ (màu nhấn) cùng các ảnh của nó qua các phép phản xạ qua các cạnh. Mỗi viên lát có diện tích $\pi/6$.
:::

Các song ánh chỉnh hình của $\mathbb{D}$ là các ánh xạ của @thm:conf-disc-automorphisms, và đó là các phép đẳng cự của @thm:pdh-disc-isometries giữ nguyên hướng. Khoảng cách của @def:conf-hyperbolic-distance chính là khoảng cách của ta, vì $d(z, w) = d(0, \varphi_w(z)) = 2 \operatorname{artanh} |\varphi_w(z)|$. Khi đó bổ đề Schwarz-Pick (@thm:conf-schwarz-pick) nói rằng một ánh xạ chỉnh hình từ $\mathbb{D}$ vào chính nó không làm tăng khoảng cách hyperbolic.

::: check chk:pdh-tilings
1. Tìm đường horocycle của $\mathbb{U}$ có tâm $0$ đi qua $i$.
2. Những phép lát nào trong $\{3, 7\}$, $\{4, 4\}$, $\{5, 4\}$ và $\{3, 6\}$ là phép lát hyperbolic? Với mỗi phép lát hyperbolic, cho biết diện tích viên lát.
3. Chứng minh rằng $s_3 s_2$ có cấp $3$.
:::
