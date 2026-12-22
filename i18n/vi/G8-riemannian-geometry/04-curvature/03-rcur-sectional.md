---
title: "Độ cong thiết diện"
source: content/G8-riemannian-geometry/04-curvature/03-rcur-sectional.md
source_hash: "932129b0"
translator: agent
reviewed_by: ""
---

::: definition def:rcur-sectional (Độ cong thiết diện)
Cho $\sigma \subseteq T_pM$ là một mặt phẳng, tức là một không gian con có số chiều $2$, với cơ sở $u, v$. **Độ cong thiết diện** của $\sigma$ là
$$ K(\sigma) = K(u, v) = \frac{\langle R(u, v) v, u \rangle}{|u|^2 |v|^2 - \langle u, v \rangle^2} . $$ {#eq:rcur-sectional}
:::

Mẫu số là bình phương diện tích của hình bình hành dựng trên $u$ và $v$. Một phép đổi cơ sở bằng một ma trận có định thức $d$ nhân cả tử số và mẫu số với $d^2$, vì $R(u, v, z, w)$ phản đối xứng theo $u, v$ và theo $z, w$. Vậy $K(\sigma)$ chỉ phụ thuộc vào mặt phẳng.

Với $n = 2$ có một mặt phẳng tại mỗi điểm, và $K$ là một hàm trên $M$. Ta gọi nó là độ cong Gauss cả khi $M$ không nằm trong $\mathbb{R}^3$. Với một mặt trong $\mathbb{R}^3$, nó là [[gauss-curvature|độ cong Gauss]] của G3, như ta đã thấy sau @eq:rcur-chart. Trong một khung trực chuẩn, @ex:lcc-warped-frame cho $K = -f''/f$ với mêtric $dr^2 + f(r)^2 d\theta^2$.

::: example ex:rcur-spheroid (Một ellipsoid tròn xoay)
Quay elip có các bán trục $1$ và $c$ quanh trục có nửa độ dài $c$. Điểm $(\sin\varphi \cos\theta, \sin\varphi \sin\theta, c \cos\varphi)$ cho mêtric $w^2 d\varphi^2 + \sin^2\varphi \, d\theta^2$ với $w^2 = \cos^2\varphi + c^2 \sin^2\varphi$. Độ dài cung $r$ của đường cong sinh có $dr = w \, d\varphi$. Với $f = \sin\varphi$, ta được $\frac{df}{dr} = \frac{\cos\varphi}{w}$. Vì $w^2 + (c^2 - 1) \cos^2\varphi = c^2$ nên đạo hàm cấp hai là $-\frac{c^2 \sin\varphi}{w^4}$, và $K = \frac{c^2}{w^4}$. Tại hai cực $K = c^2$, và trên xích đạo $K = 1/c^2$.
:::

## Các mặt phẳng xác định tensor

::: proposition prop:rcur-sectional-determines (Độ cong thiết diện xác định tensor)
Cho $R$ và $R'$ thuộc $\mathcal{R}(V)$. Nếu $R(u, v, v, u) = R'(u, v, v, u)$ với mọi $u, v \in V$, thì $R = R'$.
:::

::: proof
Hiệu $D = R - R'$ thuộc $\mathcal{R}(V)$, và $D(u, v, v, u) = 0$ với mọi $u, v$. Thay $u$ bằng $u + w$. Các số hạng hỗn hợp cho $D(u, v, v, w) + D(w, v, v, u) = 0$. Theo các tính đối xứng, hai số hạng này bằng nhau: $D(w, v, v, u) = D(v, u, w, v) = D(u, v, v, w)$. Vậy $D(u, v, v, w) = 0$. Bây giờ thay $v$ bằng $v + z$. Ta được $D(u, v, z, w) = -D(u, z, v, w)$, nên $D$ phản đối xứng theo đối số thứ hai và thứ ba. Nó cũng phản đối xứng theo đối số thứ nhất và thứ hai. Do đó nó không đổi qua một phép hoán vị vòng quanh của ba đối số đầu, và đồng nhất thức Bianchi thứ nhất nói rằng $3D = 0$.
:::

::: corollary cor:rcur-constant (Độ cong hằng)
Tại một điểm $p$, mọi mặt phẳng có độ cong thiết diện $k$ khi và chỉ khi
$$ R(X, Y) Z = k \big( \langle Y, Z \rangle X - \langle X, Z \rangle Y \big) \qquad \text{với mọi } X, Y, Z \in T_pM . $$ {#eq:rcur-constant}
:::

::: proof
Vế phải của @eq:rcur-constant, ghép với $W$, là một dạng trong $\mathcal{R}(T_pM)$, và $K(\sigma) = k$ với dạng này. Theo @prop:rcur-sectional-determines, nó là dạng duy nhất như vậy.
:::

Trong một bản đồ, $R_{ijkl} = k \, (g_{il} g_{jk} - g_{ik} g_{jl})$. Ta nói rằng $M$ có độ cong hằng $k$ nếu mọi mặt phẳng tại mọi điểm có $K(\sigma) = k$.

::: example ex:rcur-models (Ba không gian mô hình)
Cho $\kappa$ là $1$, $0$ hoặc $-1$, và lấy mêtric $g = \big( 1 + \frac{\kappa}{4} |x|^2 \big)^{-2} \sum_i (dx^i)^2$. Với $\kappa = 1$, đây là mặt cầu đơn vị $S^n$ trong bản đồ chiếu nổi, và với $\kappa = -1$, đây là $\mathbb{H}^n$ trong mô hình quả cầu của @prop:rmet-hyperbolic-models. Trong cả hai trường hợp, ta đã đặt $\frac{x}{2}$ thay cho các tọa độ thông thường. Vì $g_{ij} = \big( 1 - \frac{\kappa}{2} |x|^2 + \dots \big) \delta_{ij}$ nên tại $x = 0$ các đạo hàm cấp một triệt tiêu, và $\partial_k \partial_l g_{ij} = -\kappa \, \delta_{kl} \delta_{ij}$. Theo @eq:rcur-chart,
$$ R_{ijkl} = \tfrac{\kappa}{2} \big( {-\delta_{ik} \delta_{jl}} - \delta_{jl} \delta_{ik} + \delta_{il} \delta_{jk} + \delta_{jk} \delta_{il} \big) = \kappa \, ( \delta_{il} \delta_{jk} - \delta_{ik} \delta_{jl} ) . $$
Vậy mọi mặt phẳng tại điểm này có độ cong $\kappa$. Theo @prop:rmet-models-symmetric, có một phép đẳng cự biến điểm này thành một điểm khác tùy ý. Do đó $S^n$, $\mathbb{R}^n$ và $\mathbb{H}^n$ có các độ cong hằng $1$, $0$ và $-1$.
:::

Nếu bạn nhân $g$ với một hằng số $c^2$, thì $\nabla$ và $R(X, Y)Z$ không đổi, và $K$ được chia cho $c^2$. Vậy $S^n(r)$ có độ cong $1/r^2$.

## Một tích

::: example ex:rcur-two-spheres (Các mặt phẳng trong tích của hai mặt cầu)
Cho $M = S^2 \times S^2$ với mêtric tích, và viết $u = u_1 + u_2$ với các phần của một vectơ trong hai nhân tử. Theo @exr:lcc-product, tensor độ cong là tổng của hai tensor, nên
$$ \langle R(u, v)v, u \rangle = |u_1 \wedge v_1|^2 + |u_2 \wedge v_2|^2 , \qquad |a \wedge b|^2 = |a|^2 |b|^2 - \langle a, b \rangle^2 . $$ {#eq:rcur-product}
Với $u, v$ trực chuẩn, đây là $K(u, v)$. Với $|u_1|^2 = a$ và $|v_1|^2 = b$, ta được $0 \le K(u, v) \le ab + (1 - a)(1 - b) \le 1$. Giá trị $1$ ứng với hai mặt phẳng tiếp xúc của hai nhân tử. Giá trị $0$ ứng với một mặt phẳng có một hướng từ mỗi nhân tử. Mặt phẳng đó tiếp xúc với một xuyến phẳng, tích của hai đường tròn lớn.

Để thấy các giá trị ở giữa, cho $(e_1, e_2)$ và $(f_1, f_2)$ là các cơ sở trực chuẩn trong hai nhân tử, và lấy mặt phẳng của $u = \cos\alpha \, e_1 + \sin\alpha \, f_1$ và $v = \cos\beta \, e_2 + \sin\beta \, f_2$. Khi đó $K = \cos^2\alpha \cos^2\beta + \sin^2\alpha \sin^2\beta$ (@fig:rcur-planes).
:::

::: figure fig:rcur-planes {fig=g8-rcur-planes width=1.0}
Độ cong thiết diện của các mặt phẳng của $S^2 \times S^2$ trong @ex:rcur-two-spheres. (a) Các đường mức của $K$ theo các góc $\alpha$ và $\beta$. Giá trị $1$ ở hai góc đối nhau, và giá trị $0$ ở hai góc còn lại. (b) Hàm $K$ dọc theo đường chéo $\alpha = \beta$ và dọc theo $\alpha + \beta = 90^\circ$. Mọi mặt phẳng với $\alpha = 45^\circ$ có $K = \frac{1}{2}$.
:::

::: check chk:rcur-sectional
1. Tính $K$ với mêtric $dr^2 + e^{2r} d\theta^2$.
2. Các độ cong thiết diện của $S^2(r) \times \mathbb{R}$ là những số nào?
3. Tìm một cặp trực chuẩn trong $S^2 \times S^2$ với $K(u, v) = \frac{1}{4}$.
:::
