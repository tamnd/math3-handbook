---
title: Sự phân loại
source: content/G2-classical-geometry/02-plane-isometries/04-ipl-classification.md
source_hash: "722e0ddd"
translator: agent
reviewed_by: ""
---

Theo @thm:ipl-three-reflections, mỗi phép đẳng cự là một tích của nhiều nhất ba phép phản xạ. Trước hết ta tìm mọi tích của hai phép phản xạ.

::: proposition prop:ipl-two-reflections (Hai phép phản xạ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\ell$ và $m$ là các đường thẳng.

1. Nếu $\ell$ và $m$ song song, cho $\mathbf{w}$ là vectơ từ một điểm của $\ell$ đến điểm gần nhất của $m$. Khi đó $\sigma_m \sigma_\ell = \tau_{2\mathbf{w}}$, phép tịnh tiến theo hai lần vectơ từ $\ell$ đến $m$.
2. Nếu $\ell$ và $m$ gặp nhau tại $P$, và $\theta$ là góc quay $\ell$ thành $m$ quanh $P$, thì $\sigma_m \sigma_\ell = \rho_{P, 2\theta}$.
:::

@fig:ipl-two-reflections cho thấy hai trường hợp.

::: proof
(1) Cho $\mathbf{n}$ là một vectơ pháp tuyến đơn vị của cả hai đường thẳng, $p$ là một điểm của $\ell$ và $q = p + \mathbf{w}$ là điểm gần nhất của $m$, nên $\mathbf{w} = ((q - p) \cdot \mathbf{n}) \mathbf{n}$. Với $y = \sigma_\ell(x)$, ta có $y \cdot \mathbf{n} = -x \cdot \mathbf{n} + 2 p \cdot \mathbf{n}$. Khi đó
$$\sigma_m(y) = y - 2 (y \cdot \mathbf{n} - q \cdot \mathbf{n}) \mathbf{n} = x + 2 \big( (q - p) \cdot \mathbf{n} \big) \mathbf{n} = x + 2\mathbf{w}.$$

(2) Cho $\ell_0$ và $m_0$ là các đường thẳng qua $O$ song song với $\ell$ và $m$. Công thức của @def:ipl-reflection với điểm $P$ cho $\sigma_\ell(x) = P + \sigma_{\ell_0}(x - P)$, và tương tự với $m$. Vậy $\sigma_m \sigma_\ell(x) = P + \sigma_{m_0} \sigma_{\ell_0}(x - P)$, và chỉ cần xét trường hợp $P = O$. Cho $\ell$ và $m$ có các phương $\varphi$ và $\varphi + \theta$. Theo @prop:ipl-o2, tích là $S_{\varphi + \theta} S_\varphi$. Nhân ra và dùng các công thức cộng: $S_\beta S_\alpha = R_{2(\beta - \alpha)}$. Vậy tích là $R_{2\theta}$.
:::

::: figure fig:ipl-two-reflections {fig=g2-ipl-two-reflections width=1}
Hai phép phản xạ. Đường viền nét đứt là ảnh của tam giác xám qua $\ell$, và tam giác tô màu là ảnh của tam giác đó qua $m$. (a) Với các đường thẳng song song $\ell$ và $m$, cách nhau $d$, tam giác dời đi $2d$. (b) Với các đường thẳng $\ell$ và $m$ gặp nhau tại $P$ dưới góc $\theta$, tam giác quay quanh $P$ một góc $2\theta$.
:::

Chỉ góc giữa hai đường thẳng và khoảng cách giữa chúng là quan trọng. Vậy một phép quay $\rho_{P, \alpha}$ là $\sigma_m \sigma_\ell$ với mỗi cặp đường thẳng qua $P$ tạo với nhau góc $\alpha/2$, và ta có thể chọn tự do một trong hai đường thẳng. Tương tự, một phép tịnh tiến $\tau_{\mathbf{v}}$ là $\sigma_m \sigma_\ell$ với mỗi cặp đường thẳng vuông góc với $\mathbf{v}$ cách nhau $\lVert \mathbf{v} \rVert / 2$. Ta dùng sự tự do này trong @sec:ipl-composition.

Các tích của ba phép phản xạ cho một loại mới.

::: definition def:ipl-glide (Phép đối xứng trượt)
Một **phép đối xứng trượt** là một ánh xạ $\tau_{\mathbf{v}} \sigma_\ell$, trong đó $\ell$ là một đường thẳng và $\mathbf{v} \ne 0$ là một vectơ song song với $\ell$. Đường thẳng $\ell$ là [trục]{.idx sub="của một phép đối xứng trượt"} của nó.
:::

::: lean def:ipl-glide
:::

Phép phản xạ và phép tịnh tiến giao hoán, vì $\sigma_\ell(x + \mathbf{v}) = \sigma_\ell(x) + \mathbf{v}$ khi $\mathbf{v}$ song song với $\ell$. Một phép đối xứng trượt không có điểm bất động, vì nó dời mỗi điểm của $\ell$ theo $\mathbf{v}$ và đưa mỗi điểm khác sang phía bên kia của $\ell$. Bình phương của nó là phép tịnh tiến $\tau_{2\mathbf{v}}$. Một chuỗi dấu chân trên cát là hoa văn của một phép đối xứng trượt, như trong @fig:ipl-glide.

::: figure fig:ipl-glide {fig=g2-ipl-glide width=0.85}
Các dấu chân dọc theo trục $\ell$ của một phép đối xứng trượt $g$. Ánh xạ $g$ dời mỗi bàn chân trái đến bàn chân phải kế tiếp và mỗi bàn chân phải đến bàn chân trái kế tiếp. Ánh xạ $g^2$ là phép tịnh tiến dời mỗi bàn chân đến bàn chân kế tiếp cùng bên.
:::

::: theorem thm:ipl-chasles (Phân loại các phép đẳng cự của mặt phẳng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mỗi phép đẳng cự của mặt phẳng là đúng một trong các loại sau:

1. ánh xạ đồng nhất;
2. một phép tịnh tiến $\tau_{\mathbf{v}}$ với $\mathbf{v} \ne 0$;
3. một phép quay $\rho_{P, \theta}$ với $\theta$ không phải là bội của $2\pi$;
4. một phép phản xạ $\sigma_\ell$;
5. một phép đối xứng trượt.
:::

::: proof
Viết phép đẳng cự dưới dạng $f(x) = Ax + b$ theo @thm:ipl-affine.

Cho $f$ là thuận. Theo @prop:ipl-o2, $A = R_\theta$. Nếu $R_\theta = I$ thì $f$ là ánh xạ đồng nhất hoặc một phép tịnh tiến. Nếu không thì $\det(I - R_\theta) = 2 - 2\cos\theta > 0$, nên phương trình $x = R_\theta x + b$ có đúng một nghiệm $c$. Khi đó $b = c - R_\theta c$ và $f(x) = c + R_\theta(x - c) = \rho_{c, \theta}(x)$.

Cho $f$ là nghịch. Theo @prop:ipl-o2, $A = S_\varphi$, ma trận này giữ nguyên vectơ đơn vị $\mathbf{u}$ có phương $\varphi$ và đổi dấu vectơ pháp tuyến đơn vị $\mathbf{n}$. Viết $b = s\mathbf{u} + t\mathbf{n}$. Cho $\ell$ là đường thẳng gồm các điểm $a\mathbf{u} + (t/2)\mathbf{n}$, với $a$ thuộc $\mathbb{R}$. Điểm $(t/2)\mathbf{n}$ nằm trên $\ell$, và $\mathbf{n}$ là một vectơ pháp tuyến đơn vị của $\ell$. Vậy theo @def:ipl-reflection,
$$\sigma_\ell(x) = x - 2 (x \cdot \mathbf{n}) \mathbf{n} + t\mathbf{n} = Ax + t\mathbf{n},$$
vì $x \mapsto x - 2(x \cdot \mathbf{n})\mathbf{n}$ là phép phản xạ qua đường thẳng đi qua $O$ có phương $\mathbf{u}$. Khi đó $f = \tau_{s\mathbf{u}} \sigma_\ell$. Đây là một phép phản xạ nếu $s = 0$ và một phép đối xứng trượt có trục $\ell$ nếu $s \ne 0$.

Năm loại khác nhau ở các điểm bất động và ở dấu của $\det A$. Ánh xạ đồng nhất giữ nguyên mọi điểm, một phép tịnh tiến không giữ điểm nào, một phép quay giữ một điểm, một phép phản xạ giữ một đường thẳng, và một phép đối xứng trượt không giữ điểm nào. Trong hai loại không có điểm bất động, một phép tịnh tiến là thuận và một phép đối xứng trượt là nghịch.
:::

Định lý mang tên Michel Chasles, người đã phân loại các phép dời của một vật rắn trong không gian năm 1830 [@chasles1830]. Bảng dưới đây đếm số phép phản xạ mà mỗi loại cần. Một phép đẳng cự thuận cần một số chẵn, và một phép đẳng cự nghịch cần một số lẻ, theo @cor:ipl-orientation. Một phép đối xứng trượt không có điểm bất động, nên nó không phải là một phép phản xạ, và nó cần ba phép.

| Loại | Điểm bất động | $\det A$ | Số phép phản xạ ít nhất |
| --- | --- | --- | --- |
| ánh xạ đồng nhất | mọi điểm | $1$ | $0$ |
| phép tịnh tiến | không có | $1$ | $2$ |
| phép quay | một điểm | $1$ | $2$ |
| phép phản xạ | một đường thẳng | $-1$ | $1$ |
| phép đối xứng trượt | không có | $-1$ | $3$ |

::: check chk:ipl-classification
1. Các đường thẳng $x = 1$ và $x = 4$ là $\ell$ và $m$. Tìm $\sigma_m \sigma_\ell$ và $\sigma_\ell \sigma_m$.
2. Tìm loại của $(x, y) \mapsto (-x + 2, y + 3)$, và trục của nó.
3. Một tích của bốn phép phản xạ có thể là một phép đối xứng trượt không? Nó có thể là một phép quay không?
:::
