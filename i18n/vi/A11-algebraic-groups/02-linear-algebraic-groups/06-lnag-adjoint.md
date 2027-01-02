---
title: "Biểu diễn phụ hợp"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/06-lnag-adjoint.md
source_hash: "82777db3"
translator: agent
reviewed_by: ""
---

Một nhóm tác động lên chính nó bằng phép liên hợp, và mỗi phép liên hợp giữ cố định $e$. Vậy vi phân của phép liên hợp tác động lên $\mathfrak{g}$. Điều này cho một biểu diễn hữu tỉ của $G$ trên chính đại số Lie của nhóm đó.

## Định nghĩa và công thức ma trận

Với $g \in G$, cho $\operatorname{Int} g \colon G \to G$ là ánh xạ $x \mapsto gxg^{-1}$. Ánh xạ này là một tự đẳng cấu của nhóm đại số $G$.

::: definition def:lnag-adjoint (Biểu diễn phụ hợp) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Với $g \in G$, cho $\operatorname{Ad}(g) = d(\operatorname{Int} g) \colon \mathfrak{g} \to \mathfrak{g}$. Ánh xạ $g \mapsto \operatorname{Ad}(g)$ là **biểu diễn phụ hợp của nhóm** $G$.
:::

::: proposition prop:lnag-ad (Tính chất của biểu diễn phụ hợp) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G$ là một nhóm đại số.

1. $\operatorname{Ad} \colon G \to \mathrm{GL}(\mathfrak{g})$ là một biểu diễn hữu tỉ.
2. Nếu $G \subseteq \mathrm{GL}_n$ đóng, thì $\operatorname{Ad}(g)X = gXg^{-1}$ với $X \in \mathfrak{g} \subseteq \mathfrak{gl}_n$.
3. $d(\operatorname{Ad}) = \operatorname{ad}$, nghĩa là $d(\operatorname{Ad})(X) = \operatorname{ad} X = [X, \cdot\,]$ với $X \in \mathfrak{g}$.
:::

*Kế hoạch chứng minh.* Nhúng $G$ vào $\mathrm{GL}_n$ theo @prop:lnag-embedding. Ở đó $\operatorname{Int} g$ là thu hẹp của một ánh xạ tuyến tính, nên vi phân của ánh xạ đó là chính ánh xạ tuyến tính này. Các hệ số của $gXg^{-1}$ trong một cơ sở của $\mathfrak{g}$ là các hàm chính quy theo $g$, và @eq:lnag-taylor cho vi phân của các hàm đó.

::: proof
*Phần 2.* Trước hết cho $G = \mathrm{GL}_n$. Ánh xạ $\operatorname{Int} g$ là thu hẹp lên tập mở $\mathrm{GL}_n$ của ánh xạ tuyến tính $L_g \colon Y \mapsto gYg^{-1}$ của $\mathfrak{gl}_n = k^{n^2}$. Ma trận các vi phân của một ánh xạ tuyến tính là chính ánh xạ đó (@eq:tspc-jacobian), nên $\operatorname{Ad}(g) = L_g$. Với $G \subseteq \mathrm{GL}_n$ đóng, với phép nhúng $\iota$, ta có $\iota \circ \operatorname{Int} g = \operatorname{Int} g \circ \iota$. Theo @thm:lnag-lie-algebra, phần 3, $\operatorname{Ad}(g)$ trên $\mathfrak{g}$ là thu hẹp của $L_g$.

*Phần 1.* Ta có $\operatorname{Int}(gh) = \operatorname{Int} g \circ \operatorname{Int} h$, nên $\operatorname{Ad}(gh) = \operatorname{Ad}(g)\operatorname{Ad}(h)$ theo @thm:lnag-lie-algebra, phần 3, và $\operatorname{Ad}(g)$ khả nghịch. Theo @prop:lnag-embedding và đẳng cấu đại số Lie mà một đẳng cấu cho, ta có thể lấy $G \subseteq \mathrm{GL}_n$ đóng. Cho $X_1, \dots, X_d$ là một cơ sở của $\mathfrak{g}$, và chọn các dạng tuyến tính $\lambda_i$ trên $\mathfrak{gl}_n$ với $\lambda_i(X_j) = \delta_{ij}$. Theo phần 2, ma trận của $\operatorname{Ad}(g)$ có các phần tử $a_{ij}(g) = \lambda_i(gX_jg^{-1})$. Các phần tử của $g^{-1}$ là các đa thức theo các phần tử của $g$ và $1/\det g$, nên $a_{ij} \in k[G]$. Ngoài ra $1/\det \operatorname{Ad}(g) = \det \operatorname{Ad}(g^{-1})$ là chính quy. Vậy $\operatorname{Ad}$ là một cấu xạ.

