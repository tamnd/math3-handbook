---
title: "Mặt và mặt tối đa"
source: content/G26-convex-geometry/03-polytopes/04-pltp-faces.md
source_hash: "3b4c6715"
translator: agent
reviewed_by: ""
---

## Các mặt của một đa diện lồi

::: definition def:pltp-face (Mặt) {lean="none: Mathlib có IsExposed cho các tập lộ"}
Cho $P \subseteq \mathbb{R}^n$ là một đa diện lồi khác rỗng. Với $u \in \mathbb{R}^n$, đặt $F(P, u) = \{ x \in P : \langle x, u \rangle = h_P(u) \}$. Một *mặt* của $P$ là tập rỗng hoặc một tập $F(P, u)$ với $u \in \mathbb{R}^n$. Các mặt khác $P$ được gọi là các mặt *thực sự*. Đặt $d = \dim P$. Các mặt có số chiều $0$, $1$, $d - 2$ và $d - 1$ lần lượt là các *đỉnh*, *cạnh*, *gờ* (ridge) và *mặt tối đa* của $P$, và $\operatorname{vert} P$ là tập các đỉnh. Mặt duy nhất của $\varnothing$ là $\varnothing$.
:::

Vì $h_P(0) = 0$, ta có $F(P, 0) = P$, nên $P$ là một mặt của chính nó. Mặt rỗng có số chiều $-1$ (@def:cvxh-affine-hull). Với $u \ne 0$, tập $F(P, u)$ là mặt của @def:cbod-support-function. Vậy các mặt khác rỗng của $P$ là các mặt lộ của nó (@def:cbod-exposed) và chính $P$.

Trong mục này, $P = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$ là một đa diện lồi khác rỗng với một danh sách hàng cố định, và danh sách này tồn tại theo @thm:pltp-main. Với $x \in P$, *tập tích cực* là $I(x) = \{ i : \langle a_i, x \rangle = b_i \}$. Với một tập $J$ các hàng, đặt $P_J = \{ x \in P : \langle a_i, x \rangle = b_i \text{ với } i \in J \}$, nên $P_\varnothing = P$.

::: lemma lem:pltp-normal-cone (Nón pháp tuyến của một đa diện lồi) {lean="none: Mathlib không có nón pháp tuyến của một tập lồi"}
Với $x \in P$, nón pháp tuyến của @def:cbod-normal-cone là $N(P, x) = \operatorname{pos}\{ a_i : i \in I(x) \}$.
:::

::: proof
Cho $u = \sum_{i \in I(x)} \lambda_i a_i$ với $\lambda_i \ge 0$. Với $y \in P$, $\langle y, u \rangle \le \sum_i \lambda_i b_i = \langle x, u \rangle$, nên $u \in N(P, x)$. Ngược lại, cho $u \in N(P, x)$ và giả sử $u$ không nằm trong nón đó. Theo @cor:pltp-farkas, có một $y$ sao cho $\langle a_i, y \rangle \le 0$ với $i \in I(x)$ và $\langle u, y \rangle > 0$. Các hàng ngoài $I(x)$ thỏa mãn với dấu bất đẳng thức ngặt tại $x$, nên $x + \varepsilon y \in P$ với $\varepsilon > 0$ đủ nhỏ. Nhưng $\langle x + \varepsilon y, u \rangle > \langle x, u \rangle = h_P(u)$, và điều này sai.
:::

::: proposition prop:pltp-faces (Các mặt của một đa diện lồi) {lean="none: Mathlib có IsExposed và không có cấu trúc mặt của đa diện lồi"}

