---
title: "Lời giải"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/solutions.md
source_hash: "41cd5652"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lnag-opening
1. Cho $\operatorname{char} k \neq 2$. Cách làm của Mục 2.1 với $a = 0$ và $c = 2$ cho ma trận $g$ có các hàng $(0, -1/2)$ và $(2, 0)$. Định thức của ma trận này là $1$, và cột thứ nhất của ma trận này là $ge_1 = (0, 2)$. Nếu $\operatorname{char} k = 2$, thì $(0, 2) = 0$, và không có $g$ nào.
2. Điều kiện $ge_2 = e_2$ nói rằng cột thứ hai của $g$ là $e_2$. Với $\det g = 1$, ta được các ma trận có các hàng $(1, 0)$ và $(z, 1)$, $z \in k$. Nhóm này đẳng cấu với $\mathbb{G}_a$, có số chiều $1$.
3. Ở đây $a = 1$, $b = 1$ và $c = -1$, nên $a^2 + bc = 0$, và $X^2 = 0$ theo @eq:lnag-square. Lấy $v = e_1$. Khi đó $Xv = (1, -1)$, và $P$ có các hàng $(1, 1)$ và $(-1, 0)$, với $\det P = 1$. Cả $XP$ và $Pe$ đều có các hàng $(0, 1)$ và $(0, -1)$, nên $P^{-1}XP = e$.
:::

::: answer chk:lnag-definition
1. Ánh xạ là $x \mapsto 1 + xE_{12}$. Ánh xạ này là một cấu xạ, và $(1 + xE_{12})(1 + yE_{12}) = 1 + (x + y)E_{12}$, nên ánh xạ này là một đồng cấu. Ánh xạ ngược $u \mapsto u_{12}$ là thu hẹp của một hàm tọa độ, nên ánh xạ ngược là một cấu xạ.
2. Các hệ số nhị thức $\binom{p}{j}$ với $0 < j < p$ bằng $0$ trong $k$, nên $(x + y)^p = x^p + y^p$. Ánh xạ này là một đa thức, nên ánh xạ này là một cấu xạ. Nếu $x^p = y^p$, thì $(x - y)^p = 0$ và $x = y$. Vì $k$ đóng đại số, $t^p - a$ có một nghiệm với mỗi $a$, nên $F$ là toàn ánh.
3. Các phần tử $n \cdot 1$ đôi một khác nhau trong đặc số $0$, nên tập này vô hạn. Một tập con đóng của $k$ khác $k$ có dạng $V(f)$ với $f \neq 0$, và tập đó hữu hạn. Vậy bao đóng là $\mathbb{G}_a$.
:::

::: answer chk:lnag-identity-component
1. $G = \{(\pm 1, t)\}$ là hợp của $\{1\} \times \mathbb{G}_m = V(x_1 - 1) \cap G$ và $\{-1\} \times \mathbb{G}_m = V(x_1 + 1) \cap G$. Hai tập này rời nhau, vì $1 \neq -1$, và đóng và bất khả quy, vì mỗi tập đẳng cấu với $\mathbb{G}_m$. Vậy hai tập này là các thành phần, và $G^\circ = \{1\} \times \mathbb{G}_m$, có chỉ số $2$.
2. Theo @thm:lnag-identity-component, một nhóm con đóng $H$ có chỉ số hữu hạn chứa $G^\circ$. Nếu $G$ liên thông, thì $G^\circ = G$, nên $H = G$.
3. Ở đây $s^{-1} = s$, và $s$ đổi chỗ $e_1$ và $e_2$. Vậy $s\operatorname{diag}(t, t^{-1})s^{-1} = \operatorname{diag}(t^{-1}, t)$. Phép liên hợp bởi $s$ đưa mỗi phần tử của $T$ đến nghịch đảo của phần tử đó.
:::

::: answer chk:lnag-orbits
1. Các quỹ đạo là $\{0\}$, hai trục tọa độ bỏ đi $0$, và các hypebol $xy = c$ với $c \neq 0$. Với $xy = c = x'y'$ và $c \neq 0$, lấy $t = x'/x$; khi đó $t^{-1}y = xy/x' = y'$. Điểm $0$ và các hypebol $V(xy - c)$ là đóng. Bao đóng của mỗi trục bỏ đi gốc thêm vào $0$, nên hai quỹ đạo này không đóng.
2. Các quỹ đạo là $\{0\}$ và các đường thẳng đi qua $0$ bỏ đi $0$. Bao đóng của mỗi đường thẳng bỏ đi gốc là chính đường thẳng đó, nên $\{0\}$ là quỹ đạo đóng duy nhất.
3. Với $a \neq 0$ ta có $\operatorname{diag}(a, a^2) = \varphi(a)$. Ngược lại, mỗi $\varphi(t)$ có dạng này với $a = t$. Tập này là $V(x_{12}, x_{21}, x_{22} - x_{11}^2)$ trong $\mathrm{GL}_2$, và tập này đóng, như @prop:lnag-image nói.
:::

