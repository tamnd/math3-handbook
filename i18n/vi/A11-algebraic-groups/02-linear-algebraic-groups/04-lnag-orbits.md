---
title: "Quỹ đạo"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/04-lnag-orbits.md
source_hash: "5783926a"
translator: agent
reviewed_by: ""
---

Một *tác động* của một nhóm đại số $G$ lên một đa tạp $X$ là một tác động của nhóm $G$ lên tập $X$ sao cho ánh xạ $a \colon G \times X \to X$, $(g, x) \mapsto gx$, là một cấu xạ. Khi đó, với $g \in G$, ánh xạ $x \mapsto gx$ là một đẳng cấu của đa tạp $X$, với nghịch đảo $x \mapsto g^{-1}x$. [[stabilizer|Nhóm con ổn định]] $G_x$ là đóng, vì nhóm con này là nghịch ảnh của điểm $x$ qua cấu xạ $g \mapsto gx$. Số chiều của một [[orbit|quỹ đạo]] $Gx$ là số chiều của bao đóng $\overline{Gx}$ của quỹ đạo đó.

## Mỗi quỹ đạo là mở trong bao đóng của quỹ đạo đó

::: proposition prop:lnag-orbit (Quỹ đạo và bao đóng của quỹ đạo) {lean="none: Mathlib has no actions of algebraic groups on varieties as sets of points"}
Cho $G$ tác động lên $X$, và cho $x \in X$.

1. Quỹ đạo $Gx$ là mở trong $\overline{Gx}$.
2. Tập $\overline{Gx} \setminus Gx$ là đóng và ổn định dưới $G$, nên tập này là một hợp các quỹ đạo. Mỗi thành phần của tập này có số chiều nhỏ hơn $\dim Gx$, nên mỗi quỹ đạo trong tập này có số chiều nhỏ hơn $\dim Gx$.
:::

Cùng với @cor:lnag-closed-orbit ở dưới, đây là **bổ đề quỹ đạo đóng**.

*Kế hoạch chứng minh.*

- Ánh xạ quỹ đạo $G^\circ \to X$ là một cấu xạ từ một đa tạp bất khả quy, nên $G^\circ x$ chứa một tập con mở khác rỗng $U$ của bao đóng của quỹ đạo này (@prop:vdim-image).
- Các ảnh tịnh tiến của $U$ theo $G^\circ$ phủ $G^\circ x$, và sau khi ta bỏ các thành phần khác của $\overline{Gx}$ ra khỏi $U$, các ảnh tịnh tiến theo $G$ phủ $Gx$ bằng các tập con mở của $\overline{Gx}$.
- $\overline{Gx}$ là một hợp hữu hạn các ảnh tịnh tiến của $\overline{G^\circ x}$, tất cả có cùng số chiều.
- Phần còn lại $\overline{Gx} \setminus Gx$ là đóng, và phần này không chứa thành phần nào của $\overline{Gx}$, nên phần này có số chiều nhỏ hơn.

::: proof
*Quỹ đạo của $G^\circ$.* Ánh xạ $G^\circ \to X$, $g \mapsto gx$, là một cấu xạ. Ảnh $G^\circ x$ của ánh xạ này là bất khả quy, và $Y = \overline{G^\circ x}$ cũng vậy. Cấu xạ $G^\circ \to Y$ là trội, nên theo @prop:vdim-image tồn tại một tập con mở khác rỗng $U$ của $Y$ với $U \subseteq G^\circ x$.

*Bao đóng của $Gx$.* Viết $G = g_1G^\circ \cup \dots \cup g_tG^\circ$ với $g_1 = e$ (@thm:lnag-identity-component). Khi đó $Gx = \bigcup_i g_iG^\circ x$, và $g_iY$ là bao đóng của $g_iG^\circ x$, vì $y \mapsto g_iy$ là một đẳng cấu của $X$. Vậy
$$ \overline{Gx} = g_1Y \cup \dots \cup g_tY , $$
là một hợp hữu hạn các tập đóng bất khả quy có cùng số chiều $d = \dim Y$. Nếu $g_iY \subseteq g_jY$, thì hai tập này bằng nhau, vì một tập con đóng bất khả quy thực sự có số chiều nhỏ hơn (@def:vdim-dimension). Vậy các thành phần của $\overline{Gx}$ là các tập $g_iY$ phân biệt, và $\dim Gx = d$.

*Phần 1.* Cho $Y'$ là hợp của các thành phần của $\overline{Gx}$ khác $Y$, và cho $U' = U \setminus Y'$. Tập $\overline{Gx} \setminus Y'$ là mở trong $\overline{Gx}$ và nằm trong $Y$. Vì $U = Y \cap W$ với một tập mở $W$ của $X$, ta được $U' = (\overline{Gx} \setminus Y') \cap W$, nên $U'$ là mở trong $\overline{Gx}$. Các tập $U$ và $Y \setminus Y'$ là khác rỗng và mở trong không gian bất khả quy $Y$, vì $Y \not\subseteq Y'$. Vậy hai tập này giao nhau (@prop:avar-dense), và $U' \neq \emptyset$. Mỗi $g \in G$ đưa $\overline{Gx}$ lên chính nó, nên $gU'$ là mở trong $\overline{Gx}$, và $gU' \subseteq Gx$. Cho $y = hx \in Gx$ và chọn $h_0x \in U'$. Khi đó $y = (hh_0^{-1})h_0x$ nằm trong $hh_0^{-1}U'$. Vậy $Gx$ là một hợp các tập con mở của $\overline{Gx}$.

