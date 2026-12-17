---
title: Nửa mặt phẳng
source: content/G2-classical-geometry/11-disc-half-plane/04-pdh-half-plane.md
source_hash: "322aa221"
translator: agent
reviewed_by: ""
---

Một ánh xạ Möbius biến đường tròn đơn vị thành một đường tròn suy rộng, và biến đĩa thành một phía của đường tròn suy rộng đó. Nếu đường tròn ảnh là một đường thẳng, đĩa đi tới một nửa mặt phẳng, và mặt phẳng hyperbolic có thêm một hình vẽ thứ hai. Trong hình vẽ này, các phép đẳng cự là các ma trận thực.

::: definition def:pdh-half-plane (Mô hình nửa mặt phẳng)
Đặt $\mathbb{U} = \{ z \in \mathbb{C} : \operatorname{Im} z > 0 \}$ và đặt $\psi(z) = i (1 + z)/(1 - z)$. **Mô hình nửa mặt phẳng** là $\mathbb{U}$ với khoảng cách $d(\psi z, \psi w) = d(z, w)$ của $\mathbb{D}$ và với ảnh của các đường thẳng của $\mathbb{D}$ làm các đường thẳng của nó.
:::

Ta gọi $\psi$ là ánh xạ Cayley. Các điểm lý tưởng của $\mathbb{U}$ là các số thực và điểm $\infty$.

::: proposition prop:pdh-cayley-map (Ánh xạ Cayley)
Ánh xạ $\psi$ là một ánh xạ Möbius, và với $z$ và $w$ thuộc $\mathbb{C} \setminus \{ 1 \}$
$$\operatorname{Im} \psi(z) = \frac{1 - |z|^2}{|1 - z|^2}, \qquad \psi(z) - \psi(w) = \frac{2 i (z - w)}{(1 - z)(1 - w)}.$$
Vậy $\psi$ biến $\mathbb{D}$ lên $\mathbb{U}$ và biến đường tròn đơn vị lên đường thẳng thực cùng với $\infty$. Nó biến $0$, $1$, $-1$ thành $i$, $\infty$, $0$.
:::

::: proof
Nhân $\psi(z) = i(1 + z)/(1 - z)$ với $(1 - \overline{z})/(1 - \overline{z})$. Tử số trở thành $i(1 + z - \overline{z} - |z|^2)$, có phần ảo là $1 - |z|^2$, và mẫu số trở thành $|1 - z|^2$. Với công thức thứ hai, $(1 + z)(1 - w) - (1 + w)(1 - z) = 2(z - w)$. Vậy $\operatorname{Im} \psi(z) > 0$ đúng khi $|z| < 1$, và $\psi$ biến $\mathbb{D}$ vào $\mathbb{U}$. Ánh xạ ngược của nó $w \mapsto (w - i)/(w + i)$ biến $\mathbb{U}$ vào $\mathbb{D}$, vì $|w - i| < |w + i|$ khi $\operatorname{Im} w > 0$.
:::

## Khoảng cách và đường thẳng

::: theorem thm:pdh-distance-half-plane (Khoảng cách trong nửa mặt phẳng)
Với $z$ và $w$ thuộc $\mathbb{U}$,
$$\cosh d(z, w) = 1 + \frac{|z - w|^2}{2 \operatorname{Im} z \operatorname{Im} w}.$$
:::

::: proof
Đặt $z = \psi(\zeta)$ và $w = \psi(\omega)$. Theo @prop:pdh-cayley-map,
$$\frac{|z - w|^2}{2 \operatorname{Im} z \operatorname{Im} w} = \frac{4 |\zeta - \omega|^2}{|1 - \zeta|^2 |1 - \omega|^2} \cdot \frac{|1 - \zeta|^2 |1 - \omega|^2}{2 (1 - |\zeta|^2)(1 - |\omega|^2)} = \frac{2 |\zeta - \omega|^2}{(1 - |\zeta|^2)(1 - |\omega|^2)},$$
và theo @prop:pdh-distance-disc, biểu thức này bằng $\cosh d(\zeta, \omega) - 1$.
:::

