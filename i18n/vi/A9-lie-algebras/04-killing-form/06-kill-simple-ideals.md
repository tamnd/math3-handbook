---
title: "Các iđêan đơn"
source: content/A9-lie-algebras/04-killing-form/06-kill-simple-ideals.md
source_hash: "297f05d1"
translator: agent
reviewed_by: ""
---

Một đại số Lie là đơn khi nó không abel và không có iđêan nào ngoài $0$ và chính nó (@def:lalg-simple). Mỗi đại số đơn là nửa đơn (@ex:nsol-semisimple-examples). Ta giữ $k \subseteq \mathbb{C}$.

## Tách ra một iđêan

::: lemma lem:kill-split (Một iđêan và không gian trực giao của nó)
Cho $L$ là một đại số Lie nửa đơn và $I$ là một iđêan của $L$. Đối với dạng Killing, $L = I \oplus I^{\perp}$, và $[I, I^{\perp}] = 0$. Mọi iđêan của $I$ là một iđêan của $L$, và mỗi không gian $I$ và $I^{\perp}$ bằng $0$ hoặc nửa đơn.
:::

::: proof
Theo @prop:kill-perp-ideal, $I^{\perp}$ là một iđêan, và $J = I \cap I^{\perp}$ cũng vậy. Với $x, y \in J$ ta có $\kappa(x, y) = 0$, vì $x \in I^{\perp}$ và $y \in I$. Theo @prop:kill-ideal-restriction, $\kappa_J = 0$, nên $J$ giải được theo @cor:kill-solvable-killing. Vì $\operatorname{Rad} L = 0$, $J = 0$. Dạng $\kappa$ không suy biến theo @thm:kill-cartan-semisimple, nên $\dim I + \dim I^{\perp} = \dim L$ (@exr:form-perp-dim). Do đó $L = I \oplus I^{\perp}$. Ngoài ra $[I, I^{\perp}] \subseteq I \cap I^{\perp} = 0$.

Cho $U$ là một iđêan của $I$. Khi đó $[L, U] \subseteq [I, U] + [I^{\perp}, U] \subseteq U$, vì $[I^{\perp}, U] \subseteq [I^{\perp}, I] = 0$. Vậy $U$ là một iđêan của $L$. Nói riêng một iđêan abel của $I$ là một iđêan abel của $L$, và do đó nó bằng $0$. Theo @prop:nsol-no-abelian, $I$ bằng $0$ hoặc nửa đơn. Điều tương tự đúng cho $I^{\perp}$, vì $(I^{\perp})^{\perp} = I$ (@exr:form-perp-dim).
:::

::: lean lem:kill-split
:::

::: theorem thm:kill-simple-ideals (Các iđêan đơn của một đại số nửa đơn)
Cho $L$ là một đại số Lie nửa đơn trên $k \subseteq \mathbb{C}$. Khi đó có các iđêan $L_1, \dots, L_m$ của $L$, mỗi iđêan là một đại số Lie đơn, với
$$ L = L_1 \oplus \dots \oplus L_m . $$
Mọi iđêan đơn của $L$ là một trong các $L_i$. Với $i \neq j$, $[L_i, L_j] = 0$ và $\kappa(L_i, L_j) = 0$.
:::

::: proof
*Sự tồn tại.* Ta dùng quy nạp theo $\dim L$. Cho $L_1$ là một iđêan khác không của $L$ có số chiều nhỏ nhất. Theo @lem:kill-split mọi iđêan của $L_1$ là một iđêan của $L$, nên $L_1$ không có iđêan nào ngoài $0$ và $L_1$. Nó không abel, vì $L$ không có iđêan abel khác không. Vậy $L_1$ là đơn. Nếu $L_1 = L$, ta đã xong. Nếu không thì $L = L_1 \oplus L_1^{\perp}$ với $L_1^{\perp}$ nửa đơn và có số chiều nhỏ hơn. Theo quy nạp $L_1^{\perp} = L_2 \oplus \dots \oplus L_m$ với các iđêan đơn $L_i$ của $L_1^{\perp}$. Chúng là các iđêan của $L$, theo @lem:kill-split cho iđêan $L_1^{\perp}$.

