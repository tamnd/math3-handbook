---
title: "Mômen động lượng và lực xuyên tâm"
source: content/C8-classical-mechanics/01-newton-two-body/04-nwtn-central.md
source_hash: "a8860bb1"
translator: agent
reviewed_by: ""
---

Mặt trời kéo một hành tinh dọc theo đường thẳng nối chúng. Một lực như vậy không thể xoay hành tinh quanh tâm, và từ đó có một hằng số mới: mômen động lượng. Nó giữ chuyển động trong một mặt phẳng và cho định luật thứ hai của Kepler. Sau đó năng lượng rút gọn chuyển động về một bậc tự do [@arnold1989, §§7-8].

## Mômen động lượng và trường xuyên tâm

::: definition def:nwtn-angular-momentum (Mômen động lượng)
Với một điểm khối lượng $m$ tại $\mathbf{x}$, ta gọi $\mathbf{M} = m \, \mathbf{x} \times \mathbf{x}'$ là **mômen động lượng** của nó đối với gốc tọa độ, với [[cross-product|tích có hướng]] của @def:cross-product. Mômen lực của một lực $\mathbf{F}$ tại $\mathbf{x}$ là $\mathbf{x} \times \mathbf{F}$.
:::

::: lean def:nwtn-angular-momentum
:::

Mỗi thành phần của $\mathbf{x} \times \mathbf{x}'$ là một tổng các tích, nên quy tắc đạo hàm của tích đúng. Nếu $m\mathbf{x}'' = \mathbf{F}$, thì vì $\mathbf{x}' \times \mathbf{x}' = \mathbf{0}$ theo @prop:cross-rules,
$$ \mathbf{M}' = m \, \mathbf{x}' \times \mathbf{x}' + m \, \mathbf{x} \times \mathbf{x}'' = \mathbf{x} \times \mathbf{F} . $$ {#eq:nwtn-torque}

::: definition def:nwtn-central-force (Lực xuyên tâm)
Một **lực xuyên tâm** là một trường $\mathbf{F}(\mathbf{x}) = f(\lvert \mathbf{x} \rvert) \, \mathbf{x}/\lvert \mathbf{x} \rvert$ trên $\mathbb{R}^3 \setminus \{\mathbf{0}\}$, với $f$ thuộc lớp $C^1$ trên $(0, \infty)$.
:::

::: lean def:nwtn-central-force
:::

Một lực xuyên tâm là bảo toàn: với $U(r) = -\int_1^r f(s) \, ds$ và $r = \lvert \mathbf{x} \rvert$, $-\nabla U(r) = -U'(r) \, \mathbf{x}/r = \mathbf{F}$. Ngược lại, mỗi thế năng $U(\lvert \mathbf{x} \rvert)$ thuộc lớp $C^2$ cho một lực xuyên tâm với $f = -U'$.

::: proposition prop:nwtn-central-planar (Chuyển động trong một trường xuyên tâm là phẳng)
Cho một điểm chuyển động trong một trường xuyên tâm. Khi đó:

1. mômen động lượng $\mathbf{M}$ của nó không đổi;
2. nếu $\mathbf{M} \ne \mathbf{0}$, chuyển động nằm trong mặt phẳng qua $\mathbf{0}$ trực giao với $\mathbf{M}$;
3. nếu $\mathbf{M} = \mathbf{0}$, chuyển động nằm trên một đường thẳng qua $\mathbf{0}$.
:::

::: proof
1. Lực là $c\mathbf{x}$ với $c = f(r)/r$, và $\mathbf{x} \times (c\mathbf{x}) = c(\mathbf{x} \times \mathbf{x}) = \mathbf{0}$. Vậy $\mathbf{M}' = \mathbf{0}$ theo @eq:nwtn-torque.