Với hai điểm $i a$ và $i b$ trên trục ảo, với $0 < a < b$, công thức cho $\cosh d = (a^2 + b^2)/(2ab) = \cosh \ln(b/a)$, nên
$$d(i a, i b) = \ln \frac{b}{a}.$$
Đặc biệt $d(i, 2i) = \ln 2$, và trục thực xa mọi điểm một khoảng vô hạn. Ánh xạ $\psi$ là một ánh xạ Möbius, nên nó giữ nguyên góc và biến đường tròn suy rộng thành đường tròn suy rộng. Các đường thẳng của $\mathbb{D}$ gặp đường tròn đơn vị dưới góc vuông, nên các đường thẳng của $\mathbb{U}$ là phần nằm trong $\mathbb{U}$ của các đường tròn suy rộng gặp đường thẳng thực dưới góc vuông. Đó là các nửa đường thẳng thẳng đứng và các nửa đường tròn có tâm trên đường thẳng thực, như trong @fig:pdh-half-plane.

::: figure fig:pdh-half-plane {fig=g2-pdh-half-plane width=0.9}
Bên trái: các đường thẳng của $\mathbb{D}$, với đường kính từ $-1$ tới $1$ (màu nhấn). Bên phải: ảnh của chúng qua ánh xạ Cayley $\psi$. Đường kính màu nhấn trở thành trục ảo, và các đường thẳng có đầu mút $1$ trở thành các nửa đường thẳng thẳng đứng.
:::

## Các phép đẳng cự

::: theorem thm:pdh-half-plane-isometries (Các phép đẳng cự của nửa mặt phẳng)
Các phép đẳng cự của $\mathbb{U}$ là các ánh xạ
$$z \mapsto \frac{a z + b}{c z + d} \quad (ad - bc > 0) \qquad \text{và} \qquad z \mapsto \frac{a \overline{z} + b}{c \overline{z} + d} \quad (ad - bc < 0),$$
với $a$, $b$, $c$, $d$ thực. Các ánh xạ loại thứ nhất giữ nguyên định hướng, và chúng lập thành một nhóm đẳng cấu với $\mathrm{PSL}_2(\mathbb{R}) = \mathrm{SL}_2(\mathbb{R}) / \{ \pm I \}$.
:::

::: proof
Với $a$, $b$, $c$, $d$ thực và $T(z) = (az + b)/(cz + d)$,
$$\operatorname{Im} T(z) = \frac{(ad - bc) \operatorname{Im} z}{|cz + d|^2}, \qquad T(z) - T(w) = \frac{(ad - bc)(z - w)}{(cz + d)(cw + d)}.$$
Nếu $ad - bc > 0$, công thức thứ nhất cho thấy $T$ biến $\mathbb{U}$ thành chính nó, và khi đó các thừa số triệt tiêu trong @thm:pdh-distance-half-plane, nên $T$ là một phép đẳng cự. Phép phản xạ $z \mapsto -\overline{z}$ là một phép đẳng cự, và một ánh xạ loại thứ hai là một ánh xạ loại thứ nhất thực hiện sau nó, vì $(a \overline{z} + b)/(c \overline{z} + d) = (-a(-\overline{z}) + b)/(-c(-\overline{z}) + d)$.

Ngược lại, mỗi phép đẳng cự là một tích của nhiều nhất ba phép phản xạ (@thm:hyb-three-reflections), nên chỉ cần chứng tỏ rằng mỗi phép phản xạ của $\mathbb{U}$ có dạng thứ hai. Một phép phản xạ của $\mathbb{D}$ là phép nghịch đảo $\iota$ qua một đường thẳng $K$ của $\mathbb{D}$ (@thm:pdh-disc-isometric). Ánh xạ $\psi \iota \psi^{-1}$ là phản Möbius, giữ cố định từng điểm của đường tròn suy rộng $\psi(K)$, và không phải là ánh xạ đồng nhất. Phép nghịch đảo qua $\psi(K)$ có cùng các tính chất đó. Tích của hai ánh xạ này là một ánh xạ Möbius giữ cố định ba điểm của $\psi(K)$, nên theo @prop:pdh-three-points nó là ánh xạ đồng nhất, và phép phản xạ là phép nghịch đảo qua $\psi(K)$. Với nửa đường tròn có tâm $x_0$ và bán kính $r$, phép này là
$$z \mapsto x_0 + \frac{r^2}{\overline{z} - x_0} = \frac{x_0 \overline{z} + r^2 - x_0^2}{\overline{z} - x_0},$$
với định thức $-r^2 < 0$. Với đường thẳng đứng $\operatorname{Re} z = x_0$, nó là $z \mapsto 2x_0 - \overline{z}$, với định thức $-1$.

