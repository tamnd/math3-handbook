---
title: "Thành phần đơn vị"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/03-lnag-identity-component.md
source_hash: "a319f23d"
translator: agent
reviewed_by: ""
---

Một đa tạp có hữu hạn [[irreducible-component|thành phần bất khả quy]] (@sec:avar-components). Với một nhóm đại số, các thành phần này là các lớp kề của một nhóm con chuẩn tắc đóng, và chúng cũng là các thành phần liên thông. Sau đó ta chỉ ra rằng các đường cong đi qua $e$ sinh ra các nhóm con đóng liên thông.

## Các thành phần

::: theorem thm:lnag-identity-component (Thành phần đơn vị) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G$ là một nhóm đại số.

1. Có đúng một thành phần bất khả quy $G^\circ$ của $G$ chứa $e$.
2. $G^\circ$ là một nhóm con chuẩn tắc đóng có chỉ số hữu hạn trong $G$.
3. Các lớp kề của $G^\circ$ là các thành phần bất khả quy của $G$, và chúng cũng là các thành phần liên thông của $G$.
4. Mỗi nhóm con đóng có chỉ số hữu hạn trong $G$ chứa $G^\circ$.
:::

*Kế hoạch chứng minh.*

- Các thành phần đi qua $e$ chỉ có hữu hạn; tích của chúng là bất khả quy và chứa mỗi thành phần đó, nên chỉ có một thành phần.
- Tích, nghịch đảo và các liên hợp của $G^\circ$ là bất khả quy và chứa $e$, nên chúng nằm trong $G^\circ$.
- Các lớp kề của $G^\circ$ là các thành phần, đôi một rời nhau, và chúng phủ $G$.
- Một nhóm con đóng có chỉ số hữu hạn là mở, và nhóm con đó giao $G^\circ$ theo một tập con vừa mở vừa đóng.

::: proof
Ta dùng hai sự kiện về một đa tạp $X$ có các thành phần $X_1, \dots, X_m$. Một tập con bất khả quy $Y \subseteq X$ nằm trong một $X_i$ nào đó, vì $Y$ là hợp của các tập đóng $Y \cap X_i$. Ảnh của một không gian bất khả quy qua một ánh xạ liên tục là bất khả quy.

1. Cho $X_1, \dots, X_s$ là các thành phần của $G$ chứa $e$. Tích $X_1 \times \dots \times X_s$ là bất khả quy theo @prop:vdim-product, nên ảnh $X_1 \cdots X_s$ của tích này qua phép nhân là bất khả quy, và bao đóng $Y$ của ảnh đó cũng vậy. Vì $e \in X_j$ với mỗi $j$, tập $X_1 \cdots X_s$ chứa mỗi $X_i$. Vậy $X_i \subseteq Y$, và $X_i = Y$ vì $X_i$ là một tập đóng bất khả quy cực đại. Do đó $X_1 = \dots = X_s$, và $s = 1$.
2. Tập $G^\circ G^\circ$ là ảnh của $G^\circ \times G^\circ$, nên tập này bất khả quy, và tập này chứa $e$. Vậy tập này nằm trong một thành phần đi qua $e$, tức là $G^\circ$. Các tập $(G^\circ)^{-1}$ và $gG^\circ g^{-1}$ với $g \in G$ là các thành phần, vì phép lấy nghịch đảo và phép liên hợp là các đẳng cấu của đa tạp $G$, và các tập này chứa $e$. Vậy các tập này bằng $G^\circ$. Do đó $G^\circ$ là một nhóm con chuẩn tắc, và nhóm con này đóng.
3. Mỗi lớp kề $gG^\circ$ là một thành phần, vì $x \mapsto gx$ là một đẳng cấu đa tạp. Hai lớp kề hoặc bằng nhau hoặc rời nhau. Có hữu hạn thành phần, nên có hữu hạn lớp kề, và $G = g_1G^\circ \cup \dots \cup g_tG^\circ$ là một hợp rời. Một thành phần $X$ là bất khả quy, nên thành phần đó nằm trong một $g_iG^\circ$ nào đó, và thành phần đó bằng $g_iG^\circ$ do tính cực đại. Vậy các thành phần là các lớp kề, và $G^\circ$ có chỉ số hữu hạn $t$. Phần bù của một lớp kề là một hợp hữu hạn các lớp kề đóng, nên mỗi lớp kề vừa mở vừa đóng. Một không gian bất khả quy là liên thông, nên mỗi lớp kề là liên thông. Một tập liên thông giao một lớp kề thì nằm trong lớp kề đó, vì lớp kề đó vừa mở vừa đóng. Vậy các lớp kề là các thành phần liên thông.
4. Cho $H$ là một nhóm con đóng có chỉ số hữu hạn. Các lớp kề của nhóm con này là đóng, và $G \setminus H$ là một hợp hữu hạn các lớp kề đó, nên $H$ là mở. Khi đó $H \cap G^\circ$ vừa mở vừa đóng trong $G^\circ$, và tập này chứa $e$. Vì $G^\circ$ liên thông, $H \cap G^\circ = G^\circ$.
:::