*Tính duy nhất.* Cho $S$ là một iđêan đơn của $L$. Khi đó $[S, L]$ là một iđêan của $L$ nằm trong $S$, và nó chứa $[S, S] \neq 0$. Vậy $[S, L] = S$. Bây giờ $[S, L] = [S, L_1] + \dots + [S, L_m]$, nên $[S, L_i] \neq 0$ với một $i$ nào đó. Iđêan $S \cap L_i$ chứa $[S, L_i]$, nên nó khác $0$. Nó là một iđêan trong $S$ và trong $L_i$, và cả hai đều đơn. Vậy $S = S \cap L_i = L_i$.

*Khẳng định cuối.* Với $i \neq j$, $[L_i, L_j] \subseteq L_i \cap L_j = 0$. Vậy với $x \in L_i$ và $y \in L_j$ ánh xạ $\operatorname{ad} y$ đưa $L$ vào $L_j$, và $\operatorname{ad} x$ đưa $L_j$ đến $0$. Do đó $\operatorname{ad} x \operatorname{ad} y = 0$, và $\kappa(x, y) = 0$.
:::

::: lean thm:kill-simple-ideals
:::

Ngược lại, cho $L = L_1 \oplus \dots \oplus L_m$ với $m \ge 1$ và các iđêan đơn $L_i$. Như trong phần cuối của chứng minh, $\kappa(L_i, L_j) = 0$ với $i \neq j$. Trên $L_i$, $\kappa$ là dạng Killing của $L_i$, một dạng không suy biến. Vậy $\kappa$ không suy biến, và $L$ là nửa đơn.

## Mọi iđêan và mọi thương

::: corollary cor:kill-ideals (Iđêan, đại số dẫn xuất và thương) {lean="none: needs Cartan's criterion for ideals and quotients, which Mathlib does not have"}
Cho $L = L_1 \oplus \dots \oplus L_m$ là nửa đơn, với các iđêan đơn $L_i$.

1. Mọi iđêan của $L$ là tổng của các $L_i$ mà nó chứa. Vậy $L$ có đúng $2^m$ iđêan.
2. $L = [L, L]$.
3. Với mọi iđêan $I \neq L$, thương $L/I$ là nửa đơn, và nó đẳng cấu với $I^{\perp}$.
:::

::: proof
Với phần 1, một iđêan $I$ bằng $0$ hoặc nửa đơn theo @lem:kill-split. Nếu nó nửa đơn, nó là tổng trực tiếp của các iđêan đơn của nó theo @thm:kill-simple-ideals. Chúng là các iđêan của $L$ theo @lem:kill-split, nên mỗi iđêan ấy là một trong các $L_i$. Vậy $I$ là tổng của các $L_i$ mà nó chứa. Mọi tổng như vậy là một iđêan. Các tập con khác nhau của $\{1, \dots, m\}$ cho các tổng khác nhau, vì tổng của các $L_i$ là trực tiếp.

Với phần 2, $[L_i, L_i]$ là một iđêan khác không của đại số đơn $L_i$, nên $[L_i, L_i] = L_i$. Vậy $[L, L]$ chứa mọi $L_i$.

Với phần 3, $L = I \oplus I^{\perp}$ theo @lem:kill-split, nên ánh xạ thương $L \to L/I$ thu hẹp thành một đồng cấu song ánh $I^{\perp} \to L/I$. Vì $I \neq L$, $I^{\perp} \neq 0$, và nó nửa đơn.
:::

Mệnh đề đảo của phần 2 không đúng: đại số $L$ của @exr:kill-affine có $[L, L] = L$ và không nửa đơn.

