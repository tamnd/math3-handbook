---
title: "Đa diện cyclic"
source: content/G26-convex-geometry/04-face-numbers/07-fltc-cyclic.md
source_hash: "42952de6"
translator: agent
reviewed_by: ""
---

## Các điểm trên đường cong mômen

Lấy $7$ điểm $v_i = (i, i^2, i^3, i^4)$ với $i = 1, \dots, 7$ trong $\mathbb{R}^4$, và cho $P$ là bao lồi của chúng. Chương trình của chúng tôi tìm được $f(P) = (7, 21, 28, 14)$. Vậy mỗi cặp điểm sinh ra một cạnh. Cả $14$ mặt tối đa đều là tứ diện, và các tập chỉ số của chúng là các tập $\{i, i + 1, j, j + 1\}$ gồm hai cặp kề nhau rời nhau trên một vòng tròn mang các số $1, \dots, 7$, như trong @fig:fltc-gale. Mục này chứng minh cả hai sự kiện với mọi $n$ và $d$.

::: figure fig:fltc-gale {fig=g26-fltc-gale width=0.95}
Tất cả $14$ mặt tối đa của đa diện cyclic có $7$ đỉnh trong số chiều $4$. Trong mỗi hình nhỏ, các số $1, \dots, 7$ nằm trên một vòng tròn, và hai liên kết đậm nét đánh dấu hai cặp kề nhau có hợp là một mặt tối đa.
:::

::: definition def:fltc-cyclic (Đường cong mômen và đa diện cyclic) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $d \ge 2$. **Đường cong mômen** trong $\mathbb{R}^d$ là ánh xạ $\gamma(t) = (t, t^2, \dots, t^d)$. Với $n \ge d + 1$ số thực $t_1 < t_2 < \dots < t_n$, đa diện lồi $\operatorname{conv}\{ \gamma(t_1), \dots, \gamma(t_n) \}$ là một **đa diện cyclic**.
:::

Trong mục này, $P$ là một đa diện lồi như vậy và $v_i = \gamma(t_i)$. Một đa thức $p(t) = c_0 + c_1 t + \dots + c_d t^d$ có bậc nhiều nhất là $d$ viết được thành $p(t) = c_0 + \langle c, \gamma(t) \rangle$ với $c = (c_1, \dots, c_d)$. Vậy $p$ cho hàm afin $x \mapsto c_0 + \langle c, x \rangle$, và $p(t_i)$ là giá trị của hàm này tại $v_i$. @fig:fltc-moment minh họa điều này với $d = 3$.

::: figure fig:fltc-moment {fig=g26-fltc-moment width=0.7}
Đường cong mômen $\gamma(t) = (t, t^2, t^3)$ với $-1.3 \le t \le 1.8$, vẽ qua một phép chiếu, và mặt phẳng $\tfrac{3}{4} - \tfrac{5}{4} x_1 - x_2 + x_3 = 0$. Mặt phẳng cắt đường cong tại $t = -1$, $0.5$ và $1.5$, là các nghiệm của $p(t) = (t + 1)(t - 0.5)(t - 1.5)$. Các phần của đường cong có $p > 0$ được vẽ liền nét, và các phần có $p < 0$ được vẽ nét đứt.
:::

Mỗi $d + 1$ điểm $\gamma(s_0), \dots, \gamma(s_d)$ với các $s_j$ đôi một khác nhau đều độc lập afin. Thật vậy, theo @prop:lsq-vandermonde, ma trận vuông có các hàng $(1, s_j, s_j^2, \dots, s_j^d)$ có các cột độc lập tuyến tính. Vậy ma trận đó khả nghịch, và các hàng $(1, \gamma(s_j))$ của nó độc lập tuyến tính, nghĩa là các điểm độc lập afin. Vậy $\dim P = d$, và một siêu phẳng chứa nhiều nhất $d$ điểm trong các điểm $v_i$.

## Điều kiện chẵn Gale