2. Theo @prop:cross-orthogonal, $\mathbf{x} \cdot (\mathbf{x} \times \mathbf{x}') = 0$, nên $\mathbf{x}(t) \cdot \mathbf{M} = 0$ tại mỗi thời điểm.

3. Phần này là @exr:nwtn-central-planar.
:::

::: lean prop:nwtn-central-planar
:::

@exr:nwtn-lean-torque kiểm tra bước $\mathbf{x} \times (c\mathbf{x}) = \mathbf{0}$ trong Lean. Từ đây trở đi, cho $\mathbf{M} = M\mathbf{e}_3$ với $M > 0$. Chuyển động nằm trong mặt phẳng $x_3 = 0$, và $\mathbf{x} \ne \mathbf{0}$, vì $\mathbf{x} \times \mathbf{x}' \ne \mathbf{0}$. Vậy có các tọa độ cực $r(t) > 0$ và $\theta(t)$ thuộc lớp $C^2$ với $\mathbf{x} = r\mathbf{e}_r$, trong đó $\mathbf{e}_r = (\cos\theta, \sin\theta, 0)$ và $\mathbf{e}_\theta = (-\sin\theta, \cos\theta, 0)$. Khi đó
$$ \mathbf{x}' = r' \mathbf{e}_r + r\theta' \mathbf{e}_\theta , \qquad \mathbf{x}'' = (r'' - r\theta'^2) \mathbf{e}_r + (2r'\theta' + r\theta'') \mathbf{e}_\theta , $$ {#eq:nwtn-polar-velocity}
và $\mathbf{x} \times \mathbf{x}' = r^2\theta' \mathbf{e}_3$. Vậy
$$ M = m r^2 \theta' . $$ {#eq:nwtn-m-polar}
Góc tăng, và nó quay nhanh ở nơi $r$ nhỏ.

## Định luật thứ hai của Kepler

Góc $\theta$ tăng, nên $r$ là một hàm của $\theta$. Giữa các thời điểm $t_0 < t_1$, nếu góc tăng nhiều nhất $2\pi$, thì đoạn thẳng từ $\mathbf{0}$ đến $\mathbf{x}$ quét một miền có diện tích, theo @thm:polar-integral với $f = 1$, là
$$ S = \int_{\theta(t_0)}^{\theta(t_1)} \frac12 r^2 \, d\theta = \int_{t_0}^{t_1} \frac12 r^2 \theta' \, dt . $$

::: corollary cor:nwtn-areal (Định luật thứ hai của Kepler)
Trong một trường xuyên tâm, đoạn thẳng từ tâm đến điểm quét các diện tích bằng nhau trong các thời gian bằng nhau, với tốc độ $S' = M/(2m)$.
:::

::: proof
Theo @eq:nwtn-m-polar, $\frac12 r^2 \theta' = M/(2m)$ không đổi. Một khoảng thời gian mà trong đó góc tăng nhiều hơn $2\pi$ là một tổng của các khoảng ngắn hơn.
:::

::: lean cor:nwtn-areal
:::

Định luật này đúng trong mọi trường xuyên tâm. @fig:nwtn-areal cho thấy nó trên quỹ đạo xuyên suốt của @fig:nwtn-opening, với $m = 1$, $\mathbf{M} = \mathbf{x}_0 \times \mathbf{v}_0 = (0, 0, 1.2)$ và tốc độ quét $0.6$.

::: figure fig:nwtn-areal {fig=c8-nwtn-areal width=0.8}
Định luật thứ hai của Kepler trên quỹ đạo xuyên suốt. Mỗi hình quạt tô đậm được quét trong thời gian $T/12$, trong đó $T = 14.993321$ là chu kỳ. Gần tiêu điểm các hình quạt ngắn và rộng, xa tiêu điểm chúng dài và hẹp. Cả sáu hình đều có diện tích $MT/24 = 0.749666$ với sai số $10^{-6}$.
:::

## Thế năng hiệu dụng

::: definition def:nwtn-effective-potential (Thế năng hiệu dụng)
Với một điểm khối lượng $m$ trong trường xuyên tâm có thế năng $U(r)$ và với mômen động lượng $M > 0$, ta gọi $U_{\mathrm{eff}}(r) = U(r) + M^2/(2mr^2)$ là **thế năng hiệu dụng**.
:::

::: lean def:nwtn-effective-potential
:::

Số hạng mới là động năng $\frac12 m r^2\theta'^2$ của phần quay, viết theo @eq:nwtn-m-polar như một hàm của $r$.

::: proposition prop:nwtn-effective-potential (Rút gọn về một bậc tự do)
Khoảng cách $r(t)$ thỏa mãn
$$ m r'' = -U_{\mathrm{eff}}'(r) , $$ {#eq:nwtn-radial}
năng lượng là $E = \frac12 m r'^2 + U_{\mathrm{eff}}(r)$, và góc suy ra từ $\theta' = M/(mr^2)$. Chuyển động ở lại nơi $U_{\mathrm{eff}}(r) \le E$.
:::

::: proof
Theo @eq:nwtn-polar-velocity, phần $\mathbf{e}_r$ của $m\mathbf{x}'' = -U'(r)\mathbf{e}_r$ là $m(r'' - r\theta'^2) = -U'(r)$. Theo @eq:nwtn-m-polar, $m r\theta'^2 = M^2/(mr^3)$, nên $m r'' = -U'(r) + M^2/(mr^3) = -U_{\mathrm{eff}}'(r)$. Ngoài ra $\lvert \mathbf{x}' \rvert^2 = r'^2 + r^2\theta'^2$, nên $E = \frac12 m r'^2 + M^2/(2mr^2) + U(r)$.
:::