::: answer chk:lnag-lie-algebra
1. Iđêan của $\mathrm{GL}_1$ trong $k[\mathrm{GL}_1]$ là $0$. Theo @thm:lnag-lie-algebra, phần 1, $\operatorname{Lie}(\mathbb{G}_m) = \mathfrak{gl}_1 = k$, với móc bằng $0$.
2. Nhóm các điểm $\mu_n$ là hữu hạn, nên $\dim \mu_n = 0$, và $\operatorname{Lie}(\mu_n) = 0$ theo phần 2. Điều này đúng trong mọi đặc số. Lược đồ nhóm $\mu_n$ của Chương 1 có đại số Lie $k$ khi $n = 0$ trong $k$; các điểm của nhóm không thấy điều này.
3. Cho $H$ là nhóm đó. Iđêan của nhóm này chứa $x_{12}$, $x_{21}$ và $x_{22} - x_{11}^2$. Tại $1 + \varepsilon X$, các hàm này cho $\varepsilon X_{12}$, $\varepsilon X_{21}$ và $\varepsilon(X_{22} - 2X_{11})$. Vậy $\operatorname{Lie}(H)$ nằm trong đường thẳng $k \operatorname{diag}(1, 2)$. Vì $\dim \operatorname{Lie}(H) = \dim H = 1$, đại số Lie đó là đường thẳng này. Với $p = 2$, đường thẳng đó là $kE_{11}$.
:::

::: answer chk:lnag-adjoint
1. Nếu $G$ giao hoán, thì $\operatorname{Int} g$ là ánh xạ đồng nhất của $G$. Vậy $\operatorname{Ad}(g) = d(\operatorname{Int} g)$ là ánh xạ đồng nhất của $\mathfrak{g}$.
2. Theo @prop:lnag-ad, $\operatorname{Ad}(g)X = gXg^{-1}$. Vậy $\operatorname{Ad}(g)E_{12} = (a/b)E_{12}$ và $\operatorname{Ad}(g)E_{21} = (b/a)E_{21}$.
3. Với $p = 2$ ta có $-1 = 1$, nên $h = E_{11} + E_{22} = 1$. Ma trận này giao hoán với mọi ma trận, nên $\operatorname{ad} h = 0$.
:::

::: answer chk:lnag-dimension
1. Hạt nhân là tầm thường, nên ảnh có số chiều $1 - 0 = 1$ theo @thm:lnag-homomorphism-dimension.
2. Hạt nhân $\mu_n$ có nhiều nhất $n$ phần tử. Vậy ảnh là một nhóm con đóng liên thông có số chiều $1$ của $\mathbb{G}_m$ (@prop:lnag-image). Một tập con đóng của $\mathbb{G}_m$ khác $\mathbb{G}_m$ là hữu hạn, nên ảnh là $\mathbb{G}_m$. Cách trực tiếp: $t^n = a$ có một nghiệm, vì $k$ đóng đại số.
3. Nhóm con ổn định là $\{\pm(1 + yE_{12})\}$, có số chiều $1$. Vậy quỹ đạo có số chiều $3 - 1 = 2$. Điều này phù hợp với Mục 2.1: quỹ đạo là mở trong nón $\mathcal{N}$, và nón này có số chiều $2$.
:::

::: answer chk:lnag-separable
1. Ánh xạ này là toàn ánh, và $\varphi^*$ đưa $t$ đến $t^2$. Mở rộng $k(t) \supseteq k(t^2)$ là đại số với đa thức tối tiểu $X^2 - t^2$. Đạo hàm $2X$ của đa thức này bằng $0$ khi và chỉ khi $p = 2$. Vậy $\varphi$ tách được khi và chỉ khi $p \neq 2$; với $p = 2$ ta có $X^2 - t^2 = (X - t)^2$.
2. $H \cap K$ là một nhóm con đóng của $H$ và của $K$. Theo @thm:lnag-lie-algebra, phần 4, $\operatorname{Lie}(H \cap K)$ nằm trong $\operatorname{Lie}(H)$ và trong $\operatorname{Lie}(K)$.
3. Với một phép đạo hàm $D$ tại một điểm, $D(x^p) = px^{p-1}D(x) = 0$. Vậy vi phân bằng $0$ tại mọi điểm.
:::

::: answer chk:lnag-next
1. Hai kết quả: các số chiều $\dim \mathrm{SO}_n = n(n - 1)/2$ và $\dim \mathrm{Sp}_{2m} = m(2m + 1)$ trong Mục 2.5, và @prop:lnag-char-zero-intersection. Cả hai đều dùng @thm:agsc-cartier. Trong đặc số $0$, mỗi cấu xạ trội cũng tách được.
2. Frobenius $F \colon \mathbb{G}_a \to \mathbb{G}_a$, $F(x) = x^p$, với $p > 1$ (@ex:lnag-frobenius).
3. Cho $G = \mathrm{O}(q_2)$ và $H = T = G^\circ$ của @ex:lnag-o2. Khi đó $H^\circ = G^\circ$, nên $\operatorname{Lie}(H) = \operatorname{Lie}(G)$ theo @thm:lnag-lie-algebra, phần 4, trong khi $H \neq G$.
:::

## Lời giải

