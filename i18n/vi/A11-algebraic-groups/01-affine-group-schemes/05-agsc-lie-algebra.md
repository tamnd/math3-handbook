---
title: "Đại số Lie"
source: content/A11-algebraic-groups/01-affine-group-schemes/05-agsc-lie-algebra.md
source_hash: "a383e932"
translator: agent
reviewed_by: ""
---

Với một nhóm Lie, không gian tiếp xúc tại phần tử đơn vị, cùng với móc của các trường vectơ bất biến, là đại số Lie. Với một lược đồ nhóm, một vectơ tiếp xúc tại $e$ là một điểm trên vành các số đối ngẫu $k[\varepsilon]$, $\varepsilon^2 = 0$, nằm trên $e$. Ký hiệu $\pi \colon k[\varepsilon] \to k$ là ánh xạ với $\pi(\varepsilon) = 0$, và $I = I_G$.

## Điểm trên vành các số đối ngẫu

::: definition def:agsc-lie-algebra (Đại số Lie của lược đồ nhóm) {lean="none: Mathlib has no Lie algebra of a group scheme"}
Cho $G$ là một lược đồ nhóm afin. **Đại số Lie của lược đồ nhóm** $G$ là hạt nhân
$$ \operatorname{Lie}(G) = \ker\big(G(\pi) \colon G(k[\varepsilon]) \to G(k)\big) . $$
:::

