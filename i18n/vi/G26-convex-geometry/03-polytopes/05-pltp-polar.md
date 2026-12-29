---
title: "Phép lấy cực"
source: content/G26-convex-geometry/03-polytopes/05-pltp-polar.md
source_hash: "86a8be96"
translator: agent
reviewed_by: ""
---

## Tập cực của một đa diện lồi

Hình vuông $[-1, 1]^2$ có các hàng $\pm x_1 \le 1$ và $\pm x_2 \le 1$. Một vectơ $y$ nằm trong tập cực của nó khi và chỉ khi $\langle v, y \rangle \le 1$ với bốn đỉnh $v = (\pm 1, \pm 1)$, tức là $|y_1| + |y_2| \le 1$. Vậy tập cực của hình vuông là $\operatorname{conv}\{\pm e_1, \pm e_2\}$, bao lồi của các pháp tuyến của các hàng của nó. Bốn cạnh của hình vuông tương ứng với bốn đỉnh của tập cực, và bốn đỉnh tương ứng với bốn cạnh.

Nếu $P$ là một đa diện lồi với $0 \in \operatorname{int} P$, ta gọi $P^\circ$ là **đa diện cực** của $P$. Phần 1 của định lý tiếp theo cho thấy tên gọi này hợp lý.

::: theorem thm:pltp-polar (Tập cực của một đa diện lồi) {lean="none: Mathlib có LinearMap.polar với giá trị tuyệt đối của phép ghép cặp, không có tập cực một phía này"}
Cho $P \subseteq \mathbb{R}^n$ là một đa diện lồi với $0 \in \operatorname{int} P$.

1. Nếu $P = \operatorname{conv}\{v_1, \dots, v_k\}$, thì $P^\circ = \{ y : \langle v_j, y \rangle \le 1, \ j = 1, \dots, k \}$. Đây là một đa diện lồi và $0 \in \operatorname{int} P^\circ$.
2. Ta có $P^{\circ\circ} = P$. Tổng quát hơn, $K^{\circ\circ} = K$ với mỗi vật thể lồi $K$ thỏa mãn $0 \in K$.
3. Đa diện lồi $P$ có dạng $\{ x : \langle a_i, x \rangle \le 1, \ i = 1, \dots, m \}$, và khi đó $P^\circ = \operatorname{conv}\{a_1, \dots, a_m\}$.
:::

::: proof

1. Nếu $\langle v_j, y \rangle \le 1$ với mọi $j$, thì $\langle \sum_j \lambda_j v_j, y \rangle \le 1$ với mỗi tổ hợp lồi, nên $y \in P^\circ$. Điều ngược lại đúng vì $v_j \in P$. Chọn $r, R > 0$ sao cho $B(0, r) \subseteq P \subseteq B(0, R)$. Nếu $y \in P^\circ$ và $y \ne 0$, thì $x = r y / |y| \in P$ cho $r |y| = \langle x, y \rangle \le 1$, nên $P^\circ \subseteq B(0, 1/r)$. Nếu $|y| < 1/R$, thì $\langle x, y \rangle < 1$ với mọi $x \in P$, nên $B(0, 1/R) \subseteq P^\circ$. Vậy $P^\circ$ là một H-tập đa diện bị chặn có $0$ là điểm trong, và nó là một đa diện lồi theo @thm:pltp-main.
2. Cho $K$ là một vật thể lồi sao cho $0 \in K$. Nếu $x \in K$ và $y \in K^\circ$, thì $\langle x, y \rangle \le 1$, nên $K \subseteq K^{\circ\circ}$. Cho $z \notin K$. Theo @thm:cvxh-separation, áp dụng cho $\{z\}$ và $K$, có một $u$ sao cho $h_K(u) < \langle z, u \rangle$, và $h_K(u) \ge 0$ vì $0 \in K$. Nếu $h_K(u) > 0$, thì $y = u / h_K(u) \in K^\circ$ và $\langle z, y \rangle > 1$. Nếu $h_K(u) = 0$, thì $t u \in K^\circ$ với mọi $t > 0$, và $\langle z, t u \rangle > 1$ với $t$ đủ lớn. Trong cả hai trường hợp, $z \notin K^{\circ\circ}$.
3. Viết $P = \{ x : \langle a_i, x \rangle \le b_i \}$ theo @thm:pltp-main. Trước hết bỏ các hàng có $a_i = 0$, vì $P \ne \varnothing$ nên các hàng này thỏa mãn ở mọi nơi. Vẫn còn ít nhất một hàng, vì $P$ bị chặn. Chọn $\varepsilon > 0$ sao cho $B(0, \varepsilon) \subseteq P$. Điểm $\varepsilon a_i / |a_i|$ nằm trong $P$, nên $b_i \ge \varepsilon |a_i| > 0$, và ta chia hàng $i$ cho $b_i$. Đặt $Q = \operatorname{conv}\{a_1, \dots, a_m\}$. Theo lập luận của phần 1, $Q^\circ = P$. Nếu $0 \notin Q$, thì @thm:cvxh-separation cho một $u$ sao cho $\langle a_i, u \rangle < 0$ với mọi $i$, và khi đó $t u \in P$ với mọi $t \ge 0$, điều này sai. Vậy $0 \in Q$, và phần 2 cho $P^\circ = Q^{\circ\circ} = Q$.
:::