::: solution exr:lnag-gln-affine
Tập $Y$ là đóng. Một điểm $(g, t)$ nằm trong $Y$ khi và chỉ khi $\det g \neq 0$ và $t = 1/\det g$. Vậy ánh xạ là một song ánh, với ánh xạ ngược $(g, t) \mapsto g$. Trên $Y$ phép nhân là $(g, t)(g', t') = (gg', tt')$, vì $\det(gg') = \det g \det g'$. Phép lấy nghịch đảo là $(g, t) \mapsto (t \operatorname{adj}(g), \det g)$, trong đó $\operatorname{adj}(g)$ là ma trận phụ hợp. Mọi phần tử của các ma trận này là đa thức, nên cả hai ánh xạ là cấu xạ. Vành $k[x_{ij}, t]/(t\det(x) - 1)$ đẳng cấu với $k[x_{ij}][1/\det(x)]$, một vành con của trường $k(x_{ij})$. Vậy vành này là một miền nguyên, iđêan $(t\det(x) - 1)$ là nguyên tố, và iđêan này là iđêan của $Y$ theo định lý không điểm Hilbert.
:::

::: solution exr:lnag-frobenius-inverse
Theo @thm:avar-pullback, một cấu xạ $\mathbb{G}_a \to \mathbb{G}_a$ cho bởi một đa thức $f \in k[t]$. Giả sử $f(x^p) = x$ với mọi $x \in k$. Khi đó đa thức $f(t^p) - t$ có vô hạn nghiệm, nên $f(t^p) = t$ trong $k[t]$. Nhưng mỗi đơn thức của $f(t^p)$ có bậc chia hết cho $p$, còn $t$ có bậc $1$. Vì $p > 1$, đây là một mâu thuẫn.
:::

::: solution exr:lnag-lie-diagonal
Tập $D_n$ là tập các không điểm của các $x_{ij}$ với $i \neq j$ trong $\mathrm{GL}_n$. Cho $J_0$ là iđêan sinh bởi các hàm này trong $k[\mathrm{GL}_n] = k[x_{ij}][1/\det(x)]$. Thương là $k[x_{11}, \dots, x_{nn}][1/x_{11} \cdots x_{nn}]$, một miền nguyên. Vậy $J_0$ là nguyên tố, và $J_{D_n} = J_0$ theo định lý không điểm Hilbert. Với $f = \sum_l a_lg_l$, trong đó các $g_l$ là phần tử sinh, ta có $f(1 + \varepsilon X) = \sum_l a_l(1 + \varepsilon X)g_l(1 + \varepsilon X)$. Vậy chỉ cần kiểm tra điều kiện của @thm:lnag-lie-algebra, phần 1, trên các phần tử sinh. Với $i \neq j$ ta có $x_{ij}(1 + \varepsilon X) = \varepsilon X_{ij}$. Vậy $\operatorname{Lie}(D_n)$ là không gian các ma trận đường chéo. Số chiều $n$ của không gian này là $\dim D_n$, như phần 2 nói, vì $D_n \cong \mathbb{G}_m^n$.
:::

::: solution exr:lnag-closure-powers
Cho $C = \{ \operatorname{diag}(a, a^2) : a \neq 0 \}$. Tập này là một nhóm con, đóng vì tập này là tập các không điểm của $x_{12}$, $x_{21}$ và $x_{22} - x_{11}^2$ trong $\mathrm{GL}_2$, và $a \mapsto \operatorname{diag}(a, a^2)$ là một đẳng cấu $\mathbb{G}_m \to C$. Các lũy thừa $g^n = \operatorname{diag}(2^n, 4^n)$ nằm trong $C$, và các lũy thừa này đôi một khác nhau, vì các số hữu tỉ $2^n$ đôi một khác nhau. Một tập con đóng của $\mathbb{G}_m = k \setminus \{0\}$ là vết của một tập con đóng của $k$, nên tập con đó hữu hạn hoặc bằng toàn bộ $\mathbb{G}_m$. Vậy bao đóng của tập vô hạn $\{g^n\}$ là $C$. Nếu $\operatorname{char} k = \ell$ là một số nguyên tố lẻ, thì $2 \in \mathbb{F}_\ell^\times$ có một cấp hữu hạn $d$. Nhóm $\{g^n\}$ có $d$ phần tử, và nhóm này đóng, vì các tập hữu hạn là đóng.
:::

::: solution exr:lnag-dim-zero
Không gian $G$ là Noether, nên không gian này có hữu hạn thành phần bất khả quy, mỗi thành phần có số chiều nhiều nhất là $\dim G$. Một đa tạp bất khả quy $X$ có hai điểm $x \neq y$ có xích $\{x\} \subsetneq X$, vì các điểm là đóng, nên $\dim X \ge 1$. Vậy nếu $\dim G = 0$, thì mỗi thành phần là một điểm, và $G$ hữu hạn. Ngược lại, các thành phần của một tập hữu hạn là các điểm của tập đó, nên $\dim G = 0$. Một nhóm liên thông là bất khả quy (@thm:lnag-identity-component), nên một nhóm liên thông có số chiều $0$ là một điểm, tức là nhóm $\{e\}$. Cuối cùng $\dim G = \dim G^\circ$, vì các thành phần là các lớp kề của $G^\circ$. Vậy $\dim G = 0$ khi và chỉ khi nhóm liên thông $G^\circ$ là tầm thường.
:::

::: solution exr:lnag-sp-connected
1. Ta có $\omega(x, x) = \sum_{i \le m} (x_ix_{m+i} - x_{m+i}x_i) = 0$, và do đó $\omega(x, y) = -\omega(y, x)$. Cho $\tau = \tau_{v, a}$. Khi đó
$$ \omega(\tau x, \tau y) = \omega(x, y) + a\,\omega(v, y)\,\omega(x, v) + a\,\omega(v, x)\,\omega(v, y) + a^2\omega(v, x)\,\omega(v, y)\,\omega(v, v) . $$
Hai số hạng ở giữa triệt tiêu nhau, và số hạng cuối bằng $0$. Vậy $\tau \in \mathrm{Sp}_{2m}$; ánh xạ này khả nghịch theo phần 2.
2. Vì $\omega(v, v) = 0$, ta được $\tau_{v, a}(\tau_{v, b}x) = x + b\,\omega(v, x)\,v + a\,\omega(v, x)\,v = \tau_{v, a + b}x$. Nói riêng, $\tau_{v, -a}$ là nghịch đảo của $\tau_{v, a}$. Vì $\omega(v, x) = v^{\mathsf T}J_mx$, ánh xạ là $x \mapsto x + a\,v(v^{\mathsf T}J_mx)$, với ma trận $1 + a\,vv^{\mathsf T}J_m$.
3. Ánh xạ $\varphi \colon k^{2m} \times k \to \mathrm{Sp}_{2m}$, $(v, a) \mapsto 1 + a\,vv^{\mathsf T}J_m$, là một cấu xạ từ một đa tạp bất khả quy, và $\varphi(0, 0) = e$. Ảnh của ánh xạ này là tập mọi phép trượt symplectic. Theo @prop:lnag-generation, nhóm con sinh bởi ảnh đó là đóng và liên thông. Theo sự kiện đã cho, nhóm con này là $\mathrm{Sp}_{2m}$.
:::

::: solution exr:lnag-so-connected
Cho $b$ là dạng cực của $q = q_n$, và cho $K_n = \{ g \in \mathrm{O}(q_n) : \det g = 1 \}$, một nhóm con đóng. Vì $\operatorname{char} k \neq 2$, dạng $b$ là không suy biến (Mục 2.3), và $b(x, x) = 2q(x)$.

*Các phép phản xạ.* Với $q(u) \neq 0$, cho $s_u(x) = x - \frac{b(x, u)}{q(u)}u$. Khi đó $q(s_ux) = q(x) - \frac{b(x, u)^2}{q(u)} + \frac{b(x, u)^2}{q(u)^2}q(u) = q(x)$. Ánh xạ $s_u$ giữ cố định siêu phẳng $u^\perp$ và đưa $u$ đến $-u$, và $u \notin u^\perp$. Vậy $s_u \in \mathrm{O}(q)$ và $\det s_u = -1$. Do đó $\mathrm{O}(q) = K_n \cup s_uK_n$, và $K_n$ có chỉ số $2$.

*Một bổ đề.* Một dạng không suy biến $q'$ trên một không gian $W \neq 0$ có một vectơ $u$ với $q'(u) \neq 0$: nếu không, thì $b'(x, y) = q'(x + y) - q'(x) - q'(y) = 0$ với mọi $x, y$. Bằng quy nạp theo $\dim W$, với $W = ku \oplus u^\perp$, không gian $W$ có một cơ sở $u_1, \dots, u_r$ với $b'(u_i, u_j) = 0$ khi $i \neq j$. Nhân mỗi $u_i$ với một căn bậc hai của $q'(u_i)^{-1}$, ta được $q' = y_1^2 + \dots + y_r^2$. Vậy mọi dạng không suy biến có số chiều $r$ là tương đương. Cho $K(q') = \{ g \in \mathrm{O}(q') : \det g = 1 \}$. Một phép tương đương $W \to k^r$ mang $K(q')$ một cách đẳng cấu lên $K_r$.

*Tính bắc cầu.* Cho $n \ge 2$ và $X = \{ v : q(v) = 1 \}$, một tập đóng. Cho $v, w \in X$. Khi đó $q(v - w) + q(v + w) = 2q(v) + 2q(w) = 4 \neq 0$. Nếu $q(v - w) \neq 0$, thì $b(v, v - w) = 2 - b(v, w) = q(v - w)$, nên $s_{v - w}v = w$. Nếu $q(v + w) \neq 0$, thì theo cùng cách đó $s_{v + w}v = -w$, và $s_ws_{v+w}v = w$. Vậy có một $g \in \mathrm{O}(q)$ đưa $v$ đến $w$. Vì $b(w, w) = 2 \neq 0$, ta có $k^n = kw \oplus w^\perp$, và dạng này không suy biến trên $w^\perp$, có số chiều $n - 1 \ge 1$. Vậy theo bổ đề, có $u \perp w$ với $q(u) \neq 0$. Nếu $\det g = -1$, thay $g$ bằng $s_ug$; khi đó $s_ugv = w$. Vậy $K_n$ tác động bắc cầu trên $X$.

*$X$ là bất khả quy.* Một tích của hai đa thức bậc $1$ có phần bậc hai $l_1l_2$, và dạng cực của phần bậc hai này có hạng nhiều nhất là $2$. Phần bậc hai của $q - 1$ có hạng $n$. Vậy với $n \ge 3$, đa thức $q - 1$ là bất khả quy. Với $n = 2$, so sánh các hệ số cho thấy $x_1x_2 - 1$ không có nhân tử bậc nhất. Vậy $X = V(q - 1)$ là bất khả quy.

*Nhóm con ổn định.* Cho $w = e_1 + e_{m+1} \in X$ và $W = w^\perp$, nên $k^n = kw \oplus W$. Một phần tử $g$ của nhóm con ổn định $(K_n)_w$ đưa $W$ vào $W$, và $\det g = \det(g|_W)$. Vậy $g \mapsto g|_W$ là một đẳng cấu nhóm đại số từ $(K_n)_w$ lên $K(q|_W)$, với ánh xạ ngược $h \mapsto h \oplus \mathrm{id}_{kw}$. Dạng $q|_W$ là không suy biến, nên $(K_n)_w \cong K_{n-1}$ theo bổ đề.

*Từ nhóm con ổn định đến nhóm.* Cho một nhóm $G$ tác động bắc cầu trên một đa tạp bất khả quy $X$, với một nhóm con ổn định liên thông $G_x$. Cho $g_1, \dots, g_r$ là các đại diện của các lớp kề của $G^\circ$. Vì $G^\circ$ là chuẩn tắc, các $G^\circ$-quỹ đạo là các tập $g_iG^\circ x$, và số các tập này là hữu hạn. Các bao đóng của các tập này phủ $X$, nên một trong các tập này là trù mật, và khi đó $G^\circ x$ là trù mật, vì $g_i$ tác động như một tự đẳng cấu của $X$. Theo @prop:lnag-orbit, $G^\circ x$ là mở trong bao đóng $X$ của tập đó, nên mọi tập $g_iG^\circ x$ là mở. Các tập này rời nhau và phủ không gian bất khả quy $X$, nên $G^\circ x = X$. Với $g \in G$, chọn $h \in G^\circ$ với $gx = hx$. Nhóm $G_x$ là bất khả quy và chứa $e$, nên $G_x \subseteq G^\circ$. Khi đó $h^{-1}g \in G_x \subseteq G^\circ$, nên $g \in G^\circ$, và $G$ liên thông.

*Quy nạp.* $K_1 = \{1\}$, vì $\mathrm{O}(q_1) = \{\pm 1\}$. Với $n \ge 2$, nhóm con ổn định $(K_n)_w \cong K_{n-1}$ liên thông theo giả thiết quy nạp, nên $K_n$ liên thông. Với $n = 2$ ta được $K_2 = T$, như trong @ex:lnag-o2. Một nhóm con liên thông nằm trong $\mathrm{O}(q_n)^\circ$, và một nhóm con đóng có chỉ số hữu hạn chứa thành phần đơn vị đó (@thm:lnag-identity-component). Vậy $K_n = \mathrm{O}(q_n)^\circ = \mathrm{SO}_n$.
:::

::: solution exr:lnag-borel-derived
1. Ánh xạ $B_n \to D_n$ giữ lại đường chéo là một đồng cấu với hạt nhân $U_n$, vì đường chéo của một tích các ma trận tam giác trên là tích của các đường chéo. Nhóm $D_n$ giao hoán, nên mỗi giao hoán tử nằm trong $U_n$, và $(B_n, B_n) \subseteq U_n$. Ngược lại, cho $i < j$, $b \in k$ và $t = \operatorname{diag}(t_1, \dots, t_n)$. Khi đó, với mọi $a \in k$,
$$ t(1 + aE_{ij})t^{-1}(1 + aE_{ij})^{-1} = (1 + (t_i/t_j)aE_{ij})(1 - aE_{ij}) = 1 + (t_i/t_j - 1)aE_{ij} . $$
Vì $k$ vô hạn, ta có thể chọn $t$ với $t_i/t_j \neq 1$. Với $a = b/(t_i/t_j - 1)$ ta được $1 + bE_{ij}$. Các ma trận này sinh ra $U_n$: phép nhân bên trái với $1 + cE_{il}$ cộng $c$ lần hàng $l$ vào hàng $i$, và lần lượt với $l = i + 1, \dots, n$, các phép này làm sạch hàng $i$ của $u \in U_n$. Vậy $U_n \subseteq (B_n, B_n)$.
2. Phần tử duy nhất của $\mathbb{F}_2^\times$ là $1$. Vậy $B_2(\mathbb{F}_2) = U_2(\mathbb{F}_2)$ có hai phần tử, nhóm này giao hoán, và nhóm giao hoán tử của nhóm này là tầm thường, trong khi $U_2(\mathbb{F}_2)$ không tầm thường. Bước không còn đúng là việc chọn $t$ với $t_i/t_j \neq 1$. Hàm `DerivedOrder` của `examples/A11/lie` tìm được các cấp $1$ so với $2$ khi $n = 2$ và $2$ so với $8$ khi $n = 3$ trên $\mathbb{F}_2$. Trên $\mathbb{F}_3$ hàm này tìm được đẳng thức khi $n = 2, 3$, và trên $\mathbb{F}_5$ khi $n = 2$.
:::

::: solution exr:lnag-ad-eigenvalues
1. Ở đây $g^{-1}$ có các hàng $(a^{-1}, -b)$ và $(0, a)$. Theo @prop:lnag-ad, $\operatorname{Ad}(g)X = gXg^{-1}$, và một phép tính trực tiếp cho
$$ \operatorname{Ad}(g)e = a^2e , \qquad \operatorname{Ad}(g)h = h - 2ab\,e , \qquad \operatorname{Ad}(g)f = a^{-2}f + a^{-1}b\,h - b^2e . $$
Vậy ma trận của $\operatorname{Ad}(g)$ trong cơ sở $e, h, f$ là tam giác trên với đường chéo $a^2, 1, a^{-2}$.
2. Cho $v$ là một vectơ riêng của $g$ ứng với $a$, và bổ sung vectơ này thành một cơ sở $v, w$ với $\det(v, w) = 1$. Ma trận $P$ có các cột $v$ và $w$ nằm trong $\mathrm{SL}_2$, và $g' = P^{-1}gP$ có các hàng $(a, b)$ và $(0, a^{-1})$ với một $b$ nào đó. Khi đó $\operatorname{Ad}(g) = \operatorname{Ad}(P)\operatorname{Ad}(g')\operatorname{Ad}(P)^{-1}$, vì $\operatorname{Ad}$ là một đồng cấu. Vậy $\operatorname{Ad}(g)$ và $\operatorname{Ad}(g')$ có cùng các trị riêng, và phần 1 cho các trị riêng đó.
3. Với $a = b = 1$, phần 1 cho các cột $(1, 0, 0)$, $(-2, 1, 0)$ và $(-1, 1, 1)$. Đây là $\operatorname{Ad}(u)$ trong @eq:lnag-ad-sl2.
:::

::: solution exr:lnag-nilpotent-orbits
1. Cho $P^{-1}NP$ là một tổng các khối Jordan. Cho $J$ là một khối cỡ $r$, với $Je_1 = 0$ và $Je_i = e_{i-1}$, và cho $D = \operatorname{diag}(1, t, \dots, t^{r-1})$. Khi đó $D^{-1}JDe_i = t^{i-1}D^{-1}e_{i-1} = te_{i-1}$, nên $D^{-1}JD = tJ$. Làm như vậy trong mỗi khối cho thấy $tN$ nằm trong quỹ đạo $GN$. Vậy $GN$ chứa $k^\times N$. Tập $k^\times N$ là một tập con mở khác rỗng của đường thẳng bất khả quy $kN$, nên bao đóng của tập này là $kN$, và bao đóng đó chứa $0$. Vậy $0$ nằm trong bao đóng của $GN$. Với $N \neq 0$, quỹ đạo không chứa $0$, nên quỹ đạo đó không đóng. Quỹ đạo $\{0\}$ là đóng.
2. Nhóm con ổn định của $N$ là $C(N) \cap \mathrm{GL}_n$, tập con mở $\det \neq 0$ của không gian tuyến tính $C(N)$. Nhóm con này chứa $1$, nên khác rỗng, và có số chiều $\dim C(N)$ (@thm:vdim-trdeg). Theo @cor:lnag-orbit-dimension, quỹ đạo có số chiều $n^2 - \dim C(N)$.
3. Cho $N = J$ là một khối cỡ $n$, và cho $Y \in C(N)$. Viết $Ye_n = \sum_i c_ie_i = q(N)e_n$ với $q(N) = \sum_i c_iN^{n-i}$. Cả $Y$ và $q(N)$ đều giao hoán với $N$, nên hai ma trận này bằng nhau trên mỗi $N^je_n = e_{n-j}$, và $Y = q(N)$. Các ma trận $1, N, \dots, N^{n-1}$ là độc lập tuyến tính, vì $N^je_n = e_{n-j}$. Vậy $\dim C(N) = n$, và quỹ đạo có số chiều $n^2 - n$ theo phần 2.
:::

::: solution exr:lnag-finite-kernel-surjective
Theo @thm:lnag-homomorphism-dimension, $\dim \varphi(G) = \dim G - \dim \ker \varphi = \dim G$, vì một tập hữu hạn có số chiều $0$. Theo @prop:lnag-image, $\varphi(G)$ là một nhóm con đóng, và nhóm con này bất khả quy vì nhóm con này là ảnh của nhóm bất khả quy $G$. Một tập con đóng bất khả quy thực sự của không gian bất khả quy $H$ có số chiều nhỏ hơn, vì một xích trong tập con đó kéo dài thêm được bởi $H$. Vậy $\varphi(G) = H$. Với ví dụ, ánh xạ $t \mapsto (t, 1)$ là đơn ánh, và cả hai nhóm có số chiều $1$. Ảnh $\mathbb{G}_m \times \{1\}$ của ánh xạ này là thành phần đơn vị của $\mathbb{G}_m \times \mu_2$, có chỉ số $2$, nên ánh xạ này không là toàn ánh.
:::

::: solution exr:lnag-nilpotent-compute
Lời gọi `NilpotentOrbits(4)` trả về một quỹ đạo cho mỗi phân hoạch của $4$. Phép kiểm thử `TestNilpotentOrbits` kiểm tra các tâm hóa tử so với $\sum_j (\lambda'_j)^2$ khi $n \le 5$. Các giá trị nằm trong bảng.

| $\lambda$ | $\lambda'$ | $\dim C(N)$ | $\dim$ quỹ đạo |
| --- | --- | --- | --- |
| $(4)$ | $(1, 1, 1, 1)$ | $4$ | $12$ |
| $(3, 1)$ | $(2, 1, 1)$ | $6$ | $10$ |
| $(2, 2)$ | $(2, 2)$ | $8$ | $8$ |
| $(2, 1, 1)$ | $(3, 1)$ | $10$ | $6$ |
| $(1, 1, 1, 1)$ | $(4)$ | $16$ | $0$ |

Với $n = 3$, lời gọi `NilpotentOrbits(3)` cho các tâm hóa tử có số chiều $3$, $5$ và $9$ và các quỹ đạo có số chiều $6$, $4$ và $0$, như trong @ex:lnag-nilpotent-dimension; phép kiểm thử `TestComputeGL3` kiểm tra các giá trị này. Với $\lambda = (2, 2)$, cho $N = J_2 \oplus J_2$, với $J_2 = E_{12}$ trong $\mathfrak{gl}_2$. Viết $Y$ thành các khối $2 \times 2$ là $Y_{ab}$. Khi đó $YN = NY$ nói rằng $Y_{ab}J_2 = J_2Y_{ab}$ với cả bốn khối. Một ma trận $Z$ với $ZJ_2 = J_2Z$ có các hàng $(z, z')$ và $(0, z)$, và các ma trận này tạo thành một không gian có số chiều $2$. Vậy $\dim C(N) = 4 \cdot 2 = 8$, và quỹ đạo có số chiều $16 - 8 = 8$. Quỹ đạo lớn nhất có số chiều $12 = n^2 - n$, như @exr:lnag-nilpotent-orbits nói.
:::

::: solution exr:lnag-intersection-char-p
1. $J = (y - x^p) + (y) = (y, x^p)$, và $k[x, y]/J = k[x]/(x^p)$. Lược đồ nhóm $M$ có các điểm $M(R) = \{ (r, 0) : r \in R,\ r^p = 0 \}$ trong mỗi $k$-đại số $R$, với phép cộng của $\mathbb{G}_a^2$. Đây là $\alpha_p$ trên tọa độ thứ nhất.
2. Bước 1 đúng: $\operatorname{Lie}(M)$ là tập các phép suy dẫn triệt tiêu $y$ và $x^p$, tức là $k\,\partial_x = \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$. Bước 2 sai: $M$ không trơn, vì $k[x]/(x^p)$ có phần tử lũy linh $x \neq 0$. @thm:agsc-cartier cần đặc số $0$, và $\alpha_p$ không trơn. Ở Bước 3, tập các điểm của $M$ vẫn là $H \cap K = \{0\}$. Nhưng $J$ không là iđêan căn, nên $J \neq J_{H \cap K} = (x, y)$, và $M$ không là lược đồ nhóm của $H \cap K$. Vậy $\operatorname{Lie}(H \cap K) = 0$, trong khi $\operatorname{Lie}(H) \cap \operatorname{Lie}(K) = k\,\partial_x$.
3. $H \cap K$ là tập các $c \cdot 1$ với $c^2 = 1$. Với $p = 2$, tập này là $\{1\}$, nên $\operatorname{Lie}(H \cap K) = 0$. Ta có $\operatorname{Lie}(H) = k \cdot 1$, vì $H \cong \mathbb{G}_m$, và $\operatorname{Lie}(K) = \mathfrak{sl}_2$ (@ex:lnag-lie-classical). Vì $\operatorname{tr}(c \cdot 1) = 2c = 0$, giao là $k \cdot 1 \neq 0$.
:::

::: solution exr:lnag-u3-derived
1. Ánh xạ $\pi \colon U_3 \to \mathbb{G}_a^2$, $u \mapsto (u_{12}, u_{23})$, là một đồng cấu, vì $(uv)_{12} = u_{12} + v_{12}$ và $(uv)_{23} = u_{23} + v_{23}$. Hạt nhân của ánh xạ này là $Z$, và $\mathbb{G}_a^2$ giao hoán, nên mỗi giao hoán tử nằm trong $Z$. Mỗi $z = 1 + sE_{13}$ nằm trong tâm của $U_3$, vì $E_{13}M = ME_{13} = 0$ với mỗi ma trận tam giác trên ngặt $M$. Viết $xx' = (x, x')\,x'x$ với $(x, x') = 1 + sE_{13}$. Các phần tử ở vị trí $(1, 3)$ cho $b + b' + ac' = s + b' + b + a'c$, nên $s = ac' - a'c$. Với $a = 1$, $c = 0$, $a' = 0$ và $c' = s$, mọi phần tử của $Z$ là một giao hoán tử, nên $(U_3, U_3) = Z$. Nếu $u$ nằm trong tâm, thì $u$ giao hoán với $1 + E_{12}$ và $1 + E_{23}$, và công thức cho $u_{23} = u_{12} = 0$. Vậy $Z$ là tâm, và tâm này đẳng cấu với $\mathbb{G}_a$, có số chiều $1$.
2. Cho $U^{(2)}$ là tập các $u \in U_n$ với $u_{i, i+1} = 0$ với mọi $i$. Ánh xạ $u \mapsto (u_{12}, u_{23}, \dots, u_{n-1, n})$ là một đồng cấu $U_n \to \mathbb{G}_a^{n-1}$ với hạt nhân $U^{(2)}$, nên $(U_n, U_n) \subseteq U^{(2)}$. Với $i < j < l$, cho $A = aE_{ij}$ và $B = bE_{jl}$. Khi đó $A^2 = B^2 = BA = 0$ và $AB = abE_{il}$, và khai triển cho
$$ (1 + A)(1 + B)(1 - A)(1 - B) = 1 + abE_{il} . $$
Với $l \ge i + 2$, lấy $j = i + 1$; vậy mỗi $1 + cE_{il}$ với $l \ge i + 2$ là một giao hoán tử. Các ma trận này sinh ra $U^{(2)}$: với $u \in U^{(2)}$, lần lượt cộng các bội của các hàng $l = i + 2, \dots, n$ vào hàng $i$ làm sạch hàng $i$, và các bước này không đổi các phần tử ở vị trí $(i, i+1)$. Vậy $(U_n, U_n) = U^{(2)}$. Nhóm này là một không gian afin trong các tọa độ $u_{il}$ với $l \ge i + 2$, có số chiều $n(n - 1)/2 - (n - 1) = (n - 1)(n - 2)/2$.
:::

::: solution exr:lnag-generation-subgroups
1. Áp dụng @prop:lnag-generation cho các phép nhúng $H_i \to G$. Mỗi $H_i$ liên thông, nên nhóm đó bất khả quy, và nhóm đó chứa $e$. Vậy $H$ là đóng và liên thông, và $H = H_{a_1}^{\sigma_1} \cdots H_{a_m}^{\sigma_m}$ với $m \le 2\dim H$. Vì $H_i^{-1} = H_i$, các dấu không quan trọng.
2. Chứng minh của @prop:lnag-generation cho một từ $\mathbf a = (a_1, \dots, a_r)$ với $r \le \dim H$ và $H = Y_{\mathbf a}Y_{\mathbf a}$. Ở đây mỗi chữ cái chỉ một tập $H_i$ hoặc $H_i^{-1}$, và cả hai tập đều là $H_i$. Vậy $H = H_{a_1} \cdots H_{a_r}H_{a_1} \cdots H_{a_r}$, và $r$ nhóm $H_{a_1}, \dots, H_{a_r}$ sinh ra $H$.
3. Một tích trong $UU^-U$ là
$$ (1 + aE_{12})(1 + bE_{21})(1 + cE_{12}) = \begin{pmatrix} 1 + ab & a + c(1 + ab) \\ b & 1 + bc \end{pmatrix} . $$
Cho $g \in \mathrm{SL}_2$ có các hàng $(x, y)$ và $(z, w)$ với $z \neq 0$. Lấy $b = z$, $a = (x - 1)/z$ và $c = (w - 1)/z$. Các phần tử đường chéo là $x$ và $w$, và phần tử ở vị trí $(1, 2)$ là $a + cx = (xw - 1)/z = y$. Vậy $UU^-U$ chứa tập mở $z \neq 0$. Nhóm $\mathrm{SL}_2$ liên thông (@ex:lnag-sl-connected), nên @lem:lnag-uv cho $\mathrm{SL}_2 = (UU^-U)(UU^-U) = UU^-UU^-U$, vì $UU = U$. Riêng tập $UU^-U$ không phải là toàn bộ $\mathrm{SL}_2$: với $z = 0$, tập này chỉ cho các ma trận $1 + (a + c)E_{12}$.
:::

::: solution exr:lnag-trace-lean
```lean
import Mathlib

example (n : Type) [Fintype n] [DecidableEq n] (X Y : Matrix n n ℚ) :
    Matrix.trace ⁅X, Y⁆ = 0 := by
  rw [Ring.lie_def, Matrix.trace_sub, Matrix.trace_mul_comm, sub_self]
```

Bổ đề `Ring.lie_def` khai triển móc của một vành thành $XY - YX$. Sau đó `Matrix.trace_sub` và `Matrix.trace_mul_comm` cho $\operatorname{tr}(YX) - \operatorname{tr}(YX)$, và hiệu này bằng $0$. Mathlib cũng có phát biểu này dưới tên `LieAlgebra.matrix_trace_commutator_zero n ℚ X Y`.
:::