::: definition def:lnag-identity-component (Thành phần đơn vị) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Nhóm con $G^\circ$ của @thm:lnag-identity-component là **thành phần đơn vị của nhóm đại số** $G$. Nhóm $G$ là *liên thông* khi $G = G^\circ$.
:::

Vậy với một nhóm đại số, hai từ bất khả quy và liên thông có cùng nghĩa. Mọi thành phần của $G$ là các ảnh tịnh tiến của $G^\circ$, nên chúng có cùng số chiều, và $\dim G = \dim G^\circ$.

::: example ex:lnag-connected (Các nhóm liên thông)
Nhóm $\mathrm{GL}_n$ là tập con mở $\det \neq 0$ của đa tạp bất khả quy $k^{n^2}$, nên nhóm này bất khả quy (@prop:avar-dense). Cũng như vậy, $D_n \cong \mathbb{G}_m^n$ là mở trong $k^n$. Đa tạp $U_n$ đẳng cấu với $k^{n(n-1)/2}$ qua các phần tử nằm phía trên đường chéo. Ánh xạ $D_n \times U_n \to B_n$, $(d, u) \mapsto du$, là một đẳng cấu đa tạp, với nghịch đảo $b \mapsto (d, d^{-1}b)$, trong đó $d$ là phần đường chéo của $b$. Vậy cả bốn nhóm đều liên thông.
:::

::: example ex:lnag-o2 (Các thành phần của $\mathrm{O}_2$)
Cho $q_2(x_1, x_2) = x_1x_2$ và cho $\mathrm{O}(q_2)$ là nhóm các $g \in \mathrm{GL}_2$ với $q_2(gx) = q_2(x)$. Với $g$ có các hàng $(a, b)$ và $(c, d)$,
$$ q_2(gx) = ac\,x_1^2 + (ad + bc)\,x_1x_2 + bd\,x_2^2 . $$
Vậy $g \in \mathrm{O}(q_2)$ khi và chỉ khi $ac = 0$, $bd = 0$ và $ad + bc = 1$. Nếu $a \neq 0$, thì $c = 0$, $ad = 1$ và $b = 0$, nên $g = \operatorname{diag}(t, t^{-1})$. Nếu $a = 0$, thì $bc = 1$ và $d = 0$. Cho $T$ là nhóm các $\operatorname{diag}(t, t^{-1})$ và $s = E_{12} + E_{21}$. Khi đó
$$ \mathrm{O}(q_2) = T \cup sT , $$
là một hợp rời của hai tập đóng, mỗi tập đẳng cấu với $\mathbb{G}_m$. Vậy $\mathrm{O}(q_2)^\circ = T$ có chỉ số $2$, trong mọi đặc số. Trên $sT$, định thức bằng $-1$. Khi $\operatorname{char} k = 2$, giá trị này bằng $1$, nên $\det$ không phân biệt được hai thành phần.
:::

Khi $\operatorname{char} k \neq 2$, dạng $x^2 + y^2$ trở thành $x_1x_2$ với $x_1 = x + iy$ và $x_2 = x - iy$, trong đó $i^2 = -1$. @fig:lnag-components cho thấy nhóm của dạng này trên $\mathbb{R}$. Qua phép đổi tọa độ này, ma trận $s = E_{12} + E_{21}$ của @ex:lnag-o2 trở thành $\operatorname{diag}(1, -1)$.

