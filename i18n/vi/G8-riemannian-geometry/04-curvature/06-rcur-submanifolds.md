---
title: "Đa tạp con"
source: content/G8-riemannian-geometry/04-curvature/06-rcur-submanifolds.md
source_hash: "923d3e66"
translator: agent
reviewed_by: ""
---

Độ cong của một đa tạp con có hai nguồn: độ cong của không gian quanh nó, và cách nó uốn cong trong không gian đó.

## Dạng cơ bản thứ hai

Cho $N$ là một đa tạp Riemann với liên thông $\bar{\nabla}$, và cho $M \subseteq N$ là một đa tạp con với mêtric cảm sinh. Tại $p \in M$, hãy tách $T_pN = T_pM \oplus T_pM^\perp$, và viết $v = v^\top + v^\perp$. Một trường pháp tuyến $\nu$ có $\nu(p) \in T_pM^\perp$.

::: definition def:rcur-second-form (Dạng cơ bản thứ hai)
**Dạng cơ bản thứ hai của một đa tạp con** là $\mathrm{II}(X, Y) = (\bar{\nabla}_X Y)^\perp$ với các trường tiếp xúc $X, Y$ của $M$. Vậy
$$ \bar{\nabla}_X Y = \nabla_X Y + \mathrm{II}(X, Y) . $$ {#eq:rcur-second-form}
**Vectơ độ cong trung bình** là vết của dạng này, $\vec{H} = \sum_i \mathrm{II}(e_i, e_i)$ trong một cơ sở trực chuẩn của $T_pM$. Với một trường pháp tuyến $\nu$, đặt $S_\nu X = -(\bar{\nabla}_X \nu)^\top$.
:::

Theo @prop:lcc-submanifold, phần tiếp xúc trong @eq:rcur-second-form là liên thông Levi-Civita $\nabla$ của $M$. Dạng $\mathrm{II}$ là một tensor đối xứng. Thật vậy, $\mathrm{II}(X, Y) - \mathrm{II}(Y, X)$ là phần pháp tuyến của $\bar{\nabla}_X Y - \bar{\nabla}_Y X = [X, Y]$, và trường này tiếp xúc với $M$. Giá trị tại $p$ chỉ phụ thuộc vào $X_p$, và theo tính đối xứng, chỉ phụ thuộc vào $Y_p$. Từ $X \langle Y, \nu \rangle = 0$ ta được
$$ \langle S_\nu X, Y \rangle = \langle \mathrm{II}(X, Y), \nu \rangle . $$ {#eq:rcur-shape}
Vậy $S_\nu$ là một ánh xạ tuyến tính đối xứng của $T_pM$, và nó chỉ phụ thuộc vào $\nu(p)$. @fig:rcur-second-form cho thấy cả hai phần của một đạo hàm.

::: figure fig:rcur-second-form {fig=g8-rcur-second-form width=1.0}
Mặt paraboloid $z = \frac{1}{2}(x^2 + y^2)$ trong $\mathbb{R}^3$ và trường $\partial_x + x \partial_z$ dọc theo đường cong $y = 0$. (a) Đạo hàm $\bar{\nabla}_X X$ (màu nhấn) tại một điểm, với phần tiếp xúc $\nabla_X X$ và phần pháp tuyến $\mathrm{II}(X, X)$ của nó. (b) Vectơ pháp tuyến đơn vị $\nu$ dọc theo cùng đường cong đó. Nó quay, và vectơ tiếp xúc $S_\nu X = -\bar{\nabla}_X \nu$ đo sự quay này. Các mũi tên trong (b) được vẽ ngắn hơn.
:::

Với một mặt trong $\mathbb{R}^3$ có vectơ pháp tuyến đơn vị $\nu$, số $\langle \mathrm{II}(X, Y), \nu \rangle$ là [[second-fundamental-form|dạng cơ bản thứ hai]] của G3. Độ cong trung bình của @def:gcv-mean-curvature là $\frac{1}{2} \langle \vec{H}, \nu \rangle$, vì nó là một trung bình, còn $\vec{H}$ là một tổng.

Một đường cong $\gamma$ trong $M$ có $\bar{D}_t \gamma' = D_t \gamma' + \mathrm{II}(\gamma', \gamma')$. Nếu $\mathrm{II} = 0$, thì các đường trắc địa của $M$ là các đường trắc địa của $N$, nên $M$ là [[totally-geodesic-submanifold|hoàn toàn trắc địa]]. Ngược lại, cho $M$ hoàn toàn trắc địa và $v \in T_pM$. Đường trắc địa $\gamma$ của $N$ với $\gamma'(0) = v$ ở lại trong $M$ trong một thời gian ngắn, và $\bar{D}_t \gamma' = 0$. Vậy cả hai phần bằng $0$, và $\mathrm{II}(v, v) = 0$ với mọi $v$. Theo tính đối xứng, $\mathrm{II} = 0$.

## Các phương trình Gauss và Codazzi

Với một trường pháp tuyến $\nu$, đặt $\nabla^\perp_X \nu = (\bar{\nabla}_X \nu)^\perp$. Gọi $(\nabla_X \mathrm{II})(Y, Z)$ là $\nabla^\perp_X (\mathrm{II}(Y, Z)) - \mathrm{II}(\nabla_X Y, Z) - \mathrm{II}(Y, \nabla_X Z)$.

::: theorem thm:rcur-gauss-codazzi (Các phương trình Gauss và Codazzi)
Cho $\bar{R}$ là tensor độ cong của $N$. Với các vectơ $X, Y, Z, W$ tiếp xúc với $M$ tại một điểm,
$$ R(X, Y, Z, W) = \bar{R}(X, Y, Z, W) + \langle \mathrm{II}(X, W), \mathrm{II}(Y, Z) \rangle - \langle \mathrm{II}(X, Z), \mathrm{II}(Y, W) \rangle , $$ {#eq:rcur-gauss}
$$ \big( \bar{R}(X, Y) Z \big)^\perp = (\nabla_X \mathrm{II})(Y, Z) - (\nabla_Y \mathrm{II})(X, Z) . $$ {#eq:rcur-codazzi}
Nói riêng, với $u, v \in T_pM$ trực chuẩn,
$$ K_M(u, v) = K_N(u, v) + \langle \mathrm{II}(u, u), \mathrm{II}(v, v) \rangle - |\mathrm{II}(u, v)|^2 . $$ {#eq:rcur-gauss-sectional}
:::

::: proof
Áp dụng @eq:rcur-second-form hai lần cho các trường tiếp xúc, và tách đạo hàm của trường pháp tuyến $\mathrm{II}(Y, Z)$:
$$ \bar{\nabla}_X \bar{\nabla}_Y Z = \nabla_X \nabla_Y Z + \mathrm{II}(X, \nabla_Y Z) + \nabla^\perp_X \big( \mathrm{II}(Y, Z) \big) - S_{\mathrm{II}(Y, Z)} X . $$
Trừ đi cùng công thức đó với $X$ và $Y$ đổi chỗ, và trừ đi $\bar{\nabla}_{[X, Y]} Z = \nabla_{[X, Y]} Z + \mathrm{II}([X, Y], Z)$. Phần tiếp xúc của $\bar{R}(X, Y) Z$ là $R(X, Y) Z - S_{\mathrm{II}(Y, Z)} X + S_{\mathrm{II}(X, Z)} Y$. Tích với $W$ và @eq:rcur-shape cho @eq:rcur-gauss. Với $[X, Y] = \nabla_X Y - \nabla_Y X$, phần pháp tuyến là vế phải của @eq:rcur-codazzi. Với công thức cuối cùng, đặt $X = W = u$ và $Y = Z = v$ trong @eq:rcur-gauss.
:::

Với một mặt trong $\mathbb{R}^3$, đây là các phương trình của G3 (@thm:egr-gauss-equation, @thm:egr-codazzi). Khi đó @eq:rcur-gauss-sectional nói rằng $K$ là định thức của dạng cơ bản thứ hai trong một cơ sở trực chuẩn của mặt phẳng tiếp xúc.

::: example ex:rcur-hypersurface (Các siêu mặt của $\mathbb{R}^{n+1}$)
Cho $M$ có số chiều $n$ và một trường pháp tuyến đơn vị $\nu$, và cho $e_1, \dots, e_n$ là một cơ sở trực chuẩn gồm các vectơ riêng của $S_\nu$ với các giá trị riêng $\kappa_1, \dots, \kappa_n$. Khi đó $\mathrm{II}(e_i, e_j) = \kappa_i \delta_{ij} \nu$, và
$$ K(e_i, e_j) = \kappa_i \kappa_j \quad (i \ne j) , \qquad \operatorname{scal} = \Big( \sum_i \kappa_i \Big)^2 - \sum_i \kappa_i^2 . $$ {#eq:rcur-hypersurface}
Mặt cầu bán kính $r$ với $\nu = x/r$ có $\bar{\nabla}_X \nu = X/r$. Vậy $\mathrm{II}(X, Y) = -\frac{1}{r} \langle X, Y \rangle \nu$, mọi $\kappa_i = -\frac{1}{r}$, và ta lại được $K = \frac{1}{r^2}$. Vectơ độ cong trung bình của nó là $\vec{H} = -\frac{n}{r} \nu$, và vectơ này hướng về tâm.
:::

Các tích $\kappa_1 \kappa_2$, $\kappa_2 \kappa_3$ và $\kappa_1 \kappa_3$ không thể cùng âm. Vậy không có siêu mặt nào của $\mathbb{R}^4$ có $K < 0$ với mọi mặt phẳng tại một điểm.

## Ý nghĩa của một mặt phẳng

Riemann mô tả độ cong bằng các mặt tạo bởi các đường trắc địa [@riemann1868]. Lấy một mặt phẳng $\sigma \subseteq T_pM$, và đặt $S = \exp_p(D)$ với một đĩa nhỏ $D$ quanh $0$ trong $\sigma$. Mặt nhúng này gồm các đường trắc địa ngắn có hướng thuộc $\sigma$.

::: corollary cor:rcur-riemann-meaning (Định nghĩa của Riemann)
Độ cong thiết diện $K(\sigma)$ là độ cong Gauss tại $p$ của mặt $S = \exp_p(D)$ với mêtric cảm sinh.
:::

::: proof
Ta có $T_pS = \sigma$, vì $d(\exp_p)_0$ là ánh xạ đồng nhất (@prop:rgeo-exp-local). Với $v \in \sigma$, đường cong $\gamma(t) = \exp_p(tv)$ là một đường trắc địa của $M$ và nằm trong $S$. Như trên, $\mathrm{II}(v, v) = 0$. Do đó $\mathrm{II} = 0$ tại $p$, và @eq:rcur-gauss-sectional cho $K_S(p) = K(\sigma)$.
:::

::: example ex:rcur-heisenberg-discs (Hai đĩa trong nhóm Heisenberg)
Trên $\mathbb{R}^3$, lấy mêtric $dx^2 + dy^2 + \big( dz - \frac{1}{2}(x \, dy - y \, dx) \big)^2$. Các đường thẳng qua $0$ trong mặt phẳng $z = 0$ là các đường trắc địa (@exr:rcur-heisenberg). Vậy mặt phẳng $\sigma$ của $\partial_x$ và $\partial_y$ tại $0$ cho một đĩa trong mặt phẳng $z = 0$. Trong tọa độ cực, $x \, dy - y \, dx = r^2 d\theta$, và mêtric cảm sinh là $dr^2 + \big( r^2 + \frac{1}{4} r^4 \big) d\theta^2$. Với $f = r \sqrt{1 + \frac{1}{4} r^2} = r + \frac{1}{8} r^3 + \dots$, giới hạn của $-f''/f$ tại $r = 0$ là $-\frac{3}{4}$. Vậy $K(\sigma) = -\frac{3}{4}$. Mặt phẳng của $\partial_x$ và $\partial_z$ có $K = +\frac{1}{4}$. Độ dài của các đường tròn cho thấy hai dấu này (@fig:rcur-exp-surface).
:::

::: figure fig:rcur-exp-surface {fig=g8-rcur-exp-surface width=1.0}
Các đĩa tạo bởi các đường trắc địa trong nhóm Heisenberg. (a) Mặt $\exp_0(D)$ với mặt phẳng của $\partial_x$ và $\partial_z$, cùng các đường trắc địa của nó từ $0$ và các đường tròn của nó. Nó xoắn ra khỏi mặt phẳng của đường tròn nét đứt. (b) Độ dài của đường tròn bán kính $r$, chia cho $2\pi r$, với mặt phẳng này và với mặt phẳng của $\partial_x$ và $\partial_y$. Các parabol nét đứt là $1 - \frac{1}{6} K r^2$.
:::

::: check chk:rcur-submanifolds
1. Tính $\mathrm{II}$ của mặt trụ $x^2 + y^2 = 1$ trong $\mathbb{R}^3$, và từ đó tìm $K$.
2. Một mặt trong $S^3$ là hoàn toàn trắc địa. Độ cong Gauss của nó bằng bao nhiêu?
3. Cho $M \subseteq \mathbb{R}^m$ là một mặt với $\vec{H} = 0$. Chứng tỏ rằng $K \le 0$.
:::
