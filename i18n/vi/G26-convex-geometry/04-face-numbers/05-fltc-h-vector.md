---
title: "h-vectơ"
source: content/G26-convex-geometry/04-face-numbers/05-fltc-h-vector.md
source_hash: "de749c11"
translator: agent
reviewed_by: ""
---

## Các cạnh đi xuống

Cho $P$ là hình lăng trụ trên ngũ giác của @fig:fltc-line, với đáy dưới ở độ cao $x_3 = 0$ và đáy trên ở độ cao $x_3 = 1$. Đó là một đa diện đơn với $f = (10, 15, 7)$. Lấy hàm tuyến tính $\ell(x) = x_1 + 2 x_2 + 50 x_3$, và tại mỗi đỉnh hãy đếm các cạnh mà dọc theo chúng $\ell$ đi xuống. @fig:fltc-sweep cho thấy các số đếm này. Các số $0, 1, 2, 3$ xuất hiện lần lượt $1, 4, 4, 1$ lần. Hình lập phương với $\ell(x) = x_1 + 2x_2 + 5x_3$ cho các số đếm $1, 3, 3, 1$. Chương trình của chúng tôi tìm được đúng các số đếm đó với các hàm tuyến tính khác, và trong mỗi trường hợp, danh sách đọc từ hai đầu đều như nhau. Mục này giải thích cả hai sự kiện đó.

::: figure fig:fltc-sweep {fig=g26-fltc-sweep width=0.75}
Hình lăng trụ trên một ngũ giác, vẽ sao cho hàm $\ell(x) = x_1 + 2 x_2 + 50 x_3$ tăng theo chiều đi lên. Số tại mỗi đỉnh là số các cạnh đi xuống tại đỉnh đó. Các số $0$, $1$, $2$ và $3$ xuất hiện lần lượt $1$, $4$, $4$ và $1$ lần, nên $h = (1, 4, 4, 1)$.
:::

Trong mục này, $P \subseteq \mathbb{R}^d$ là một đa diện đơn có số chiều $d \ge 1$, với một hàng $\langle a_i, x \rangle \le b_i$ cho mỗi mặt tối đa $F_i$ (@thm:pltp-facets, phần 1). Một đỉnh $v$ nằm trong $F_i$ khi và chỉ khi hàng $i$ tích cực tại $v$.

::: lemma lem:fltc-simple-vertex (Nón tại một đỉnh đơn) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $v$ là một đỉnh của $P$. Vì $P$ là đa diện đơn, $v$ nằm trong đúng $d$ mặt tối đa, và ta đánh số các hàng sao cho $I(v) = \{1, \dots, d\}$. Các vectơ $a_1, \dots, a_d$ là một cơ sở của $\mathbb{R}^d$. Cho $w_1, \dots, w_d$ thỏa mãn $\langle a_i, w_k \rangle = -1$ với $i = k$ và $\langle a_i, w_k \rangle = 0$ với $i \ne k$.

1. Mỗi $x \in \mathbb{R}^d$ viết được thành $x = v + \sum_k c_k w_k$ với $c_k = b_k - \langle a_k, x \rangle$. Vậy $P \subseteq v + \operatorname{pos}\{ w_1, \dots, w_d \}$.
2. Với mỗi $J \subseteq \{1, \dots, d\}$, tập $P_J$ là một mặt có số chiều $d - |J|$ với $I(P_J) = J$. Mỗi mặt chứa $v$ là một trong các tập này.
3. Các cạnh tại $v$ là $E_k = P_{\{1, \dots, d\} \setminus \{k\}} = v + [0, s_k] w_k$ với $s_k > 0$, với $k = 1, \dots, d$.
4. Mặt $P_J$ chứa $E_k$ khi và chỉ khi $k \notin J$. Nếu $\ell$ tuyến tính và $\ell(w_k) > 0$ với mỗi $k \notin J$, thì trên $P_J$ hàm $\ell$ chỉ đạt giá trị nhỏ nhất tại $v$.
:::

::: proof
Theo phép thử hạng của @prop:pltp-faces, phần 4, các hàng trong $I(v)$ sinh ra $\mathbb{R}^d$, và có $d$ hàng như vậy, nên chúng là một cơ sở. Khi đó các $w_k$ tồn tại và cũng là một cơ sở.

