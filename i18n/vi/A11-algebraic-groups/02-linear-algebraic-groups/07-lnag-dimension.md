---
title: "Số chiều"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/07-lnag-dimension.md
source_hash: "75df139a"
translator: agent
reviewed_by: ""
---

Trong Mục 2.1 ta đã tìm được $\dim \mathrm{SL}_2 = 3$ như tổng của số chiều của một quỹ đạo và số chiều của một nhóm con ổn định. Với các đồng cấu và với các quỹ đạo, tổng này luôn đúng, theo định lý về số chiều của thớ của G7 (@thm:vdim-fibres).

## Hạt nhân và ảnh

::: theorem thm:lnag-homomorphism-dimension (Số chiều của hạt nhân và của ảnh) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $\varphi \colon G \to H$ là một đồng cấu nhóm đại số. Khi đó
$$ \dim G = \dim \ker \varphi + \dim \varphi(G) , $$ {#eq:lnag-dimension}
và $\varphi(G^\circ) = \varphi(G)^\circ$.
:::

*Kế hoạch chứng minh.* Ảnh của $G^\circ$ là đóng, bất khả quy và có chỉ số hữu hạn trong $\varphi(G)$, nên ảnh đó là $\varphi(G)^\circ$. Mỗi thớ của $\varphi$ trên $G^\circ$ là một lớp kề của $\ker \varphi \cap G^\circ$, nên mọi thớ có cùng số chiều. Khi đó áp dụng @thm:vdim-fibres cho $G^\circ \to \varphi(G^\circ)$, ta được tổng.

::: proof
*Thành phần đơn vị.* Theo @prop:lnag-image, $\varphi(G)$ và $\varphi(G^\circ)$ là các nhóm con đóng của $H$. Tập $\varphi(G^\circ)$ bất khả quy và chứa $e$, nên $\varphi(G^\circ) \subseteq \varphi(G)^\circ$. Nếu $G = \bigcup_{i \le t} g_iG^\circ$, thì $\varphi(G) = \bigcup_i \varphi(g_i)\varphi(G^\circ)$, nên $\varphi(G^\circ)$ có chỉ số hữu hạn trong $\varphi(G)$. Theo @thm:lnag-identity-component, phần 4, tập này chứa $\varphi(G)^\circ$.

*Các thớ.* Cho $N = \ker \varphi$ và $N' = N \cap G^\circ$. Khi đó $N'$ là một nhóm con đóng có chỉ số hữu hạn trong $N$, nên nhóm con này chứa $N^\circ$ và $\dim N' = \dim N$. Cho $\psi \colon G^\circ \to \varphi(G^\circ)$ là thu hẹp của $\varphi$. Với $y = \varphi(g)$, trong đó $g \in G^\circ$, thớ $\psi^{-1}(y)$ là $gN'$, một bản sao đẳng cấu của $N'$. Vậy mỗi thớ của $\psi$ có số chiều thuần $\dim N$.

*Tổng.* Cấu xạ $\psi$ là toàn ánh, và $G^\circ$ và $\varphi(G^\circ)$ là bất khả quy. Cho $r = \dim G^\circ = \dim G$ và $s = \dim \varphi(G^\circ) = \dim \varphi(G)$. Theo @thm:vdim-fibres, phần 2, tồn tại một tập mở khác rỗng mà trên đó các thớ có số chiều thuần $r - s$. Vậy $\dim N = r - s$, và đó là @eq:lnag-dimension.
:::

::: example ex:lnag-det-dimension (Định thức)
Ánh xạ $\det \colon \mathrm{GL}_n \to \mathbb{G}_m$ là toàn ánh, với hạt nhân $\mathrm{SL}_n$. Vậy $n^2 = \dim \mathrm{SL}_n + 1$, và ta lại được $\dim \mathrm{SL}_n = n^2 - 1$. Trên các đại số Lie, $d(\det) = \operatorname{tr}$, với hạt nhân $\mathfrak{sl}_n$, phù hợp với @prop:lnag-centralizer-lie, phần 3.
:::

::: example ex:lnag-ad-image (Ảnh của $\operatorname{Ad}$)
Cho $G = \mathrm{SL}_2$. Nếu $\operatorname{Ad}(g) = 1$, thì $g$ giao hoán với $e$ và $f$, nên $g$ vừa là tam giác trên vừa là tam giác dưới với các phần tử đường chéo bằng nhau, và $g = \pm 1$. Vậy $\ker \operatorname{Ad}$ hữu hạn, và $\operatorname{Ad}(\mathrm{SL}_2)$ là một nhóm con đóng liên thông có số chiều $3$ của $\mathrm{GL}(\mathfrak{sl}_2) \cong \mathrm{GL}_3$.
:::

## Số chiều của một quỹ đạo

::: corollary cor:lnag-orbit-dimension (Số chiều của một quỹ đạo) {lean="none: Mathlib has no actions of algebraic groups on varieties as sets of points"}
Cho $G$ tác động lên một đa tạp $X$, và cho $x \in X$. Khi đó $\dim Gx = \dim G - \dim G_x$.
:::

::: proof
Cho $Y = \overline{G^\circ x}$ và cho $\psi \colon G^\circ \to Y$ là ánh xạ $g \mapsto gx$, một cấu xạ trội giữa các đa tạp bất khả quy. Theo chứng minh của @prop:lnag-orbit, $\dim Gx = \dim Y$. Với $y = gx$, trong đó $g \in G^\circ$, thớ $\psi^{-1}(y)$ là $g(G_x \cap G^\circ)$. Như trong chứng minh của @thm:lnag-homomorphism-dimension, thớ này có số chiều thuần $\dim G_x$. Theo @thm:vdim-fibres, phần 2, một thớ nào đó trên một điểm của $G^\circ x$ có số chiều thuần $\dim G - \dim Y$. Vậy $\dim G_x = \dim G - \dim Gx$.
:::

::: example ex:lnag-nilpotent-dimension (Các quỹ đạo lũy linh của $\mathrm{GL}_3$)
Cho $N$ lũy linh có kiểu Jordan $\lambda = (\lambda_1 \ge \lambda_2 \ge \dots)$. Nhóm con ổn định của ma trận này trong $\mathrm{GL}_n$ là tập con mở $\det \neq 0$ của không gian tuyến tính $\{ Y : YN = NY \}$, nên nhóm con đó có số chiều của không gian này (@thm:vdim-trdeg). Gói `examples/A11/lie` tính số chiều này như số chiều của một hạt nhân, trên $\mathbb{Q}$, $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$. Các phép kiểm thử của gói kiểm tra rằng số chiều đó bằng $\sum_j (\lambda'_j)^2$ với mọi phân hoạch của $n \le 5$, trong đó $\lambda'_j$ là số các $i$ với $\lambda_i \ge j$. Với $n = 3$ ta được $3$, $5$ và $9$ cho $\lambda = (3)$, $(2, 1)$ và $(1, 1, 1)$. Vậy các quỹ đạo có số chiều $9 - 3 = 6$, $9 - 5 = 4$ và $0$, như @ex:lnag-nilpotent-orbits đã nói.
:::

::: check chk:lnag-dimension
1. Tìm số chiều của ảnh của ánh xạ $\mathbb{G}_m \to \mathrm{GL}_2$, $t \mapsto \operatorname{diag}(t, t^{-1})$.
2. Cho $n \ge 1$. Chứng minh rằng $t \mapsto t^n$ đưa $\mathbb{G}_m$ lên $\mathbb{G}_m$.
3. Dùng @cor:lnag-orbit-dimension và nhóm con ổn định của $e$ trong Mục 2.1 để tìm số chiều của quỹ đạo của $e$.
:::
