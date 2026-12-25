---
title: "Đồng cấu"
source: content/A9-lie-algebras/01-lie-algebras/05-lalg-homomorphisms.md
source_hash: "44f04577"
translator: agent
reviewed_by: ""
---

## Đồng cấu và hạt nhân

::: definition def:lalg-homomorphism (Đồng cấu đại số Lie)
Cho $L$ và $L'$ là các đại số Lie trên $k$. Một **đồng cấu đại số Lie** là một ánh xạ tuyến tính $\varphi : L \to L'$ với $\varphi([x, y]) = [\varphi(x), \varphi(y)]$ với mọi $x, y \in L$. Một đẳng cấu đại số Lie là một đồng cấu song ánh.
:::

::: lean def:lalg-homomorphism
:::

Ta viết $L \cong L'$ khi có một đẳng cấu. Các phép nhúng của đại số con và các ánh xạ thương là các đồng cấu. Vết $\mathfrak{gl}_n \to k$, với $k$ abel, cũng vậy, vì $\operatorname{tr}[x, y] = 0$. Theo @prop:lalg-so3-cross, $\mathbf{v} \mapsto \hat{\mathbf{v}}$ là một đẳng cấu từ $\mathbb{R}^3$ với tích có hướng lên $\mathfrak{so}_3$.

Hạt nhân của một đồng cấu là một iđêan, vì $\varphi(y) = 0$ cho $\varphi([x, y]) = [\varphi(x), 0] = 0$. Ảnh là một đại số Lie con.

Với hai đại số Lie $L$ và $M$, tích $L \times M$ là không gian các cặp với móc $[(x, y), (x', y')] = ([x, x'], [y, y'])$. Các bản sao $L \times 0$ và $0 \times M$ là các iđêan, và chúng giao hoán với nhau. Ngược lại, nếu $L = I \oplus J$ với các iđêan $I$ và $J$, thì $[I, J] \subseteq I \cap J = 0$, nên $L \cong I \times J$.

## Các định lý đẳng cấu

::: theorem thm:lalg-isomorphism (Các định lý đẳng cấu) {lean="none: thư viện này chỉ có phần đầu trong bốn phần, chưa có ba phần còn lại"}
Cho $L$ là một đại số Lie.

1. Nếu $\varphi : L \to L'$ là một đồng cấu, thì $x + \ker \varphi \mapsto \varphi(x)$ là một đẳng cấu $L / \ker \varphi \cong \operatorname{im} \varphi$.
2. Nếu $I \subseteq J$ là các iđêan của $L$, thì $J/I$ là một iđêan của $L/I$, và $(L/I)/(J/I) \cong L/J$.
3. Nếu $I$ là một iđêan và $K$ là một đại số Lie con của $L$, thì $I + K$ là một đại số Lie con, $I \cap K$ là một iđêan của $K$, và $(I + K)/I \cong K/(I \cap K)$.
4. Nếu $I$ là một iđêan của $L$, thì $J \mapsto J/I$ là một song ánh từ các iđêan của $L$ chứa $I$ lên các iđêan của $L/I$, và nó giữ quan hệ bao hàm.
:::

::: proof
Với phần 1, @thm:quo-first-isomorphism nói rằng $\bar{\varphi}(x + \ker \varphi) = \varphi(x)$ là một song ánh tuyến tính lên $\operatorname{im} \varphi$. Nó giữ nguyên móc, vì $\bar{\varphi}([x, y] + \ker \varphi) = \varphi([x, y]) = [\varphi(x), \varphi(y)]$.

Với phần 2, $x + I \mapsto x + J$ là một đồng cấu xác định tốt $L/I \to L/J$ lên $L/J$, với hạt nhân $J/I$. Phần 1 cho đẳng cấu ấy.

Với phần 3, lấy $a, b \in I$ và $x, y \in K$. Khi đó $[a + x, b + y] = ([a, b] + [a, y] + [x, b]) + [x, y]$, trong đó ba số hạng đầu nằm trong $I$ và số hạng cuối nằm trong $K$. Vậy $I + K$ là một đại số Lie con. Đồng cấu $K \to (I + K)/I$, $x \mapsto x + I$, là toàn ánh với hạt nhân $I \cap K$, và phần 1 hoàn tất chứng minh.