Theo phần 3, hình lập phương $[-1, 1]^n$, với $2n$ hàng $\pm x_i \le 1$, có tập cực là $\operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$. Đây là đa diện chữ thập của @sec:pltp-opening. Chương trình của chúng tôi tìm được các f-vectơ $(8, 12, 6)$ và $(6, 12, 8)$ khi $n = 3$, và $(16, 32, 24, 8)$ và $(8, 24, 32, 16)$ khi $n = 4$. Mỗi danh sách là danh sách kia viết theo thứ tự ngược lại, đúng như kết quả tiếp theo dự đoán.

## Các mặt của đa diện cực

Với một mặt $F$ của $P$, đặt
$$ \widehat{F} = \{ y \in P^\circ : \langle x, y \rangle = 1 \text{ với mọi } x \in F \} . $$ {#eq:pltp-dual-face}
Với một mặt $G$ của $P^\circ$, ta định nghĩa $\widehat{G} \subseteq P^{\circ\circ} = P$ theo cùng cách đó. Trong @fig:pltp-polar, hình bát giác $P = [-1, 1]^2 \cap \{ |x_1| + |x_2| \le 3/2 \}$ có đỉnh $v = (1, 1/2)$. Chỉ có hai đỉnh $(1, 0)$ và $(2/3, 2/3)$ của $P^\circ$ cho giá trị $1$ tại $v$, nên $\widehat{\{v\}}$ là cạnh nối hai đỉnh đó.

::: figure fig:pltp-polar {fig=g26-pltp-polar}
(a) Hình bát giác $P$ với đỉnh $v = (1, 1/2)$ và cạnh $F$ nằm trên đường thẳng $x_1 = 1$. (b) Đa diện cực $P^\circ = \operatorname{conv}\{(\pm 1, 0), (0, \pm 1), (\pm 2/3, \pm 2/3)\}$. Cạnh $\widehat{\{v\}}$, có nhãn $\widehat{v}$, từ $(1, 0)$ đến $(2/3, 2/3)$ ứng với $v$, và đỉnh $\widehat{F} = (1, 0)$ ứng với $F$.
:::

::: proposition prop:pltp-polar-faces (Các mặt của đa diện cực) {lean="none: Mathlib có LinearMap.polar với giá trị tuyệt đối của phép ghép cặp, không có tập cực một phía này"}
Cho $P \subseteq \mathbb{R}^n$ là một đa diện lồi với $0 \in \operatorname{int} P$. Ánh xạ $F \mapsto \widehat{F}$ là một song ánh từ tập các mặt của $P$ lên tập các mặt của $P^\circ$, có ánh xạ ngược là $G \mapsto \widehat{G}$. Nó đảo ngược quan hệ bao hàm, và $\dim \widehat{F} = n - 1 - \dim F$. Nói riêng, $\widehat{\varnothing} = P^\circ$ và $\widehat{P} = \varnothing$.
:::

::: proof
Ta chứng minh rằng $\widehat{F}$ là một mặt và $\widehat{\widehat{F}} = F$, rồi đếm số chiều dọc theo một xích các mặt.

Đặt $V = \operatorname{vert} P$. Theo @prop:pltp-faces, phần 4, $P = \operatorname{conv} V$, nên $P^\circ$ có một hàng $\langle v, y \rangle \le 1$ cho mỗi $v \in V$. Với một mặt khác rỗng $F$ ta có $F = \operatorname{conv}(V \cap F)$, nên $\widehat{F}$ là tập các điểm của $P^\circ$ tại đó các hàng với $v \in V \cap F$ thỏa mãn với dấu bằng. Theo @prop:pltp-faces, phần 1, tập này là một mặt của $P^\circ$. Ngoài ra $\widehat{\varnothing} = P^\circ$, và $\widehat{P} = \varnothing$ vì $\langle 0, y \rangle = 0$. Nếu $F \subseteq F'$, thì $\widehat{F'} \subseteq \widehat{F}$.

