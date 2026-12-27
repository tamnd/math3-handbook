---
title: "Phép biến đổi phủ và tác động nhóm"
source: content/G5-algebraic-topology/04-covering-spaces/04-covr-deck.md
source_hash: "5d26814e"
translator: agent
reviewed_by: ""
---

Mục này nghiên cứu các phép đối xứng của một không gian phủ, chẳng hạn các phép tịnh tiến của $\mathbb{R}$ trên $S^1$. Sau đó nó chỉ ra rằng một nhóm tác động tốt lên một không gian đơn liên là nhóm cơ bản của không gian quỹ đạo.

## Nhóm biến đổi phủ

Trong mục này $p \colon \tilde{X} \to X$ là một ánh xạ phủ, $X$ liên thông đường và liên thông đường địa phương, và $\tilde{X}$ liên thông đường. Ta cố định $x_0 \in X$ và $\tilde{x}_0 \in p^{-1}(x_0)$, và ta viết $H = p_* \pi_1(\tilde{X}, \tilde{x}_0)$.

::: definition def:covr-deck (Phép biến đổi phủ)
Một **phép biến đổi phủ** của $p$ là một phép đồng phôi $\varphi \colon \tilde{X} \to \tilde{X}$ với $p \circ \varphi = p$. Các phép biến đổi phủ tạo thành một nhóm với phép hợp thành, nhóm biến đổi phủ $\operatorname{Deck}(\tilde{X})$.
:::

::: lean def:covr-deck
:::