::: figure fig:lnag-components {fig=a11-lnag-components width=0.7}
Các điểm thực của nhóm trực giao của $x^2 + y^2$: thành phần đơn vị, một đường tròn đi qua $e$, và lớp kề của thành phần đó theo $s = \operatorname{diag}(1, -1)$, một đường tròn thứ hai.
:::

## Nhóm trực giao

Với $n = 2m$ hoặc $n = 2m + 1$, dạng toàn phương chẻ ra trên $k^n$ là
$$ q_n(x) = x_1x_{m+1} + x_2x_{m+2} + \dots + x_mx_{2m} \quad (+\, x_{2m+1}^2 \text{ nếu } n = 2m + 1) . $$ {#eq:lnag-split-form}
Cho $\mathrm{O}(q_n)$ là nhóm các $g \in \mathrm{GL}_n$ với $q_n(gx) = q_n(x)$. Các hệ số của $q_n(gx) - q_n(x)$ là các đa thức theo các phần tử của $g$, nên $\mathrm{O}(q_n)$ là một nhóm con đóng. Ta định nghĩa
$$ \mathrm{SO}_n = \mathrm{O}(q_n)^\circ $$
trong mọi đặc số. Dạng cực của $q_n$ là $b(x, y) = q_n(x + y) - q_n(x) - q_n(y)$.

- Khi $\operatorname{char} k \neq 2$, dạng $b$ không suy biến, và $g^{\mathsf T}Bg = B$ với ma trận $B$ của dạng này, nên $\det g = \pm 1$ trên $\mathrm{O}(q_n)$. Ảnh $\det(\mathrm{SO}_n)$ là bất khả quy và chứa $1$, nên ảnh đó bằng $\{1\}$. @exr:lnag-so-connected chỉ ra rằng $\mathrm{SO}_n$ đúng bằng hạt nhân của $\det$ trên $\mathrm{O}(q_n)$.
- Khi $\operatorname{char} k = 2$ và $n = 2m + 1$, ta có $b(x, y) = \sum_{i \le m} (x_iy_{m+i} + x_{m+i}y_i)$, vì $2x_ny_n = 0$. Vậy $b$ có đường thẳng căn $ke_n$. Chương 6 dùng đường thẳng này. Ở đây $\mathrm{O}(q_n)$ liên thông, nên $\mathrm{SO}_n = \mathrm{O}(q_n)$. Tóm tắt lý do: mỗi $g \in \mathrm{O}(q_n)$ bảo toàn đường thẳng căn, nên $ge_n = \lambda e_n$, và $q_n(e_n) = 1$ cho $\lambda^2 = 1$, nên $\lambda = 1$. Trên $k^n/ke_n$, được đồng nhất với không gian con $W$ sinh bởi $e_1, \dots, e_{2m}$, dạng $b$ có ma trận $J_m$, vì $-1 = 1$. Vậy $g$ cho một phần tử $\pi(g)$ của $\mathrm{Sp}_{2m}$, và $\pi$ là một đồng cấu. Đồng cấu này đơn ánh: nếu $gx = x + f(x)e_n$ với mọi $x$, thì $q_n(gx) = q_n(x) + f(x)^2$, nên $f = 0$. Đồng cấu này toàn ánh: với $h \in \mathrm{Sp}_{2m}$, dạng $Q(w) = q_n(w) - q_n(hw)$ trên $W$ có dạng cực bằng $0$, nên $Q = \sum_i c_iw_i^2$ là bình phương của dạng tuyến tính $\ell = \sum_i \sqrt{c_i}\,w_i$, và $g(w + te_n) = hw + (\ell(w) + t)e_n$ nằm trong $\mathrm{O}(q_n)$ với $\pi(g) = h$. Ảnh $\pi(\mathrm{O}(q_n)^\circ)$ là một nhóm con đóng có chỉ số hữu hạn (@prop:lnag-image, @thm:lnag-identity-component) của nhóm liên thông $\mathrm{Sp}_{2m}$ (@exr:lnag-sp-connected), nên ảnh đó là toàn bộ $\mathrm{Sp}_{2m}$. Vì $\pi$ đơn ánh, $\mathrm{O}(q_n)^\circ = \mathrm{O}(q_n)$. Với $n = 1$, điều này nói rằng $\mathrm{O}(q_1) = \{1\}$.

Trong đặc số $2$, ta không bao giờ định nghĩa $\mathrm{SO}_n$ bởi $\det = 1$: ở đó $\det g = 1$ trên $sT$ trong @ex:lnag-o2. Nhóm symplectic $\mathrm{Sp}_{2m}$ của dạng có ma trận $J_m = \begin{pmatrix} 0 & 1_m \\ -1_m & 0 \end{pmatrix}$, chia thành các khối cỡ $m$, là nhóm các $g$ với $g^{\mathsf T}J_mg = J_m$. Nhóm này là một nhóm con đóng của $\mathrm{GL}_{2m}$, và nhóm này liên thông (@exr:lnag-sp-connected).

## Sinh bởi các đường cong

::: lemma lem:lnag-uv (Hai tập con lớn) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G$ là một nhóm đại số liên thông, và cho $U, V \subseteq G$ mỗi tập chứa một tập con mở khác rỗng của $G$. Khi đó $UV = G$.
:::

::: proof
Cho $U_0 \subseteq U$ và $V_0 \subseteq V$ là các tập mở khác rỗng, và cho $g \in G$. Tập $gV_0^{-1}$ là mở và khác rỗng, vì phép lấy nghịch đảo và phép tịnh tiến là các đẳng cấu đa tạp. Hai tập con mở khác rỗng của không gian bất khả quy $G$ giao nhau (@prop:avar-dense). Vậy tồn tại $u \in U_0 \cap gV_0^{-1}$, với $u = gv^{-1}$ cho một $v \in V_0$ nào đó. Khi đó $g = uv \in UV$.
:::

::: proposition prop:lnag-generation (Sinh bởi các họ bất khả quy) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G$ là một nhóm đại số, và với mỗi $i$ trong một tập $I$, cho $\varphi_i \colon X_i \to G$ là một cấu xạ từ một đa tạp bất khả quy $X_i$, với $e \in Y_i = \varphi_i(X_i)$. Cho $H$ là nhóm con sinh bởi các tập $Y_i$. Khi đó $H$ đóng và liên thông. Tồn tại các chỉ số $a_1, \dots, a_m$ trong $I$ và các dấu $\sigma_j = \pm 1$ với
$$ H = Y_{a_1}^{\sigma_1}Y_{a_2}^{\sigma_2} \cdots Y_{a_m}^{\sigma_m} , \qquad m \le 2 \dim H \le 2 \dim G . $$ {#eq:lnag-generation}
:::

*Kế hoạch chứng minh.*

- Thêm các nghịch đảo $Y_i^{-1}$ vào họ, và lập các tích $Y_{\mathbf a}$ theo các từ $\mathbf a$.
- Lấy một từ mà bao đóng $Z = \overline{Y_{\mathbf a}}$ của nó có số chiều lớn nhất, và trong các từ đó lấy một từ ngắn nhất.
- Do tính cực đại, $ZY_b \subseteq Z$ với mỗi $b$, nên $Z = \overline{H}$, và độ dài $r$ của từ không vượt quá $\dim Z$.
- $Y_{\mathbf a}$ chứa một tập con mở khác rỗng của $Z$, nên $H = Y_{\mathbf a}Y_{\mathbf a}$ theo @lem:lnag-uv.

::: proof
*Các từ.* Mở rộng họ bằng các cấu xạ $x \mapsto \varphi_i(x)^{-1}$ trên $X_i$, với các ảnh $Y_i^{-1}$. Gọi tập chỉ số mới là $I'$. Với một từ $\mathbf a = (a_1, \dots, a_r)$ trong $I'$, cho $Y_{\mathbf a} = Y_{a_1} \cdots Y_{a_r}$, với $Y_{\mathbf a} = \{e\}$ khi $r = 0$. Tập này là ảnh của đa tạp bất khả quy $X_{a_1} \times \dots \times X_{a_r}$ (@prop:vdim-product) qua một cấu xạ, nên $Y_{\mathbf a}$ và $\overline{Y_{\mathbf a}}$ là bất khả quy. Mỗi phần tử của $H$ là một tích các phần tử của các tập $Y_i$ và $Y_i^{-1}$, nên $H$ là hợp của các tập $Y_{\mathbf a}$. Với các tập con $A, B \subseteq G$, ta có $\overline{A}b = \overline{Ab} \subseteq \overline{AB}$ với $b \in B$, nên
$$ \overline{AB} = \overline{\overline{A}B} . $$ {#eq:lnag-closure-product}

*Cách chọn.* Mọi $\dim \overline{Y_{\mathbf a}}$ đều không vượt quá $\dim G$. Chọn $\mathbf a$ có $\dim \overline{Y_{\mathbf a}}$ lớn nhất, và trong các từ đó chọn một từ có độ dài $r$ nhỏ nhất. Cho $Z = \overline{Y_{\mathbf a}}$.

*$Z$ là một nhóm.* Cho $b \in I'$. Vì $e \in Y_b$, ta có $Y_{\mathbf a} \subseteq Y_{\mathbf a}Y_b = Y_{\mathbf a b}$, nên $Z \subseteq \overline{Y_{\mathbf a b}}$. Cả hai tập đều bất khả quy và đóng, và $\dim \overline{Y_{\mathbf ab}} \le \dim Z$ theo cách chọn. Một tập con đóng bất khả quy thực sự có số chiều nhỏ hơn, vì một xích trong tập con đó kéo dài được bằng tập lớn hơn (@def:vdim-dimension). Vậy $Z = \overline{Y_{\mathbf ab}}$, và theo @eq:lnag-closure-product
$$ ZY_b \subseteq \overline{ZY_b} = \overline{Y_{\mathbf a}Y_b} = Z . $$
Bằng quy nạp, $ZY_{\mathbf w} \subseteq Z$ với mỗi từ $\mathbf w$, nên $ZH \subseteq Z$. Vì $e \in Y_{\mathbf a} \subseteq Z$, điều này cho $H \subseteq Z$. Ngoài ra $Z \subseteq \overline{H}$, vì $Y_{\mathbf a} \subseteq H$. Vậy $Z = \overline{H}$, một nhóm con đóng theo @prop:lnag-subgroup, và nhóm con này bất khả quy, nên liên thông.

*Độ dài.* Với $s \le r$, cho $\mathbf a(s) = (a_1, \dots, a_s)$. Vì $e \in Y_{a_{s+1}}$, các bao đóng tạo thành một xích $\overline{Y_{\mathbf a(0)}} \subseteq \overline{Y_{\mathbf a(1)}} \subseteq \dots \subseteq \overline{Y_{\mathbf a(r)}} = Z$. Giả sử $\overline{Y_{\mathbf a(s)}} = \overline{Y_{\mathbf a(s+1)}}$ với một $s$ nào đó, và cho $\mathbf c = (a_{s+2}, \dots, a_r)$. Theo @eq:lnag-closure-product
$$ \overline{Y_{\mathbf a(s)}Y_{\mathbf c}} = \overline{\overline{Y_{\mathbf a(s)}}\,Y_{\mathbf c}} = \overline{\overline{Y_{\mathbf a(s+1)}}\,Y_{\mathbf c}} = Z , $$
và từ $\mathbf a$ bỏ đi chữ cái $a_{s+1}$ là một từ ngắn hơn có cùng bao đóng $Z$. Điều này mâu thuẫn với cách chọn. Vậy xích là tăng ngặt, xích có độ dài $r$, và $r \le \dim Z = \dim H$.

*Tích.* Cấu xạ $X_{a_1} \times \dots \times X_{a_r} \to Z$ là trội, nên $Y_{\mathbf a}$ chứa một tập con mở khác rỗng của $Z$ theo @prop:vdim-image. Theo @lem:lnag-uv trong nhóm liên thông $Z$, ta được $Y_{\mathbf a}Y_{\mathbf a} = Z$. Vì $Y_{\mathbf a}Y_{\mathbf a} \subseteq H \subseteq Z$, điều này cho $H = Z = Y_{\mathbf a}Y_{\mathbf a}$. Đây là một tích như trong @eq:lnag-generation với $m = 2r \le 2\dim H \le 2 \dim G$.
:::

Chứng minh cho nhiều hơn phát biểu: một từ $\mathbf a$ có độ dài $r \le \dim H$, và từ đó được dùng hai lần. Nếu họ đã đóng với phép lấy nghịch đảo, thì các chữ cái của $\mathbf a$ lấy từ chính họ đó.

::: example ex:lnag-generation-plane (Hai đường cong trong mặt phẳng)
Cho $G = \mathbb{G}_a^2$ với luật nhóm viết thành phép cộng, $X_1 = X_2 = k$, $\varphi_1(s) = (s, 0)$ và $\varphi_2(t) = (t, t^3)$. Với $(x, y) \in G$, chọn $t$ với $t^3 = y$. Khi đó $(x, y) = (x - t, 0) + (t, t^3)$, nên $Y_1 + Y_2 = G$ (@fig:lnag-generation). Ở đây từ $(1, 2)$ đã có bao đóng $G$, và $r = 2 = \dim G$.
:::

::: figure fig:lnag-generation {fig=a11-lnag-generation width=0.6}
Đường thẳng $Y_1 = \{(s, 0)\}$, đường cong $Y_2 = \{(t, t^3)\}$, và các ảnh tịnh tiến $Y_1 + (t, t^3)$ của đường thẳng theo các điểm của $Y_2$: đó là các đường thẳng $y = t^3$. Các ảnh tịnh tiến phủ mặt phẳng, nên $Y_1 + Y_2 = \mathbb{G}_a^2$.
:::

Với các nhóm con $H, K$ của $G$, cho $(H, K)$ là nhóm con sinh bởi các hoán tử $(h, k) = hkh^{-1}k^{-1}$.

::: corollary cor:lnag-commutator (Nhóm con hoán tử) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $H, K$ là các nhóm con đóng của $G$, với $K$ liên thông. Khi đó $(H, K)$ đóng và liên thông. Nếu $G$ liên thông, thì mỗi số hạng $G^{(i+1)} = (G^{(i)}, G^{(i)})$ của dãy dẫn xuất, với $G^{(0)} = G$, là đóng và liên thông.
:::

::: proof
Với $h \in H$, ánh xạ $K \to G$, $k \mapsto hkh^{-1}k^{-1}$, là một cấu xạ từ đa tạp bất khả quy $K$, và ánh xạ này đưa $e$ đến $e$. Các ảnh của các ánh xạ này sinh ra $(H, K)$, nên @prop:lnag-generation áp dụng được. Phần thứ hai suy ra bằng quy nạp theo $i$, với $H = K = G^{(i)}$.
:::

::: example ex:lnag-sl-connected (Nhóm tuyến tính đặc biệt)
Với $i \neq j$, ánh xạ $x_{ij} \colon \mathbb{G}_a \to \mathrm{SL}_n$, $t \mapsto 1 + tE_{ij}$, là một cấu xạ với $x_{ij}(0) = 1$. Phép nhân bên trái với $1 + tE_{ij}$ cộng $t$ lần hàng $j$ vào hàng $i$, và phép nhân bên phải cộng $t$ lần cột $i$ vào cột $j$. Cho $g \in \mathrm{SL}_n$. Bằng các bước này ta đạt được $g_{21} \neq 0$, rồi $g_{11} = 1$, rồi các phần tử $0$ ở phần còn lại của hàng thứ nhất và cột thứ nhất. Khối còn lại có định thức $1$, và bằng quy nạp theo $n$ khối đó trở thành $1$. Vậy các ảnh của các $x_{ij}$ sinh ra $\mathrm{SL}_n$, và theo @prop:lnag-generation nhóm $\mathrm{SL}_n$ liên thông. Số chiều của nhóm này là $n^2 - 1$ (@exr:vdim-sl).
:::

::: check chk:lnag-identity-component
1. Cho $\operatorname{char} k \neq 2$ và $G = \mu_2 \times \mathbb{G}_m \subseteq \mathbb{G}_m^2$, với $\mu_2 = \{\pm 1\}$. Tìm $G^\circ$ và các thành phần của $G$.
2. Chứng minh rằng một nhóm liên thông không có nhóm con đóng có chỉ số hữu hạn nào khác chính nhóm đó.
3. Trong @ex:lnag-o2, tính $s\operatorname{diag}(t, t^{-1})s^{-1}$.
:::