1. Các hệ số $c_k$ của $x - v$ trong cơ sở $w_k$ thỏa mãn $\langle a_k, x - v \rangle = -c_k$, và $\langle a_k, v \rangle = b_k$. Nếu $x \in P$, thì mọi $c_k \ge 0$.
2. Mỗi hàng ngoài $I(v)$ không tích cực tại $v \in P_J$, nên $J \subseteq I(P_J) \subseteq I(v)$. Cho $k \le d$ với $k \notin J$. Với $t > 0$ đủ nhỏ, điểm $v + t w_k$ thỏa mãn các hàng ngoài $I(v)$, nó có $\langle a_i, v + t w_k \rangle = b_i$ với $i \le d$, $i \ne k$, và hàng $k$ không tích cực tại điểm đó. Vậy điểm này nằm trong $P_J$, và $k \notin I(P_J)$. Do đó $I(P_J) = J$, và @prop:pltp-faces, phần 2, cho $\dim P_J = d - |J|$. Cũng theo phần đó, một mặt $G \ni v$ là $P_{I(G)}$, và $I(G) \subseteq I(v)$.
3. Theo phần 2, $E_k$ là một cạnh tại $v$, và mỗi cạnh tại $v$ là một trong các tập này. Một điểm $x \in E_k$ có $c_i = 0$ với $i \ne k$, nên $E_k \subseteq v + [0, \infty) w_k$. Cạnh này chứa $v + t w_k$ với $t > 0$ đủ nhỏ, như trong phần 2, và nó bị chặn. Vậy nó là một đoạn thẳng $v + [0, s_k] w_k$.
4. Theo phần 2, $P_K \subseteq P_J$ khi và chỉ khi $J \subseteq K$. Với $K = \{1, \dots, d\} \setminus \{k\}$, đây là khẳng định thứ nhất. Với $x \in P_J$ ta có $c_k = 0$ với $k \in J$, nên $\ell(x) - \ell(v) = \sum_{k \notin J} c_k \ell(w_k) \ge 0$, và dấu bằng chỉ xảy ra khi mọi $c_k = 0$, tức là $x = v$.
:::

Vậy một đỉnh đơn trông giống như đỉnh của một góc tọa độ. Có $d$ cạnh tại $v$, và chúng đi theo các hướng $w_k$. Mỗi tập $S$ gồm các cạnh này nằm trong đúng một mặt có số chiều $|S|$ tại $v$, cụ thể là $P_J$ với $J$ là phần bù của $S$, và mỗi mặt tại $v$ đều có được theo cách này. Vậy mỗi mặt tại $v$ được xác định bởi tập các cạnh của nó tại $v$.

## h-vectơ

Một hàm tuyến tính $\ell(x) = \langle g, x \rangle$ là *tổng quát* đối với $P$ nếu $\ell(v) \ne \ell(w)$ với hai đỉnh $v, w$ của mỗi cạnh. Các vectơ $v - w$ khác $0$, nên @lem:fltc-general-point với $A = U = \mathbb{R}^d$ cho một $g$ như vậy. Tại một đỉnh $v$, cạnh $E_k$ *đi xuống* nếu $\ell(w_k) < 0$ và *đi lên* nếu $\ell(w_k) > 0$, vì $\ell(v + s_k w_k) - \ell(v) = s_k \ell(w_k)$. Gọi $\delta(v)$ là số các cạnh đi xuống tại $v$, và gọi $h_i(P, \ell)$ là số các đỉnh $v$ có $\delta(v) = i$.

Mục 4.8 và Mục 4.9 cần một hàm tổng quát đặt một mặt cho trước ở dưới cùng. Điều này làm được với mọi đa diện lồi.

::: lemma lem:fltc-low-face (Một mặt ở dưới cùng) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $R \subseteq \mathbb{R}^d$ là một đa diện lồi và $F$ là một mặt khác rỗng của $R$. Có một hàm tuyến tính $\ell$ nhận các giá trị khác nhau tại hai đỉnh bất kỳ của $R$, và giá trị của nó tại mỗi đỉnh của $F$ nhỏ hơn giá trị tại mỗi đỉnh nằm ngoài $F$.
:::