::: theorem thm:fltc-gale (Điều kiện chẵn Gale) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P = \operatorname{conv}\{ v_1, \dots, v_n \}$ là một đa diện cyclic trong $\mathbb{R}^d$ như trên. Khi đó $P$ là đa diện đơn hình. Một tập $S \subseteq \{1, \dots, n\}$ với $|S| = d$ là tập đỉnh của một mặt tối đa $\operatorname{conv}\{ v_k : k \in S \}$ khi và chỉ khi **điều kiện chẵn Gale** đúng. Điều kiện này nói rằng với mọi $i < j$ nằm ngoài $S$, số các $k \in S$ với $i < k < j$ là số chẵn. Mỗi mặt tối đa đều có được theo cách này.
:::

::: proof
Cho $F$ là một mặt tối đa. Theo @prop:pltp-faces, phần 4, $F$ là bao lồi của các điểm $v_i$ nằm trong $F$, và các điểm này nằm trong siêu phẳng $\operatorname{aff} F$. Vậy có nhiều nhất $d$ điểm như vậy nằm trong $F$. Chúng phải sinh ra một không gian có số chiều $d - 1$, nên có đúng $d$ điểm và chúng độc lập afin. Vậy $F$ là một đơn hình, và $P$ là đa diện đơn hình.

Với $|S| = d$, đặt $p_S(t) = \prod_{k \in S} (t - t_k) = c_0 + \langle c, \gamma(t) \rangle$, với $c \ne 0$ vì $c_d = 1$. Hàm afin $\phi_S(x) = c_0 + \langle c, x \rangle$ bằng $0$ tại $v_k$ với $k \in S$ và khác $0$ tại các $v_i$ còn lại, vì $p_S$ không có nghiệm nào khác. Với $i \notin S$, thừa số $t_i - t_k$ âm khi và chỉ khi $k > i$, nên dấu của $\phi_S(v_i)$ là $(-1)^{N(i)}$ với $N(i) = |\{ k \in S : k > i \}|$. Với $i < j$ nằm ngoài $S$, hiệu $N(i) - N(j)$ là số các $k \in S$ với $i < k < j$. Vậy điều kiện Gale được thỏa mãn khi và chỉ khi $\phi_S$ có cùng một dấu $\sigma$ tại mọi $v_i$ với $i \notin S$.

Nếu điều kiện đúng, thì $\langle -\sigma c, v_i \rangle = \sigma c_0 - \sigma \phi_S(v_i) \le \sigma c_0$, và dấu bằng xảy ra khi và chỉ khi $i \in S$. Vì $P = \operatorname{conv}\{ v_i \}$, @prop:pltp-faces, phần 4, cho $F(P, -\sigma c) = \operatorname{conv}\{ v_k : k \in S \}$. Mặt này có $d$ đỉnh độc lập afin, nên nó là một mặt tối đa. Ngược lại, cho $F$ là một mặt tối đa với tập đỉnh $\{ v_k : k \in S \}$, và $F = F(P, u)$ với $u \ne 0$. Siêu phẳng $\{ x : \langle u, x \rangle = h_P(u) \}$ và tập các không điểm của $\phi_S$ đều là bao afin của $d$ điểm độc lập $v_k$, $k \in S$. Vậy $\langle u, x \rangle - h_P(u) = \lambda \phi_S(x)$ với một $\lambda \ne 0$ nào đó. Vế trái không lớn hơn $0$ tại mỗi $v_i$, nên $\phi_S$ có cùng một dấu tại mọi $v_i$ với $i \notin S$, và điều kiện Gale đúng.
:::

Theo @thm:pltp-facets, phần 3, mỗi mặt thực sự là giao của các mặt tối đa chứa nó. Vậy dàn các mặt chỉ phụ thuộc vào $n$ và $d$, không phụ thuộc vào các số $t_i$, và ta viết $C(n, d)$ cho đa diện cyclic có $n$ đỉnh trong số chiều $d$. Định lý cũng cho thấy mỗi $v_i$ là một đỉnh, vì mỗi $i$ thuộc một tập $S$ thỏa mãn điều kiện.

