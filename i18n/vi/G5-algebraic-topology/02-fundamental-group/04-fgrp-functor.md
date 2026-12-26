---
title: "Đồng cấu cảm sinh"
source: content/G5-algebraic-topology/02-fundamental-group/04-fgrp-functor.md
source_hash: "d46d7d92"
translator: agent
reviewed_by: ""
---

Một ánh xạ mang vòng tới vòng và mang đồng luân đường tới đồng luân đường. Vì thế nó cảm sinh một đồng cấu giữa các nhóm cơ bản. Mục này chứng minh các quy tắc cho các đồng cấu đó. Nhờ chúng, các không gian tương đương đồng luân có các nhóm đẳng cấu, và nhóm của một tích là tích của các nhóm. Trong mục này $f$ và $g$ là các ánh xạ, còn $\gamma$ và $\delta$ là các vòng.

## Đồng cấu của một ánh xạ

::: definition def:fgrp-induced (Đồng cấu cảm sinh)
Cho $f \colon X \to Y$ là một ánh xạ và $x_0 \in X$. **Đồng cấu cảm sinh** $f_* \colon \pi_1(X, x_0) \to \pi_1(Y, f(x_0))$ là $f_*[\gamma] = [f \circ \gamma]$.
:::

::: lean def:fgrp-induced
:::

