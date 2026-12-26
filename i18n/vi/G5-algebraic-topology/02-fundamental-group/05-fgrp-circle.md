---
title: Đường tròn
source: content/G5-algebraic-topology/02-fundamental-group/05-fgrp-circle.md
source_hash: "d327a0f4"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng $\pi_1(S^1) \cong \mathbb{Z}$. Một vòng trong đường tròn được theo dõi bởi một điểm di chuyển trên đường thẳng thực, và vòng đã đi quanh bao nhiêu lần thì điểm đó đã di chuyển bấy nhiêu. Công cụ là phép nâng các đường đi và các đồng luân lên đường thẳng. Khi đã xong đường tròn, quy tắc tích cho ta xuyến. Mục này kết thúc với hai chương trình tính bậc của một vòng đa giác.

## Phép nâng lên đường thẳng thực

Cho
$$ p \colon \mathbb{R} \to S^1 , \qquad p(x) = (\cos 2\pi x, \sin 2\pi x) . $$ {#eq:fgrp-p}
Trên $I$ nó là vòng $\omega_1$ của @sec:fgrp-examples. Ta có $p(x) = p(y)$ đúng khi $x - y$ là một số nguyên. @fig:fgrp-helix vẽ $\mathbb{R}$ thành đường xoắn ốc $x \mapsto (\cos 2\pi x, \sin 2\pi x, x)$ trong $\mathbb{R}^3$, và $p$ thành phép chiếu xuống mặt phẳng của đường tròn. Một phép nâng của một ánh xạ $f \colon Z \to S^1$ là một ánh xạ $\tilde{f} \colon Z \to \mathbb{R}$ với $p \circ \tilde{f} = f$.

::: figure fig:fgrp-helix {fig=g5-fgrp-helix width=0.85}
Đường thẳng thực được vẽ thành một đường xoắn ốc phía trên đường tròn, với $p$ là phép chiếu thẳng xuống. Một vòng $f$ trong $S^1$ tại $(1, 0)$ đi quanh hai lần, và phép nâng $\tilde{f}$ của nó từ điểm $0$ của đường xoắn ốc. Phép nâng kết thúc tại điểm $2$, cao hơn hai vòng xoắn, nên bậc của $f$ là $2$.
:::

::: lemma lem:fgrp-unique-lift (Tính duy nhất của phép nâng)
Cho $Z$ là một không gian liên thông và cho $u, v \colon Z \to \mathbb{R}$ là hai phép nâng của cùng một ánh xạ $f \colon Z \to S^1$. Khi đó $u - v$ là một số nguyên không đổi. Nếu $u$ và $v$ trùng nhau tại một điểm, thì $u = v$.
:::

::: proof
Với mỗi $z$, $p(u(z)) = p(v(z))$, nên $u(z) - v(z)$ là một số nguyên. Cho $n$ là giá trị của nó tại một điểm $z_0$. Tập mà trên đó $u - v = n$ là nghịch ảnh của khoảng mở $(n - \frac12, n + \frac12)$ qua ánh xạ liên tục $u - v$, nên nó mở. Nó cũng là nghịch ảnh của đoạn đóng $[n - \frac12, n + \frac12]$, nên nó đóng. Nó khác rỗng, nên theo @prop:tcon-clopen nó là $Z$.
:::

::: lean lem:fgrp-unique-lift
:::

Ta nâng các ánh xạ của hình vuông trước, trên một lưới các hình vuông nhỏ. Các đường đi khi đó là một trường hợp riêng.

::: proposition prop:fgrp-homotopy-lifting (Nâng đồng luân)
Cho $F \colon I \times I \to S^1$ là một ánh xạ và cho $\tilde{x}_0 \in \mathbb{R}$ với $p(\tilde{x}_0) = F(0, 0)$. Có đúng một phép nâng $\tilde{F} \colon I \times I \to \mathbb{R}$ của $F$ với $\tilde{F}(0, 0) = \tilde{x}_0$.
:::

::: proof
Tính duy nhất suy ra từ @lem:fgrp-unique-lift, vì $I \times I$ liên thông. Về sự tồn tại, hai cung mở $U_+ = S^1 \setminus \{ (-1, 0) \}$ và $U_- = S^1 \setminus \{ (1, 0) \}$ phủ đường tròn. Nghịch ảnh $p^{-1}(U_+)$ là hợp của các khoảng mở rời nhau $(k - \frac12, k + \frac12)$, $k \in \mathbb{Z}$. Trên mỗi khoảng đó $p$ là một song ánh lên $U_+$, với nghịch đảo liên tục $(x, y) \mapsto k + \operatorname{atan2}(y, x) / 2\pi$. Điều tương tự đúng với $U_-$, với các khoảng $(k, k + 1)$ và nghịch đảo $(x, y) \mapsto k + \frac12 + \operatorname{atan2}(-y, -x) / 2\pi$.

Các tập $F^{-1}(U_+)$ và $F^{-1}(U_-)$ tạo thành một phủ mở của hình vuông compact. Theo @thm:cpt-lebesgue-number có một $N$ sao cho $F$ ánh xạ mỗi hình vuông nhỏ $S_{ij} = [\frac{i}{N}, \frac{i+1}{N}] \times [\frac{j}{N}, \frac{j+1}{N}]$ vào $U_+$ hoặc vào $U_-$. Ta nâng các hình vuông nhỏ từng cái một, theo từng hàng: trước hết $j = 0$ với $i = 0, 1, \dots, N - 1$, rồi $j = 1$, và cứ thế (@fig:fgrp-lifting-square).

Cho $A$ là hợp của các hình vuông đã xong, với một phép nâng $\tilde{F}$ trên $A$ liên tục và có $\tilde{F}(0, 0) = \tilde{x}_0$. Cho $S = S_{ij}$ là hình vuông tiếp theo, với $F(S) \subseteq U$, trong đó $U$ là $U_+$ hoặc $U_-$. Tập $S \cap A$ là cạnh dưới của $S$, cạnh trái, hoặc hợp của chúng, nên nó liên thông. Ảnh của nó qua $\tilde{F}$ liên thông và nằm trong $p^{-1}(U)$, nên nó nằm trong một trong các khoảng mở rời nhau, chẳng hạn $J$. Với hình vuông đầu tiên, $A$ rỗng, và $J$ là khoảng chứa $\tilde{x}_0$. Cho $\ell_J \colon U \to J$ là nghịch đảo của $p$ trên $J$, và đặt $\tilde{F} = \ell_J \circ F$ trên $S$. Trên $S \cap A$ các giá trị cũ và mới là các phép nâng của cùng một điểm trong $J$, và $p$ đơn ánh trên $J$, nên chúng trùng nhau. Cả $A$ và $S$ đều đóng, nên theo @thm:tmap-pasting $\tilde{F}$ liên tục trên $A \cup S$. Sau $N^2$ bước $\tilde{F}$ được định nghĩa trên toàn bộ hình vuông.
:::

::: lean prop:fgrp-homotopy-lifting
:::

::: figure fig:fgrp-lifting-square {fig=g5-fgrp-lifting-square width=0.9}
Nâng đồng luân trên một lưới. (a) Hình vuông $I \times I$ được cắt thành $4 \times 4$ hình vuông nhỏ, đánh số theo thứ tự nâng. Các hình vuông tô bóng đã xong. Hình vuông $7$, tức $S_{21}$, là hình tiếp theo, và các cạnh dưới và trái của nó đã được nâng. (b) $F$ ánh xạ $S_{21}$ vào cung $U_+$. Phía trên $U_+$ đường thẳng tách thành các khoảng rời nhau, và phép nâng của hình vuông đi vào khoảng chứa phép nâng của các cạnh dưới và trái của nó.
:::

::: proposition prop:fgrp-path-lifting (Nâng đường đi)
Cho $f \colon I \to S^1$ là một đường đi và cho $\tilde{x}_0 \in \mathbb{R}$ với $p(\tilde{x}_0) = f(0)$. Có đúng một phép nâng $\tilde{f} \colon I \to \mathbb{R}$ của $f$ với $\tilde{f}(0) = \tilde{x}_0$.
:::

::: proof
Đặt $F(s, t) = f(s)$, một ánh xạ $I \times I \to S^1$ với $F(0, 0) = p(\tilde{x}_0)$. Theo @prop:fgrp-homotopy-lifting nó có một phép nâng $\tilde{F}$ với $\tilde{F}(0, 0) = \tilde{x}_0$. Khi đó $\tilde{f}(s) = \tilde{F}(s, 0)$ là một phép nâng của $f$ với $\tilde{f}(0) = \tilde{x}_0$. Nó là phép nâng duy nhất, theo @lem:fgrp-unique-lift, vì $I$ liên thông.
:::

::: lean prop:fgrp-path-lifting
:::

## Bậc

::: definition def:fgrp-loop-degree (Bậc của một vòng trong đường tròn)
Cho $f$ là một vòng trong $S^1$ và $\tilde{f}$ là một phép nâng của $f$. **Bậc của một vòng** $f$ trong đường tròn là $\deg f = \tilde{f}(1) - \tilde{f}(0)$.
:::

::: lean def:fgrp-loop-degree
:::

Số $\deg f$ là một số nguyên, vì $p(\tilde{f}(1)) = f(1) = f(0) = p(\tilde{f}(0))$. Nó không phụ thuộc vào phép nâng, vì hai phép nâng sai khác nhau một hằng số (@lem:fgrp-unique-lift). Với các vòng của @eq:fgrp-omega, $s \mapsto n s$ là một phép nâng của $\omega_n$, nên $\deg \omega_n = n$. Vòng của @fig:fgrp-helix có bậc $2$.

::: lemma lem:fgrp-degree-homotopy (Đồng luân qua các vòng) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $F \colon I \times I \to S^1$ là một ánh xạ với $F(0, t) = F(1, t)$ với mọi $t$. Khi đó các vòng $F(\cdot, 0)$ và $F(\cdot, 1)$ có cùng bậc.
:::

::: proof
Cho $\tilde{F}$ là một phép nâng của $F$, theo @prop:fgrp-homotopy-lifting. Với mỗi $t$ đường đi $s \mapsto \tilde{F}(s, t)$ nâng vòng $F(\cdot, t)$, nên bậc của vòng đó là $\tilde{F}(1, t) - \tilde{F}(0, t)$. Đây là một số nguyên phụ thuộc liên tục vào $t$, nên nó không đổi trên không gian liên thông $I$, theo lập luận trong chứng minh của @lem:fgrp-unique-lift.
:::

Trong bổ đề, điểm gốc có thể di chuyển. Vậy hai ánh xạ $S^1 \to S^1$ đồng luân với nhau cho các vòng cùng bậc, và ta nói về bậc của một ánh xạ $g \colon S^1 \to S^1$: đó là bậc của vòng $g \circ \omega_1$.

::: theorem thm:fgrp-circle (Nhóm cơ bản của đường tròn)
Quy tắc $[f] \mapsto \deg f$ là một đẳng cấu $\deg \colon \pi_1(S^1, (1, 0)) \to \mathbb{Z}$. Nó gửi $[\omega_n]$ tới $n$.
:::

::: proof
Một đồng luân đường giữa các vòng tại $(1, 0)$ thỏa điều kiện của @lem:fgrp-degree-homotopy. Vậy $\deg$ được định nghĩa tốt trên các lớp. Cho $f$ và $g$ là các vòng tại $(1, 0)$, với các phép nâng $\tilde{f}$ và $\tilde{g}$ bắt đầu tại $0$. Khi đó $\tilde{f}(1) = \deg f$ là một số nguyên, và đường đi bằng $\tilde{f}(2s)$ với $s \le \frac12$ và bằng $\deg f + \tilde{g}(2s - 1)$ với $s \ge \frac12$ liên tục và nâng $f \cdot g$, vì $p(\deg f + x) = p(x)$. Nó kết thúc tại $\deg f + \deg g$, nên $\deg$ là một đồng cấu. Nó toàn ánh, vì $\deg \omega_n = n$. Cho $\deg f = 0$. Khi đó $\tilde{f}$ là một vòng tại $0$ trong $\mathbb{R}$, và $H(s, t) = (1 - t) \tilde{f}(s)$ là một đồng luân đường từ $\tilde{f}$ đến vòng hằng. Vậy $p \circ H$ là một đồng luân đường từ $f$ đến $c_{(1, 0)}$, và hạt nhân tầm thường.
:::

::: lean thm:fgrp-circle
:::

Theo @thm:fgrp-basepoint nhóm tại mỗi điểm của đường tròn là $\mathbb{Z}$, nên $S^1$ không đơn liên. Theo @cor:fgrp-contractible nó không co rút được, điều này giải quyết một khẳng định của Chương 1. Vậy các chữ hình tròn của @ex:htpy-letters, như O, không co rút được, và ánh xạ đồng nhất của $S^1$ không đồng luân không. Phép co rút xuyên tâm $x \mapsto x / |x|$ là một tương đương đồng luân từ $\mathbb{R}^2 \setminus \{ 0 \}$ đến $S^1$ (@prop:htpy-punctured-space), nên $\pi_1(\mathbb{R}^2 \setminus \{ 0 \}) \cong \mathbb{Z}$. Với một vòng $\gamma$ trong $\mathbb{R}^2 \setminus \{ 0 \}$ ta gọi $\deg(\gamma / |\gamma|)$ là bậc của $\gamma$ quanh $0$, viết là $\deg \gamma$.

## Các ánh xạ của đường tròn

::: example ex:fgrp-semicircles (Hai nửa đường tròn)
Cho $u(s) = (\cos \pi s, \sin \pi s)$ và $l(s) = (\cos \pi s, -\sin \pi s)$, nửa trên và nửa dưới của $S^1$, cả hai đi từ $(1, 0)$ đến $(-1, 0)$. Trong $\mathbb{R}^2$ chúng đồng luân đường với nhau, qua đồng luân đường thẳng. Trong $S^1$ thì không. Nếu $u \simeq_p l$, thì $u \cdot \bar{l} \simeq_p l \cdot \bar{l} \simeq_p c_{(1, 0)}$ theo @lem:fgrp-product-classes và @prop:fgrp-path-laws. Nhưng $u \cdot \bar{l}$ là một vòng tại $(1, 0)$ với phép nâng $s \mapsto s$: trên $[0, \frac12]$ nó là $p(s)$, và trên $[\frac12, 1]$ nó là $\bar{l}(2s - 1) = l(2 - 2s) = (\cos 2\pi s, \sin 2\pi s) = p(s)$. Vậy $\deg(u \cdot \bar{l}) = 1 \ne 0$. Điều tương tự đúng trong $\mathbb{R}^2 \setminus \{ 0 \}$, vì phép co rút xuyên tâm ánh xạ nó lên $S^1$ và giữ cố định $u$ và $l$. Đồng luân đường thẳng đi qua $0$ tại $s = \frac12$, $t = \frac12$, và không có đồng luân đường nào từ $u$ đến $l$ tránh được $0$.
:::

::: example ex:fgrp-circle-maps (Các phép quay và phép đối xứng)
Cho $\tau(x, y) = (x, -y)$ là phép đối xứng của $S^1$ qua trục $x$. Nó giữ cố định $(1, 0)$, và $\tau \circ \omega_n = \omega_{-n}$, nên $\tau_*$ là phép nhân với $-1$ trên $\pi_1(S^1, (1, 0)) \cong \mathbb{Z}$. Phép quay $\mathrm{rot}_\alpha$ một góc $\alpha$ đồng luân với $\mathrm{id}_{S^1}$ qua đồng luân $(z, t) \mapsto \mathrm{rot}_{t\alpha}(z)$. Vết của $(1, 0)$ là một cung $h$, và phần 1 của @thm:fgrp-homotopy-invariance cho $(\mathrm{rot}_\alpha)_* = \beta_h$. Cho $d$ là độ thay đổi của một phép nâng của đường đi $h$. Một phép nâng của $\bar{h} \cdot f \cdot h$ dịch chuyển một lượng $-d$, rồi $\deg f$, rồi $d$, nên $\beta_h[f]$ có bậc của $[f]$. Vậy mỗi phép quay có bậc $1$, còn $\tau$ có bậc $-1$. Do đó $\tau$ không đồng luân với một phép quay. Ánh xạ xuyên tâm đối $z \mapsto -z$ là phép quay một góc $\pi$, nên trên $S^1$ nó đồng luân với ánh xạ đồng nhất.
:::

::: proposition prop:fgrp-circle-classes (Các ánh xạ của đường tròn sai khác đồng luân) {lean="none: Mathlib có số vòng quấn của một vòng, nhưng không có bậc của một ánh xạ của đường tròn"}
Hai ánh xạ $S^1 \to S^1$ đồng luân với nhau đúng khi chúng có cùng bậc. Vậy bậc là một song ánh từ tập $[S^1, S^1]$ các lớp đồng luân lên $\mathbb{Z}$, và lớp có bậc $n$ chứa ánh xạ $z \mapsto z^n$.
:::

::: proof
Các ánh xạ đồng luân với nhau có cùng bậc, theo @lem:fgrp-degree-homotopy và nhận xét sau nó. Ngược lại, cho $g$ có bậc $n$, và cho $\tilde{f}$ là một phép nâng của $g \circ \omega_1$, với $\tilde{f}(0) = x_0$ và do đó $\tilde{f}(1) = x_0 + n$. Đặt
$$ H(s, t) = p \bigl( (1 - t) \tilde{f}(s) + t (x_0 + n s) \bigr) . $$
Khi đó $H(0, t) = p(x_0)$ và $H(1, t) = p(x_0 + n) = p(x_0)$, nên mỗi $H(\cdot, t)$ là một vòng. Ánh xạ $\omega_1 \times \mathrm{id}_I \colon I \times I \to S^1 \times I$ liên tục và toàn ánh, từ một không gian compact vào một không gian Hausdorff, nên nó đóng (@thm:tcpt-homeomorphism) và là một ánh xạ thương (@prop:spq-closed-surjection). Nó chỉ dán $(0, t)$ vào $(1, t)$, nơi $H$ trùng nhau, nên theo @thm:spq-quotient-universal $H$ cho một đồng luân trên $S^1 \times I$. Đồng luân này đi từ $g$ đến ánh xạ $z \mapsto \mathrm{rot}_{2\pi x_0}(z^n)$, và ánh xạ này đồng luân với $z \mapsto z^n$ bằng cách quay ngược phép quay lại. Vậy mỗi ánh xạ bậc $n$ đồng luân với $z \mapsto z^n$, và ánh xạ này có bậc $n$ (@exr:fgrp-power-degree).
:::

Điều này tính được tập $[S^1, S^1]$ của Chương 1. Mỗi ánh xạ $S^1 \to S^1$ đồng luân với đúng một trong các ánh xạ $z \mapsto z^n$. Bậc biến phép hợp thành thành phép nhân. Cho $f$ có bậc $m$ và $g$ có bậc $n$. Khi đó $f$ đồng luân với $z \mapsto z^m$ và $g$ đồng luân với $z \mapsto z^n$, nên theo @prop:htpy-composition $g \circ f$ đồng luân với $z \mapsto (z^m)^n = z^{mn}$, và $\deg(g \circ f) = m n$. Với một phép đồng phôi $f$ điều này cho $\deg f \cdot \deg f^{-1} = \deg \mathrm{id} = 1$, nên $f$ có bậc $1$ hoặc $-1$.

## Xuyến

::: corollary cor:fgrp-torus (Nhóm cơ bản của xuyến) {lean="none: chứng minh cần nhóm cơ bản của một tích, mà thư viện này chưa phát biểu"}
Cho $x_0 = ((1, 0), (1, 0))$. Khi đó $\pi_1(T^2, x_0) \cong \mathbb{Z}^2$, và lớp của vòng $(\omega_m, \omega_n)$ ứng với $(m, n)$. Các vòng $a$ và $b$ của @ex:fgrp-torus-loops cho các phần tử sinh $(1, 0)$ và $(0, 1)$.
:::

::: proof
Theo G1, $T^2 \cong S^1 \times S^1$. Áp dụng @prop:fgrp-product và @thm:fgrp-circle cho mỗi thừa số.
:::

Điều này trả lời câu hỏi của @fig:fgrp-opening. Kinh tuyến $a$ không co được về một điểm, vì $[a] \ne 1$, và nó không biến dạng được thành vĩ tuyến $b$ khi giữ cố định điểm gốc, vì $[a] \ne [b]$. Một vòng tại $x_0$ đồng luân đường với $a$ đúng khi hai tọa độ của nó có bậc $1$ và $0$.

Nhóm này giao hoán, nên $a \cdot b \simeq_p b \cdot a$. @fig:fgrp-torus-loops cho thấy một đồng luân đường. Cho $q \colon I^2 \to T^2$, $q(s, t) = (p(s), p(t))$, là ánh xạ thương của hình vuông. Nó ánh xạ các cạnh dưới và trên thành $a$, và các cạnh trái và phải thành $b$. Vậy $a \cdot b$ là ảnh qua $q$ của đường đi dọc cạnh dưới rồi lên cạnh phải, và $b \cdot a$ là ảnh qua $q$ của đường đi lên cạnh trái rồi dọc cạnh trên. Cả hai đường đi đều đi từ $(0, 0)$ đến $(1, 1)$ trong hình vuông lồi, nên chúng đồng luân đường với nhau ở đó, và $q$ mang đồng luân đó sang $T^2$.

::: figure fig:fgrp-torus-loops {fig=g5-fgrp-torus-loops width=0.85}
Hệ thức $a b = b a$ trong xuyến. (a) Hình vuông của xuyến với từ $a b a^{-1} b^{-1}$, và đường đi dọc cạnh dưới rồi lên cạnh phải, tức $a \cdot b$. (b) Đường đi lên cạnh trái rồi dọc cạnh trên, tức $b \cdot a$. (c) Các đường đi của đồng luân đường thẳng giữa chúng, quét ngang hình vuông qua đường chéo.
:::

::: example ex:fgrp-solid-torus (Xuyến đặc)
Xuyến đặc là $D^2 \times S^1$, chiếc bánh vòng của @fig:fgrp-opening cùng với phần bên trong của nó. Theo @prop:fgrp-product, @ex:fgrp-convex và @thm:fgrp-circle, nhóm của nó tại $x_0 = ((1, 0), (1, 0))$ đẳng cấu với $\{ 0 \} \times \mathbb{Z} \cong \mathbb{Z}$. Xuyến $S^1 \times S^1$ là biên của nó, với phép nhúng $i = j \times \mathrm{id}$, trong đó $j \colon S^1 \to D^2$ là phép nhúng. Vì $j_*$ tầm thường, các đẳng cấu của @prop:fgrp-product biến $i_*$ thành đồng cấu $(m, n) \mapsto n$ từ $\mathbb{Z}^2$ vào $\mathbb{Z}$. Vậy kinh tuyến $a$ co được về một điểm trong xuyến đặc, vì nó bao đĩa $D^2 \times \{ (1, 0) \}$, nhưng vĩ tuyến $b$ thì không. Một vòng của xuyến co được trong xuyến đặc đúng khi tọa độ thứ hai của nó có bậc $0$. Vì $i_*$ không đơn ánh, xuyến biên không phải là một co rút của xuyến đặc, theo nhận xét về các co rút trong @sec:fgrp-functor.
:::

::: example ex:fgrp-figure-eight (Hình số tám không đơn liên)
Cho $X = S^1 \vee S^1$ là hình số tám của @def:spq-wedge, với điểm nêm $x_0$, và cho $a$ và $b$ là các vòng tại $x_0$ chạy một lần quanh đường tròn thứ nhất và đường tròn thứ hai. Cho $r_1 \colon X \to S^1$ là ánh xạ đồng nhất trên đường tròn thứ nhất, đọc như $S^1$ với $x_0 = (1, 0)$, và là ánh xạ hằng $x_0$ trên đường tròn thứ hai. Hai đường tròn đóng trong $X$ và $r_1$ liên tục trên mỗi đường tròn, nên theo @thm:tmap-pasting $r_1$ liên tục. Định nghĩa $r_2$ theo cùng cách. Đồng cấu $\gamma \mapsto ((r_1)_* \gamma, (r_2)_* \gamma)$ từ $\pi_1(X, x_0)$ vào $\mathbb{Z}^2$ gửi $[a]$ tới $(1, 0)$ và $[b]$ tới $(0, 1)$, nên nó toàn ánh. Do đó $\pi_1(X, x_0)$ không tầm thường. Nó cũng không đẳng cấu với $\mathbb{Z}$, vì ảnh của một nhóm cyclic là cyclic và $\mathbb{Z}^2$ không cyclic. Theo @thm:fgrp-homotopy-invariance, hình số tám và đường tròn, cả hai đều không co rút được, có các kiểu đồng luân khác nhau. Vậy điểm, đường tròn và hình số tám nằm trong ba lớp khác nhau, và các chữ cái của @ex:htpy-letters rơi vào đúng ba kiểu đồng luân. Chương 3 chứng minh rằng $[a][b] \ne [b][a]$, nên đồng cấu này không đơn ánh.
:::

## Các vòng đa giác

Một vòng đa giác được cho bởi các đỉnh $v_0, v_1, \dots, v_{m-1}$ của nó trong $\mathbb{R}^2$. Nó chạy dọc các cạnh từ $v_k$ đến $v_{k+1}$, với $v_m = v_0$, mỗi cạnh trong một khoảng thời gian bằng nhau. Ta giả sử không cạnh nào đi qua $0$. Với các điểm $u = (u_1, u_2)$ và $v = (v_1, v_2)$ đặt
$$ \sigma(u, v) = \operatorname{atan2}(u_1 v_2 - u_2 v_1, \ u_1 v_1 + u_2 v_2) \in (-\pi, \pi) , $$ {#eq:fgrp-step}
góc có hướng từ hướng của $u$ đến hướng của $v$. Ở đây $\operatorname{atan2}(y, x)$ là góc của điểm $(x, y)$ trong $(-\pi, \pi]$. Giá trị $\pi$ không xảy ra, vì khi đó $0$ sẽ nằm trên cạnh.

Dọc một cạnh từ $u$ đến $v$, góc của điểm di chuyển thay đổi đúng một lượng $\sigma(u, v)$. Nếu đường thẳng qua $u$ và $v$ không đi qua $0$, cạnh nằm trong một nửa mặt phẳng mở giới hạn bởi một đường thẳng qua $0$. Khi đó các hướng của nó nằm trong một nửa đường tròn mở, và một phép nâng dịch chuyển một lượng bằng góc có hướng từ $u$ đến $v$, có độ lớn nhỏ hơn $\pi$. Nếu đường thẳng đi qua $0$, thì $u$ và $v$ cùng hướng, và độ thay đổi cùng với $\sigma(u, v)$ đều bằng $0$. Cộng trên các cạnh ta được
$$ \deg = \frac{1}{2\pi} \sum_{k=0}^{m-1} \sigma(v_k, v_{k+1}) . $$ {#eq:fgrp-angle-sum}

::: algorithm alg:fgrp-winding (Bậc qua các bước góc)
1. đầu vào: các đỉnh $v_0, \dots, v_{m-1}$ của một vòng đa giác không có cạnh nào đi qua $0$
2. $S \leftarrow 0$
3. với $k = 0, 1, \dots, m - 1$: $S \leftarrow S + \sigma(v_k, v_{k+1})$, với $v_m = v_0$
4. trả về số nguyên gần $S / 2\pi$ nhất
:::

Hàm `Steps` trong `examples/G5/winding/winding.go` làm theo thuật toán. Trong số học dấu phẩy động tổng $S$ gần một bội của $2\pi$, và bước 4 làm tròn. Các phép thử kiểm tra rằng $S$ cách $2\pi \deg$ không quá $10^{-9}$.

Phương pháp thứ hai đếm số lần cắt một tia. Một phép nâng của vòng đi từ một số $\tilde{x}_0$ đến $\tilde{x}_0 + \deg$, nên nó đi qua các số nguyên theo chiều đi lên nhiều hơn theo chiều đi xuống $\deg$ lần. Nó đi qua một số nguyên đúng khi điểm di chuyển cắt trục $x$ dương, đi lên khi điểm cắt trục ngược chiều kim đồng hồ. Một đỉnh nằm trên trục được tính là ở phía trên trục, để mỗi lần đi qua được đếm một lần.

::: algorithm alg:fgrp-crossing (Bậc qua các lần cắt có dấu)
1. đầu vào: các đỉnh $v_0, \dots, v_{m-1}$ của một vòng đa giác không có cạnh nào đi qua $0$
2. $D \leftarrow 0$
3. với mỗi cạnh từ $u$ đến $v$: nếu $u_2 < 0 \le v_2$ hoặc $v_2 < 0 \le u_2$, cho $x = u_1 - u_2 (v_1 - u_1) / (v_2 - u_2)$, điểm mà cạnh gặp trục $x$
4. nếu $x > 0$, cộng $+1$ vào $D$ khi $u_2 < 0 \le v_2$ và $-1$ khi $v_2 < 0 \le u_2$
5. trả về $D$
:::

Hàm `Crossings` trong cùng tệp làm theo thuật toán này, và `Signs` trả về hai số đếm. Cả hai phương pháp tốn thời gian tỉ lệ với $m$. Phương pháp thứ hai không dùng góc và không làm tròn, chỉ dùng các phép so sánh, một phép nhân và một phép chia cho mỗi cạnh.

::: example ex:fgrp-pentagram (Ngôi sao năm cánh)
Lấy năm điểm $(\cos \phi_k, \sin \phi_k)$ với $\phi_k = \frac{\pi}{2} + \frac{4\pi}{5} k$ với $k = 0, \dots, 4$, và nối chúng theo thứ tự này (@fig:fgrp-winding). Mỗi bước quay một góc $\sigma = \frac{4\pi}{5}$, nên tổng là $4\pi$ và bậc là $2$. Trục $x$ dương bị cắt hai lần theo chiều đi lên và không lần nào theo chiều đi xuống, nên số đếm lại là $2$. Các phép thử của gói kiểm tra các số này. Chúng cũng kiểm tra một hình vuông quanh $0$ (bậc $1$), cùng hình vuông đó chạy hai lần (bậc $2$) và một hình vuông không chứa $0$ (bậc $0$). Các đa giác của các vòng $\omega_3$ và $\omega_{-2}$ cho các bậc $3$ và $-2$. Trên $1000$ đa giác ngẫu nhiên hai phương pháp cho cùng kết quả. Một đỉnh tại $0$ được báo là lỗi, và một đỉnh mà tại đó vòng chạm trục dương rồi quay lại cho một lần cắt đi lên và một lần cắt đi xuống, hoặc không lần nào.
:::

::: figure fig:fgrp-winding {fig=g5-fgrp-winding width=0.6}
Ngôi sao năm cánh như một vòng đa giác quanh gốc tọa độ. Các cung xám đánh dấu năm bước góc, mỗi bước $\frac{4\pi}{5}$, cộng lại thành $4\pi$. Tia nét đứt dọc trục $x$ dương bị cắt hai lần, cả hai lần đều theo chiều đi lên. Bậc là $2$.
:::

Số đếm không phụ thuộc vào tia. Một phép quay của mặt phẳng cộng một hằng số vào góc của điểm di chuyển, nên nó không làm thay đổi bậc, và nó biến một tia bất kỳ từ $0$ thành trục $x$ dương.

::: example ex:fgrp-convex-polygon (Đa giác lồi)
Cho $v_0, \dots, v_{m-1}$ là các đỉnh của một đa giác lồi $Q$, liệt kê ngược chiều kim đồng hồ. Trước hết cho $0$ nằm trong phần trong của $Q$. Khi đó $0$ nằm bên trái mỗi cạnh, nên $u_1 v_2 - u_2 v_1 > 0$ với mỗi cạnh từ $u$ đến $v$, và mỗi bước $\sigma(u, v)$ nằm trong $(0, \pi)$. Một tia từ $0$ gặp biên của $Q$ tại đúng một điểm. Nếu nó gặp biên tại $b$ và tại một điểm xa hơn $b'$, thì bao lồi của $b'$ và một đĩa nhỏ quanh $0$ sẽ chứa một đĩa quanh $b$. Vậy tia cắt vòng một lần, theo chiều đi lên vì các bước đều dương, và bậc là $1$. Giờ cho $0$ nằm ngoài $Q$, và cho $y$ là một điểm của $Q$ gần $0$ nhất, điểm này tồn tại vì $Q$ compact. Với $k \in Q$ và $t \in (0, 1]$ điểm $y + t (k - y)$ nằm trong $Q$, nên $|y + t (k - y)|^2 \ge |y|^2$. Điều này cho $2 y \cdot (k - y) + t |k - y|^2 \ge 0$, và khi $t \to 0$, $y \cdot (k - y) \ge 0$. Vậy $Q$ nằm trong nửa mặt phẳng $y \cdot x \ge |y|^2 > 0$, tia từ $0$ theo hướng $-y$ không gặp $Q$, và bậc là $0$.
:::

::: check chk:fgrp-circle
1. Hãy tìm một phép nâng của vòng $f(s) = (\cos 2\pi s^2, \sin 2\pi s^2)$ bắt đầu tại $3$, và tính $\deg f$.
2. Cho $f$ là một vòng trong $S^1$ không đi qua điểm $(-1, 0)$. Vì sao $\deg f = 0$?
3. Lớp của $a \cdot b \cdot \bar{a}$ trong $\pi_1(T^2, x_0)$ là phần tử nào của $\mathbb{Z}^2$?
4. @eq:fgrp-angle-sum cho kết quả gì với tam giác có các đỉnh $(1, 0)$, $(0, 1)$ và $(-1, -1)$?
5. Vì sao @alg:fgrp-crossing cần quy tắc rằng một đỉnh nằm trên trục được tính là ở phía trên trục? Hãy thử với hình vuông có các đỉnh $(1, 0)$, $(0, 1)$, $(-1, 0)$ và $(0, -1)$.
:::
