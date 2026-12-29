---
title: "Dịch chuyển các mặt tối đa"
source: content/G26-convex-geometry/03-polytopes/07-pltp-moving.md
source_hash: "30acab38"
translator: agent
reviewed_by: ""
---

## Những dịch chuyển nhỏ

Hình chóp $P = \{ z \ge 0, \ \pm x + z \le 1, \ \pm y + z \le 1 \}$ trong $\mathbb{R}^3$ có f-vectơ $(5, 8, 5)$, và đỉnh chóp $(0, 0, 1)$ của nó nằm trong bốn mặt tối đa. Vậy $P$ không phải là đa diện đơn. Đổi hàng $x + z \le 1$ thành $x + z \le 3/5$. Khi đó đỉnh chóp tách thành cạnh từ $(-1/5, -1/5, 4/5)$ đến $(-1/5, 1/5, 4/5)$, và f-vectơ là $(6, 9, 5)$ (@fig:pltp-moving). Nếu thay vào đó dùng $x + z \le 7/5$, thì phần trên cùng là cạnh từ $(0, 0, 1)$ đến $(2/5, 0, 1)$. Vậy với một đa diện lồi không phải là đa diện đơn, hình dạng sau một dịch chuyển nhỏ phụ thuộc vào dịch chuyển đó, và chương trình của chúng tôi xác nhận cả hai f-vectơ.

::: figure fig:pltp-moving {fig=g26-pltp-moving}
(a) Hình chóp trên hình vuông $[-1, 1]^2$, với đỉnh chóp $(0, 0, 1)$ nằm trong bốn mặt tối đa. (b) Đa diện lồi sau khi hàng $x + z \le 1$ trở thành $x + z \le 3/5$: đỉnh chóp được thay bằng một cạnh ngắn, vẽ đậm, và mỗi đỉnh nằm trong ba mặt tối đa. Các nhãn cho vế phải $h$ của hàng $x + z \le h$.
:::