Một phép biến đổi phủ là một phép nâng của $p$ qua $p$. Vậy theo @prop:covr-unique-lift, một phép biến đổi phủ được xác định bởi ảnh của một điểm, và chỉ có ánh xạ đồng nhất là có điểm bất động. Nếu $\tilde{f}$ nâng $f$, thì $\varphi \circ \tilde{f}$ cũng vậy, nên theo ngôn ngữ của tác động @eq:covr-fiber-action,
$$ \varphi(\tilde{x} \cdot [f]) = \varphi(\tilde{x}) \cdot [f] \quad \text{for } \tilde{x} \in p^{-1}(x_0), \ [f] \in \pi_1(X, x_0) . $$ {#eq:covr-deck-commutes}

::: example ex:covr-deck-examples (Các nhóm biến đổi phủ)
Với đường thẳng trên đường tròn, các phép tịnh tiến $x \mapsto x + n$ là các phép biến đổi phủ. Mỗi phép biến đổi phủ ánh xạ $0$ tới một số nguyên $n$ nào đó, nên nó là phép tịnh tiến theo $n$, và $\operatorname{Deck}(\mathbb{R}) \cong \mathbb{Z}$. Với $z \mapsto z^n$, nhóm biến đổi phủ là nhóm các phép quay $z \mapsto \zeta z$ với $\zeta^n = 1$, một nhóm cyclic cấp $n$. Với mặt phẳng trên mặt xuyến, đó là nhóm $\mathbb{Z}^2$ các phép tịnh tiến nguyên, và với $S^n \to \mathbb{R}P^n$, đó là $\{ \mathrm{id}, -\mathrm{id} \}$. Với cây trên hình số tám, mỗi $g \in F_2$ cho một phép biến đổi phủ. Nó gửi cạnh từ $w$ tới $w a$ thành cạnh từ $g w$ tới $g w a$, và tương tự với $b$, và nhóm biến đổi phủ là $F_2$.
:::

Trong mỗi ví dụ này, nhóm biến đổi phủ tác động bắc cầu lên mỗi thớ. Điều này không phải lúc nào cũng đúng.

::: definition def:covr-normal (Không gian phủ chuẩn tắc)
Không gian phủ $\tilde{X}$ là một **không gian phủ chuẩn tắc** của $X$ khi $\operatorname{Deck}(\tilde{X})$ tác động bắc cầu lên mỗi thớ của $p$.
:::

::: lean def:covr-normal
:::

Một số sách gọi là phủ chính quy. Vì các phép biến đổi phủ ánh xạ các phép nâng của đường thành các phép nâng của đường, chỉ cần nhóm biến đổi phủ tác động bắc cầu lên một thớ. Nhắc lại từ A3 chuẩn hóa tử $N(H) = \{ g : g H g^{-1} = H \}$ của một nhóm con $H$ (@def:act-centralizer). Đó là nhóm con lớn nhất của $\pi_1(X, x_0)$ trong đó $H$ chuẩn tắc.

::: theorem thm:covr-deck-group (Nhóm biến đổi phủ) {lean="none: Mathlib có nhóm biến đổi phủ, nhưng không có mô tả của nó qua chuẩn hóa tử"}
Cho $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ như trên, với $H = p_* \pi_1(\tilde{X}, \tilde{x}_0)$, và cho $N(H)$ là chuẩn hóa tử của $H$ trong $\pi_1(X, x_0)$.

1. Không gian phủ là chuẩn tắc khi và chỉ khi $H$ là một nhóm con chuẩn tắc của $\pi_1(X, x_0)$.
2. Với $[g] \in N(H)$, cho $\varphi_g$ là phép biến đổi phủ với $\varphi_g(\tilde{x}_0) = \tilde{x}_0 \cdot [g]$. Ánh xạ $[g] \mapsto \varphi_g$ là một đồng cấu toàn ánh $N(H) \to \operatorname{Deck}(\tilde{X})$ với hạt nhân $H$. Vậy
$$ \operatorname{Deck}(\tilde{X}) \cong N(H) / H . $$ {#eq:covr-deck-group}

Nếu $\tilde{X}$ chuẩn tắc, thì $\operatorname{Deck}(\tilde{X}) \cong \pi_1(X, x_0) / H$. Nếu $\tilde{X}$ đơn liên, thì $\operatorname{Deck}(\tilde{X}) \cong \pi_1(X, x_0)$.
:::

::: proof
Mỗi điểm của thớ trên $x_0$ là $\tilde{x}_1 = \tilde{x}_0 \cdot [g]$ với một vòng $g$ nào đó, theo chứng minh của @prop:covr-sheets. Một phép biến đổi phủ với $\tilde{x}_0 \mapsto \tilde{x}_1$ là một đẳng cấu của không gian phủ với chính nó dời điểm gốc $\tilde{x}_0$ tới $\tilde{x}_1$. Theo @prop:covr-isomorphic, nó tồn tại khi và chỉ khi $p_* \pi_1(\tilde{X}, \tilde{x}_1) = H$. Theo @lem:covr-conjugate, điều này có nghĩa là $[g]^{-1} H [g] = H$, tức là $[g] \in N(H)$. Vậy $\varphi_g$ tồn tại đúng khi $[g] \in N(H)$, và nó là duy nhất.

1. Không gian phủ là chuẩn tắc đúng khi $\varphi_g$ tồn tại với mọi $[g]$, tức là khi $N(H) = \pi_1(X, x_0)$. Điều này có nghĩa là $H$ chuẩn tắc.

2. Với $[g], [h] \in N(H)$, theo @eq:covr-deck-commutes,
$$ \varphi_g \varphi_h (\tilde{x}_0) = \varphi_g(\tilde{x}_0 \cdot [h]) = \varphi_g(\tilde{x}_0) \cdot [h] = \tilde{x}_0 \cdot [g] [h] . $$
Vậy $\varphi_g \varphi_h$ và $\varphi_{gh}$ trùng nhau tại $\tilde{x}_0$, và chúng bằng nhau. Ánh xạ là toàn ánh: một phép biến đổi phủ $\varphi$ ánh xạ $\tilde{x}_0$ tới một $\tilde{x}_0 \cdot [g]$ nào đó, và khi đó $[g] \in N(H)$ và $\varphi = \varphi_g$. Hạt nhân của nó là tập các $[g]$ với $\tilde{x}_0 \cdot [g] = \tilde{x}_0$, tập này là $H$ theo @prop:covr-injective. Đẳng cấu @eq:covr-deck-group suy ra từ định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism). Nếu $H$ chuẩn tắc, thì $N(H)$ là toàn bộ nhóm, và nếu $\tilde{X}$ đơn liên, thì $H$ tầm thường.
:::

Nhóm cơ bản tác động lên thớ từ bên phải, còn nhóm biến đổi phủ tác động từ bên trái. Đẳng cấu của định lý biến tác động này thành tác động kia: $\varphi_g(\tilde{x}_0) = \tilde{x}_0 \cdot [g]$.

## Tác động phủ

Bây giờ ta bắt đầu từ một nhóm $G$ tác động lên một không gian $Y$ bằng các phép đồng phôi (@def:act-action), với ánh xạ thương $q \colon Y \to Y / G$ của @def:spq-orbit-space.

::: definition def:covr-action (Tác động phủ)
Cho một nhóm $G$ tác động lên một không gian $Y$ bằng các phép đồng phôi. Tác động là một **tác động phủ** khi mỗi điểm $y \in Y$ có một lân cận mở $V$ sao cho các tập $g V$, $g \in G$, đôi một rời nhau.
:::

::: lean def:covr-action
:::

Vì $g V \cap h V = g (V \cap g^{-1} h V)$, chỉ cần $V \cap g V$ rỗng với mỗi $g \ne 1$. Một tác động phủ là tự do: $g y = y$ buộc $g = 1$. Một số sách gọi là tác động gián đoạn chặt chẽ, nhưng tên này còn có những nghĩa khác.

::: lemma lem:covr-finite-free (Tác động tự do của các nhóm hữu hạn) {lean="none: thư viện này chưa phát biểu kết quả này"}
Một tác động tự do của một nhóm hữu hạn $G$ lên một không gian Hausdorff $Y$ là một tác động phủ.
:::

::: proof
Cho $y \in Y$ và cho $G = \{ g_1, \dots, g_k \}$. Các điểm $g_1 y, \dots, g_k y$ đôi một khác nhau, vì tác động là tự do. Vì $Y$ là Hausdorff, có các tập mở đôi một rời nhau $W_i$ với $g_i y \in W_i$: tách từng cặp, và lấy $W_i$ là giao của $k - 1$ tập quanh $g_i y$. Đặt $V = g_1^{-1} W_1 \cap \dots \cap g_k^{-1} W_k$. Nó là một lân cận mở của $y$, và $g_i V \subseteq W_i$, nên các tập $g_i V$ đôi một rời nhau.
:::

::: theorem thm:covr-orbit (Không gian quỹ đạo của các tác động phủ) {lean="none: thư viện này có ánh xạ phủ của phần 1 và phần 3, nhưng không có tính chuẩn tắc và nhóm biến đổi phủ của phần 1, và không có phần 2"}
Cho một nhóm $G$ tác động lên một không gian $Y$ bằng một tác động phủ, và cho $q \colon Y \to Y / G$ là ánh xạ thương.

1. Ánh xạ $q$ là một ánh xạ phủ. Nếu $Y$ liên thông đường, nó là một ánh xạ phủ chuẩn tắc, và nhóm biến đổi phủ của nó là $G$.
2. Nếu $Y$ liên thông đường và liên thông đường địa phương, thì $G \cong \pi_1(Y / G) / q_* \pi_1(Y)$.
3. Nếu $Y$ đơn liên và liên thông đường địa phương, thì $\pi_1(Y / G) \cong G$.
:::

::: proof
1. Ánh xạ $q$ liên tục và mở (@prop:spq-orbit-open). Cho $y \in Y$, cho $V$ như trong @def:covr-action, và cho $U = q(V)$, một tập mở. Nghịch ảnh $q^{-1}(U)$ của nó là hợp của các tập $g V$, các tập này mở và đôi một rời nhau. Ánh xạ $q$ liên tục và mở trên $g V$, và nó ánh xạ $g V$ lên $U$. Nó đơn ánh trên $g V$: nếu $q(g v) = q(g v')$ với $v, v' \in V$, thì $g v' = h g v$ với một $h \in G$ nào đó, nên $g v'$ nằm trong $g V \cap h g V$, và do đó $h g = g$ và $v = v'$. Vậy $q$ ánh xạ mỗi $g V$ đồng phôi lên $U$, và $U$ được phủ đều.

Mỗi $g \in G$ là một phép đồng phôi của $Y$ với $q \circ g = q$, nên là một phép biến đổi phủ. Các thớ của $q$ là các quỹ đạo, nên $G$ tác động bắc cầu lên mỗi thớ, và $q$ chuẩn tắc. Cho $Y$ liên thông đường và cho $\varphi$ là một phép biến đổi phủ. Cố định $y_0 \in Y$. Khi đó $\varphi(y_0)$ nằm trong quỹ đạo của $y_0$, nên $\varphi(y_0) = g y_0$ với một $g$ nào đó. Các phép biến đổi phủ $\varphi$ và $g$ trùng nhau tại $y_0$, nên $\varphi = g$. Tác động là tự do, nên các phần tử khác nhau của $G$ cho các phép biến đổi phủ khác nhau, và $G = \operatorname{Deck}(Y)$.

2. Không gian quỹ đạo liên thông đường, vì là ảnh của $Y$. Nó liên thông đường địa phương, vì $q$ là một phép đồng phôi địa phương và là ánh xạ mở. Theo phần 1 và @thm:covr-deck-group, $G = \operatorname{Deck}(Y) \cong \pi_1(Y / G) / q_* \pi_1(Y)$.

3. Nếu $Y$ đơn liên, thì $q_* \pi_1(Y)$ tầm thường.
:::

Đẳng cấu của phần 3 gửi lớp của một vòng $f$ tại $q(y_0)$ tới phần tử $g$ với $g y_0 = \tilde{f}(1)$, trong đó $\tilde{f}$ là phép nâng của $f$ từ $y_0$.

::: corollary cor:covr-rpn (Nhóm của không gian xạ ảnh) {lean="none: chứng minh cần tính đơn liên của các mặt cầu, mà thư viện này chưa phát biểu"}
Với $n \ge 2$, $\pi_1(\mathbb{R}P^n) \cong \mathbb{Z}/2$. Phần tử sinh là lớp của ảnh của một đường trong $S^n$ đi từ một điểm tới điểm xuyên tâm đối của nó.
:::

::: proof
Nhóm $\{ 1, -1 \}$ tác động tự do lên không gian Hausdorff $S^n$, nên theo @lem:covr-finite-free đó là một tác động phủ. Mặt cầu $S^n$ đơn liên với $n \ge 2$ (@prop:fgrp-sphere) và liên thông đường địa phương. Theo @thm:covr-orbit, $\pi_1(\mathbb{R}P^n) \cong \{ 1, -1 \} \cong \mathbb{Z}/2$. Ảnh của một đường từ $x$ tới $-x$ là một vòng mà phép nâng từ $x$ kết thúc tại $-x$, nên nó được ánh xạ thành $-1$.
:::

Điều này chứng minh khẳng định của G2 rằng $\pi_1(\mathbb{R}P^2)$ có cấp $2$, và nó phù hợp với @prop:svk-surfaces. Với $n = 1$ điều này không đúng, vì $S^1$ không đơn liên.

## Chai Klein và các không gian thấu kính

::: example ex:covr-klein (Chai Klein như một không gian quỹ đạo)
Cho $a$ và $b$ là các ánh xạ của mặt phẳng
$$ a(x, y) = (x + 1, y) , \qquad b(x, y) = (-x, y + 1) , $$ {#eq:covr-klein-maps}
và cho $G$ là nhóm các phép đồng phôi do chúng sinh ra. Một phép tính ngắn cho $b a b^{-1} = a^{-1}$, và
$$ a^m b^n (x, y) = ((-1)^n x + m, y + n) \quad \text{for } m, n \in \mathbb{Z} . $$
Hệ thức này cho phép ta chuyển mỗi $b^{\pm 1}$ trong một từ sang bên phải của mỗi $a^{\pm 1}$, nên mỗi phần tử của $G$ là một $a^m b^n$ nào đó, và các ánh xạ này đôi một khác nhau. Mỗi $g \ne 1$ trong $G$ dời mỗi điểm đi một khoảng ít nhất là $1$: nếu $n \ne 0$ nó làm thay đổi $y$ một lượng $n$, và nếu $n = 0$ nó làm thay đổi $x$ một lượng $m \ne 0$. Vậy với một đĩa mở $V$ bán kính $\frac12$, đĩa $g V$ không giao $V$, và tác động là một tác động phủ.

Hình vuông đơn vị $[0, 1]^2$ giao mỗi quỹ đạo, và chỉ tại các cạnh của nó thì nó mới giao một quỹ đạo nhiều hơn một lần. Ánh xạ $a$ dán $(0, y)$ với $(1, y)$, và $a b$ dán $(x, 0)$ với $(1 - x, 1)$. Đây là các phép đồng nhất của chai Klein $K$, nên $\mathbb{R}^2 / G \cong K$, và @thm:covr-orbit cho $\pi_1(K) \cong G$. Hệ thức $b a b^{-1} = a^{-1}$ là hệ thức $a b a b^{-1} = 1$ của @prop:svk-surfaces.
:::

Cho $m \ge 2$ và cho $r$ là một số nguyên nguyên tố cùng nhau với $m$. Đặt $\zeta = e^{2 \pi i / m}$, và xem $S^3$ là tập các cặp $(z_1, z_2) \in \mathbb{C}^2$ với $|z_1|^2 + |z_2|^2 = 1$. Nhóm cyclic $\mathbb{Z}/m$ tác động lên $S^3$ bởi
$$ k \cdot (z_1, z_2) = (\zeta^k z_1, \zeta^{k r} z_2) . $$ {#eq:covr-lens-action}
Không gian quỹ đạo $L(m, r) = S^3 / (\mathbb{Z}/m)$ là **không gian thấu kính**. Với $m = 2$ và $r = 1$, tác động là $x \mapsto -x$, và $L(2, 1) = \mathbb{R}P^3$.

::: proposition prop:covr-lens (Nhóm của một không gian thấu kính) {lean="none: chứng minh cần tính đơn liên của các mặt cầu, mà thư viện này chưa phát biểu"}
Tác động @eq:covr-lens-action là một tác động phủ, và $\pi_1(L(m, r)) \cong \mathbb{Z}/m$.
:::

::: proof
Cho $k \cdot (z_1, z_2) = (z_1, z_2)$. Một trong hai số $z_1$ và $z_2$ khác $0$. Nếu $z_1 \ne 0$, thì $\zeta^k = 1$, nên $m$ chia hết $k$. Nếu $z_2 \ne 0$, thì $\zeta^{k r} = 1$, nên $m$ chia hết $k r$, và vì $r$ nguyên tố cùng nhau với $m$, $m$ chia hết $k$. Vậy tác động là tự do. Nhóm hữu hạn và $S^3$ là Hausdorff, nên tác động là một tác động phủ (@lem:covr-finite-free). Mặt cầu $S^3$ đơn liên và liên thông đường địa phương, và @thm:covr-orbit cho $\pi_1(L(m, r)) \cong \mathbb{Z}/m$.
:::

Các không gian thấu kính $L(m, r)$ với $m$ cố định có cùng nhóm cơ bản, nhưng chúng không nhất thiết đồng phôi. Chẳng hạn $L(7, 1)$ và $L(7, 2)$ tương đương đồng luân nhưng không đồng phôi [@reidemeister1935].

::: check chk:covr-deck
1. Hãy tìm phép biến đổi phủ $\varphi_g$ của mặt phẳng trên mặt xuyến ứng với lớp $g = (2, -1)$ trong $\pi_1(T^2) \cong \mathbb{Z}^2$.
2. Cho $G = \mathbb{Z}$ tác động lên $\mathbb{R}$ bởi $n \cdot x = 2^n x$. Đây có phải là một tác động phủ không? Còn cùng tác động đó trên $(0, \infty)$ thì sao?
3. Phần tử nào của $\mathbb{Z}/m$ được cho bởi vòng $t \mapsto (e^{2 \pi i t / m}, 0)$, đọc trong $L(m, r)$, qua đẳng cấu của @prop:covr-lens?
:::
