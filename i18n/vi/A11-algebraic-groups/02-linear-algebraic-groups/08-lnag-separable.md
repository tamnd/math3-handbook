---
title: "Ánh xạ tách được và đặc số $0$"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/08-lnag-separable.md
source_hash: "5b70b2d6"
translator: agent
reviewed_by: ""
---

Trong đặc số $p$, một đồng cấu song ánh không nhất thiết là một đẳng cấu, và đại số Lie của một giao có thể quá nhỏ. Cả hai hiện tượng này đến từ các mở rộng không tách được của trường hàm. Ta định nghĩa các cấu xạ tách được, và ta dùng các lược đồ nhóm để chứng minh rằng hiện tượng thứ hai không xảy ra trong đặc số $0$.

## Cấu xạ tách được

Cho $\varphi \colon X \to Y$ là một cấu xạ trội giữa các đa tạp bất khả quy. Khi đó $\varphi^*$ là một phép nhúng trường hàm $k(Y) \to k(X)$ (@thm:mrat-function-fields).

::: definition def:lnag-separable (Cấu xạ tách được) {lean="none: Mathlib has no morphisms of varieties as sets of points"}
Một cấu xạ trội $\varphi \colon X \to Y$ giữa các đa tạp bất khả quy là một **cấu xạ tách được** khi $k(X)$ sinh tách được trên $\varphi^*k(Y)$. Điều này có nghĩa là tồn tại một cơ sở siêu việt $t_1, \dots, t_d$ của $k(X)$ trên $\varphi^*k(Y)$ sao cho $k(X)$ là một mở rộng đại số [[separable-extension|tách được]] của $\varphi^*k(Y)(t_1, \dots, t_d)$.
:::

Trong đặc số $0$, mỗi mở rộng đại số là tách được, nên mỗi cấu xạ trội là tách được.

::: example ex:lnag-frobenius (Frobenius của nhóm cộng tính)
Cho $p > 1$ và $F \colon \mathbb{G}_a \to \mathbb{G}_a$, $F(x) = x^p$. Ánh xạ này là một đồng cấu, vì $(x + y)^p = x^p + y^p$. Ánh xạ này là đơn ánh, vì $x^p = y^p$ cho $(x - y)^p = 0$, và là toàn ánh, vì $k$ đóng đại số. Phép kéo lùi của ánh xạ này đưa $t$ đến $t^p$, nên $F^*k(t) = k(t^p)$, và $k(t)$ là hoàn toàn không tách được bậc $p$ trên $k(t^p)$. Vậy $F$ không tách được. Vi phân của ánh xạ này là phép nhân với $pt^{p-1} = 0$ (@ex:tspc-fibre). Vậy $F$ không phải là một đẳng cấu: một đẳng cấu có vi phân song ánh theo @thm:lnag-lie-algebra, phần 3. Ngoài ra $F^*$ không toàn ánh, vì $t \notin k[t^p]$.
:::

Vậy một đồng cấu nhóm đại số song ánh không nhất thiết là một đẳng cấu. @exr:lnag-frobenius-inverse yêu cầu tìm ánh xạ ngược của $F$.

## Giao trong đặc số 0

::: proposition prop:lnag-char-zero-intersection (Đại số Lie của một giao) {lean="none: Mathlib has no Lie algebra of a group scheme"}
Cho $\operatorname{char} k = 0$, và cho $H, K$ là các nhóm con đóng của một nhóm đại số $G$. Khi đó
$$ \operatorname{Lie}(H \cap K) = \operatorname{Lie}(H) \cap \operatorname{Lie}(K) . $$
:::

*Kế hoạch chứng minh.* Iđêan $J_H + J_K$ xác định một lược đồ nhóm con đóng $M$ của $G$. Đại số Lie của lược đồ này là $\operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ trong mọi đặc số. Trong đặc số $0$, lược đồ này là trơn, nên lược đồ đó là lược đồ nhóm của nhóm đại số $H \cap K$.

::: proof
Cho $A = k[G]$, và xem $G$ là một lược đồ nhóm trơn với $\mathcal{O}(G) = A$ (@thm:agsc-points). Các iđêan $J_H$ và $J_K$ là hạt nhân của các ánh xạ đại số Hopf $A \to k[H]$ và $A \to k[K]$ (@thm:agsc-points). Vậy $\Delta(J_H) \subseteq J_H \otimes A + A \otimes J_H$, và điều tương tự đúng cho $J_K$, và cả hai iđêan đều ổn định dưới ánh xạ đối cực và nằm trong $I_G$. Vậy $J = J_H + J_K$ có cùng các tính chất đó, và iđêan này xác định một lược đồ nhóm con đóng $M$ với $\mathcal{O}(M) = A/J$ (@prop:tnag-closed, @lem:agsc-closed-subgroup).

