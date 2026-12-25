---
title: Phép biến đổi xạ ảnh
source: content/G2-classical-geometry/09-projective-maps/01-pmap-transformations.md
source_hash: "178f5d85"
translator: agent
reviewed_by: ""
---

Cho $F$ là một [[field|trường]] và $V$ là một [[vector-space|không gian vectơ]] trên $F$ có số chiều hữu hạn. Một [[linear-map|ánh xạ tuyến tính]] khả nghịch của $V$ biến các không gian con có số chiều $1$ thành các không gian con có số chiều $1$. Vậy nó di chuyển các điểm của $\mathbf{P}(V)$.

::: definition def:pmap-projective-transformation (Phép biến đổi xạ ảnh)
Cho $A \colon V \to V$ là một ánh xạ tuyến tính khả nghịch. Ánh xạ $f_A \colon \mathbf{P}(V) \to \mathbf{P}(V)$, $[v] \mapsto [Av]$, là **phép biến đổi xạ ảnh** của $A$. Trên $\mathbf{P}^n(F)$, ánh xạ $A$ là một ma trận khả nghịch cỡ $(n + 1) \times (n + 1)$.
:::

::: lean def:pmap-projective-transformation
:::

Ánh xạ này được định nghĩa tốt. Nếu $[v] = [w]$, thì $w = \lambda v$ với $\lambda \ne 0$, nên $Aw = \lambda Av$ và $[Aw] = [Av]$. Ngoài ra $Av \ne 0$ với $v \ne 0$, nên $[Av]$ là một điểm.

Một phép biến đổi xạ ảnh biến đường thẳng thành đường thẳng, vì $A$ biến một không gian con có số chiều $2$ thành một không gian con có số chiều $2$. Nó giữ nguyên quan hệ liên thuộc, vì $U \subseteq W$ kéo theo $AU \subseteq AW$. Nó là một song ánh với nghịch đảo $f_{A^{-1}}$, và $f_A \circ f_B = f_{AB}$. Vậy nhóm tuyến tính tổng quát $\mathrm{GL}(V)$ tác động trên $\mathbf{P}(V)$ bởi $A \cdot [v] = [Av]$, theo nghĩa của @def:act-action.

::: example ex:pmap-chart-map (Một ánh xạ xạ ảnh trong một bản đồ)
Ma trận
$$A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix}$$
biến $[x : y : 1]$ thành $[x : y : x + 1]$. Trong bản đồ $z \ne 0$, đây là ánh xạ $(x, y) \mapsto (x / (x + 1), y / (x + 1))$. Nó biến đường thẳng $x = -1$ thành đường thẳng ở vô cực, và đường thẳng ở vô cực $z = 0$ thành đường thẳng $z = x$, tức là $x = 1$ trong bản đồ. Ánh xạ không xác định trên toàn bộ $F^2$, nhưng nó xác định trên toàn bộ $\mathbf{P}^2(F)$.
:::

Các ánh xạ afin của Chương 5 (@def:afg-affine-map) là các phép biến đổi xạ ảnh giữ nguyên đường thẳng ở vô cực.

::: proposition prop:pmap-affine-maps (Ánh xạ afin như ánh xạ xạ ảnh) {lean="none: thư viện này chưa phát biểu kết quả này"}
Một phép biến đổi xạ ảnh $f_A$ của $\mathbf{P}^2(F)$ biến đường thẳng $z = 0$ thành chính nó khi và chỉ khi $A$ là một bội khác không của một ma trận
$$\begin{pmatrix} M & t \\ 0 & 1 \end{pmatrix}$$
với $M \in \mathrm{GL}_2(F)$ và $t \in F^2$. Trong bản đồ $z \ne 0$, ánh xạ này là ánh xạ afin $x \mapsto Mx + t$.
:::

::: proof
Đường thẳng $z = 0$ là không gian con sinh bởi $e_1$ và $e_2$. Ánh xạ $A$ giữ nguyên nó khi và chỉ khi tọa độ thứ ba của $Ae_1$ và $Ae_2$ bằng $0$, tức là khi hàng cuối của $A$ là $(0, 0, c)$. Khi đó $c \ne 0$, vì $A$ khả nghịch, và ta chia $A$ cho $c$. Ma trận biến $(x, 1)$ thành $(Mx + t, 1)$.
:::

## Hạt nhân của tác động

Các ma trận khác nhau có thể cho cùng một ánh xạ. Ma trận $\lambda I$ với $\lambda \ne 0$ biến $v$ thành $\lambda v$, nên $f_{\lambda I}$ là ánh xạ đồng nhất.