Các ma trận thực tác động như trong @thm:pdh-inversive-mobius, và tích của các ma trận thực là ma trận thực, có định thức bằng tích các định thức. Vậy các phép đẳng cự là các ánh xạ trong danh sách. Một ma trận thực có định thức dương là một bội dương của một ma trận thuộc $\mathrm{SL}_2(\mathbb{R})$, và hai ma trận của $\mathrm{SL}_2(\mathbb{R})$ cho cùng một ánh xạ chỉ khi chúng sai khác thừa số $\pm 1$ (@prop:pmap-pgl-kernel).
:::

Ba loại của @thm:hyb-classification dễ thấy trong $\mathbb{U}$. Ánh xạ $z \mapsto z + 1$ chỉ giữ cố định $\infty$, nên nó là parabolic. Ánh xạ $z \mapsto 2z$ giữ cố định các điểm lý tưởng $0$ và $\infty$, nên nó là một phép tịnh tiến dọc theo trục ảo, một đoạn $\ln 2$. Ánh xạ $z \mapsto (z \cos \theta + \sin \theta)/(-z \sin \theta + \cos \theta)$ giữ cố định $i$, nên nó là eliptic. Đạo hàm của nó tại $i$ là $e^{2i\theta}$, nên nó là phép quay quanh $i$ một góc $2\theta$.

## Khoảng cách từ tỉ số kép

::: proposition prop:pdh-distance-cross-ratio (Khoảng cách và tỉ số kép)
Cho $z \ne w$ thuộc $\mathbb{U}$, và cho $p$ và $q$ là các đầu mút của đường thẳng qua chúng. Khi đó
$$d(z, w) = \big| \ln (z, w; p, q) \big|,$$
với tỉ số kép của @def:pmap-cross-ratio cho các số phức.
:::

::: proof
Một phép đẳng cự $T$ loại thứ nhất biến $p$ và $q$ thành $0$ và $\infty$. Với $p$ và $q$ thực, lấy $T(z) = \pm (z - p)/(z - q)$, với dấu làm cho định thức dương; lấy $T(z) = z - p$ khi $q = \infty$, và $T(z) = -1/(z - q)$ khi $p = \infty$. Nó giữ nguyên khoảng cách và tỉ số kép (@thm:pmap-cross-ratio-invariant). Đường thẳng qua $T z$ và $T w$ có các đầu mút $0$ và $\infty$, nên nó là trục ảo, và $T z = i a$ và $T w = i b$. Theo @lem:pmap-cross-ratio-coordinates,
$$(ia, ib; 0, \infty) = \frac{0 - ia}{0 - ib} = \frac{a}{b},$$
và $d(ia, ib) = |\ln(b/a)|$.
:::

Chương 12 tìm một công thức cùng loại trong mô hình Klein, với một thừa số $1/2$, dưới dạng khoảng cách mà một đường cônic cho phần bên trong của nó.

::: check chk:pdh-half-plane
1. Tìm $d(i, 1 + i)$ trong $\mathbb{U}$.
2. Tìm đường thẳng của $\mathbb{U}$ qua $-1 + i$ và $1 + i$, cùng các đầu mút của nó.
3. Chứng tỏ rằng $z \mapsto -1/z$ là một phép đẳng cự của $\mathbb{U}$ và tìm điểm bất động của nó.
:::
