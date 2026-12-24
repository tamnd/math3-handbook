---
title: Lời giải
source: content/G2-classical-geometry/11-disc-half-plane/solutions.md
source_hash: "c38c3939"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pdh-inversion
1. $1/(2 - 2i) = (1 + i)/4$.
2. Bộ ba $(1, -2, 3)$ đi đến $(3, -2, 1)$, tức là $|z - 2/3|^2 = 1/9$: đường tròn có tâm $2/3$ và bán kính $1/3$. Các điểm $1$ và $3$ đi đến $1$ và $1/3$.
3. Có: bình phương khoảng cách giữa hai tâm là $4 = 1 + 3$.
:::

::: answer chk:pdh-inversive-group
1. Bộ ba là $(1, -1, 0)$, nên $M$ có các hàng $(1, 0)$ và $(1, -1)$, và phép nghịch đảo là $z \mapsto \overline{z}/(\overline{z} - 1)$.
2. $T(z) = (iz + 1)/(-iz + 1)$. Nó biến $0$ thành $1$, $\infty$ thành $i/(-i) = -1$, và $1$ thành $(1 + i)/(1 - i) = i$.
3. Không. Tỉ số kép $(2i, 1; i, -1) = 2i/(3 + i) = (1 + 3i)/5$ không thực. Ngoài ra, đường tròn duy nhất qua $1$, $i$ và $-1$ là đường tròn đơn vị.
:::

::: answer chk:pdh-disc
1. $\ln(1.9/0.1) = \ln 19 \approx 2.944$ và $\ln 199 \approx 5.293$.
2. $\langle n, n \rangle = 2 - 1 = 1$. Bộ ba là $(-1, \sqrt{2}, -1)$, tức là $|z - \sqrt{2}|^2 = 1$: tâm $\sqrt{2}$ và bán kính $1$. Nó cắt đường tròn đơn vị theo góc vuông, vì $2 = 1 + 1$.
3. $z \mapsto (z - 1/2)/(1 - z/2) = (2z - 1)/(2 - z)$, với $\theta = 0$ vì $1$ phải đi đến $1$.
:::

::: answer chk:pdh-half-plane
1. $\cosh d = 1 + 1/2 = 3/2$, nên $d = \ln((3 + \sqrt{5})/2) \approx 0.962$.
2. Nửa đường tròn $|z| = \sqrt{2}$, với các đầu mút $\pm \sqrt{2}$.
3. Ma trận có các hàng $(0, -1)$ và $(1, 0)$, là ma trận thực với định thức $1$. Các điểm bất động là nghiệm của $z^2 = -1$, và điểm nằm trong $\mathbb{U}$ là $i$.
:::

::: answer chk:pdh-metric
1. Độ dài là $\int_0^1 dt = 1$, trong khi $d(i, 1 + i) \approx 0.962$ theo câu tự kiểm tra trước. Đoạn nằm ngang không phải là một đường thẳng.
2. $\pi - \pi/2 - \pi/4 - \pi/8 = \pi/8$.
3. Tâm $i \cosh(\ln 2) = 5i/4$ và bán kính $\sinh(\ln 2) = 3/4$.
:::

::: answer chk:pdh-tilings
1. Đường tròn $|z - i/2| = 1/2$ bỏ đi điểm $0$.
2. $\{3, 7\}$ và $\{5, 4\}$ là hyperbolic, với diện tích viên lát $\pi - 6\pi/7 = \pi/7$ và $3\pi - 10\pi/4 = \pi/2$. $\{4, 4\}$ và $\{3, 6\}$ có $1/p + 1/q = 1/2$ và lát mặt phẳng Euclid.
3. $s_3 s_2 (z) = 1/\overline{(1 - \overline{z})} = 1/(1 - z)$. Áp dụng nó ba lần cho $z \mapsto 1/(1 - z) \mapsto (z - 1)/z \mapsto z$. Nó là phép quay quanh $\omega$ một góc $2\pi/3$.
:::

::: answer chk:pdh-compute
1. $\lambda(0) = (1, 0, 0)$ và $\lambda(1/2) = (5/4, 1, 0)$, với tích có hướng $(0, 0, 1)$. Bộ ba $(0, i, 0)$ là đường thẳng $2 \operatorname{Im} z = 0$, đường kính thực.
2. $\lambda(1/2) = (5/4, 1, 0)$ và $\lambda(i/2) = (5/4, 0, 1)$, với tích có hướng $(1, -5/4, -5/4)$. Bộ ba $(1, -5(1 + i)/4, 1)$ có tâm $5(1 + i)/4$ và bán kính $\sqrt{50/16 - 1} = \sqrt{34}/4 \approx 1.458$.
:::

