---
title: "Đa diện lồi trong không gian"
source: content/G26-convex-geometry/04-face-numbers/06-fltc-steinitz.md
source_hash: "b84b6f98"
translator: agent
reviewed_by: ""
---

## Ba bất đẳng thức

Hình lăng trụ tam giác có $V = 6$ đỉnh, $E = 9$ cạnh và $F = 5$ mặt tối đa. Hệ thức Euler với $d = 3$ nói rằng $V - E + F = 2$, và ở đây $6 - 9 + 5 = 2$. Mỗi mặt tối đa có ít nhất $3$ cạnh và mỗi cạnh nằm trong $2$ mặt tối đa, nên $2E \ge 3F$. Mỗi đỉnh nằm trên ít nhất $3$ cạnh, nên $2E \ge 3V$, và ở đây $18 \ge 18$. Một đa diện lồi có số chiều $3$ không thể có $E = 7$. Thật vậy, khi đó $V + F = 9$, nhưng $3V \le 14$ và $3F \le 14$ cho $V, F \le 4$. Mục này chứng minh rằng ba điều kiện này là tất cả các điều kiện. @fig:fltc-region cho thấy miền mà chúng xác định.

Do $V - E + F = 2$, bất đẳng thức $2E \ge 3F$ tương đương với $F \le 2V - 4$, và $2E \ge 3V$ tương đương với $V \le 2F - 4$. Gộp lại, chúng cho $V \le 2(2V - 4) - 4$, nên $V \ge 4$, và tương tự $F \ge 4$.

## Đặt một hình chóp lên một mặt tối đa

Trong tiểu mục này, $P \subseteq \mathbb{R}^d$ là một đa diện lồi có số chiều $d \ge 2$ với $0 \in \operatorname{int} P$, viết dưới dạng $P = \{ x : \langle a_i, x \rangle \le 1, \ i = 1, \dots, m \}$ với một hàng cho mỗi mặt tối đa $F_i$, như trong Mục 4.3. Cho $T = F_1$ và $y \in \operatorname{relint} T$. Khi đó theo @prop:pltp-faces, phần 2, $I(y) = I(T) = \{1\}$, nên $\langle a_i, y \rangle < 1$ với $i \ne 1$. Do đó có một $\varepsilon > 0$ với $(1 + \varepsilon) \langle a_i, y \rangle < 1$ với mọi $i \ne 1$. Đặt $p = (1 + \varepsilon) y$ và $P' = \operatorname{conv}(P \cup \{p\})$.

::: lemma lem:fltc-stacking (Một hình chóp trên một mặt tối đa) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$, $T$, $y$, $\varepsilon$ và $p$ như trên. Các mặt của $P'$ là các mặt của $P$ khác $T$ và $P$, điểm $\{p\}$, các tập $\operatorname{conv}(H \cup \{p\})$ với $H$ là mặt thực sự khác rỗng của $T$, và $P'$. Mặt $\operatorname{conv}(H \cup \{p\})$ có số chiều $\dim H + 1$.
:::

::: proof
Kế hoạch:

1. Viết mỗi điểm của $P'$ dưới dạng $(1 - \lambda) x + \lambda p$ với $x \in P$.
2. So sánh $h_P(w)$ với $\langle p, w \rangle$ để tìm $F(P', w)$.
3. Tìm những mặt nào của $P$ xuất hiện trong mỗi trường hợp.

Theo @prop:cvxh-combinations, một điểm của $P'$ là một tổ hợp lồi của $p$ và các điểm của $P$. Các điểm của $P$ gộp lại thành một điểm $x \in P$, vì $P$ lồi. Vậy mỗi điểm của $P'$ có dạng $x' = (1 - \lambda) x + \lambda p$ với $x \in P$ và $0 \le \lambda \le 1$. Khi đó $\langle w, x' \rangle \le \max(h_P(w), \langle p, w \rangle)$. Với $w = 0$ ta được $F(P', 0) = P'$. Với $w \ne 0$, mặt $F(P, w)$ khác $P$, vì $0 \in \operatorname{int} P$, và có ba trường hợp.

1. Nếu $h_P(w) > \langle p, w \rangle$, thì dấu bằng chỉ xảy ra khi $\lambda = 0$ và $x \in F(P, w)$. Vậy $F(P', w) = F(P, w)$.
2. Nếu $h_P(w) < \langle p, w \rangle$, thì $F(P', w) = \{p\}$. Điều này xảy ra với $w = a_1$, vì $h_P(a_1) = 1 < 1 + \varepsilon$.
3. Nếu $h_P(w) = \langle p, w \rangle$, thì $F(P', w) = \operatorname{conv}(H \cup \{p\})$ với $H = F(P, w)$.

Mặt $T$ không xuất hiện trong trường hợp 1. Thật vậy, $y$ nằm trên đoạn mở từ $0$ tới $p$, và $0 \in \operatorname{int} P$. Nếu $\langle w, \cdot \rangle$ đạt giá trị lớn nhất trên $P'$ tại $y$, thì hàm này là hằng trên đoạn đó, nên $p$ cũng nằm trong mặt.

Cho $G$ là một mặt thực sự khác rỗng của $P$ khác $T$, và $w = \sum_{i \in I(G)} \mu_i a_i$ với mọi $\mu_i > 0$. Với $x \in P$ ta có $\langle w, x \rangle \le \sum_i \mu_i$, và dấu bằng xảy ra khi và chỉ khi $x \in P_{I(G)} = G$. Vậy $F(P, w) = G$ và $h_P(w) = \sum_i \mu_i$. Ngoài ra
$$ h_P(w) - \langle p, w \rangle = \sum_{i \in I(G), \, i \ne 1} \mu_i \bigl(1 - (1 + \varepsilon) \langle a_i, y \rangle\bigr) - [1 \in I(G)] \, \varepsilon \mu_1 . $$
Ở đây $[1 \in I(G)]$ bằng $1$ nếu $1 \in I(G)$ và bằng $0$ trong trường hợp ngược lại. Mỗi số hạng của tổng đều dương. Nếu $1 \notin I(G)$, thì $G$ xuất hiện trong trường hợp 1. Nếu $1 \in I(G)$, thì $G \subsetneq T$, và $I(G)$ có một phần tử khác $1$. Một $\mu_1$ nhỏ cho trường hợp 1, và giá trị của $\mu_1$ làm cho hiệu bằng $0$ cho trường hợp 3 với $H = G$.

Còn phải chứng minh rằng mỗi $H$ trong trường hợp 3 là một mặt thực sự khác rỗng của $T$. Đặt $c = h_P(w) = \langle p, w \rangle$. Khi đó $c > 0$, vì $0 \in \operatorname{int} P$ và $w \ne 0$, nên $\langle w, y \rangle = c/(1 + \varepsilon) < c$ và $y \notin H$. Giả sử có $x \in H$ với $\langle a_1, x \rangle < 1$. Vì $\langle a_1, p \rangle > 1$, đoạn mở từ $x$ tới $p$ có một điểm $q$ với $\langle a_1, q \rangle = 1$, và $\langle a_i, q \rangle < 1$ với $i \ne 1$. Vậy $q \in P$, $I(q) = \{1\} = I(T)$, và $\langle w, q \rangle = c$, nên $q \in H$. Theo @prop:pltp-faces, phần 2, $I(H) \subseteq I(q) = \{1\}$ và $H = P_{I(H)} \supseteq T \ni y$, điều này sai. Vậy $H \subseteq T$, và $H \ne T$ vì $y \notin H$. Theo @lem:fltc-faces-of-face, $H$ là một mặt của $T$.

Cuối cùng, $\langle a_1, p \rangle \ne 1$, nên $p \notin \operatorname{aff} T \supseteq \operatorname{aff} H$, và $\dim \operatorname{conv}(H \cup \{p\}) = \dim H + 1$.
:::

Với $d = 3$ và một tam giác $T$, bước này bỏ $T$ đi và thêm đỉnh $p$, $3$ cạnh từ $p$ tới các đỉnh của $T$, và $3$ tam giác. Vậy $(V, E, F)$ trở thành $(V + 1, E + 3, F + 2)$, và đa diện lồi mới lại có một mặt tam giác.

## Mọi bộ ba

::: theorem thm:fltc-three-vectors (Số các mặt trong số chiều 3) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Các số nguyên $V, E, F$ là số đỉnh, số cạnh và số mặt tối đa của một đa diện lồi có số chiều $3$ khi và chỉ khi
$$ V - E + F = 2, \qquad 2E \ge 3F, \qquad 2E \ge 3V. $$
:::

::: proof
Cho $P$ là một đa diện lồi có số chiều $3$. Theo @thm:fltc-euler, $V - E + F = 1 - (-1)^3 = 2$. Mỗi mặt tối đa là một đa giác. Một đa giác có ít nhất $3$ đỉnh, vì các đỉnh của nó sinh ra một mặt phẳng, và theo @thm:fltc-euler với $d = 2$, nó có số cạnh bằng số đỉnh. Mỗi cạnh là một gờ, nên theo @prop:pltp-ridge, nó nằm trong đúng hai mặt tối đa. Hãy đếm các cặp (cạnh, mặt tối đa) mà cạnh nằm trong mặt tối đa: có $2E$ cặp như vậy, và có ít nhất $3F$ cặp. Bây giờ tịnh tiến $P$ sao cho $0 \in \operatorname{int} P$. Theo @prop:pltp-polar-faces, đa diện cực $P^\circ$ có $F$ đỉnh, $E$ cạnh và $V$ mặt tối đa, nên cách đếm đó cho $2E \ge 3V$.

Ngược lại, cho các số nguyên $V, E, F$ thỏa mãn ba điều kiện. Trước hết xét $V \le F$, và đặt $m = 2V - F - 1$. Khi đó $m \ge 3$, vì $F \le 2V - 4$. Theo @lem:fltc-pyramid-prism, hình chóp trên một đa giác có $m$ đỉnh có $m + 1$ đỉnh, $2m$ cạnh và $m + 1$ mặt tối đa, và $m$ mặt tối đa của nó là tam giác. Theo @lem:fltc-stacking, ta đặt một hình chóp lên một tam giác $F - V$ lần, với một phép tịnh tiến trước mỗi bước. Kết quả có
$$ m + 1 + (F - V) = V \text{ đỉnh}, \qquad m + 1 + 2(F - V) = F \text{ mặt tối đa}, $$
và có $E$ cạnh theo hệ thức Euler. Nếu $V > F$, thì bộ ba $(F, E, V)$ thỏa mãn các điều kiện với $F < V$. Lấy một đa diện lồi có bộ ba này và có $0$ nằm trong phần trong của nó. Theo @prop:pltp-polar-faces, đa diện cực của nó có bộ ba $(V, E, F)$.
:::

Hình chóp đáy vuông là trường hợp $V = F = 5$, với $m = 4$ và không có bước nào. Với $(5, 9, 6)$ ta được $m = 3$: một hình chóp đặt lên một mặt tối đa của tứ diện cho song chóp trên một tam giác. Đa diện cực của nó là hình lăng trụ tam giác, với $(6, 9, 5)$. Chương trình của chúng tôi dựng các bộ ba với $V, F \le 40$ theo cách này, tìm được tất cả $685$ bộ ba của miền đó, và không tìm thấy bộ ba nào có $E = 7$.

Một đa diện lồi có số chiều $3$ có *kiểu đều* $(p, q)$ nếu mỗi mặt tối đa có $p$ cạnh và mỗi đỉnh nằm trên $q$ cạnh. Khi đó $pF = 2E = qV$, và hệ thức Euler cho $2E/q - E + 2E/p = 2$, tức là
$$ \frac{1}{p} + \frac{1}{q} = \frac{1}{2} + \frac{1}{E} > \frac{1}{2}. $$
Ở đây $p, q \ge 3$. Nếu $p, q \ge 4$, thì vế trái không lớn hơn $1/2$, nên một trong hai số bằng $3$ và số kia không lớn hơn $5$. Các nghiệm là $(3, 3)$, $(3, 4)$, $(4, 3)$, $(3, 5)$ và $(5, 3)$, với $E = 6, 12, 12, 30, 30$. Đây là các kiểu của tứ diện, khối bát diện, hình lập phương, khối hai mươi mặt và khối mười hai mặt trong Mục 4.1. Vậy có nhiều nhất năm kiểu đều.

## Định lý Steinitz

Các đỉnh và các cạnh của một đa diện lồi $P$ tạo thành một đồ thị: các nút của nó là các đỉnh, và hai nút được liên kết nếu chúng là hai đầu của một cạnh. Mục 4.9 nghiên cứu đồ thị này. Một đồ thị là *phẳng* nếu ta có thể vẽ nó trong mặt phẳng sao cho không có hai liên kết nào cắt nhau. Đồ thị là *$3$-liên thông* nếu nó có ít nhất $4$ nút và vẫn liên thông sau khi bỏ đi hai nút bất kỳ cùng các liên kết của chúng.

::: theorem thm:fltc-steinitz (Định lý Steinitz) {lean="none: định lý này được phát biểu ở đây mà không chứng minh"}
Một đồ thị là đồ thị của một đa diện lồi có số chiều $3$ khi và chỉ khi nó phẳng và $3$-liên thông.
:::

Ta không chứng minh định lý này ở đây. Đó là Định lý 15.1.3 trong [@henkrichtergebertziegler2017], sách này dẫn Định lý 43 (Satz 43) ở trang 77 trong bài báo năm 1922 của Steinitz, và là Định lý 19.1.2 trong [@kalai2017]. Mục 4.9 chứng minh một phần: đồ thị của mỗi đa diện lồi có số chiều $d$ vẫn liên thông sau khi bỏ đi $d - 1$ đỉnh bất kỳ.

::: check chk:fltc-steinitz

1. Bộ ba nào trong các bộ ba $(7, 12, 7)$ và $(5, 7, 4)$ là số đếm của một đa diện lồi có số chiều $3$?
2. Chứng minh của @thm:fltc-three-vectors cho đa diện lồi nào ứng với $(6, 10, 6)$?
3. Một đa diện lồi có số chiều $3$ có $8$ đỉnh và $6$ mặt tối đa. Nó có bao nhiêu cạnh, và nếu mỗi mặt tối đa có $4$ cạnh thì kiểu của nó có đều không?
:::