Với phần 4, cho $q : L \to L/I$ là ánh xạ thương. Theo @thm:quo-correspondence, $J \mapsto q(J) = J/I$ và $S \mapsto q^{-1}(S)$ là hai song ánh ngược nhau giữa các không gian con của $L$ chứa $I$ và các không gian con của $L/I$, và chúng giữ quan hệ bao hàm. Vì $q([x, y]) = [q(x), q(y)]$ và $q$ là toàn ánh, chúng đưa iđêan đến iđêan.
:::

::: example ex:lalg-gl-mod-sl
Vết là toàn ánh lên $k$ với hạt nhân $\mathfrak{sl}_n$, nên phần 1 cho $\mathfrak{gl}_n / \mathfrak{sl}_n \cong k$. Theo phần 4, các iđêan duy nhất của $\mathfrak{gl}_n$ chứa $\mathfrak{sl}_n$ là $\mathfrak{sl}_n$ và $\mathfrak{gl}_n$, vì $k$ chỉ có các iđêan $0$ và $k$.
:::

## Các đại số trực giao nhỏ trên các số phức

Trên $\mathbb{C}$, $\mathfrak{so}_3$ vẫn có cơ sở $L_1$, $L_2$, $L_3$ với $[L_1, L_2] = L_3$, $[L_2, L_3] = L_1$ và $[L_3, L_1] = L_2$.