## Bài tập

::: solution exr:pdh-invert-line
Đường thẳng $z + \overline{z} - 2 = 0$ có bộ ba $(0, 1, -2)$, và ảnh của nó là $(-2, 1, 0)$, tức là $|z|^2 = \operatorname{Re} z$, hay $|z - 1/2| = 1/2$. Đó là đường tròn có tâm $1/2$ và bán kính $1/2$, và nó đi qua $0$, ảnh của $\infty$.
:::

::: solution exr:pdh-distance-disc
$d(0, 1/2) = \ln((1 + 1/2)/(1 - 1/2)) = \ln 3$. Với khoảng cách thứ hai, $\cosh d = 1 + 2 \cdot 1 / (9/16) = 41/9$, và $\cosh(2 \ln 3) = (9 + 1/9)/2 = 41/9$, nên $d = 2 \ln 3$. Điểm $0$ nằm trên đoạn thẳng từ $-1/2$ đến $1/2$, và phép quay một góc $\pi$ cho thấy nó là trung điểm.
:::

::: solution exr:pdh-distance-half
$d(i, 2i) = \ln 2$. Với khoảng cách thứ hai, $\cosh d = 1 + 4/2 = 3$, nên $d = \ln(3 + 2\sqrt{2}) \approx 1.763$.
:::

::: solution exr:pdh-cross-ratio-conjugate
Viết $\iota(z) = M(\overline{z})$ với một ánh xạ Möbius $M$. Tỉ số kép là một thương của các tích của các hiệu, nên phép liên hợp $z \mapsto \overline{z}$ biến nó thành số liên hợp của nó, còn $M$ giữ nguyên nó (@thm:pmap-cross-ratio-invariant). Nếu một điểm là $\infty$, dùng công thức của @lem:pmap-cross-ratio-coordinates với các thừa số chứa $\infty$ bị bỏ đi, và lập luận vẫn đúng.
:::

::: solution exr:pdh-half-turn
$h = e^{i\pi} \varphi_a$, nên $h$ là một phép đẳng cự loại thứ nhất theo @thm:pdh-disc-isometries, và $h(0) = a$, $h(a) = 0$. Tiếp theo,
$$h(h(z)) = \frac{a - (a - z)/(1 - \overline{a} z)}{1 - \overline{a}(a - z)/(1 - \overline{a} z)} = \frac{(1 - |a|^2) z}{1 - |a|^2} = z.$$
Ánh xạ $h$ giữ nguyên đường thẳng qua $0$ và $a$ và hoán đổi hai điểm này, nên nó giữ cố định trung điểm $m$ của đoạn thẳng. Nó là phép quay quanh $m$ một góc $\pi$, tức là phép quay nửa vòng.
:::

::: solution exr:pdh-orthogonal-through-two
Nếu đường tròn $K$ qua $z$ trực giao với đường tròn đơn vị, phép nghịch đảo $\iota_{0,1}$ biến $K$ thành chính nó (@thm:pdh-orthogonal-fixed), nên $1/\overline{z}$ nằm trên $K$. Ngược lại, nếu $K$ đi qua $z$ và $1/\overline{z} \ne z$, phần 2 của @thm:pdh-orthogonal-fixed cho thấy $K$ trực giao với đường tròn đơn vị. Với $1/2$ và $(1 + i)/2$, đường tròn cũng đi qua $2$. Tâm của nó nằm trên $\operatorname{Re} z = 5/4$, và điều kiện cách đều $1/2$ và $(1 + i)/2$ cho tâm $5/4 + i/4$ và bán kính $\sqrt{10}/4$. Bộ ba $(1, -(5 + i)/4, 1)$ của nó có $A = C$, đúng như mong đợi.
:::

::: solution exr:pdh-circumference-half
$|z'(t)| = \sinh r$ và $\operatorname{Im} z = \cosh r + \sinh r \sin t$, nên
$$L = \int_0^{2\pi} \frac{\sinh r \, dt}{\cosh r + \sinh r \sin t} = \frac{2 \pi \sinh r}{\sqrt{\cosh^2 r - \sinh^2 r}} = 2\pi \sinh r.$$
:::