::: proposition prop:pmap-pgl-kernel (Các ma trận cho cùng một ánh xạ) {lean="none: thư viện này có tâm của nhóm tuyến tính tổng quát, nhưng không có phát biểu này"}
Cho $\dim V \ge 2$. Khi đó $f_A = f_B$ khi và chỉ khi $B = \lambda A$ với một $\lambda \ne 0$ nào đó trong $F$.
:::

::: proof
Vì $f_A = f_B$ khi và chỉ khi $f_{A^{-1}B}$ là ánh xạ đồng nhất, ta có thể lấy $A = I$ và chứng minh: nếu $[Bv] = [v]$ với mọi $v \ne 0$, thì $B$ là một bội của $I$. Khi đó mỗi $v \ne 0$ là một [[eigenvector|vectơ riêng]] của $B$, với $Bv = c_v v$. Cho $u$ và $w$ độc lập tuyến tính. Khi đó
$$c_{u + w}(u + w) = B(u + w) = c_u u + c_w w,$$
và tính độc lập cho $c_u = c_{u + w} = c_w$. Vậy mọi $c_v$ đều bằng cùng một số $\lambda$, và $B = \lambda I$.
:::

::: definition def:pmap-pgl (Nhóm tuyến tính xạ ảnh)
**Nhóm tuyến tính xạ ảnh** $\mathrm{PGL}(V)$ là thương của $\mathrm{GL}(V)$ theo nhóm con chuẩn tắc $\{\lambda I : \lambda \ne 0\}$. Ta viết $\mathrm{PGL}_{n+1}(F)$ thay cho $\mathrm{PGL}(F^{n+1})$.
:::

::: lean def:pmap-pgl
:::

Ánh xạ $A \mapsto f_A$ là một đồng cấu từ $\mathrm{GL}(V)$ lên nhóm các phép biến đổi xạ ảnh của $\mathbf{P}(V)$. Theo @prop:pmap-pgl-kernel, hạt nhân của nó là nhóm các ma trận vô hướng. Theo định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism), nhóm các phép biến đổi xạ ảnh đẳng cấu với $\mathrm{PGL}(V)$. Vậy ta xem một phần tử của $\mathrm{PGL}_3(F)$ như một ma trận được xác định sai khác một thừa số khác không, giống như tọa độ của một điểm.

Với một trường hữu hạn $\mathbb{F}_q$, nhóm $\mathrm{GL}_3(\mathbb{F}_q)$ có $(q^3 - 1)(q^3 - q)(q^3 - q^2)$ phần tử: cột thứ nhất là một vectơ khác không bất kỳ, cột thứ hai tránh các bội của cột thứ nhất, và cột thứ ba tránh bao tuyến tính của hai cột đó. Hạt nhân có $q - 1$ phần tử, nên
$$|\mathrm{PGL}_3(\mathbb{F}_q)| = q^3(q^3 - 1)(q^2 - 1).$$
Với $q = 2$, số này là $168$, cấp của nhóm các phép đối xứng của mặt phẳng Fano.

## Phép cộng tuyến

Một phép biến đổi xạ ảnh giữ nguyên đường thẳng. Ta đặt tên cho các ánh xạ có tính chất này.

::: definition def:pmap-collineation (Phép cộng tuyến)
Một **phép cộng tuyến** của một mặt phẳng xạ ảnh là một song ánh của tập điểm của nó biến mỗi đường thẳng thành một đường thẳng.
:::

::: lean def:pmap-collineation
:::

Mọi phép biến đổi xạ ảnh của $\mathbf{P}^2(F)$ đều là một phép cộng tuyến. Điều ngược lại không đúng với một số trường. Trên $\mathbf{P}^2(\mathbb{C})$, ánh xạ $[x : y : z] \mapsto [\bar{x} : \bar{y} : \bar{z}]$ là một phép cộng tuyến, vì liên hợp của một đường thẳng $ax + by + cz = 0$ là đường thẳng $\bar{a}x + \bar{b}y + \bar{c}z = 0$. Nó không phải là ánh xạ xạ ảnh (@exr:pmap-conjugation). @sec:pmap-frames chỉ ra rằng trên $\mathbb{R}$ điều ngược lại đúng.

::: check chk:pmap-transformations
1. Tìm ảnh của điểm $[2 : 3 : 1]$ qua ánh xạ của @ex:pmap-chart-map, và điểm tương ứng của nó trong bản đồ $z \ne 0$.
2. Các ma trận $\begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix}$ và $I$ có cho cùng một phép biến đổi xạ ảnh không? Còn $\operatorname{diag}(1, 1, -1)$ và $\operatorname{diag}(-1, -1, 1)$?
3. $\mathrm{PGL}_3(\mathbb{F}_3)$ có bao nhiêu phần tử?
:::
