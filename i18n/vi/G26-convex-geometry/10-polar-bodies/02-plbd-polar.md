---
title: "Vật thể cực"
source: content/G26-convex-geometry/10-polar-bodies/02-plbd-polar.md
source_hash: "f8180ac0"
translator: agent
reviewed_by: ""
---

## Các quy tắc cho tập cực

Tập cực $A^\circ$ của một tập $A$ là giao của các nửa không gian đóng $\{ y : \langle x, y \rangle \le 1 \}$ với $x \in A$. Vì vậy $A^\circ$ đóng, lồi và chứa $0$. Trong mục này ta tìm tập cực của một vật thể lồi, và viết thể tích của nó thành một tích phân của hàm tựa.

::: proposition prop:plbd-polar-rules (Các quy tắc cho tập cực) {lean="none: Mathlib có LinearMap.polar, tập cực tuyệt đối với chuẩn không quá 1, và nó chỉ trùng với tập cực của chúng tôi khi A = -A"}
Cho $A, A' \subseteq \mathbb{R}^n$, cho $\lambda > 0$, $r > 0$ và cho $T$ là một ánh xạ tuyến tính khả nghịch của $\mathbb{R}^n$. Khi đó:

1. Nếu $A \subseteq A'$, thì $A'^\circ \subseteq A^\circ$.
2. $(A \cup A')^\circ = A^\circ \cap A'^\circ$.
3. $(\lambda A)^\circ = \lambda^{-1} A^\circ$.
4. $(TA)^\circ = (T^{\mathsf T})^{-1} A^\circ$.
5. $(rB)^\circ = r^{-1} B$.
:::

::: proof
Phần 1 và phần 2 suy ra từ định nghĩa, vì mỗi điểm của $A$ cho một điều kiện đối với $y$. Phần 3: ta có $\langle \lambda x, y \rangle = \langle x, \lambda y \rangle$, nên $y \in (\lambda A)^\circ$ khi và chỉ khi $\lambda y \in A^\circ$. Phần 4: ta có $\langle Tx, y \rangle = \langle x, T^{\mathsf T} y \rangle$, nên $y \in (TA)^\circ$ khi và chỉ khi $T^{\mathsf T} y \in A^\circ$. Phần 5: giá trị lớn nhất của $\langle x, y \rangle$ trên $rB$ là $r |y|$, và giá trị này không quá $1$ khi và chỉ khi $|y| \le r^{-1}$.
:::

## Định lý song cực

Phần 2 của @thm:pltp-polar cho $K^{\circ\circ} = K$ với các vật thể lồi có $0 \in K$. Bây giờ ta tìm $A^{\circ\circ}$ cho mỗi tập $A$, và xác định khi nào tập cực bị chặn.

::: theorem thm:plbd-bipolar (Định lý song cực) {lean="none: Mathlib có LinearMap.subset_bipolar, phát biểu rằng một tập nằm trong tập song cực của nó đối với tập cực tuyệt đối"}

1. Với mỗi tập $A \subseteq \mathbb{R}^n$, tập $A^{\circ\circ}$ là bao đóng của $\operatorname{conv}(A \cup \{0\})$. Nói riêng, $C^{\circ\circ} = C$ với mỗi tập lồi đóng $C$ có $0 \in C$.

2. Cho $K$ là một vật thể lồi. Khi đó $K^\circ$ bị chặn khi và chỉ khi $0 \in \operatorname{int} K$.
3. Cho $K$ là một vật thể lồi với $0 \in \operatorname{int} K$. Khi đó $K^\circ$ là một vật thể lồi với $0 \in \operatorname{int} K^\circ$, và $K^{\circ\circ} = K$.
:::

::: proof
Phần 1. Gọi $C$ là bao đóng của $\operatorname{conv}(A \cup \{0\})$. Mỗi $x \in A$ thỏa mãn $\langle x, y \rangle \le 1$ với mọi $y \in A^\circ$, nên $A \subseteq A^{\circ\circ}$, và ta cũng có $0 \in A^{\circ\circ}$. Tập $A^{\circ\circ}$ đóng và lồi, nên $C \subseteq A^{\circ\circ}$. Ngược lại, cho $x \notin C$. Theo phần 1 của @thm:cvxh-separation, tồn tại $y$ và $c$ sao cho $\langle w, y \rangle \le c < \langle x, y \rangle$ với mọi $w \in C$. Vì $0 \in C$, ta có $c \ge 0$. Đặt $c' = (c + \langle x, y \rangle)/2 > 0$. Khi đó $\langle w, y/c' \rangle \le 1$ với mọi $w \in C$, nên $y/c' \in A^\circ$, trong khi $\langle x, y/c' \rangle > 1$. Vậy $x \notin A^{\circ\circ}$.

Phần 2. Nếu $rB \subseteq K$ với $r > 0$, thì $K^\circ \subseteq (rB)^\circ = r^{-1} B$ theo phần 1 và phần 5 của @prop:plbd-polar-rules. Ngược lại, cho $0 \notin \operatorname{int} K$. Ta tìm một $y \ne 0$ sao cho $\langle x, y \rangle \le 0$ với mọi $x \in K$. Nếu $\operatorname{int} K = \varnothing$, thì $K$ nằm trong một siêu phẳng afin $\{ x : \langle x, y \rangle = c \}$, và ta chọn dấu của $y$ để $c \le 0$. Nếu $\operatorname{int} K \ne \varnothing$, thì phần 2 của @thm:cvxh-separation tách $\{0\}$ và tập lồi $\operatorname{int} K$. Điều này cho một $y \ne 0$ sao cho $\langle x, y \rangle \le 0$ trên $\operatorname{int} K$, và do đó cả trên bao đóng $K$ của nó (@prop:cvxh-closure, phần 4). Khi đó $ty \in K^\circ$ với mọi $t \ge 0$, và $K^\circ$ không bị chặn.

Phần 3. Cho $K \subseteq RB$. Khi đó $R^{-1} B \subseteq K^\circ$ theo phần 1 và phần 5 của @prop:plbd-polar-rules. Vậy $K^\circ$ đóng, lồi, bị chặn theo phần 2, và có $0$ là điểm trong. Phần 1 cho $K^{\circ\circ} = K$.
:::

Điều kiện $0 \in \operatorname{int} K$ là cần thiết. Tập cực của $[0, 1]$ trong $\mathbb{R}$ là $(-\infty, 1]$, và tập cực của đoạn thẳng từ $-e_1$ đến $e_1$ trong mặt phẳng là một dải.

## Phiếm hàm Minkowski và hàm bán kính

Cho $K$ là một vật thể lồi với $0 \in \operatorname{int} K$. Với $x \in \mathbb{R}^n$, tập các $t \ge 0$ có $x \in tK$ là một nửa đường thẳng đóng, vì $K$ lồi, đóng và chứa $0$. Ta viết $\|x\|_K$ cho điểm nhỏ nhất của nó, và gọi đó là phiếm hàm Minkowski của $K$ tại $x$. Nếu $x \ne 0$, thì $\|x\|_K > 0$ vì $K$ bị chặn, và ta đặt $\rho_K(x) = 1/\|x\|_K$. Đây là hàm bán kính (radial function): $\rho_K(x)$ là số $t$ lớn nhất có $tx \in K$. Vậy $K = \{ x : \|x\|_K \le 1 \}$, và với $u \ne 0$ và $r \ge 0$, ta có $ru \in K$ khi và chỉ khi $r \le \rho_K(u)$.

::: proposition prop:plbd-radial (Phiếm hàm Minkowski, hàm tựa và thể tích) {lean="none: Mathlib có phiếm hàm Minkowski là gauge cùng với gauge_le_one_iff_mem_closure, nhưng không có hàm tựa của vật thể lồi"}
Cho $K$ là một vật thể lồi với $0 \in \operatorname{int} K$. Khi đó:

1. $h_{K^\circ}(x) = \|x\|_K$ và $h_K(x) = \|x\|_{K^\circ}$ với mọi $x \in \mathbb{R}^n$.
2. $\rho_{K^\circ}(u) = 1/h_K(u)$ với mọi $u \ne 0$.
3. $\operatorname{vol}(K) = \frac1n \int_{S^{n-1}} \rho_K(u)^n \, d\sigma(u)$.
4. $\operatorname{vol}(K^\circ) = \frac1n \int_{S^{n-1}} h_K(u)^{-n} \, d\sigma(u)$.
:::

::: proof
Phần 1. Cho $\lambda > 0$. Theo @thm:plbd-bipolar, $K = K^{\circ\circ}$. Vậy $x \in \lambda K$ khi và chỉ khi $\langle x/\lambda, y \rangle \le 1$ với mọi $y \in K^\circ$, tức là khi và chỉ khi $h_{K^\circ}(x) \le \lambda$. Vì $0 \in K^\circ$, ta có $h_{K^\circ}(x) \ge 0$, và số $\lambda \ge 0$ nhỏ nhất có $x \in \lambda K$ là $h_{K^\circ}(x)$. Công thức thứ hai là công thức thứ nhất cho vật thể $K^\circ$, vì $K^{\circ\circ} = K$.

Phần 2. Theo phần 1, $\rho_{K^\circ}(u) = 1/\|u\|_{K^\circ} = 1/h_K(u)$. Ở đây $h_K(u) > 0$, vì $0 \in \operatorname{int} K$.

Phần 3. Áp dụng @thm:cvar-polar cho hàm chỉ thị của tập đóng $K$. Với $u \in S^{n-1}$, điểm $ru$ nằm trong $K$ khi và chỉ khi $0 \le r \le \rho_K(u)$, nên
$$ \operatorname{vol}(K) = \int_{S^{n-1}} \int_0^{\rho_K(u)} r^{n-1} \, dr \, d\sigma(u) = \frac1n \int_{S^{n-1}} \rho_K(u)^n \, d\sigma(u) . $$

Phần 4 là phần 3 cho vật thể $K^\circ$, cùng với phần 2.
:::

Phiếm hàm Minkowski là hàm dưới tuyến tính. Nếu $x \in sK$ và $x' \in tK$ với $s, t > 0$, thì $x + x' \in (s + t) K$ do tính lồi, và $\|\lambda x\|_K = \lambda \|x\|_K$ với $\lambda \ge 0$. Điều này cũng suy ra từ phần 1, vì hàm tựa là hàm dưới tuyến tính.

## Thiết diện và hình chiếu

Cho $E$ là một không gian con tuyến tính có số chiều $k \ge 1$, và gọi $K|E$ là hình chiếu trực giao của $K$ lên $E$. Với một tập $A \subseteq E$, ta lấy tập cực của nó bên trong $E$:
$$ A^{\circ_E} = \{ y \in E : \langle x, y \rangle \le 1 \text{ với mọi } x \in A \} . $$
Một cơ sở trực chuẩn của $E$ đồng nhất $E$ với $\mathbb{R}^k$ và giữ nguyên tích vô hướng. Vậy các kết quả ở trên đúng trong $E$ với $A^{\circ_E}$.

::: proposition prop:plbd-sections (Thiết diện và hình chiếu đổi chỗ cho nhau) {lean="none: Mathlib không có tập cực của một vật thể lồi bên trong một không gian con"}
Cho $K$ là một vật thể lồi với $0 \in \operatorname{int} K$, và cho $E$ là một không gian con tuyến tính có số chiều $k \ge 1$. Khi đó:

1. $(K|E)^{\circ_E} = K^\circ \cap E$.
2. $(K \cap E)^{\circ_E} = K^\circ | E$.
:::

::: proof
Gọi $\pi$ là phép chiếu trực giao lên $E$. Với $y \in E$ và $x \in \mathbb{R}^n$ ta có $\langle \pi x, y \rangle = \langle x, \pi y \rangle = \langle x, y \rangle$.

Phần 1. Cho $y \in E$. Khi đó $\langle \pi x, y \rangle \le 1$ với mọi $x \in K$ khi và chỉ khi $\langle x, y \rangle \le 1$ với mọi $x \in K$. Vậy $y \in (K|E)^{\circ_E}$ khi và chỉ khi $y \in K^\circ$.

Phần 2. Vật thể $K^\circ$ có $0$ là điểm trong (@thm:plbd-bipolar), nên phần 1 áp dụng được cho nó: $(K^\circ|E)^{\circ_E} = K^{\circ\circ} \cap E = K \cap E$. Tập $K^\circ|E$ là một vật thể lồi trong $E$, và nó chứa $rB \cap E$ nếu $rB \subseteq K^\circ$. Vậy phần 3 của @thm:plbd-bipolar trong $E$ cho $K^\circ|E = (K^\circ|E)^{\circ_E \circ_E} = (K \cap E)^{\circ_E}$.
:::

Với hình lập phương $K = [-1, 1]^3$ và mặt phẳng $E = \{ x_3 = 0 \}$, thiết diện $K \cap E$ và hình chiếu $K|E$ là cùng một hình vuông. Vật thể cực $K^\circ$ là khối bát diện có các đỉnh $\pm e_i$, còn $K^\circ \cap E$ và $K^\circ|E$ đều là hình vuông có các đỉnh $\pm e_1$, $\pm e_2$. Với mặt phẳng $x_1 + x_2 + x_3 = 0$, chúng khác nhau: thiết diện của hình lập phương là một lục giác đều có diện tích $3\sqrt3$, còn hình chiếu của nó là một lục giác đều có diện tích $4\sqrt3$. Với khối bát diện, hai diện tích này là $\frac{3\sqrt3}{4}$ và $\sqrt3$.

::: check chk:plbd-polar

1. Tìm tập cực của tam giác có các cạnh nằm trên các đường thẳng $x_1 = -1$, $x_2 = -1$ và $x_1 + x_2 = 1$.
2. Tìm phiếm hàm Minkowski $\|x\|_K$ của $K = [-1, 2]$ trong $\mathbb{R}$, và kiểm tra phần 1 của @prop:plbd-radial cho $K^\circ$.
3. Trong phần 4 của @prop:plbd-radial, điều gì không còn đúng khi $0$ nằm trên biên của $K$?
:::