::: solution exr:pdh-triangle-area
Diện tích là $\pi - \pi/2 - \pi/4 - \pi/6 = \pi/12$. Cạnh dài nhất là cạnh huyền $c$, vì $\cosh c = \cosh a \cosh b$. Theo @thm:hyb-dual-law-cosines với góc vuông là $\gamma$, $\cosh c = \cot(\pi/4) \cot(\pi/6) = \sqrt{3}$, nên $c \approx 1.146$.
:::

::: solution exr:pdh-classify-half
Cả ba ma trận đều có định thức $1$. Ánh xạ $(2z + 1)/(z + 1)$ có các điểm bất động $z^2 - z - 1 = 0$, nên là $(1 \pm \sqrt{5})/2$ trên biên. Nó là phép tịnh tiến dọc theo nửa đường tròn giữa hai điểm đó, và vết $3$ của nó lớn hơn $2$. Ánh xạ $(z - 1)/z$ có $z^2 - z + 1 = 0$, nên là $\omega = (1 + i\sqrt{3})/2$ trong $\mathbb{U}$. Nó là eliptic, phép quay quanh $\omega$ cấp $3$ của @ex:pdh-two-inversions. Ánh xạ $z/(z + 1)$ có $z^2 = 0$, nên chỉ có điểm lý tưởng $0$. Nó là parabolic, với vết $2$.
:::

::: solution exr:pdh-horocycle-length
Trên cung có $\operatorname{Im} z = 1$, nên độ dài là $\int |dx| = |t|$. Theo @thm:pdh-distance-half-plane, $\cosh d = 1 + t^2/2$, nên $2 \sinh^2(d/2) = t^2/2$ và $\sinh(d/2) = |t|/2$. Với $t$ lớn, $d \approx 2 \ln |t|$, nhỏ hơn nhiều so với $|t|$.
:::

::: solution exr:pdh-inversion-circles-proof
Cho $C$ có tâm $O$ và bán kính $r$, và cho $k \ne 0$ là phương tích của $O$ đối với $K$. Với $P$ trên $K$, gọi $P^*$ là giao điểm thứ hai của đường thẳng $OP$ với $K$ ($P^* = P$ với một tiếp tuyến). Theo @prop:cir-power, $\overrightarrow{OP^*} = (k / OP^2) \, \overrightarrow{OP}$ với dấu của $k$. Phép nghịch đảo cho $\overrightarrow{O \iota(P)} = (r^2/OP^2) \, \overrightarrow{OP} = (r^2/k) \, \overrightarrow{OP^*}$. Khi $P$ chạy trên $K$ thì $P^*$ cũng vậy, nên $\iota(K)$ là ảnh của $K$ qua phép vị tự tâm $O$ tỉ số $r^2/k$, và đó là một đường tròn.
:::

::: solution exr:pdh-disc-isometric-proof
Với $x = \sigma^{-1}(z)$, $k = 2 \operatorname{Re}(\overline{B} z) - n_3 (1 + |z|^2)$. Nhân các tọa độ của $r_n x = x - 2 \langle x, n \rangle n$ với $1 - |z|^2$: hai tọa độ đầu cho $2z - 2kB$ ở dạng phức, và $1 + x_3$ cho $2 - 2k n_3$. Vậy $\sigma(r_n x) = (z - kB)/(1 - k n_3)$. Phép nghịch đảo qua $C_n = (-n_3, B, -n_3)$ là $(n_3 - B \overline{z})/(\overline{B} - n_3 \overline{z})$. Nhân chéo:
$$(z - kB)(\overline{B} - n_3 \overline{z}) - (n_3 - B \overline{z})(1 - k n_3) = 2 \operatorname{Re}(\overline{B} z) - n_3(1 + |z|^2) - k(|B|^2 - n_3^2) = k - k = 0.$$
:::