Quy tắc này được định nghĩa tốt: nếu $H$ là một đồng luân đường từ $\gamma$ tới $\gamma'$, thì $f \circ H$ là một đồng luân đường từ $f \circ \gamma$ tới $f \circ \gamma'$. Nó là một đồng cấu, vì $f \circ (\gamma \cdot \delta) = (f \circ \gamma) \cdot (f \circ \delta)$ theo @eq:fgrp-product. Hai quy tắc suy ra ngay từ $(g \circ f) \circ \gamma = g \circ (f \circ \gamma)$ và $\mathrm{id} \circ \gamma = \gamma$:
$$ (g \circ f)_* = g_* \circ f_* , \qquad (\mathrm{id}_X)_* = \mathrm{id} . $$ {#eq:fgrp-functor}
Theo ngôn ngữ của F6, $\pi_1$ là một hàm tử từ các không gian có một điểm được chọn, cùng các ánh xạ giữ điểm được chọn, tới các nhóm. Một phép đồng phôi $f$ có một nghịch đảo $g$, và @eq:fgrp-functor cho $g_* f_* = \mathrm{id}$ và $f_* g_* = \mathrm{id}$. Vậy các không gian đồng phôi có các nhóm cơ bản đẳng cấu.

Các quy tắc này đã cho thấy một số ánh xạ không tồn tại. Cho $A \subseteq X$ với phép nhúng $i \colon A \to X$, và cho $r \colon X \to A$ là một phép co rút (@def:htpy-retraction). Khi đó $r \circ i = \mathrm{id}_A$, nên $r_* i_* = \mathrm{id}$ trên $\pi_1(A, a_0)$ với mỗi $a_0 \in A$. Do đó $i_*$ đơn ánh và $r_*$ toàn ánh. Mục 2.6 dùng điều này cho đĩa và đường tròn biên của nó. Với xuyến, đường tròn $A = S^1 \times \{ (1, 0) \}$ là một co rút, nhờ phép chiếu $(z, z') \mapsto (z, (1, 0))$. Vậy phép nhúng đường kinh tuyến cảm sinh một đồng cấu đơn ánh, như Mục 2.5 xác nhận: đó là $m \mapsto (m, 0)$ từ $\mathbb{Z}$ vào $\mathbb{Z}^2$.

## Các ánh xạ đồng luân

Cho $F$ là một đồng luân từ $f$ tới $g \colon X \to Y$, và cho $x_0 \in X$. Đường đi $h(t) = F(x_0, t)$ là vết của điểm gốc, từ $f(x_0)$ tới $g(x_0)$. Hai đồng cấu $f_*$ và $g_*$ đi tới các nhóm tại hai điểm khác nhau, và vết này so sánh chúng.

::: theorem thm:fgrp-homotopy-invariance (Tính bất biến đồng luân) {lean="none: Mathlib có tương đương của các grupoit cơ bản của một tương đương đồng luân, nhưng không có đẳng cấu của các nhóm cơ bản"}
1. Cho $F$ là một đồng luân từ $f$ tới $g \colon X \to Y$ và $h(t) = F(x_0, t)$. Khi đó $g_* = \beta_h \circ f_*$ như các đồng cấu từ $\pi_1(X, x_0)$ tới $\pi_1(Y, g(x_0))$.
2. Nếu $f \colon X \to Y$ là một tương đương đồng luân, thì $f_* \colon \pi_1(X, x_0) \to \pi_1(Y, f(x_0))$ là một đẳng cấu với mỗi $x_0 \in X$.
:::

::: proof
1. Cho $\gamma$ là một vòng tại $x_0$ và đặt $G(s, t) = F(\gamma(s), t)$, một ánh xạ $I \times I \to Y$. Nó gửi cạnh dưới của hình vuông tới $f \circ \gamma$, cạnh trên tới $g \circ \gamma$, và cả hai cạnh đứng tới $h$. Trong hình vuông lồi, đường đi dọc cạnh dưới rồi lên cạnh phải và đường đi lên cạnh trái rồi dọc cạnh trên có cùng hai đầu $(0, 0)$ và $(1, 1)$. Vậy chúng đồng luân đường với nhau, theo nhận xét sau @def:fgrp-path-homotopy. Hợp với $G$, điều này cho $(f \circ \gamma) \cdot h \simeq_p h \cdot (g \circ \gamma)$. Nhân bên trái với $\bar{h}$ và dùng @prop:fgrp-path-laws: $g \circ \gamma \simeq_p \bar{h} \cdot (f \circ \gamma) \cdot h$. Điều này nói rằng $g_*[\gamma] = \beta_h f_*[\gamma]$.
2. Cho $g \colon Y \to X$ với $g f \simeq \mathrm{id}_X$ và $f g \simeq \mathrm{id}_Y$. Đặt $x_1 = g f(x_0)$. Theo phần 1 và @eq:fgrp-functor, $g_* f_* = (g f)_* = \beta_h$ với một đường đi $h$ nào đó, và đây là một đẳng cấu theo @thm:fgrp-basepoint. Ở đây $f_*$ xuất phát tại $x_0$, còn $g_*$ đi từ $\pi_1(Y, f(x_0))$ tới $\pi_1(X, x_1)$. Vậy $g_*$ toàn ánh. Tương tự, $f_* g_* = (f g)_*$, với $f_*$ giờ ở tại điểm $x_1$, là một đẳng cấu, nên $g_*$ đơn ánh. Do đó $g_*$ là một đẳng cấu, và $f_* = g_*^{-1} \beta_h$ cũng vậy.
:::

Phần 2 cần sự cẩn thận với các điểm gốc. Ánh xạ $g$ không nhất thiết gửi $f(x_0)$ về lại $x_0$, nên $g_*$ và nghịch đảo của $f_*$ nằm ở các điểm khác nhau, và $\beta_h$ nối chúng lại.

::: corollary cor:fgrp-contractible (Các không gian co rút được)
Một không gian co rút được là đơn liên.
:::

::: proof
Cho $X$ co rút được. Theo @def:htpy-contractible có các ánh xạ $f \colon X \to \{ * \}$ và $g \colon \{ * \} \to X$ với $g f \simeq \mathrm{id}_X$. Cho $H$ là một đồng luân từ $\mathrm{id}_X$ tới $g f$. Với mỗi $x$, đường đi $t \mapsto H(x, t)$ nối $x$ với điểm $g(*)$, nên $X$ liên thông đường. Theo phần 2 của @thm:fgrp-homotopy-invariance, $\pi_1(X, x_0)$ đẳng cấu với nhóm của một điểm, tức nhóm tầm thường.
:::

::: lean cor:fgrp-contractible
:::

Vậy giờ mỗi bất biến của Chương 1 đều có một nhóm. Theo @prop:htpy-punctured-space, $\pi_1(\mathbb{R}^n \setminus \{ 0 \}) \cong \pi_1(S^{n-1})$. Theo @ex:htpy-mobius dải Möbius có nhóm của đường tròn, và theo @ex:htpy-letters mỗi chữ cái in hoa có nhóm của một điểm, của đường tròn hoặc của hình số tám.

## Tích

Cho $\mathrm{pr}_X \colon X \times Y \to X$ và $\mathrm{pr}_Y \colon X \times Y \to Y$ là hai phép chiếu.

::: proposition prop:fgrp-product (Nhóm cơ bản của một tích) {lean="none: Mathlib có tích của các grupoit cơ bản, nhưng không có đẳng cấu của các nhóm cơ bản"}
Cho $x_0 \in X$ và $y_0 \in Y$. Ánh xạ
$$ \pi_1(X \times Y, (x_0, y_0)) \to \pi_1(X, x_0) \times \pi_1(Y, y_0) , \qquad [\gamma] \mapsto ((\mathrm{pr}_X)_* [\gamma], (\mathrm{pr}_Y)_* [\gamma]) $$
là một đẳng cấu.
:::

::: proof
Nó là một đồng cấu, vì cả hai thành phần đều là đồng cấu. Theo @thm:spq-product-universal, một ánh xạ vào $X \times Y$ là một cặp ánh xạ, mỗi ánh xạ vào một thừa số. Vậy một vòng $\gamma$ tại $(x_0, y_0)$ là một cặp $(\alpha, \beta)$ gồm các vòng tại $x_0$ và $y_0$, và một đồng luân đường trong $X \times Y$ là một cặp đồng luân đường. Vòng $(\alpha, \beta)$ được gửi tới $([\alpha], [\beta])$, nên ánh xạ toàn ánh. Nếu $\alpha \simeq_p c_{x_0}$ nhờ $H$ và $\beta \simeq_p c_{y_0}$ nhờ $G$, thì $(H, G)$ là một đồng luân đường từ $(\alpha, \beta)$ tới vòng hằng. Vậy hạt nhân tầm thường.
:::

Mệnh đề này đưa xuyến $T^2 \cong S^1 \times S^1$ về đường tròn, mà Mục 2.5 xử lý.

::: check chk:fgrp-functor
1. Cho $f \colon X \to Y$ là một ánh xạ hằng. $f_*$ là gì?
2. Cho $i \colon S^1 \to \mathbb{R}^2$ là phép nhúng. $i_*$ là gì? Từ đó bạn có thể kết luận rằng $\pi_1(S^1)$ tầm thường không?
3. Cho $F(z, t) = e^{2\pi i t} z$ là một đồng luân từ $\mathrm{id}$ tới $\mathrm{id}$ trên $S^1 \subseteq \mathbb{C}$. Vết $h$ của điểm gốc $1$ là gì, và phần 1 của @thm:fgrp-homotopy-invariance nói gì ở đây?
:::