Tiếp theo, rõ ràng $F \subseteq \widehat{\widehat{F}}$ với mỗi $F$. Cho $F$ là một mặt thực sự khác rỗng, $F = F(P, u)$ với $u \ne 0$. Khi đó $h_P(u) > 0$, vì $0 \in \operatorname{int} P$. Điểm $y_0 = u / h_P(u)$ nằm trong $P^\circ$, và $\langle x, y_0 \rangle = 1$ khi và chỉ khi $x \in F$. Vậy $y_0 \in \widehat{F}$, và $\widehat{\widehat{F}} \subseteq \{ x \in P : \langle x, y_0 \rangle = 1 \} = F$. Với $F = P$ và $F = \varnothing$, đẳng thức suy ra từ đoạn trước, áp dụng cho $P$ và cho $P^\circ$. Theo @thm:pltp-polar, phần 2, điều tương tự đúng khi đổi vai trò của $P$ và $P^\circ$. Vậy ánh xạ này là một song ánh đảo ngược quan hệ bao hàm.

Để tính số chiều, trước hết ta dựng một xích. Cho $F$ là một mặt khác rỗng có số chiều $j$. Một mặt $G$ của $P$ với $G \subseteq H$, trong đó $H$ là một mặt, cũng là một mặt của $H$, vì $G = F(P, u)$ cho $G = F(H, u)$. Theo @thm:pltp-facets, phần 3, một mặt thực sự khác rỗng $G$ của $H$ nằm trong một mặt tối đa của $H$, và mặt tối đa này là một mặt của $P$ theo @prop:pltp-faces, phần 5. Bắt đầu với $H = P$, và thay $H$ bằng một mặt tối đa của $H$ chứa $F$ cho tới khi $H = F$. Sau đó làm như vậy bên trong $F$, với một đỉnh của $F$ thay cho $F$. Ta được các mặt $\varnothing = G_{-1} \subset G_0 \subset \dots \subset G_n = P$ sao cho $\dim G_i = i$ và $G_j = F$.

Nếu $G \subset G'$ là các mặt và $G \ne G'$, thì $\dim G < \dim G'$ theo @prop:pltp-faces, phần 3. Các mặt $\widehat{G_{-1}} \supset \widehat{G_0} \supset \dots \supset \widehat{G_n}$ là $n + 2$ mặt khác nhau của $P^\circ$, nên số chiều của chúng giảm ngặt từ một số không lớn hơn $n$ xuống một số không nhỏ hơn $-1$. Vậy $\dim \widehat{G_i} = n - 1 - i$.
:::

## Đa diện đơn và đa diện đơn hình