::: solution exr:pdh-area-gauss
Các đoạn thẳng từ $P$ đến ba đỉnh cắt tam giác lý tưởng thành ba tam giác, mỗi tam giác có hai đỉnh lý tưởng. Các góc của chúng tại $P$ có tổng $2\pi$, nên khi viết các góc này là $\pi - \theta_i$, ta có $\theta_1 + \theta_2 + \theta_3 = \pi$, và tổng các diện tích là $\pi$ (@prop:pdh-ideal-area). Mỗi bộ ba như vậy đều xuất hiện, khi di chuyển $P$. Cho $\theta_3 \to 0$: khi đó $f(\theta) + f(\pi - \theta) = \pi$. Thế lại: $f(\theta_1) + f(\theta_2) = \pi - f(\pi - \theta_1 - \theta_2) = f(\theta_1 + \theta_2)$. Một hàm cộng tính liên tục có dạng $c\theta$, và $f(\theta) + f(\pi - \theta) = \pi$ cho $c = 1$.
:::

::: solution exr:pdh-tiling-angles
Góc tại đỉnh $\alpha(s)$ là một góc Euclid trong $\mathbb{D}$ và phụ thuộc liên tục vào $s$. Với $s$ nhỏ, các đường tròn chứa các cạnh có bán kính tiến tới $\infty$, nên đa giác tiến tới một $p$-giác đều Euclid, với góc $(p - 2)\pi/p$. Khi $s \to 1$ các đỉnh tiến tới các điểm lý tưởng, và hai đường thẳng có chung một đầu mút gặp nhau theo góc $0$ tại đó, nên $\alpha(s) \to 0$. Nếu $1/p + 1/q < 1/2$, thì $0 < 2\pi/q < (p - 2)\pi/p$, và định lý giá trị trung gian cho một $s$ với $\alpha(s) = 2\pi/q$.
:::

::: solution exr:pdh-tiling-count
Với $\{7, 3\}$ các số đếm ứng với các độ sâu $0$ đến $5$ là $1, 8, 29, 85, 232, 617$. Với $\{5, 4\}$ chúng là $1, 6, 21, 61, 166, 441$, và với $\{4, 5\}$ chúng là $1, 5, 17, 45, 109, 257$. Các lớp tăng theo hệ số gần $2.6$ với $\{7, 3\}$ và $\{5, 4\}$ và gần $2.3$ với $\{4, 5\}$. Độ sâu tăng như khoảng cách từ $0$, nên các số đếm tăng theo hàm mũ, như diện tích $4\pi \sinh^2(r/2) \approx \pi e^r$. Trong mặt phẳng Euclid số đếm đến độ sâu $k$ tăng như $k^2$.
:::

::: solution exr:pdh-fuchsian
Đưa đỉnh chung về $0$ trong $\mathbb{D}$. Hai cạnh là các đường kính tạo góc $\pi/l$, các phép phản xạ qua chúng là các phép phản xạ Euclid, và tích của chúng là phép quay một góc $2\pi/l$ (@prop:ipl-two-reflections), có cấp $l$. Tam giác $(2, 3, 7)$ có diện tích $\pi - \pi/2 - \pi/3 - \pi/7 = \pi/42$. Một viên lát của $\{7, 3\}$ có diện tích $\pi/3 = 14 \cdot \pi/42$, và nó gồm $14$ tam giác $O M V$ trong chứng minh của @thm:pdh-tilings, với các góc $\pi/7$, $\pi/2$ và $\pi/3$.
:::

::: solution exr:pdh-beltrami
Đường thẳng $L_n$ nằm trong mặt phẳng $n^{\perp}$ qua $0$, và phép chiếu từ $0$ biến nó vào đường thẳng giao của $n^{\perp}$ với mặt phẳng $x_3 = 1$. Vì $x_1^2 + x_2^2 < x_3^2$, ảnh nằm bên trong đĩa đơn vị, và các đầu mút của $L_n$ đi đến hai điểm của đường tròn đơn vị. Vậy ảnh là một dây cung. Trong $\mathbb{D}$, với $x = \sigma^{-1}(z)$, $(x_1 + i x_2)/x_3 = 2z/(1 + |z|^2)$. Đây là mô hình Klein của Chương 12.
:::

::: solution exr:pdh-circle-limit
Đưa đường thẳng về trục ảo của $\mathbb{U}$. Các đường cách đều là các tia $\arg z = \varphi$, cắt trục thực theo góc $\varphi$, và $\cosh h = 1/\sin \varphi$. Các ánh xạ Möbius giữ nguyên góc, nên điều tương tự đúng trong $\mathbb{D}$. Ở đây $\cos \omega \approx 0.1742$, nên $\omega \approx 79.97^\circ$, và $\cosh h = 1/\sin \omega \approx 1.0155$, nên $h \approx 0.176$.
:::