1. Các mặt khác rỗng của $P$ chính là các tập $P_J$ khác rỗng. Vậy $P$ có hữu hạn mặt.
2. Cho $F$ là một mặt khác rỗng và $I(F) = \bigcap_{x \in F} I(x)$. Khi đó $F = P_{I(F)}$, $\operatorname{aff} F = \{ y : \langle a_i, y \rangle = b_i \text{ với } i \in I(F) \}$, $\dim F = n - \operatorname{rank}\{ a_i : i \in I(F) \}$, và một điểm $x \in F$ nằm trong $\operatorname{relint} F$ khi và chỉ khi $I(x) = I(F)$.
3. Một mặt thực sự $F$ không cắt $\operatorname{relint} P$, và $\dim F < \dim P$.
4. Nếu $P = \operatorname{conv} X$ với $X$ hữu hạn, thì mỗi mặt $F$ bằng $\operatorname{conv}(X \cap F)$. Các đỉnh của $P$ chính là các điểm cực biên của nó, chúng nằm trong $X$, và $P = \operatorname{conv} \operatorname{vert} P$. Một điểm $x \in P$ là một đỉnh khi và chỉ khi các $a_i$ với $i \in I(x)$ sinh ra $\mathbb{R}^n$.
5. Một mặt của một mặt của $P$ là một mặt của $P$, và giao của hai mặt là một mặt.
:::

::: proof

1. Cho $F = F(P, u)$ khác rỗng và $x \in F$. Khi đó $u \in N(P, x)$, nên theo @lem:pltp-normal-cone, $u = \sum_{i \in J} \lambda_i a_i$, trong đó $J \subseteq I(x)$ và mọi $\lambda_i > 0$. Với $y \in P$, $\langle y, u \rangle \le \sum_{i \in J} \lambda_i b_i = h_P(u)$, và dấu bằng xảy ra khi và chỉ khi $y \in P_J$. Vậy $F = P_J$. Ngược lại, cho $P_J \ne \varnothing$ và $u = \sum_{i \in J} a_i$. Với $y \in P$, $\langle y, u \rangle \le \sum_{i \in J} b_i$, và dấu bằng xảy ra khi và chỉ khi $y \in P_J$. Vậy $F(P, u) = P_J$.
2. Theo phần 1, $F = P_J$ với một $J \subseteq I(F)$ nào đó, nên $P_{I(F)} \subseteq F \subseteq P_{I(F)}$. Với mỗi hàng $j \notin I(F)$, chọn $x_j \in F$ sao cho $\langle a_j, x_j \rangle < b_j$. Gọi $x_0$ là trung bình của các điểm này, hoặc một điểm bất kỳ của $F$ nếu không có điểm nào như vậy. Khi đó $I(x_0) = I(F)$. Gọi $E$ là không gian con afin ở vế phải. Gần $x_0$, mỗi điểm của $E$ thỏa mãn các hàng ngoài $I(F)$, nên một hình cầu tâm $x_0$ trong $E$ nằm trong $F$. Do đó $\operatorname{aff} F = E$, và @thm:rank-nullity cho số chiều. Lập luận này cũng đúng tại mỗi $x \in F$ có $I(x) = I(F)$, nên $x \in \operatorname{relint} F$. Bây giờ cho $x \in \operatorname{relint} F$ và $j \in I(x)$. Nếu có một $y \in F$ sao cho $\langle a_j, y \rangle < b_j$, thì $x + \varepsilon(x - y) \in F$ với $\varepsilon > 0$ đủ nhỏ, nhưng điểm này vi phạm hàng $j$. Vậy $j \in I(F)$.
3. Cho $F = F(P, u) \ne P$, nên hàm $\langle \cdot, u \rangle$ không là hằng trên $P$. Nếu $x \in F \cap \operatorname{relint} P$, lấy $y \in P$ sao cho $\langle y, u \rangle < \langle x, u \rangle$. Khi đó $x + \varepsilon(x - y) \in P$ với $\varepsilon > 0$ đủ nhỏ, và giá trị của hàm tại điểm này lớn hơn $h_P(u)$. Về số chiều, $\operatorname{aff} F$ nằm trong $\operatorname{aff} P \cap \{ \langle \cdot, u \rangle = h_P(u) \}$, một không gian con afin thực sự của $\operatorname{aff} P$.
4. Cho $F = F(P, u)$ và $x = \sum_j \lambda_j x_j \in F$, trong đó $x_j \in X$, $\lambda_j > 0$ và $\sum_j \lambda_j = 1$. Mỗi $\langle x_j, u \rangle \le h_P(u)$, và trung bình có trọng số của chúng bằng $h_P(u)$, nên mỗi $x_j \in F$. Vậy $F = \operatorname{conv}(X \cap F)$. Cho $\{v\} = F(P, u)$ là một đỉnh. Nếu $v = (y + z)/2$ với $y, z \in P$, thì $y, z \in F(P, u)$, nên $y = z = v$, và $v$ là điểm cực biên. Ngoài ra $\{v\} = \operatorname{conv}(X \cap \{v\})$, nên $v \in X$. Ngược lại, cho $x$ là một điểm cực biên, $J = I(x)$, và $E = \{ y : \langle a_i, y \rangle = b_i \text{ với } i \in J \}$. Như trong phần 2, các điểm của $E$ gần $x$ nằm trong $P$. Nếu $w \ne 0$ là một hướng của $E$, thì $x \pm \varepsilon w \in P$ với $\varepsilon > 0$ đủ nhỏ, và điều này sai. Vậy $E = \{x\}$, và $P_J = \{x\}$ là một đỉnh. Bây giờ @thm:cvxh-minkowski cho $P = \operatorname{conv} \operatorname{vert} P$. Phép thử hạng được suy ra từ phần 2.
5. Cho $F = P_J$ là một mặt khác rỗng và $G$ là một mặt của $F$. Đa diện lồi $F$ có các hàng $\langle a_i, x \rangle \le b_i$ với mọi $i$, và các hàng $-\langle a_j, x \rangle \le -b_j$, $j \in J$. Các hàng mới thỏa mãn với dấu bằng trên toàn bộ $F$. Vậy phần 1, áp dụng cho $F$, cho $G = \varnothing$ hoặc $G = P_{J \cup K}$ với một tập $K$ các hàng của $P$, và đây là một mặt của $P$. Cuối cùng, $P_J \cap P_K = P_{J \cup K}$.
:::