Với $C(6, 3)$, điều kiện cho $8$ mặt tối đa $123$, $126$, $134$, $145$, $156$, $236$, $346$ và $456$, trong đó $134$ nghĩa là $\{1, 3, 4\}$. Cho $d$ chẵn. Các khối phần tử liên tiếp của $S$ nằm giữa hai phần tử ngoài $S$ có độ dài chẵn. Khi đó khối đầu và khối cuối của $S$ có cùng tính chẵn lẻ, vì $|S|$ chẵn, và nếu cả hai đều lẻ thì chúng nối thành một khối đi qua $n$ và $1$. Vậy $S$ là một mặt tối đa khi và chỉ khi nó là hợp của $d/2$ cặp kề nhau rời nhau $\{i, i + 1\}$ trên một vòng tròn, với $n + 1$ được đọc là $1$. Với $d = 4$, có $n(n - 3)/2$ tập như vậy: chọn một cặp theo $n$ cách và một cặp thứ hai rời cặp đó theo $n - 3$ cách, và mỗi tập được đếm hai lần.

## Đa diện láng giềng (neighborly)

::: proposition prop:fltc-neighborly (Đa diện cyclic là đa diện láng giềng) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện cyclic có $n$ đỉnh trong $\mathbb{R}^d$, và $1 \le k \le d/2$. Với mỗi tập $S$ gồm $k$ đỉnh, $\operatorname{conv} S$ là một mặt của $P$ có số chiều $k - 1$. Vậy $f_{k-1}(C(n, d)) = \binom{n}{k}$.
:::

::: proof
Cho $S = \{ v_i : i \in J \}$ với $|J| = k$, và $q(t) = \prod_{i \in J} (t - t_i)^2 = c_0 + \langle c, \gamma(t) \rangle$. Điều này làm được vì $\deg q = 2k \le d$. Khi đó $q(t_i) = 0$ với $i \in J$ và $q(t_i) > 0$ với $i \notin J$. Vậy $\langle -c, v_i \rangle \le c_0$, dấu bằng xảy ra khi và chỉ khi $i \in J$, và theo @prop:pltp-faces, phần 4, $F(P, -c) = \operatorname{conv} S$. Có $k \le d + 1$ điểm này và chúng độc lập afin, nên mặt đó có số chiều $k - 1$. Hai tập $S$ khác nhau cho hai mặt khác nhau, vì một mặt chỉ có một tập đỉnh. Ngược lại, theo @thm:fltc-gale, $P$ là đa diện đơn hình, nên mỗi mặt có số chiều $k - 1$ là một đơn hình có $k$ đỉnh, và nó là $\operatorname{conv} S$ với $S$ là tập đỉnh của nó.
:::

Với $d = 4$, kết quả này cho toàn bộ $f(C(n, 4))$. Ở đây $f_0 = n$, $f_1 = \binom{n}{2}$ và $f_3 = n(n - 3)/2$. Mỗi mặt tối đa là một tứ diện có $4$ tam giác, và mỗi tam giác là một gờ nằm trong hai mặt tối đa (@prop:pltp-ridge), nên $f_2 = 2 f_3$. Với $n = 6, 7, 8$, ta được $(6, 15, 18, 9)$, $(7, 21, 28, 14)$ và $(8, 28, 40, 20)$, và chương trình của chúng tôi tìm được đúng các vectơ đó từ các tọa độ. Hệ thức Euler đúng: $n - \binom{n}{2} + n(n - 3)/2 = 0$. Theo @sec:fltc-h-vector, h-vectơ của $C(7, 4)$ là $(1, 3, 6, 3, 1)$.

::: check chk:fltc-cyclic

1. Tập $\{1, 2, 4, 5\}$ có phải là tập đỉnh của một mặt tối đa của $C(7, 4)$ không? Tập $\{1, 3, 4, 6\}$ thì sao?
2. Đa diện $C(10, 4)$ có bao nhiêu mặt tối đa?
3. Vì sao $[v_2, v_9]$ là một cạnh của đa diện cyclic có $9$ đỉnh trong $\mathbb{R}^4$?
:::