::: definition def:pltp-simple (Đa diện đơn và đa diện đơn hình) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi có số chiều $d \ge 1$. Nó là một **đa diện đơn** nếu mỗi đỉnh nằm trong đúng $d$ mặt tối đa. Nó là một **đa diện đơn hình** nếu mỗi mặt tối đa là một đơn hình, tức là bao lồi của $d$ điểm độc lập afin.
:::

Theo phép thử hạng của @prop:pltp-faces, phần 4, và @thm:pltp-facets, một đỉnh của một đa diện lồi có số chiều $d$ nằm trong ít nhất $d$ mặt tối đa. Hình lập phương là đa diện đơn và đa diện chữ thập là đa diện đơn hình. Hình chóp đáy vuông không thuộc loại nào: đỉnh chóp của nó nằm trong bốn mặt tối đa, và đáy của nó là một hình vuông.

::: proposition prop:pltp-simple-simplicial (Đa diện đơn và đa diện đơn hình là cực của nhau) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P \subseteq \mathbb{R}^n$ là một đa diện lồi với $0 \in \operatorname{int} P$. Khi đó $P$ là đa diện đơn khi và chỉ khi $P^\circ$ là đa diện đơn hình, và $P$ là đa diện đơn hình khi và chỉ khi $P^\circ$ là đa diện đơn.
:::

::: proof
Theo @prop:pltp-polar-faces, một đỉnh $v$ của $P$ ứng với mặt tối đa $\widehat{\{v\}}$ của $P^\circ$, và các mặt tối đa của $P$ đi qua $v$ ứng với các đỉnh của $P^\circ$ nằm trong $\widehat{\{v\}}$. Theo @prop:pltp-faces, phần 5, đây chính là các đỉnh của mặt $\widehat{\{v\}}$. Vậy $v$ nằm trong đúng $n$ mặt tối đa khi và chỉ khi mặt tối đa $\widehat{\{v\}}$ có đúng $n$ đỉnh. Một đa diện lồi có số chiều $n - 1$ là bao lồi của các đỉnh của nó, nên nó có ít nhất $n$ đỉnh, và nó là một đơn hình khi và chỉ khi nó có đúng $n$ đỉnh. Khẳng định thứ hai suy ra từ khẳng định thứ nhất, áp dụng cho $P^\circ$, vì $P^{\circ\circ} = P$.
:::

Phép lấy cực còn cho một sự kiện về các gờ mà phần còn lại của tập sách dùng tới.

::: proposition prop:pltp-ridge (Mỗi gờ nằm trong hai mặt tối đa) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi có số chiều $d \ge 1$. Mỗi gờ của $P$ nằm trong đúng hai mặt tối đa của $P$.
:::

::: proof
Như trong @sec:pltp-faces, một song ánh afin từ $\operatorname{aff} P$ lên $\mathbb{R}^d$ giữ nguyên các mặt và số chiều, và ta có thể dời một điểm của $\operatorname{int} P$ về $0$. Vậy ta có thể giả sử $d = n$ và $0 \in \operatorname{int} P$. Theo @prop:pltp-polar-faces, một gờ $R$ ứng với một mặt $\widehat{R}$ có số chiều $1$, và các mặt tối đa đi qua $R$ ứng với các đỉnh của $\widehat{R}$, như trong chứng minh trước. Một đa diện lồi có số chiều $1$ là một đoạn thẳng $[a, b]$ với $a \ne b$, và các điểm cực biên của nó chỉ là $a$ và $b$. Theo @prop:pltp-faces, phần 4, đây là các đỉnh của nó.
:::

::: check chk:pltp-polar

1. Tìm tập cực của tam giác $\operatorname{conv}\{(-1, -1), (2, -1), (-1, 2)\}$.
2. Một đa diện lồi $P$ có số chiều $4$ với $0 \in \operatorname{int} P$ có f-vectơ $(5, 10, 10, 5)$. Hãy tìm f-vectơ của $P^\circ$.
3. Hình bát giác của @fig:pltp-polar có phải là đa diện đơn không? Nó có phải là đa diện đơn hình không?
:::