Trong mục này, $P = \{ x : \langle u_i, x \rangle \le h_i, \ i = 1, \dots, m \}$ là một đa diện lồi có điểm trong, với một hàng cho mỗi mặt tối đa. Với $t \in \mathbb{R}^m$, đặt $P(t) = \{ x : \langle u_i, x \rangle \le h_i + t_i \}$, và gọi $I_t(x)$ là tập tích cực của $x$ trong $P(t)$. Ta ký hiệu nón nhỏ nhất của $\mathcal{N}(P)$ chứa $u$ là $C_P(u) = N(P, F(P, u))$. Vì $F(P, u) = \operatorname{conv}\{ v \in \operatorname{vert} P : u \in N(P, v) \}$, định nghĩa @eq:pltp-normal-cone-face cho
$$ C_P(u) = \bigcap \{ N(P, v) : v \in \operatorname{vert} P, \ u \in N(P, v) \} . $$ {#eq:pltp-least-cone}

::: lemma lem:pltp-moving (Dịch chuyển nhỏ làm mịn quạt) {lean="none: Mathlib không có quạt pháp tuyến"}
Có một $\delta > 0$ có tính chất sau. Nếu $t$ thỏa mãn $|t_i| < \delta$ với mọi $i$, thì:

1. tập $P(t)$ là một đa diện lồi có điểm trong;
2. với mỗi đỉnh $w$ của $P(t)$, có một đỉnh $v$ của $P$ sao cho $I_t(w) \subseteq I(v)$, và khi đó $N(P(t), w) \subseteq N(P, v)$;
3. ta có $C_{P(t)}(u) \subseteq C_P(u)$ với mọi $u \in \mathbb{R}^n$.
:::

::: proof

1. Cho $x_0 \in \operatorname{int} P$. Mọi hàng thỏa mãn với dấu ngặt tại $x_0$, nên điều này vẫn đúng trong $P(t)$ khi $t$ nhỏ. Giả sử $P(t)$ không bị chặn, tức là có các điểm $x_k$ của nó sao cho $|x_k| \to \infty$. Một dãy con của $x_k / |x_k|$ hội tụ tới một vectơ đơn vị $y$, và $\langle u_i, y \rangle \le 0$ với mọi $i$. Khi đó $x_0 + s y \in P$ với mọi $s \ge 0$, và điều này sai.
2. Cho $J$ là một tập gồm $n$ hàng sao cho các $u_j$ độc lập. Ta gọi $x_J(t)$ là nghiệm của hệ $\langle u_j, x \rangle = h_j + t_j$, $j \in J$. Theo @cor:cramer, nghiệm này phụ thuộc liên tục vào $t$. Chỉ có hữu hạn tập $J$. Vậy khi $t$ nhỏ, một hàng sai ngặt tại $x_J(0)$ thì sai tại $x_J(t)$, và một hàng đúng ngặt tại $x_J(0)$ thì đúng ngặt tại $x_J(t)$. Bây giờ cho $w$ là một đỉnh của $P(t)$. Theo phép thử hạng, $I_t(w)$ chứa một tập $J$ như vậy, và $w = x_J(t)$. Vậy $v = x_J(0)$ nằm trong $P$ và $J \subseteq I(v)$, nên $v$ là một đỉnh, và $I_t(w) \subseteq I(v)$. Khẳng định về các nón suy ra từ @lem:pltp-normal-cone.
3. Cho $v$ là một đỉnh của $P$ và $u \in \operatorname{int} N(P, v)$. Nếu $v' \in F(P, u)$ và $v' \ne v$, thì $u + s(v' - v) \in N(P, v)$ với $s > 0$ đủ nhỏ, nên $\langle v - v', u \rangle \ge s |v' - v|^2 > 0$, và điều này sai. Vậy $F(P, u) = \{v\}$. Theo @prop:pltp-fan, các nón $N(P(t), w)$ phủ $\mathbb{R}^n$, nên $u \in N(P(t), w)$ với một $w$ nào đó, và theo phần 2, có một đỉnh $v'$ sao cho $u \in N(P, v')$, tức là $v' \in F(P, u)$. Vậy $v' = v$. Do đó $\operatorname{int} N(P, v)$ nằm trong hợp của những nón đóng $N(P(t), w)$ mà nằm trong $N(P, v)$, nên hợp đó bằng $N(P, v)$. Bây giờ cho $u \in N(P, v)$. Khi đó $u \in N(P(t), w) \subseteq N(P, v)$ với một $w$ nào đó, và $C_{P(t)}(u) \subseteq N(P(t), w)$ theo @eq:pltp-least-cone. Điều này đúng với mỗi $v$ có $u \in N(P, v)$, nên áp dụng @eq:pltp-least-cone cho $P$, ta được khẳng định.
:::

Trong phần 3, ta đã dùng sự kiện $N(P, v)$ là bao đóng của phần trong của nó. Nón này có điểm trong theo @prop:pltp-fan, phần 3, và @prop:cvxh-relative-interior. Nếu $B(u_0, r) \subseteq N(P, v)$ và $u \in N(P, v)$, thì $(1 - s)u + s B(u_0, r) \subseteq N(P, v)$ với $0 < s \le 1$, nên $u$ là một giới hạn của các điểm trong.

::: proposition prop:pltp-simple-stable (Đa diện đơn giữ nguyên quạt) {lean="none: Mathlib không có quạt pháp tuyến"}
Cho $P$ là một đa diện đơn. Có một $\delta > 0$ sao cho khi $|t_i| < \delta$, đa diện lồi $P(t)$ là đa diện đơn, $\mathcal{N}(P(t)) = \mathcal{N}(P)$, và mỗi hàng $i$ cho một mặt tối đa của $P(t)$ có pháp tuyến ngoài $u_i$.
:::

::: proof
Lấy $\delta$ như trong @lem:pltp-moving, nên $P(t)$ vẫn bị chặn. Tại một đỉnh $v$ của $P$ có đúng $n$ hàng tích cực, nên khi $t$ nhỏ, điểm $x_{I(v)}(t)$ thỏa mãn mọi hàng và là một đỉnh của $P(t)$. Theo bổ đề, mỗi đỉnh $w$ của $P(t)$ thỏa mãn $I_t(w) \subseteq I(v)$ với một đỉnh $v$ nào đó, và $I_t(w)$ có ít nhất $n$ hàng, nên $I_t(w) = I(v)$ và $N(P(t), w) = N(P, v)$. Vậy các nón của các đỉnh trùng nhau, và @eq:pltp-least-cone cho $C_{P(t)}(u) = C_P(u)$ với mọi $u$. Vì mỗi mặt khác rỗng có dạng $F(P, u)$, hai quạt bằng nhau. Theo @lem:pltp-simple-fan, $P(t)$ là đa diện đơn. Tia $\operatorname{pos}\{u_i\}$ là một nón của quạt, nên theo @prop:pltp-fan, phần 3, nó bằng $N(P(t), G)$ với một mặt $G$ có số chiều $n - 1$. Khi đó $G = F(P(t), u_i)$, và theo @thm:pltp-facets, phần 2, hàng của nó có một pháp tuyến song song với $u_i$. Các hàng khác nhau của $P$ có các pháp tuyến không song song, nên hàng này là hàng $i$.
:::

## Một nhiễu chung

::: theorem thm:pltp-common-perturbation (Nhiễu chung) {lean="none: Mathlib không có quạt pháp tuyến"}
Cho $P_1, \dots, P_k$ là các đa diện lồi khác rỗng trong $\mathbb{R}^n$. Tồn tại một đa diện đơn $Q$ có điểm trong sao cho với mỗi $\varepsilon > 0$, các đa diện lồi $P_1 + \varepsilon Q, \dots, P_k + \varepsilon Q$ là đa diện đơn và đẳng cấu mạnh với $Q$. Ngoài ra $d_H(P_i + \varepsilon Q, P_i) \le \varepsilon \max_{|u| = 1} |h_Q(u)|$, và số này dần tới $0$ khi $\varepsilon \to 0$.
:::

::: proof

1. Đặt $P = P_1 + \dots + P_k$, và cộng thêm một đơn hình có điểm trong nếu $P$ không có điểm trong.
2. Khi đó theo @prop:pltp-sum, $C_P(u) \subseteq C_{P_i}(u)$ với mọi $i$ và $u$.
3. Dịch chuyển các vế phải của các hàng ứng với các mặt tối đa của $P$ dọc theo một đường cong tổng quát; ta được một đa diện đơn $Q$ sao cho $C_Q \subseteq C_P$.
4. Khi đó theo @prop:pltp-sum, $P_i + \varepsilon Q$ có quạt của $Q$.

*Bước 1 và bước 2.* Tổng $P$ là một đa diện lồi (@cor:pltp-operations). Nếu $\operatorname{int} P = \varnothing$, gọi $S$ là một đơn hình có điểm trong và thay $P$ bằng $P + S$. Tổng với một tập có điểm trong thì có điểm trong. Theo @prop:pltp-sum, phần 3, áp dụng $k - 1$ hoặc $k$ lần, $C_P(u)$ là giao của các nón $C_{P_i}(u)$ và có thể cả $C_S(u)$, nên $C_P(u) \subseteq C_{P_i}(u)$.

*Bước 3.* Viết $P$ bằng các hàng của các mặt tối đa của nó, và dùng $P(t)$ như ở trên, trong đó $t(s) = (s, s^2, \dots, s^m)$. Giả sử một đỉnh $w$ của $P(t(s))$ có $n + 1$ hàng tích cực $J \cup \{i\}$, với $J$ như trong chứng minh của @lem:pltp-moving. Khi đó $w = x_J(t(s))$ và
$$ \langle u_i, x_J(t(s)) \rangle - h_i - s^i = 0 . $$ {#eq:pltp-general}
Theo @cor:cramer, $x_J(t)$ là hàm afin của $t$ và không phụ thuộc vào $t_i$, vì $i \notin J$. Vậy vế trái của @eq:pltp-general là một đa thức theo $s$ có hệ số của $s^i$ bằng $-1$, nên nó có hữu hạn nghiệm. Chỉ có hữu hạn cặp $(J, i)$. Vậy ta có thể chọn $s$ sao cho $0 < s < \min(\delta, 1)$ và $s$ không là nghiệm nào trong số đó, trong đó $\delta$ lấy từ @lem:pltp-moving. Khi đó $|s^i| < \delta$ với mỗi $i$. Đặt $Q = P(t(s))$. Mỗi đỉnh của $Q$ có đúng $n$ hàng tích cực, và mỗi mặt tối đa đến từ một hàng (@thm:pltp-facets), nên mỗi đỉnh nằm trong không quá $n$ mặt tối đa. Theo phép thử hạng, đỉnh đó nằm trong ít nhất $n$ mặt tối đa, nên $Q$ là đa diện đơn. Theo @lem:pltp-moving, $Q$ có điểm trong và $C_Q(u) \subseteq C_P(u)$.

*Bước 4.* Cho $\varepsilon > 0$. Quạt của $\varepsilon Q$ là quạt của $Q$. Theo @prop:pltp-sum, phần 3, và bước 2, $C_{P_i + \varepsilon Q}(u) = C_{P_i}(u) \cap C_Q(u) = C_Q(u)$. Vậy $\mathcal{N}(P_i + \varepsilon Q) = \mathcal{N}(Q)$, và theo @lem:pltp-simple-fan, quạt này là quạt đơn hình. Đa diện lồi $P_i + \varepsilon Q$ có điểm trong, nên theo cùng bổ đề đó, nó là đa diện đơn. Theo @prop:pltp-strong-fan, nó đẳng cấu mạnh với $Q$. Cuối cùng, @prop:cbod-support-rules cho $h_{P_i + \varepsilon Q} - h_{P_i} = \varepsilon h_Q$, và @prop:cbod-metric cho cận của $d_H$.
:::

Cùng một $Q$ dùng được cho mọi $\varepsilon > 0$ cùng lúc, vì quạt của $P_i + \varepsilon Q$ không phụ thuộc vào $\varepsilon$. Chương 7 dùng điều này để đi từ các đa diện đơn tới mọi đa diện lồi.

::: check chk:pltp-moving

1. Vì sao hình chóp đáy vuông không phải là đa diện đơn, và phép thử hạng nói gì tại đỉnh chóp của nó?
2. Cho $P = [-1, 1]^2$ với các hàng $\pm x_1 \le 1$, $\pm x_2 \le 1$. Với những $t \in \mathbb{R}^4$ nào thì $P(t)$ là một hình chữ nhật có cùng quạt?
3. Trong bước 3, vì sao đa thức của @eq:pltp-general không thể bằng $0$ với mọi $s$?
:::