Với $a \ne b$ đặt $M_{ab} = E_{ba} - E_{ab} = -M_{ba}$. Với $a$, $b$, $c$ khác nhau, @eq:lalg-matrix-units chỉ để lại các số hạng $[E_{ba}, E_{cb}] = -E_{ca}$ và $[E_{ab}, E_{bc}] = E_{ac}$ của $[M_{ab}, M_{bc}]$. Vậy
$$ [M_{ab}, M_{bc}] = M_{ca} \quad (a, b, c \text{ khác nhau}), \qquad [M_{ab}, M_{cd}] = 0 \quad (\{a, b\} \cap \{c, d\} = \emptyset) . $$ {#eq:lalg-so-rule}
Các $M_{ab}$ với $a < b$ tạo thành một cơ sở của $\mathfrak{so}_n$ ngoài đặc số $2$.

::: proposition prop:lalg-so4 ($\mathfrak{so}_3$ và $\mathfrak{so}_4$ trên các số phức) {lean="none: isomorphisms of matrix Lie algebras over ℂ that Mathlib does not have; the proof is a long computation"}
Trên $\mathbb{C}$, $\mathfrak{so}_3 \cong \mathfrak{sl}_2$ và $\mathfrak{so}_4 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2$.
:::

::: proof
Trong $\mathfrak{so}_3$ đặt $h' = 2iL_3$, $e' = L_1 + iL_2$ và $f' = -L_1 + iL_2$. Chúng độc lập, vì $L_1 = (e' - f')/2$, $L_2 = -i(e' + f')/2$ và $L_3 = -ih'/2$. Với $[L_3, L_1] = L_2$ và $[L_3, L_2] = -L_1$,
$$ \begin{aligned} [h', e'] &= 2i(L_2 - iL_1) = 2(L_1 + iL_2) = 2e', \\ [h', f'] &= 2i(-L_2 - iL_1) = 2L_1 - 2iL_2 = -2f', \\ [e', f'] &= i[L_1, L_2] - i[L_2, L_1] = 2iL_3 = h'. \end{aligned} $$
Vậy $e \mapsto e'$, $h \mapsto h'$, $f \mapsto f'$ giữ nguyên bảng @eq:lalg-sl2-table và là một đẳng cấu $\mathfrak{sl}_2 \to \mathfrak{so}_3$.

Trong $\mathfrak{so}_4$ đặt $P_1 = M_{23}$, $P_2 = M_{31}$, $P_3 = M_{12}$, các ma trận $L_i$ ở góc trên bên trái, và $Q_i = M_{i4}$. Với $(i, j, k)$ là một thứ tự vòng của $(1, 2, 3)$, quy tắc @eq:lalg-so-rule cho
$$ [P_i, P_j] = P_k, \qquad [P_i, Q_j] = [Q_i, P_j] = Q_k, \qquad [Q_i, Q_j] = P_k, \qquad [P_i, Q_i] = 0 . $$
Chẳng hạn $[P_1, Q_2] = [M_{23}, M_{24}] = -[M_{32}, M_{24}] = -M_{43} = Q_3$, và $[Q_1, Q_2] = -[M_{14}, M_{42}] = -M_{21} = P_3$. Ngoài ra $[P_1, Q_1] = [M_{23}, M_{14}] = 0$.

Bây giờ đặt $X_i = \tfrac12 (P_i + Q_i)$ và $Y_i = \tfrac12 (P_i - Q_i)$. Với $(i, j, k)$ theo vòng,
$$ [X_i, X_j] = \tfrac14 (P_k + Q_k + Q_k + P_k) = X_k, \qquad [Y_i, Y_j] = \tfrac14 (P_k - Q_k - Q_k + P_k) = Y_k . $$
Với mọi $i$ và $j$, $[X_i, Y_j] = \tfrac14 ([P_i, P_j] - [P_i, Q_j] + [Q_i, P_j] - [Q_i, Q_j]) = 0$, vì số hạng đầu và số hạng cuối triệt tiêu, và hai số hạng giữa cũng vậy. Vậy các không gian sinh bởi các $X_i$ và bởi các $Y_i$ là các iđêan có bảng của các $L_i$, và $\mathfrak{so}_4$ là tổng trực tiếp của chúng. Do đó $\mathfrak{so}_4 \cong \mathfrak{so}_3 \times \mathfrak{so}_3 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2$.
:::

Nửa sau của chứng minh đúng trên $\mathbb{R}$, nên $\mathfrak{so}_4 \cong \mathfrak{so}_3 \times \mathfrak{so}_3$ ở đó cũng đúng (@fig:lalg-so4). @exr:lalg-so4 cho một chứng minh thứ hai bằng cách cho $\mathfrak{sl}_2 \times \mathfrak{sl}_2$ tác động lên các ma trận $2 \times 2$.

::: figure fig:lalg-so4 {fig=a9-lalg-so4 width=0.95}
Sáu ma trận cơ sở của $\mathfrak{so}_4$: $P_1$, $P_2$, $P_3$ ở trên và $Q_1$, $Q_2$, $Q_3$ ở dưới. Mỗi bộ ba $X_i = \frac12(P_i + Q_i)$ và $Y_i = \frac12(P_i - Q_i)$ có bảng của $\mathfrak{so}_3$, và hai bộ ba giao hoán với nhau.
:::

Phép phức hóa của @def:tp-complexification biến một đại số Lie thực $L$ thành $L_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} L$, với cùng các hằng số cấu trúc. Vậy các đại số thực $\mathfrak{so}_3$ và $\mathfrak{sl}_2(\mathbb{R})$ có các phức hóa đẳng cấu theo @prop:lalg-so4. Bản thân chúng không đẳng cấu. Trong $\mathfrak{sl}_2(\mathbb{R})$ ánh xạ $y \mapsto [h, y]$ có các trị riêng thực $2$, $0$ và $-2$, còn trong $\mathfrak{so}_3$ không ánh xạ nào như vậy có trị riêng thực khác $0$. @exr:lalg-so3-sl2r chứng minh điều này, và Chương 4 giải thích nó bằng dạng Killing.

::: check chk:lalg-homomorphisms
1. Định thức $\mathfrak{gl}_2 \to k$ có là một đồng cấu đại số Lie không?
2. Tìm hạt nhân của ánh xạ $\mathfrak{b}_2 \to k \times k$ đưa một ma trận đến hai phần tử chéo của nó.
3. Trong chứng minh của @prop:lalg-so4, kiểm tra $[L_3, L_2] = -L_1$ từ các quy tắc vòng.
:::