*Phần 2.* Theo phần 1, $C = \overline{Gx} \setminus Gx$ là đóng trong $\overline{Gx}$, nên tập này đóng trong $X$. Mỗi $g \in G$ đưa $\overline{Gx}$ và $Gx$ lên chính chúng, nên phần tử đó đưa $C$ lên $C$. Cho $Z$ là một thành phần của $C$. Thành phần này bất khả quy, nên thành phần này nằm trong một thành phần $g_iY$ nào đó của $\overline{Gx}$. Thành phần này không bằng $g_iY$, vì $g_ix \in g_iY$ và $Z \cap Gx = \emptyset$. Vậy $\dim Z < d$. Một quỹ đạo $Gy \subseteq C$ có $\overline{Gy} \subseteq C$, nên $\dim Gy < d$.
:::

::: corollary cor:lnag-closed-orbit (Sự tồn tại của quỹ đạo đóng) {lean="none: Mathlib has no actions of algebraic groups on varieties as sets of points"}
Cho $G$ tác động lên một đa tạp khác rỗng $X$. Mỗi quỹ đạo có số chiều nhỏ nhất là đóng. Nói riêng, $X$ có một quỹ đạo đóng.
:::

::: proof
Số chiều của các quỹ đạo là các số nguyên nằm giữa $0$ và $\dim X$, nên tồn tại một quỹ đạo $Gx$ có số chiều nhỏ nhất. Theo @prop:lnag-orbit, tập $\overline{Gx} \setminus Gx$ là một hợp các quỹ đạo có số chiều nhỏ hơn, nên tập này rỗng. Do đó $Gx = \overline{Gx}$.
:::

Trong Mục 2.1, các quỹ đạo đóng là điểm $0$ của $k^2$ và điểm $0$ của $\mathcal{N}$. Một quỹ đạo có thể đóng mà không có số chiều nhỏ nhất: với tác động của $\mathbb{G}_m$ lên $k^2$ bởi $t \cdot (x, y) = (tx, t^{-1}y)$, mỗi hypebol $xy = c$ với $c \neq 0$ là một quỹ đạo đóng có số chiều $1$.

::: example ex:lnag-nilpotent-orbits (Các quỹ đạo lũy linh của $\mathrm{GL}_n$)
Cho $\mathrm{GL}_n$ tác động lên các ma trận lũy linh cỡ $n \times n$ bằng phép liên hợp. Theo dạng chuẩn Jordan của A2, các quỹ đạo là các kiểu Jordan, mỗi kiểu ứng với một phân hoạch $\lambda$ của $n$. Quỹ đạo của $0$ là quỹ đạo đóng duy nhất (@exr:lnag-nilpotent-orbits). Với $n = 3$, các phân hoạch $(3)$, $(2, 1)$ và $(1, 1, 1)$ cho các quỹ đạo có số chiều $6$, $4$ và $0$; Mục 2.7 tính các số chiều này bằng $9$ trừ số chiều của một tâm hóa tử. Bao đóng của mỗi quỹ đạo là quỹ đạo đó cùng với các quỹ đạo có số chiều nhỏ hơn, như @prop:lnag-orbit nói.
:::

## Ảnh của đồng cấu

::: proposition prop:lnag-image (Ảnh là đóng) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $\varphi \colon G \to H$ là một đồng cấu nhóm đại số. Khi đó $\varphi(G)$ là một nhóm con đóng của $H$.
:::

::: proof
Ảnh $\varphi(G)$ là một nhóm con, nên $K = \overline{\varphi(G)}$ là một nhóm con đóng theo @prop:lnag-subgroup. Trước hết cho $G$ liên thông. Khi đó $\varphi(G)$ bất khả quy, nên $K$ liên thông, và $\varphi \colon G \to K$ là trội. Theo @prop:vdim-image, $\varphi(G)$ chứa một tập con mở khác rỗng của $K$. Vậy $\varphi(G)\varphi(G) = K$ theo @lem:lnag-uv, và $\varphi(G) = K$ là đóng. Với $G$ bất kỳ, viết $G = \bigcup_i g_iG^\circ$. Khi đó $\varphi(G) = \bigcup_i \varphi(g_i)\varphi(G^\circ)$ là một hợp hữu hạn các ảnh tịnh tiến của tập đóng $\varphi(G^\circ)$, nên ảnh đó là đóng.
:::

::: check chk:lnag-orbits
1. Tìm các quỹ đạo của $\mathbb{G}_m$ trên $k^2$ với $t \cdot (x, y) = (tx, t^{-1}y)$, và cho biết quỹ đạo nào là đóng.
2. Cho $\mathbb{G}_m$ tác động lên $k^2$ bởi $t \cdot v = tv$. Tìm các quỹ đạo đóng.
3. Cho $\varphi \colon \mathbb{G}_m \to \mathrm{GL}_2$ là ánh xạ $t \mapsto \operatorname{diag}(t, t^2)$. Chứng minh rằng $\varphi(\mathbb{G}_m)$ là tập các ma trận đường chéo $\operatorname{diag}(a, b)$ với $b = a^2$, $a \neq 0$.
:::