::: proof
Cho $F = F(R, u)$. Khi đó $\langle u, v \rangle = h_R(u)$ với các đỉnh $v$ của $F$ và $\langle u, w \rangle < h_R(u)$ với các đỉnh $w$ còn lại. Theo @lem:fltc-general-point với $A = U = \mathbb{R}^d$, có một $g$ với $\langle g, v - w \rangle \ne 0$ với hai đỉnh bất kỳ $v \ne w$. Đặt $\ell(x) = -\langle u, x \rangle + \eta \langle g, x \rangle$. Với $\eta > 0$ đủ nhỏ, hiệu $\ell(v) - \ell(w)$ cùng dấu với $\langle u, w - v \rangle$ khi số này khác $0$, và hiệu đó bằng $\eta \langle g, v - w \rangle \ne 0$ khi số này bằng $0$.
:::

::: theorem thm:fltc-h-vector (Số các mặt từ các cạnh đi xuống) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện đơn có số chiều $d \ge 1$ và $\ell$ là một hàm tuyến tính tổng quát. Khi đó với $0 \le k \le d$,
$$ f_k(P) = \sum_{i=0}^{d} \binom{d - i}{k} h_i(P, \ell). $$
Các phương trình này xác định các số $h_i(P, \ell)$ từ f-vectơ. Vậy $h_i(P, \ell)$ không phụ thuộc vào $\ell$.
:::

::: proof
Cho $G$ là một mặt khác rỗng. Giá trị nhỏ nhất của $\ell$ trên $G$ đạt được trên một mặt $F(G, -g)$ của $G$. Nếu mặt này có số chiều từ $1$ trở lên, thì nó chứa một cạnh (@thm:fltc-lattice, phần 3), và cạnh này của $P$ (@lem:fltc-faces-of-face) có giá trị của $\ell$ tại hai đầu bằng nhau. Vậy $\ell$ đạt giá trị nhỏ nhất trên $G$ tại đúng một đỉnh, gọi là *đỉnh thấp nhất* của $G$.

Cố định một đỉnh $v$ và một mặt $G = P_J$ tại $v$. Nếu $v$ là đỉnh thấp nhất của $G$, thì mỗi cạnh của $G$ tại $v$ đi lên, vì đầu kia của nó nằm trong $G$. Ngược lại, nếu mỗi cạnh của $G$ tại $v$ đi lên, thì $\ell(w_k) > 0$ với mọi $k \notin J$, và theo @lem:fltc-simple-vertex, phần 4, $v$ là đỉnh thấp nhất của $G$. Theo phần 2 và phần 4 của bổ đề đó, các mặt có số chiều $k$ với đỉnh thấp nhất $v$ tương ứng với các tập gồm $k$ cạnh trong $d - \delta(v)$ cạnh đi lên tại $v$. Mỗi mặt khác rỗng có một đỉnh thấp nhất, nên
$$ f_k = \sum_{v} \binom{d - \delta(v)}{k} = \sum_{i} \binom{d - i}{k} h_i. $$
Trong phương trình ứng với $k = d - j$, hệ số của $h_i$ bằng $0$ với $i > j$ và bằng $1$ với $i = j$. Vậy các phương trình ứng với $k = d, d - 1, \dots, 0$ lần lượt cho $h_0, h_1, \dots, h_d$.
:::

::: definition def:fltc-h-vector (h-vectơ của một đa diện đơn) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện đơn có số chiều $d \ge 1$. **h-vectơ** của nó là $h(P) = (h_0, \dots, h_d)$ với $h_i = h_i(P, \ell)$ cho một hàm tuyến tính tổng quát $\ell$.
:::

Theo @thm:binomial-theorem, các phương trình của @thm:fltc-h-vector có nghĩa là $\sum_k f_k y^k = \sum_i h_i (1 + y)^{d - i}$. Với hình lăng trụ trên một ngũ giác, $h = (1, 4, 4, 1)$ cho $f_0 = 10$, $f_1 = 3 + 8 + 4 = 15$ và $f_2 = 3 + 4 = 7$, đúng như phải có.

::: theorem thm:fltc-dehn-sommerville (Các hệ thức Dehn-Sommerville) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện đơn có số chiều $d \ge 1$. Khi đó $h_i(P) \ge 0$, $h_0(P) = h_d(P) = 1$, và **các hệ thức Dehn-Sommerville** $h_i(P) = h_{d-i}(P)$ đúng với $0 \le i \le d$.
:::