Phần 5 không còn đúng cho các vật thể lồi. Trong @ex:cbod-stadium, $F(F(K, e_2), e_1) = \{(1, 1)\}$ là một mặt của một mặt của hình sân vận động $K$, nhưng nó không phải là một mặt lộ của $K$. Với một đa diện lồi, mỗi mặt của một mặt là một mặt, nên nó là một mặt lộ hoặc chính đa diện lồi đó.

## Mặt tối đa

Để tìm các mặt tối đa, ta có thể giả sử $\dim P = n$. Thật vậy, một song ánh afin từ $\operatorname{aff} P$ lên $\mathbb{R}^d$ biến $P$ thành một đa diện lồi có điểm trong. Một hàm tuyến tính trên $\mathbb{R}^n$ trở thành một hàm afin trên $\mathbb{R}^d$, và mỗi hàm afin trên $\mathbb{R}^d$ đến từ một hàm tuyến tính trên $\mathbb{R}^n$ cộng với một hằng số. Vậy các mặt và số chiều của chúng tương ứng với nhau.

::: theorem thm:pltp-facets (Mặt tối đa) {lean="none: Mathlib không có mặt tối đa của đa diện lồi"}
Cho $P$ là một đa diện lồi có số chiều $d \ge 1$ và $A = \operatorname{aff} P$. Với mỗi mặt tối đa $F$, chọn $u_F$ sao cho $F = F(P, u_F)$.

1. $P = A \cap \{ x : \langle x, u_F \rangle \le h_P(u_F) \text{ với mỗi mặt tối đa } F \}$.
2. Cho $P = A \cap \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$. Khi đó mỗi mặt tối đa $F$ bằng $P_{\{i\}}$ với một $i$ nào đó, nên $m$ không nhỏ hơn số mặt tối đa. Nếu $d = n$, thì mỗi hàng $i$ có $a_i \ne 0$ và $F \subseteq P_{\{i\}}$ là một bội dương của hàng $\langle x, u_F \rangle \le h_P(u_F)$, và $F = P_{\{i\}}$.
3. Mỗi mặt thực sự là giao của các mặt tối đa chứa nó.
:::

::: proof
Theo nhận xét ở trên, ta có thể giả sử $d = n$, nên $A = \mathbb{R}^n$. Ta cũng có thể bỏ các hàng có $a_i = 0$, vì $P \ne \varnothing$ nên các hàng đó thỏa mãn ở mọi nơi.