*Bước 1: đại số Lie của $M$.* Theo @thm:agsc-lie-algebra, phần 4, $\operatorname{Lie}(M)$ là tập các $D \in \operatorname{Lie}(G)$ với $D(J) = 0$. Một ánh xạ tuyến tính triệt tiêu trên $J_H + J_K$ khi và chỉ khi ánh xạ đó triệt tiêu trên $J_H$ và trên $J_K$. Vậy $\operatorname{Lie}(M) = \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$. Bước này đúng trong mọi đặc số.

*Bước 2: $M$ là trơn.* Vì $\operatorname{char} k = 0$, lược đồ nhóm $M$ là trơn theo @thm:agsc-cartier. Vậy $A/J$ không có phần tử lũy linh khác không (@def:agsc-smooth), và $J$ là một iđêan căn.

*Bước 3: các điểm của $M$.* Các điểm của $M$ là các đồng cấu $A/J \to k$, nghĩa là các điểm của $G$ tại đó mọi phần tử của $J_H$ và $J_K$ đều triệt tiêu. Tập này là $H \cap K$. Vì $J$ là iđêan căn, iđêan này là iđêan $J_{H \cap K}$ của $H \cap K$ theo định lý không điểm Hilbert, và $A/J = k[H \cap K]$. Vậy theo @thm:agsc-points, lược đồ nhóm trơn $M$ là lược đồ nhóm của nhóm đại số $H \cap K$, và $\operatorname{Lie}(H \cap K) = \operatorname{Lie}(M)$.

Bước 1 và bước 3 cho khẳng định.
:::

Trong @ex:lnag-strict ta có $A/J = k[x]/(x^p)$, và đại số này có phần tử lũy linh $x$. Vậy ở đó $M$ không trơn, và đại số Lie $k \times 0$ của lược đồ này lớn hơn $\operatorname{Lie}(H \cap K) = 0$. @exr:lnag-intersection-char-p hỏi bước nào của chứng minh không đúng.

## Cấu xạ đẳng biến

Cho $G$ là một nhóm đại số liên thông. Một *không gian thuần nhất* của $G$ là một đa tạp có một tác động bắc cầu của $G$. Một cấu xạ $\varphi \colon X \to Y$ giữa các không gian thuần nhất là *đẳng biến* khi $\varphi(gx) = g\varphi(x)$ với mọi $g$ và $x$. Định lý sau chỉ được phát biểu, và không được chứng minh ở đây. Không chứng minh nào trong sách này dùng định lý đó.

::: theorem thm:lnag-equivariant (Cấu xạ đẳng biến song ánh, chỉ phát biểu) {lean="none: Mathlib has no actions of algebraic groups on varieties as sets of points"}
Cho $\varphi \colon X \to Y$ là một cấu xạ đẳng biến giữa các không gian thuần nhất của một nhóm đại số liên thông $G$. Khi đó $\varphi$ là một đẳng cấu khi và chỉ khi cấu xạ đó là song ánh và $d_x\varphi \colon T_xX \to T_{\varphi(x)}Y$ là song ánh với một $x \in X$ nào đó [@springer1998, Theorem 5.3.2(iii)].
:::

Với $p > 1$, cho $G = \mathbb{G}_a$ tác động lên $X = k$ bởi $g \cdot x = x + g$ và lên $Y = k$ bởi $g \cdot y = y + g^p$. Frobenius $F$ của @ex:lnag-frobenius là đẳng biến và song ánh, và vi phân của ánh xạ này bằng $0$ tại mỗi điểm. Phù hợp với định lý, $F$ không phải là một đẳng cấu.

::: check chk:lnag-separable
1. Cho $\varphi \colon \mathbb{G}_m \to \mathbb{G}_m$ là ánh xạ $t \mapsto t^2$. Với những $p$ nào thì $\varphi$ tách được?
2. Chứng minh rằng $\operatorname{Lie}(H \cap K) \subseteq \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ trong mọi đặc số.
3. Cho $p > 1$. Tìm vi phân của $t \mapsto t^p$ trên $\mathbb{G}_m$.
:::