*Phần 3.* Cho $X \in \mathfrak{g}$. Theo @eq:lnag-taylor và $(1 + \varepsilon X)^{-1} = 1 - \varepsilon X$,
$$ a_{ij}(1 + \varepsilon X) = \lambda_i\big((1 + \varepsilon X)X_j(1 - \varepsilon X)\big) = \delta_{ij} + \varepsilon \, \lambda_i([X, X_j]) . $$
Vậy $d(\operatorname{Ad})(X)$ có ma trận $(\lambda_i([X, X_j]))$. Vì $\mathfrak{g}$ đóng với móc, đây là ma trận của $\operatorname{ad} X$ trên $\mathfrak{g}$.
:::

Vậy vi phân của [[adjoint-representation-group|biểu diễn phụ hợp của nhóm]] là [[adjoint-representation|biểu diễn phụ hợp]] của đại số Lie của nhóm, như trong A9.

::: example ex:lnag-ad-sl2 (Biểu diễn phụ hợp của $\mathrm{SL}_2$)
Lấy cơ sở $e = E_{12}$, $h = E_{11} - E_{22}$, $f = E_{21}$ của $\mathfrak{sl}_2$. Với $t = \operatorname{diag}(a, a^{-1})$,
$$ \operatorname{Ad}(t)e = a^2e , \qquad \operatorname{Ad}(t)h = h , \qquad \operatorname{Ad}(t)f = a^{-2}f . $$
Với $u = 1 + E_{12}$ ta có $u^{-1} = 1 - E_{12}$, và $ueu^{-1} = e$, $uhu^{-1} = h - 2e$, $ufu^{-1} = f + h - e$. Vậy trong cơ sở $e, h, f$
$$ \operatorname{Ad}(t) = \begin{pmatrix} a^2 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & a^{-2} \end{pmatrix} , \qquad \operatorname{Ad}(u) = \begin{pmatrix} 1 & -2 & -1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix} . $$ {#eq:lnag-ad-sl2}
Gói `examples/A11/lie` kiểm tra cả hai ma trận. Với $u_s = 1 + sE_{12}$, ma trận của $\operatorname{Ad}(u_s)$ có các cột $(1, 0, 0)$, $(-2s, 1, 0)$ và $(-s^2, s, 1)$. Đạo hàm của ma trận này theo $s$ tại $s = 0$ có các cột $0$, $(-2, 0, 0)$ và $(0, 1, 0)$, và đó là $\operatorname{ad} e$: $[e, h] = -2e$ và $[e, f] = h$ (@fig:lnag-adjoint).
:::

::: figure fig:lnag-adjoint {fig=a11-lnag-adjoint width=0.9}
Bên trái: với $a^2 = 2$, $\operatorname{Ad}(t)$ đưa hình vuông đơn vị trong mặt phẳng của $e$ và $f$ thành một hình chữ nhật có các cạnh $2$ và $1/2$. Bên phải: $\operatorname{Ad}(u)$ đưa hình vuông đơn vị trong mặt phẳng của $e$ và $h$ thành hình bình hành có các đỉnh $0$, $e$, $h - e$ và $h - 2e$.
:::

## Tâm hóa tử và chuẩn hóa tử

Với $g \in G$, cho $\mathfrak{g}^{\operatorname{Ad} g} = \{ X \in \mathfrak{g} : \operatorname{Ad}(g)X = X \}$.

::: proposition prop:lnag-centralizer-lie (Đại số Lie của tâm hóa tử) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G$ là một nhóm đại số.

1. Với $g \in G$, $\operatorname{Lie} Z_G(g) \subseteq \mathfrak{g}^{\operatorname{Ad} g}$.
2. Với một nhóm con đóng $H$ có $\mathfrak{h} = \operatorname{Lie}(H)$, $\operatorname{Lie} N_G(H) \subseteq \{ X \in \mathfrak{g} : [X, \mathfrak{h}] \subseteq \mathfrak{h} \}$.
3. Với một đồng cấu $\varphi \colon G \to H$, $\operatorname{Lie}(\ker \varphi) \subseteq \ker d\varphi$.
:::

::: proof
Ta có thể lấy $G \subseteq \mathrm{GL}_n$ đóng. Cả $Z_G(g)$ và $N_G(H)$ đều đóng theo @prop:lnag-subgroup. Ta dùng @prop:tspc-chain và @thm:lnag-lie-algebra, phần 4: một cấu xạ hằng trên một nhóm con đóng $M$ có vi phân bằng $0$ trên $\operatorname{Lie}(M)$, vì một phép suy dẫn triệt tiêu các hằng số.

1. Cho $\psi \colon \mathrm{GL}_n \to \mathrm{GL}_n$ là ánh xạ $x \mapsto xgx^{-1}$. Ánh xạ này hằng trên $Z_G(g)$. Theo @eq:lnag-taylor, $\psi(1 + \varepsilon X) = (1 + \varepsilon X)g(1 - \varepsilon X) = g + \varepsilon(Xg - gX)$, nên $d_1\psi(X) = (X - gXg^{-1})g$. Với $X \in \operatorname{Lie} Z_G(g)$, giá trị này bằng $0$, nên $gXg^{-1} = X$.
2. Cho $N = N_G(H)$. Với $x \in N$, ánh xạ $\operatorname{Int} x$ đưa $H$ vào $H$, nên $\operatorname{Ad}(x)$ đưa $\mathfrak{h}$ vào $\mathfrak{h}$. Chọn một cơ sở của $\mathfrak{g}$ mà các vectơ đầu tiên sinh ra $\mathfrak{h}$. Các $A \in \mathrm{GL}(\mathfrak{g})$ với $A(\mathfrak{h}) \subseteq \mathfrak{h}$ là các ma trận tam giác trên theo khối, tạo thành một nhóm con đóng $S$. Như với $B_n$ trong @ex:lnag-lie-classical, iđêan của nhóm con này sinh bởi các phần tử nằm dưới các khối, và $\operatorname{Lie}(S)$ là không gian các $Y$ với $Y(\mathfrak{h}) \subseteq \mathfrak{h}$. Thu hẹp của $\operatorname{Ad}$ là một đồng cấu $N \to S$. Theo phần 3 của @prop:lnag-ad, vi phân của đồng cấu này đưa $X \in \operatorname{Lie}(N)$ đến $\operatorname{ad} X$, và ánh xạ này nằm trong $\operatorname{Lie}(S)$. Vậy $[X, \mathfrak{h}] \subseteq \mathfrak{h}$.
3. Hợp thành của phép nhúng $\ker \varphi \to G$ với $\varphi$ là ánh xạ hằng $e$, có vi phân bằng $0$. Vậy $d\varphi$ triệt tiêu trên $\operatorname{Lie}(\ker \varphi)$.
:::

Các bao hàm thức có thể là ngặt. Chương 4 chứng minh đẳng thức trong phần 1 với $g$ nửa đơn.

::: example ex:lnag-centralizer-char2 (Một bao hàm thức ngặt)
Cho $G = \mathrm{SL}_2$ và $u = 1 + E_{12}$. Các ma trận giao hoán với $u$ là các ma trận $\pm(1 + yE_{12})$, nên $\operatorname{Lie} Z_G(u) = ke$. Theo @eq:lnag-ad-sl2, $\operatorname{Ad}(u) - 1$ có các cột $0$, $(-2, 0, 0)$ và $(-1, 1, 0)$. Với $p \neq 2$, hạng của ma trận này là $2$, và $\mathfrak{g}^{\operatorname{Ad} u} = ke$. Với $p = 2$, hạng của ma trận này là $1$, và $\mathfrak{g}^{\operatorname{Ad} u} = ke + kh$ có số chiều $2$. Vậy trong đặc số $2$, bao hàm thức của phần 1 là ngặt.
:::

::: check chk:lnag-adjoint
1. Chứng minh rằng $\operatorname{Ad}$ tầm thường khi $G$ giao hoán.
2. Cho $g = \operatorname{diag}(a, b) \in \mathrm{GL}_2$. Tìm $\operatorname{Ad}(g)E_{12}$ và $\operatorname{Ad}(g)E_{21}$.
3. Cho $p = 2$. Chứng minh rằng $\operatorname{ad} h = 0$ trên $\mathfrak{sl}_2$.
:::