::: proof
Các số $h_i$ đếm các đỉnh, nên chúng không âm. Nếu $\ell$ tổng quát thì $-\ell$ cũng vậy, và một cạnh đi xuống đối với $-\ell$ khi và chỉ khi nó đi lên đối với $\ell$. Vậy $\delta_{-\ell}(v) = d - \delta_{\ell}(v)$ và $h_i(P, -\ell) = h_{d-i}(P, \ell)$. Theo @thm:fltc-h-vector, hai vế lần lượt bằng $h_i(P)$ và $h_{d-i}(P)$. Cuối cùng, $h_0$ đếm các đỉnh không có cạnh đi xuống. Theo @lem:fltc-simple-vertex, phần 4, một đỉnh như vậy là đỉnh thấp nhất của $P = P_\varnothing$, nên $h_0 = 1$ và $h_d = h_0$.
:::

Với $d = 3$, hệ thức $h_1 = h_2$ là hệ thức Euler cho các đa diện đơn. Trong trường hợp tổng quát, các hệ thức này là $\lfloor (d + 1)/2 \rfloor$ phương trình tuyến tính cho f-vectơ của một đa diện đơn, và một bài tập chứng minh rằng không có phương trình nào khác.

## Đa diện đơn hình

Phép lấy cực chuyển tất cả các kết quả này sang các đa diện đơn hình. Cho $Q \subseteq \mathbb{R}^d$ là một đa diện đơn hình có số chiều $d$ với $0 \in \operatorname{int} Q$. Theo @prop:pltp-simple-simplicial, đa diện cực $Q^\circ$ của nó là đa diện đơn, và theo @prop:pltp-polar-faces, $f_{j-1}(Q) = f_{d-j}(Q^\circ)$. Đặt $h(Q) = h(Q^\circ)$. Khi đó @thm:fltc-h-vector với $k = d - j$ trở thành
$$ f_{j-1}(Q) = \sum_{i=0}^{j} \binom{d - i}{j - i} h_i(Q), \qquad 0 \le j \le d. $$
Ma trận của hệ này chỉ phụ thuộc vào $d$ và là ma trận tam giác với các phần tử bằng $1$ trên đường chéo, nên $f(Q)$ xác định $h(Q)$. Đặc biệt, $h(Q)$ không phụ thuộc vào việc điểm trong nào của $Q$ là gốc tọa độ. Với một đa diện đơn hình $Q$ bất kỳ có số chiều $d$, lấy một song ánh afin từ $\operatorname{aff} Q$ lên $\mathbb{R}^d$ biến một điểm của $\operatorname{relint} Q$ thành $0$. Song ánh này bảo toàn các mặt, và ta gọi h-vectơ của ảnh là $h(Q)$. Nhân các phương trình với $(x - 1)^{d-j}$, lấy tổng theo $j$, và dùng @thm:binomial-theorem cho $\sum_m \binom{d - i}{m} (x - 1)^{d - i - m} = x^{d-i}$. Ta được
$$ \sum_{j=0}^{d} f_{j-1}(Q) (x - 1)^{d - j} = \sum_{i=0}^{d} h_i(Q) x^{d - i}, $$
và hệ số của $x^{d-i}$ ở vế trái cho
$$ h_i(Q) = \sum_{j=0}^{i} (-1)^{i - j} \binom{d - j}{i - j} f_{j-1}(Q). $$
Với $d = 3$, công thức này là $h_1 = f_0 - 3$, $h_2 = f_1 - 2 f_0 + 3$ và $h_3 = f_2 - f_1 + f_0 - 1$. Tứ diện có $h = (1, 1, 1, 1)$, còn khối bát diện có $h = (1, 3, 3, 1)$, là h-vectơ của đa diện cực của nó, hình lập phương. Song chóp (bipyramid) trên một lục giác có $f = (8, 18, 12)$ và $h = (1, 5, 5, 1)$. Mỗi đa diện đơn hình có số chiều $3$ với $8$ đỉnh đều có h-vectơ này, vì $h_1 = f_0 - 3$ và các thành phần còn lại suy ra từ tính đối xứng.

::: check chk:fltc-h-vector

1. Tìm $h$ của hình lăng trụ tam giác, với $f = (6, 9, 5)$, từ các phương trình của @thm:fltc-h-vector.
2. Với hình lập phương $[0, 1]^3$ và $\ell(x) = x_1 + 2 x_2 + 4 x_3$, đỉnh nào có ba cạnh đi xuống?
3. Một đa diện đơn hình có số chiều $4$ có $h = (1, 2, 3, 2, 1)$. Tìm $f_0$ và $f_3$.
:::