::: example ex:kill-so4 (Hai iđêan của $\mathfrak{so}_4$)
Cho $k = \mathbb{C}$. Với $a \neq b$ đặt $M_{ab} = E_{ba} - E_{ab}$ trong $\mathfrak{so}_4$, và
$$ P_1 = M_{23}, \quad P_2 = M_{31}, \quad P_3 = M_{12}, \qquad Q_1 = M_{14}, \quad Q_2 = M_{24}, \quad Q_3 = M_{34} . $$
Với $(i, j, l)$ bằng $(1, 2, 3)$, $(2, 3, 1)$ hoặc $(3, 1, 2)$, nhân các ma trận ta được
$$ [P_i, P_j] = P_l, \qquad [P_i, Q_j] = [Q_i, P_j] = Q_l, \qquad [Q_i, Q_j] = P_l, \qquad [P_i, Q_i] = 0 . $$
Đặt $X_i = \tfrac12(P_i + Q_i)$. Khi đó $[P_i, X_j] = \tfrac12(P_l + Q_l) = X_l$ và $[Q_i, X_j] = \tfrac12(Q_l + P_l) = X_l$. Theo cùng cách $[P_j, X_i] = [Q_j, X_i] = -X_l$. Ngoài ra $[P_i, X_i] = [Q_i, X_i] = 0$. Vậy không gian $I$ sinh bởi $X_1, X_2, X_3$ là một iđêan, với $[X_1, X_2] = X_3$, $[X_2, X_3] = X_1$ và $[X_3, X_1] = X_2$. Đây là bảng của $\mathfrak{so}_3$, và trên $\mathbb{C}$ nó là $\mathfrak{sl}_2$ (@prop:lalg-so4, và một lần nữa trong @ex:kill-same-complexification).

Không gian trực giao cho iđêan kia mà không cần đoán. Theo @prop:kill-classical, $\kappa = 2\operatorname{tr}(xy)$, và sáu ma trận $P_i$, $Q_i$ trực giao với nhau với $\kappa = -4$ trên mỗi ma trận. Với $x = \sum_i (p_iP_i + q_iQ_i)$ ta được $\kappa(x, X_i) = -2(p_i + q_i)$. Vậy $x \in I^{\perp}$ khi và chỉ khi $q_i = -p_i$ với mọi $i$, và $I^{\perp}$ là không gian sinh bởi các $Y_i = \tfrac12(P_i - Q_i)$ (@fig:kill-simple-ideals). Các móc ở trên cho $[Y_1, Y_2] = \tfrac14(P_3 - Q_3 - Q_3 + P_3) = Y_3$, và các quy tắc vòng còn lại theo cùng cách. Vậy $I^{\perp}$ là một bản sao thứ hai của $\mathfrak{sl}_2$, và
$$ \mathfrak{so}_4 = I \oplus I^{\perp} \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2 . $$
Theo @cor:kill-ideals các iđêan của $\mathfrak{so}_4$ là $0$, $I$, $I^{\perp}$ và $\mathfrak{so}_4$.
:::

::: figure fig:kill-simple-ideals {fig=a9-kill-simple-ideals width=0.9}
Ma trận của $\kappa$ trên $\mathfrak{so}_4$ trong cơ sở $X_1, X_2, X_3, Y_1, Y_2, Y_3$. Nó là ma trận chéo với sáu phần tử $-2$. Hai khối $3 \times 3$ được tô đậm là các iđêan $I$ và $I^{\perp}$, hai bản sao của $\mathfrak{sl}_2$. Ở bên phải là các ma trận của $2X_1$ và $2Y_1$.
:::

Đại số $\mathfrak{gl}_n$ không nửa đơn, nhưng nó cũng tách ra. Trong đặc số $0$, $\mathfrak{gl}_n = \mathfrak{sl}_n \oplus kI$, một tổng của hai iđêan. Iđêan thứ hai là tâm và là căn của $\kappa$.

::: check chk:kill-simple-ideals
1. Một đại số nửa đơn $L$ có số chiều $6$ và một iđêan có số chiều $3$. Nó có bao nhiêu iđêan đơn, và bao nhiêu iđêan? Hãy dùng việc không có đại số nửa đơn nào có số chiều $1$ hoặc $2$.
2. Chứng minh rằng một đại số nửa đơn $L$ là đơn khi mỗi iđêan khác không của nó là $L$.
3. Cho $\varphi \colon L \to K$ là một đồng cấu từ một đại số Lie đơn $L$ đến một đại số Lie giải được $K$. Chứng minh rằng $\varphi = 0$.
:::