::: lean prop:nwtn-effective-potential
:::

Vậy @sec:nwtn-one-degree áp dụng cho $r$. Nếu $U_{\mathrm{eff}} = E$ tại $r_{\min} < r_{\max}$, $U_{\mathrm{eff}} < E$ giữa chúng, và $U_{\mathrm{eff}}'(r_{\min}) < 0 < U_{\mathrm{eff}}'(r_{\max})$, thì theo @prop:nwtn-period, $r$ dao động giữa các điểm quay lại $r_{\min}$ và $r_{\max}$.

::: example ex:nwtn-running-effective (Quỹ đạo xuyên suốt)
Quỹ đạo xuyên suốt có $m = 1$, lực $-\mathbf{x}/\lvert\mathbf{x}\rvert^3$, nên $U = -1/r$, và $M = 1.2$. Vậy $U_{\mathrm{eff}} = -1/r + 0.72/r^2$ và $E = 0.72 - 1 = -0.28$. Các điểm quay lại là nghiệm của $0.28 r^2 - r + 0.72 = 0$, nên $r = (1 \pm 0.44)/0.56$: $r_{\min} = 1$ và $r_{\max} = 18/7 = 2.571429$. Cực tiểu của $U_{\mathrm{eff}}$ ở $r = 1.44$, với giá trị $-0.347222$. @fig:nwtn-effective-potential cho thấy đồ thị.
:::

::: figure fig:nwtn-effective-potential {fig=c8-nwtn-effective-potential width=0.85}
Thế năng hiệu dụng $-1/r + 0.72/r^2$ của quỹ đạo xuyên suốt (màu nhấn) nằm trên $U = -1/r$ (đứt nét). Mức $E = -0.28$ gặp nó tại các điểm quay lại $r = 1$ và $r = 2.571429$.
:::

::: example ex:nwtn-circular (Một quỹ đạo tròn)
Một quỹ đạo tròn bán kính $r_0$ có $r$ không đổi, nên $U_{\mathrm{eff}}'(r_0) = 0$. Với $U = -k/r$, điều này nghĩa là $k/r_0^2 = M^2/(m r_0^3)$. Khi đó tốc độ $v = r_0\theta' = M/(m r_0)$ là
$$ v = \sqrt{\frac{k}{m r_0}} = \sqrt{\frac{G m_0}{r_0}} $$
với một tâm có khối lượng $m_0$, trong đó $k = G m_0 m$. Theo các đơn vị xuyên suốt, tốc độ tròn tại $r_0 = 1$ là $1$. Quỹ đạo xuyên suốt xuất phát nhanh hơn, nên nó đi lên ra xa tâm.
:::

::: pitfall pit:nwtn-m-zero (Mômen động lượng bằng không)
Với $\mathbf{M} = \mathbf{0}$, điểm chuyển động trên một đường thẳng qua tâm. Trong một trường hút, nó có thể rơi vào tâm, nơi lực không được xác định, và khi đó nghiệm chấm dứt. Các tọa độ cực của mục này cần $M > 0$.
:::

::: check chk:nwtn-central
1. Một khối lượng đơn vị tại $(2, 0, 0)$ có vận tốc $(0, 0.5, 0.5)$. Hãy tìm $\mathbf{M}$ và mặt phẳng chuyển động của nó trong một trường xuyên tâm.
2. Quỹ đạo xuyên suốt mất bao lâu để quét toàn bộ đường elip của nó, có diện tích $\pi ab$ với $a = 25/14$ và $b = 1.603567$?
3. Với $U = -1/r$, $m = 1$ và $M = 1$, cực tiểu của $U_{\mathrm{eff}}$ ở đâu, và năng lượng của quỹ đạo tròn ở đó là bao nhiêu?
:::