Một điểm $g \in G(k[\varepsilon])$ là một đồng cấu $A \to k[\varepsilon]$, và ta viết điểm đó là $g(f) = a(f) + \varepsilon D(f)$. Khi đó $\pi \circ g = a$, nên $g$ nằm trong $\operatorname{Lie}(G)$ khi và chỉ khi $a(f) = f(e)$ với mọi $f$. Gọi $k_e$ là $A$-môđun $k$ với $f \cdot c = f(e)c$. Một *phép suy dẫn* $D \colon A \to k_e$ là một ánh xạ $k$-tuyến tính với $D(ff') = f(e)D(f') + D(f)f'(e)$ (G7 gọi một ánh xạ như vậy là một phép đạo hàm tại điểm đơn vị). Một *phép suy dẫn* $k$-tuyến tính $X \colon A \to A$ thỏa mãn $X(ff') = fX(f') + X(f)f'$. Một phép suy dẫn $X$ của $A$ là *bất biến trái* nếu $\Delta \circ X = (\mathrm{id} \otimes X) \circ \Delta$. Với $c \in k$, gọi $u_c$ là đồng cấu của $k[\varepsilon]$ với $u_c(\varepsilon) = c\varepsilon$.

::: theorem thm:agsc-lie-algebra (Đại số Lie của một lược đồ nhóm) {lean="none: Mathlib has no Lie algebra of a group scheme"}
Cho $G$ là một lược đồ nhóm afin với $A = \mathcal{O}(G)$.

1. Với phép nhân của $G(k[\varepsilon])$ làm phép cộng và $c \cdot g = G(u_c)(g)$, tập $\operatorname{Lie}(G)$ là một $k$-không gian vectơ. Các ánh xạ
$$ D \mapsto e + \varepsilon D , \qquad D \mapsto D|_I , \qquad D \mapsto X_D = (\mathrm{id} \otimes D) \circ \Delta $$
là các đẳng cấu tuyến tính từ $\operatorname{Der}_k(A, k_e)$ lên $\operatorname{Lie}(G)$, lên $(I/I^2)^*$, và lên không gian các phép suy dẫn bất biến trái của $A$. Các nghịch đảo của chúng là $e + \varepsilon D \mapsto D$, $\lambda \mapsto \big(f \mapsto \lambda(f - f(e))\big)$ và $X \mapsto e \circ X$.
2. Giao hoán tử của hai phép suy dẫn bất biến trái là một phép suy dẫn bất biến trái. Vậy $\operatorname{Der}_k(A, k_e)$ là một đại số Lie với móc
$$ [D, D'] = e \circ [X_D, X_{D'}] = (D \otimes D' - D' \otimes D) \circ \Delta . $$ {#eq:agsc-bracket}
3. Ánh xạ $X \mapsto 1 + \varepsilon X$ là một đẳng cấu đại số Lie từ $\mathfrak{gl}_n$, với $[X, Y] = XY - YX$, lên $\operatorname{Lie}(\mathrm{GL}_n)$.
4. Một đồng cấu $\varphi \colon G \to H$ cho một đồng cấu đại số Lie $d\varphi \colon \operatorname{Lie}(G) \to \operatorname{Lie}(H)$, $D \mapsto D \circ \varphi^*$. Nếu $H \subseteq G$ là một lược đồ nhóm con đóng với iđêan $J$, thì $\operatorname{Lie}(H)$ là đại số Lie con gồm các $D$ với $D(J) = 0$.
:::

*Kế hoạch chứng minh.* Các điểm trên $e$ là các phép suy dẫn vào $k_e$, và tích của hai điểm như vậy ứng với tổng của hai phép suy dẫn. Ánh xạ $\Delta$ chuyển chúng thành các phép suy dẫn bất biến trái, và giao hoán tử của các phép suy dẫn này cho móc.

::: proof
*Phần 1.* Cho $g(f) = f(e) + \varepsilon D(f)$. Khi đó $g(ff') = f(e)f'(e) + \varepsilon\big(f(e)D(f') + D(f)f'(e)\big)$, nên $g$ có tính nhân khi và chỉ khi $D$ là một phép suy dẫn vào $k_e$, và $D \mapsto e + \varepsilon D$ là một song ánh lên $\operatorname{Lie}(G)$. Cho $\Delta(f) = \sum f_1 \otimes f_2$. Theo @eq:tnag-group-law, tích của $e + \varepsilon D$ và $e + \varepsilon D'$ gửi $f$ đến
$$ \sum \big(f_1(e) + \varepsilon D(f_1)\big)\big(f_2(e) + \varepsilon D'(f_2)\big) = f(e) + \varepsilon\big(D(f) + D'(f)\big) , $$
vì $\sum f_1 f_2(e) = f = \sum f_1(e)f_2$ theo các luật đối đơn vị. Vì $\pi \circ u_c = \pi$, ánh xạ $G(u_c)$ bảo toàn $\operatorname{Lie}(G)$, và $u_c \circ (e + \varepsilon D) = e + \varepsilon cD$. Vậy ánh xạ thứ nhất là một đẳng cấu tuyến tính.

Một phép suy dẫn $D$ triệt tiêu $1$, vì $D(1) = 2D(1)$, và triệt tiêu $I^2$, vì $D(ff') = 0$ với $f, f' \in I$. Vì $A = k1 \oplus I$, ánh xạ $D \mapsto D|_I$ vào $(I/I^2)^*$ là đơn ánh. Với $\lambda \in (I/I^2)^*$, đặt $D_\lambda(f) = \lambda(f - f(e))$. Trong
$$ ff' - f(e)f'(e) = (f - f(e))(f' - f'(e)) + f(e)(f' - f'(e)) + f'(e)(f - f(e)) $$
số hạng đầu tiên nằm trong $I^2$, nên $D_\lambda$ là một phép suy dẫn với $D_\lambda|_I = \lambda$.

Cho $D$ là một phép suy dẫn vào $k_e$. Vì $\Delta$ có tính nhân, $X_D(ff') = \sum f_1 f'_1 \big(f_2(e)D(f'_2) + D(f_2)f'_2(e)\big) = fX_D(f') + X_D(f)f'$. Tính đối kết hợp cho
$$ \Delta X_D = (\mathrm{id} \otimes \mathrm{id} \otimes D)(\Delta \otimes \mathrm{id})\Delta = (\mathrm{id} \otimes \mathrm{id} \otimes D)(\mathrm{id} \otimes \Delta)\Delta = (\mathrm{id} \otimes X_D)\Delta . $$
Vậy $X_D$ là một phép suy dẫn bất biến trái, và $e \circ X_D = (e \otimes D) \circ \Delta = D$. Ngược lại, với một phép suy dẫn bất biến trái $X$, ánh xạ $D = e \circ X$ là một phép suy dẫn vào $k_e$, và $X_D = (\mathrm{id} \otimes e)(\mathrm{id} \otimes X)\Delta = (\mathrm{id} \otimes e)\Delta X = X$.

*Phần 2.* Giao hoán tử $[X, Y] = XY - YX$ của hai phép suy dẫn là một phép suy dẫn, vì trong $XY(ff') - YX(ff')$ các số hạng $X(f)Y(f')$ và $Y(f)X(f')$ triệt tiêu nhau. Nếu $X$ và $Y$ bất biến trái, thì $\Delta XY = (\mathrm{id} \otimes X)\Delta Y = (\mathrm{id} \otimes XY)\Delta$, và điều tương tự đúng cho $YX$, nên $[X, Y]$ bất biến trái. Giao hoán tử này song tuyến tính, thay phiên và thỏa mãn đồng nhất thức Jacobi, như với mọi ánh xạ tuyến tính, và ta chuyển móc này sang các phép suy dẫn vào $k_e$ nhờ phần 1. Ở đây $e \circ X_D \circ X_{D'} = D \circ (\mathrm{id} \otimes D') \circ \Delta = (D \otimes D') \circ \Delta$, và điều này cho @eq:agsc-bracket.

*Phần 3.* Cho $A = k[x_{ij}, t]/(t\det(x) - 1)$. Trên $k[\varepsilon]$, ma trận $1 + \varepsilon X$ có nghịch đảo $1 - \varepsilon X$, nên $X \mapsto 1 + \varepsilon X$ là một song ánh lên $\operatorname{Lie}(\mathrm{GL}_n)$, và phép suy dẫn $D_X$ của $1 + \varepsilon X$ có $D_X(x_{ij}) = X_{ij}$. Ánh xạ này tuyến tính, vì $(1 + \varepsilon X)(1 + \varepsilon Y) = 1 + \varepsilon(X + Y)$ và $u_c(1 + \varepsilon X) = 1 + \varepsilon cX$. Một phép suy dẫn vào $k_e$ được xác định bởi các giá trị của nó trên các $x_{ij}$, vì $D(t\det(x)) = 0$ cho $D(t) = -D(\det(x))$. Theo @eq:agsc-bracket và $\Delta(x_{ij}) = \sum_l x_{il} \otimes x_{lj}$,
$$ [D_X, D_Y](x_{ij}) = \sum_l \big(X_{il}Y_{lj} - Y_{il}X_{lj}\big) = (XY - YX)_{ij} , $$
nên $[D_X, D_Y] = D_{XY - YX}$.

*Phần 4.* Ánh xạ $\varphi(k[\varepsilon])$ gửi $e + \varepsilon D$ đến $(e + \varepsilon D) \circ \varphi^* = e + \varepsilon D\varphi^*$, vì $\varphi^*$ tương thích với các đối đơn vị. Vậy $d\varphi(D) = D \circ \varphi^*$ là tuyến tính, và vì $\Delta_A \circ \varphi^* = (\varphi^* \otimes \varphi^*) \circ \Delta_B$, @eq:agsc-bracket cho $[D, D'] \circ \varphi^* = [D\varphi^*, D'\varphi^*]$. Với một lược đồ nhóm con đóng, $\mathcal{O}(H) = A/J$ theo @lem:agsc-closed-subgroup, và một phép suy dẫn của $A/J$ vào $k_e$ là một phép suy dẫn của $A$ triệt tiêu $J$. Vậy $d\varphi$ của phép nhúng là đơn ánh, với ảnh là tập các $D$ với $D(J) = 0$.
:::

## Ví dụ

::: example ex:agsc-lie-examples (Đại số Lie của các nhóm cổ điển)
1. Với $\mathbb{G}_a$, các điểm là $c\varepsilon$, và với $\mathbb{G}_m$, các điểm là $1 + c\varepsilon$. Cả hai đại số Lie đều là $k$.
2. Với $\mu_n$, điểm $1 + c\varepsilon$ nằm trong $\mu_n$ khi và chỉ khi $(1 + c\varepsilon)^n = 1 + nc\varepsilon = 1$. Vậy $\operatorname{Lie}(\mu_n) = k$ nếu $n = 0$ trong $k$, tức là nếu $\operatorname{char} k = p > 0$ và $p \mid n$, và $\operatorname{Lie}(\mu_n) = 0$ trong trường hợp còn lại. Nói riêng, $\operatorname{Lie}(\mu_p) = k$ trong đặc số $p$, trong khi $\mu_p(k) = \{1\}$.
3. Với $\alpha_p$, điểm $c\varepsilon$ thỏa mãn $(c\varepsilon)^p = 0$ với mọi $c$, nên $\operatorname{Lie}(\alpha_p) = k$.
4. Vì $\det(1 + \varepsilon X) = 1 + \varepsilon \operatorname{tr} X$, đại số Lie của $\mathrm{SL}_n$ là $\mathfrak{sl}_n = \{ X : \operatorname{tr} X = 0 \}$ với móc $XY - YX$, theo các phần 3 và 4.
5. Vì $(1 + \varepsilon X)^{\mathsf T}J_n(1 + \varepsilon X) = J_n + \varepsilon(X^{\mathsf T}J_n + J_nX)$, đại số Lie của $\mathrm{Sp}_{2n}$ là đại số $\mathfrak{sp}_{2n} = \{ X : X^{\mathsf T}J_n + J_nX = 0 \}$ của A9 (@sec:lalg-classical).
:::

::: example ex:agsc-gm-invariant (Trường vectơ bất biến trên $\mathbb{G}_m$)
Cho $D$ là phép suy dẫn của $k[x, x^{-1}]$ vào $k_e$ với $D(x) = 1$. Khi đó $X_D(x) = (\mathrm{id} \otimes D)(x \otimes x) = x$. Một phép suy dẫn của $k[x, x^{-1}]$ được xác định bởi giá trị của nó trên $x$, nên $X_D = x\frac{d}{dx}$; đây là bản tương tự của trường bất biến $t\frac{d}{dt}$ trên $\mathbb{R}^\times$.
:::

@fig:agsc-tangent chỉ ra thớ của $G(k[\varepsilon]) \to G(k)$ trên $e$.

::: figure fig:agsc-tangent {fig=a11-agsc-tangent width=0.85}
Ánh xạ $G(k[\varepsilon]) \to G(k)$, với một thớ gồm các vectơ tiếp xúc trên mỗi điểm. Thớ trên $e$ là $\operatorname{Lie}(G)$, với phép nhân của $G(k[\varepsilon])$ làm phép cộng.
:::

## Tính số chiều

Với $A = k[x_1, \dots, x_N]/(f_1, \dots, f_s)$, một phép suy dẫn vào $k_e$ của vành đa thức là $D(P) = \sum_i \frac{\partial P}{\partial x_i}(e)v_i$ với một vectơ $v$, và phép suy dẫn này triệt tiêu iđêan khi và chỉ khi nó triệt tiêu mỗi $f_j$, vì $D(af_j) = a(e)D(f_j) + f_j(e)D(a) = a(e)D(f_j)$, do $f_j(e) = 0$. Vậy $\operatorname{Lie}(G)$ là hạt nhân của ma trận Jacobi $\big(\frac{\partial f_j}{\partial x_i}(e)\big)$. Phương thức `LieDim` của `examples/A11/hopf` tính số chiều này: $4$ cho $\mathrm{GL}_2$, $3$ cho $\mathrm{SL}_2$ và $\mathrm{Sp}_2$, $8$ cho $\mathrm{SL}_3$ và $10$ cho $\mathrm{Sp}_4$, và $1$ cho $\mu_n$ khi và chỉ khi $n = 0$ trong $k$.

::: check chk:agsc-lie-algebra
1. Tính móc của @eq:agsc-bracket trên $\mathcal{O}(\mathbb{G}_a)$ và chứng minh rằng móc đó bằng $0$.
2. Tìm phép suy dẫn bất biến trái $X_D$ trên $\mathrm{GL}_n$ ứng với phép suy dẫn $D_X$ của phần 3.
3. Cho $\varphi \colon \mathbb{G}_m \to \mathbb{G}_m$ là $x \mapsto x^n$. Tìm $d\varphi$.
:::