*Phần 2.* Cho $F$ là một mặt tối đa. Theo @prop:pltp-faces, phần 2, $F = P_{I(F)}$ và các $a_i$ với $i \in I(F)$ sinh ra một đường thẳng. Lấy $i \in I(F)$. Khi đó $P_{\{i\}}$ là một mặt chứa $F$. Nó là mặt thực sự, vì $a_i \ne 0$ và $P$ có điểm trong, nên $\dim P_{\{i\}} \le n - 1$ theo phần 3 của @prop:pltp-faces. Nếu $F = F(P, u)$, thì cũng có $F = F(P_{\{i\}}, u)$, nên $F$ là một mặt của $P_{\{i\}}$. Cũng phần 3 của @prop:pltp-faces cho thấy $F = P_{\{i\}}$, vì $\dim F = n - 1$. Siêu phẳng $\langle a_i, x \rangle = b_i$ chứa $\operatorname{aff} F$, và $\operatorname{aff} F$ có số chiều $n - 1$, nên siêu phẳng đó là $\operatorname{aff} F$. Trong hai nửa không gian đóng của siêu phẳng này, chỉ một nửa không gian chứa $P$, và cả hàng $i$ lẫn hàng $\langle x, u_F \rangle \le h_P(u_F)$ đều mô tả nửa không gian đó.

*Phần 1.* Bỏ lần lượt từng hàng khỏi danh sách, chừng nào tập nghiệm vẫn là $P$. Cho $k$ là một hàng trong danh sách cuối cùng. Có một $y$ thỏa mãn mọi hàng khác nhưng không thỏa mãn hàng $k$. Lấy $x_0 \in \operatorname{int} P$ (@prop:cvxh-relative-interior). Mọi hàng thỏa mãn với dấu bất đẳng thức ngặt tại $x_0$, và các hàng khác thỏa mãn tại $y$. Vậy các hàng khác thỏa mãn với dấu ngặt trên đoạn thẳng từ $x_0$ đến $y$, có thể trừ tại $y$, còn hàng $k$ đổi từ đúng với dấu ngặt sang sai. Do đó có một điểm $z$ của đoạn thẳng sao cho $I(z) = \{k\}$. Khi đó $I(P_{\{k\}}) = \{k\}$, và theo @prop:pltp-faces, phần 2, mặt $P_{\{k\}}$ có số chiều $n - 1$. Vậy nó là một mặt tối đa $F$. Theo phần 2, hàng $k$ là một bội dương của hàng của $F$. Vậy tập ở vế phải trong phần 1 nằm trong $P$, và nó chứa $P$.

*Phần 3.* Dùng danh sách các hàng của mặt tối đa từ phần 1, mỗi mặt tối đa một hàng. Một mặt thực sự khác rỗng $F$ bằng $P_{I(F)}$ với $I(F) \ne \varnothing$, vì $F \ne P$. Vậy $F$ là giao của các mặt tối đa $P_{\{i\}}$ với $i \in I(F)$, và đây chính là các mặt tối đa chứa $F$. Với $F = \varnothing$, giả sử có một điểm $v$ nằm trong mọi mặt tối đa. Khi đó $P \subseteq v + C$, trong đó $C = \{ y : \langle y, u_F \rangle \le 0 \text{ với mọi } F \}$. Nếu $y \in C$ và $y \ne 0$, thì $v + t y \in P$ với mọi $t \ge 0$, nên $P$ không bị chặn. Vậy $C = \{0\}$ và $P = \{v\}$, điều này sai khi $d \ge 1$.
:::

Nếu $d < n$, danh sách trong phần 1 là danh sách ngắn nhất bên trong $A$, nhưng ta có thể cộng vào mỗi hàng một hàm tuyến tính là hằng trên $A$. Trong $\mathbb{R}^n$ ta còn cần các phương trình của $A$.

::: check chk:pltp-faces

1. Tìm mọi mặt của tam giác $\operatorname{conv}\{0, e_1, e_2\}$ và các tập tích cực của chúng đối với các hàng $-x_1 \le 0$, $-x_2 \le 0$, $x_1 + x_2 \le 1$.
2. Điểm $(1, 0, 0)$ có phải là một đỉnh của hình lập phương $[-1, 1]^3$ không? Dùng phép thử hạng.
3. Tìm nón pháp tuyến của hình lập phương $[-1, 1]^3$ tại $(1, 1, 1)$.
:::
