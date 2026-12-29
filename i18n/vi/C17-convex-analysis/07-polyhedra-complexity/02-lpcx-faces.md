---
title: "Các mặt và tính bù chặt"
source: content/C17-convex-analysis/07-polyhedra-complexity/02-lpcx-faces.md
source_hash: "db6d32c6"
translator: agent
reviewed_by: ""
---

Hãy cực tiểu hóa $c^{\mathsf T} x$ trên hình vuông $[0, 1]^2$. Với $c = (1, 1)$, điểm cực tiểu là đỉnh $0$. Với $c = (1, 0)$, các điểm cực tiểu lập thành cạnh $x_1 = 0$, và với $c = 0$ chúng lập thành cả hình vuông. Trong mỗi trường hợp, tập các điểm cực tiểu được cắt ra bằng cách biến một số bất đẳng thức thành phương trình. Mục này chứng minh rằng điều đó luôn đúng, và rằng một quy hoạch tuyến tính có một cặp nghiệm tối ưu cho thấy mặt tối ưu ở cả hai phía.

## Các mặt và các hàng chặt

Cho $P = \{ x : A x \le b \}$. Với $x \in P$, tập $I(x) = \{ i : a_i^{\mathsf T} x = b_i \}$ gồm các hàng chặt tại $x$. Với một tập khác rỗng $F \subseteq P$, tập $I(F)$ gồm các hàng chặt tại mọi điểm của $F$. Với $I \subseteq [m]$, đặt $F_I = \{ x \in P : A_I x = b_I \}$. Số chiều của một tập lồi là số chiều của bao afin của nó, và $\dim \emptyset = -1$.

::: definition def:lpcx-face (Các mặt của một tập đa diện) {lean="none: Mathlib không có các mặt của một tập đa diện cho bởi bất đẳng thức ở dạng này"}
Một mặt của $P$ là tập rỗng, hoặc một tập $\{ x \in P : c^{\mathsf T} x = \min_{y \in P} c^{\mathsf T} y \}$ với một vectơ $c$ sao cho giá trị nhỏ nhất đạt được. Một đỉnh là một mặt chỉ gồm một điểm, một cạnh là một mặt số chiều $1$, và một mặt tối đa là một mặt số chiều $\dim P - 1$. Hai đỉnh $u \ne w$ kề nhau khi đoạn $[u, w]$ là một cạnh.
:::

Vectơ không $c = 0$ cho chính mặt $P$ nếu $P \ne \emptyset$. Các mặt khác $P$ là các mặt thực sự. Nếu $P = \emptyset$, thì mặt duy nhất của nó là $\emptyset$. Nửa mặt phẳng $\{ x \in \mathbb{R}^2 : x_2 \ge 0 \}$ có ba mặt, là chính nó, đường thẳng $x_2 = 0$ và $\emptyset$, và không có đỉnh nào. Vì $\min c^{\mathsf T} y$ có thể không tồn tại, ta đòi hỏi giá trị nhỏ nhất đạt được: với nửa mặt phẳng này và $c = (1, 0)$, không có giá trị nhỏ nhất và không có mặt nào.

::: proposition prop:lpcx-faces (Các mặt và các hàng chặt) {lean="none: Mathlib không có các mặt của một tập đa diện cho bởi bất đẳng thức ở dạng này"}
Cho $P = \{ x : A x \le b \}$ khác rỗng.

1. Với mỗi $I \subseteq [m]$, tập $F_I$ là một mặt của $P$.
2. Mỗi mặt khác rỗng $F$ chứa một điểm $\bar x$ với $I(\bar x) = I(F)$, và $F = F_{I(F)}$. Vậy $P$ có hữu hạn mặt.
3. Với mỗi mặt khác rỗng $F$, $\dim F = n - \operatorname{rank} A_{I(F)}$, trong đó hạng của một ma trận không có hàng nào là $0$.
4. Một mặt của một mặt của $P$ là một mặt của $P$. Một mặt của $P$ nằm trong một mặt $F$ là một mặt của $F$.
5. Một điểm $v \in P$ là một đỉnh khi và chỉ khi $\operatorname{rank} A_{I(v)} = n$. Hai đỉnh $u \ne w$ kề nhau khi và chỉ khi $\operatorname{rank} A_{I(u) \cap I(w)} = n - 1$.
:::

::: proof
(1) Đặt $c = -\sum_{i \in I} a_i$. Với $x \in P$, $c^{\mathsf T} x = \sum_{i \in I} (-a_i^{\mathsf T} x) \ge -\sum_{i \in I} b_i$, và dấu bằng xảy ra khi và chỉ khi $A_I x = b_I$. Vậy nếu $F_I \ne \emptyset$, thì $F_I$ là tập các điểm cực tiểu của $c^{\mathsf T} x$.

(2) Một mặt là một tập lồi. Với mỗi $i \notin I(F)$, chọn $x^i \in F$ với $a_i^{\mathsf T} x^i < b_i$, và cho $\bar x$ là trung bình của các điểm này, hoặc một điểm bất kỳ của $F$ nếu không có điểm nào như vậy. Khi đó $\bar x \in F$, và $a_i^{\mathsf T} \bar x < b_i$ với mỗi $i \notin I(F)$. Vậy $I(\bar x) = I(F)$. Theo định nghĩa của $I(F)$, $F \subseteq F_{I(F)}$. Cho $F$ là tập các điểm cực tiểu của $c^{\mathsf T} x$ với giá trị $\mu$, và cho $y \in F_{I(F)}$. Đặt $z_t = \bar x + t (\bar x - y)$. Các hàng trong $I(F)$ đúng với dấu bằng tại $z_t$, và các hàng khác là ngặt tại $\bar x$, nên $z_t \in P$ với $t > 0$ nhỏ. Khi đó $\mu \le c^{\mathsf T} z_t = (1 + t) \mu - t c^{\mathsf T} y$, nên $c^{\mathsf T} y \le \mu$ và $y \in F$.

(3) $F$ nằm trong $M = \{ x : A_{I(F)} x = b_{I(F)} \}$, một tập có số chiều $n - \operatorname{rank} A_{I(F)}$. Các hàng khác là ngặt tại $\bar x$, nên một hình cầu nhỏ tâm $\bar x$ trong $M$ nằm trong $F_{I(F)} = F$. Vậy $\dim F = \dim M$.

(4) Cho $F = F_{I(F)}$ là một mặt của $P$ và $G$ là một mặt khác rỗng của $F$. Tập đa diện $F$ được cho bởi các hàng của $A$ và các hàng $-a_i^{\mathsf T} x \le -b_i$ với $i \in I(F)$. Theo (2) áp dụng cho hệ này, $G = \{ x \in F : A_{I(G)} x = b_{I(G)} \} = F_{I(G)}$, và theo (1) đây là một mặt của $P$. Ngược lại, cho $G \subseteq F$ là tập các điểm cực tiểu của $c^{\mathsf T} x$ trên $P$. Giá trị nhỏ nhất trên $F$ cũng là giá trị đó, nên $G$ cũng là tập các điểm cực tiểu trên $F$.

(5) Theo (3), $\{ v \}$ là một mặt khi và chỉ khi $\operatorname{rank} A_{I(v)} = n$, vì khi đó $F_{I(v)} = \{ v \}$ là một mặt theo (1). Cho $u \ne w$ là các đỉnh và $J = I(u) \cap I(w)$. Nếu $[u, w]$ là một mặt, thì $I([u, w]) = J$, và (3) cho $\operatorname{rank} A_J = n - 1$. Ngược lại, nếu $\operatorname{rank} A_J = n - 1$, thì $F_J$ là một mặt nằm trên đường thẳng $\{ A_J x = b_J \}$ đi qua $u$ và $w$. Các đỉnh $u$ và $w$ của $P$ là các [[extreme-point|điểm cực biên]] của tập lồi đóng $F_J$ trên đường thẳng này, nên chúng là hai đầu mút của nó, và $F_J = [u, w]$.
:::

Theo (5), các đỉnh là các điểm cực biên của @prop:cvxs-extreme-active. Một hàng của $A$ là thừa khi bỏ nó đi không làm thay đổi $P$, và một hệ không có hàng thừa nào là một hệ không thừa. Mỗi hệ trở thành không thừa nếu ta lần lượt bỏ từng hàng thừa.

::: proposition prop:lpcx-facets (Các mặt tối đa và các hàng) {lean="none: Mathlib không có các mặt của một tập đa diện cho bởi bất đẳng thức ở dạng này"}
Cho $P = \{ x \in \mathbb{R}^n : A x \le b \}$ có số chiều $n$.

1. Nếu hệ không thừa, thì mỗi $a_i$ khác không, mỗi $F_{\{ i \}}$ là một mặt tối đa, mỗi mặt tối đa là $F_{\{ i \}}$ với đúng một $i$, và có $x \in P$ với $I(x) = \{ i \}$. Vậy $P$ có đúng $m$ mặt tối đa, và mỗi hệ mô tả $P$ có số hàng ít nhất bằng số mặt tối đa của $P$.
2. Nếu mỗi $a_i$ khác không và với mỗi $i$ có $x \in P$ với $I(x) = \{ i \}$, thì hệ không thừa.
:::

::: proof
(1) Một hàng bằng không với $b_i \ge 0$ là thừa, và một hàng bằng không với $b_i < 0$ làm $P$ rỗng. Vậy $a_i \ne 0$. Vì hàng $i$ không thừa, có $y$ thỏa mãn các hàng $j \ne i$ và có $a_i^{\mathsf T} y > b_i$. Vì $\dim P = n$, phần (3) của @prop:lpcx-faces cho một điểm $z \in P$ với $A z < b$. Trên đoạn từ $z$ đến $y$, điểm $x$ có $a_i^{\mathsf T} x = b_i$ thỏa mãn $a_j^{\mathsf T} x < b_j$ với $j \ne i$. Vậy $I(x) = \{ i \}$, và theo (2) và (3) của @prop:lpcx-faces, $I(F_{\{ i \}}) = \{ i \}$ và $\dim F_{\{ i \}} = n - 1$. Cho $F$ là một mặt tối đa. Khi đó $\operatorname{rank} A_{I(F)} = 1$, nên $I(F)$ chứa một $i$ nào đó, và $F \subseteq F_{\{ i \}}$. Nếu $j \in I(F)$ với $j \ne i$, thì $a_j = \lambda a_i$ với $\lambda \ne 0$ và $b_j = \lambda b_i$. Với $\lambda > 0$, hàng $j$ là thừa, và với $\lambda < 0$, tập $P$ nằm trong một siêu phẳng. Vậy $I(F) = \{ i \}$ và $F = F_{\{ i \}}$. Điểm $x$ với $I(x) = \{ i \}$ nằm trong $F_{\{ i \}}$ và không nằm trong $F_{\{ j \}}$ nào với $j \ne i$, nên các mặt tối đa $F_{\{ i \}}$ đôi một khác nhau. Mỗi hệ mô tả $P$ trở thành không thừa khi ta bỏ bớt hàng, và khi đó số hàng của nó đúng bằng số mặt tối đa của $P$.

(2) Cho $I(x) = \{ i \}$. Với $t > 0$ nhỏ, điểm $x + t a_i$ thỏa mãn các hàng $j \ne i$ và vi phạm hàng $i$, vì $a_i^{\mathsf T} a_i > 0$. Vậy bỏ hàng $i$ đi thì $P$ thay đổi.
:::

Ta viết $F_i$ cho $F_{\{ i \}}$. Bản thân một mặt tối đa $F_i$ là một tập đa diện số chiều $n - 1$ trong siêu phẳng $a_i^{\mathsf T} x = b_i$, được cho bởi $m - 1$ hàng còn lại. Vậy theo (1), nó có nhiều nhất $m - 1$ mặt tối đa.

## Bổ đề Farkas dạng afin

::: theorem thm:lpcx-affine-farkas (Bổ đề Farkas dạng afin) {lean="none: Mathlib phát biểu bổ đề Farkas cho nón; Mathlib không có dạng afin này với một giả thiết về tính chấp nhận được"}
Cho $A x \le b$ có nghiệm, và cho $c \in \mathbb{R}^n$ và $\delta \in \mathbb{R}$. Khi đó $c^{\mathsf T} x \le \delta$ đúng với mọi $x$ thỏa mãn $A x \le b$ khi và chỉ khi có $y \ge 0$ với $A^{\mathsf T} y = c$ và $b^{\mathsf T} y \le \delta$.
:::

::: proof
Nếu $y$ tồn tại, thì $c^{\mathsf T} x = y^{\mathsf T} A x \le y^{\mathsf T} b \le \delta$ với $A x \le b$. Ngược lại, giả sử không có $y$ như vậy. Khi đó hệ
$$ A^{\mathsf T} y = c , \qquad b^{\mathsf T} y + \lambda = \delta , \qquad y \ge 0 , \quad \lambda \ge 0 $$
vô nghiệm. Theo @thm:cvxs-farkas, có $w \in \mathbb{R}^n$ và $\mu \in \mathbb{R}$ với $A w + \mu b \ge 0$, $\mu \ge 0$ và $c^{\mathsf T} w + \delta \mu < 0$. Nếu $\mu > 0$, thì $x = -w/\mu$ thỏa mãn $A x \le b$ và $c^{\mathsf T} x > \delta$. Nếu $\mu = 0$, thì $A w \ge 0$ và $c^{\mathsf T} w < 0$. Lấy $x_0$ với $A x_0 \le b$; ở đây ta dùng giả thiết. Khi đó $x_0 - t w$ thỏa mãn hệ với mọi $t \ge 0$, và $c^{\mathsf T}(x_0 - t w) > \delta$ với $t$ lớn. Trong cả hai trường hợp, $c^{\mathsf T} x \le \delta$ không đúng tại một điểm nào đó của $P$.
:::

Giả thiết là cần thiết. Hệ $0 \cdot x \le -1$ trong $\mathbb{R}$ vô nghiệm, nên mọi bất đẳng thức, chẳng hạn $x \le 0$, đều đúng trên tập nghiệm của nó. Nhưng $A^{\mathsf T} y = 0 \cdot y = 0 \ne 1$ với mọi $y$.

## Tính bù chặt

Xét bài toán $\min c^{\mathsf T} x$ với $A x = b$, $x \ge 0$ của @def:lpsx-standard-form, và bài toán đối ngẫu $\max b^{\mathsf T} y$ với $A^{\mathsf T} y \le c$ của nó. Viết $s = c - A^{\mathsf T} y$ cho phần bù đối ngẫu. Với $x$ và $y$ tối ưu, [[complementary-slackness|điều kiện bù]] cho $x_j s_j = 0$ với mỗi $j$ (@prop:lpsx-complementary-slackness).

::: definition def:lpcx-strict-complementarity (Tính bù chặt) {lean="none: Mathlib không có các quy hoạch tuyến tính ở dạng chuẩn"}
Một nghiệm tối ưu $x$ và một nghiệm tối ưu $y$ với phần bù $s$ có **tính bù chặt** khi $x + s > 0$, tức là $x_j > 0$ hoặc $s_j > 0$ với mỗi $j$.
:::

::: theorem thm:lpcx-goldman-tucker (Định lý Goldman-Tucker) {lean="none: Mathlib không có các quy hoạch tuyến tính ở dạng chuẩn"}
Cho bài toán $\min c^{\mathsf T} x$, $A x = b$, $x \ge 0$ và bài toán đối ngẫu của nó đều có điểm chấp nhận được. Khi đó có một cặp nghiệm tối ưu bù chặt. Các tập $B = \{ j : x_j > 0$ với một nghiệm tối ưu $x$ nào đó$\}$ và $N = \{ j : s_j > 0$ với một nghiệm tối ưu $y$ nào đó$\}$ là một phân hoạch của $[n]$.
:::

::: proof
Ta có thể bỏ các phương trình phụ thuộc tuyến tính của $A x = b$. Việc này không đổi các điểm chấp nhận được, cũng không đổi các phần bù và các giá trị của bài toán đối ngẫu, nên không mất tính tổng quát. Theo @thm:lpsx-duality, cả hai bài toán đều có nghiệm tối ưu với cùng một giá trị $\mu$. Tập nghiệm tối ưu là $X = \{ x : A x = b, \ x \ge 0, \ c^{\mathsf T} x \le \mu \}$, vì $c^{\mathsf T} x \ge \mu$ với mọi $x$ chấp nhận được. Cố định $j$, và giả sử $x_j \le 0$ với mọi $x \in X$. Viết $X$ bằng các hàng $A x \le b$, $-A x \le -b$, $-x \le 0$ và $c^{\mathsf T} x \le \mu$. Theo @thm:lpcx-affine-farkas, có $u, v, w \ge 0$ và $\tau \ge 0$ với $A^{\mathsf T}(u - v) - w + \tau c = e_j$ và $b^{\mathsf T}(u - v) + \tau \mu \le 0$. Đặt $z = v - u$. Khi đó
$$ \tau c - A^{\mathsf T} z = e_j + w \ge e_j , \qquad b^{\mathsf T} z \ge \tau \mu . $$
Nếu $\tau > 0$, thì $y = z/\tau$ có phần bù $c - A^{\mathsf T} y \ge e_j/\tau$ và $b^{\mathsf T} y \ge \mu$. Nếu $\tau = 0$, lấy một nghiệm tối ưu $y^*$ và đặt $y = y^* + z$. Phần bù của nó là $s^* - A^{\mathsf T} z \ge e_j$, và $b^{\mathsf T} y \ge \mu$. Trong cả hai trường hợp, $y$ chấp nhận được với giá trị ít nhất là $\mu$, nên nó tối ưu theo @prop:lpsx-weak-duality, và $s_j > 0$.

Vậy với mỗi $j$, có một nghiệm tối ưu $x$ với $x_j > 0$, hoặc có một nghiệm tối ưu $y$ với $s_j > 0$. Với mỗi $j$, lấy một nghiệm như vậy, và cho $\bar x$ và $\bar y$ là trung bình của các nghiệm gốc và các nghiệm đối ngẫu đã chọn (một nghiệm tối ưu bất kỳ nếu không có nghiệm nào được chọn). Các tập nghiệm tối ưu là lồi, nên $\bar x$ và $\bar y$ tối ưu, và phần bù của $\bar y$ là trung bình của các phần bù đã chọn. Mọi số hạng đều $\ge 0$ và có một số hạng dương, nên $\bar x_j + \bar s_j > 0$ với mỗi $j$. Vậy $B \cup N = [n]$. Nếu $j \in B \cap N$, thì một cặp nghiệm tối ưu có $x_j s_j > 0$, trái với điều kiện bù.
:::

Cặp $(B, N)$ là phân hoạch tối ưu. Mặt gồm các nghiệm tối ưu là $\{ x \ge 0 : A x = b, \ x_N = 0 \}$, theo @prop:lpsx-complementary-slackness và một nghiệm $y$ bù chặt.

::: example ex:lpcx-volume-program (Bài toán quy hoạch của cuốn sách)
Cực đại hóa $3 x_1 + 2 x_2$ với $x_1 + x_2 \le 4$, $x_1 + 3 x_2 \le 6$, $x_1 \le 3$ và $x \ge 0$. Với các biến bù $w \ge 0$, đây là bài toán dạng chuẩn $\min -3 x_1 - 2 x_2$ theo các biến $(x_1, x_2, w_1, w_2, w_3)$. Đặt $p = -y$. Bài toán đối ngẫu tìm $p \ge 0$ với $p_1 + p_2 + p_3 \ge 3$ và $p_1 + 3 p_2 \ge 2$ làm cực tiểu $4 p_1 + 6 p_2 + 3 p_3$. Điểm $(3, 1)$ làm cho cả ba hàng đều chặt và có giá trị $11$. Các giá $p = (2 - 3t, \ t, \ 1 + 2t)$ với $0 \le t \le \frac23$ làm cho cả hai hàng đối ngẫu đều chặt và có giá trị $11$, nên chúng tối ưu. Với $t = \frac13$, ta được $p = (1, \frac13, \frac53) > 0$. Vậy mọi nghiệm tối ưu $x$ có $w = 0$, và $(3, 1)$ là điểm tối ưu duy nhất. Phân hoạch tối ưu là $B = \{ x_1, x_2 \}$ và $N = \{ w_1, w_2, w_3 \}$. Cặp với $p = (2, 0, 1)$ là tối ưu nhưng không bù chặt, vì $w_2 = 0$ và $p_2 = 0$.
:::

::: example ex:lpcx-tie (Một trường hợp hòa)
Cực đại hóa $x_1 + 3 x_2$ trên cùng tập đó. Các đỉnh $(0, 0)$, $(3, 0)$, $(3, 1)$, $(0, 2)$ cho $0, 3, 6, 6$, nên mặt tối ưu là đoạn thẳng từ $(0, 2)$ đến $(3, 1)$ trên hàng thứ hai. Trung điểm $x = (1.5, 1.5)$ của nó có $w = (1, 0, 1.5)$. Điều kiện bù với $x_1, x_2, w_1, w_3 > 0$ buộc $p_1 = p_3 = 0$ và $p_2 = 1$, nên $p = (0, 1, 0)$ là giá tối ưu duy nhất. Ở đây $B = \{ x_1, x_2, w_1, w_3 \}$ và $N = \{ w_2 \}$, và trung điểm cùng với $p$ là một cặp bù chặt. Một đỉnh như $(3, 1)$ có $w_3 = 0$ và $p_3 = 0$, nên nó tối ưu nhưng không bù chặt.
:::

Định lý cần một hàm mục tiêu tuyến tính. Bài toán lồi $\min x^2$ với $x \ge 0$ có nghiệm duy nhất $x = 0$, và nhân tử duy nhất của nó là $s = 2x = 0$. Vậy $x + s = 0$, và không có cặp bù chặt nào.

::: check chk:lpcx-faces
1. Viết $[0, 1]^2$ bằng các hàng $-x_1 \le 0$, $-x_2 \le 0$, $x_1 \le 1$, $x_2 \le 1$. Tìm $I(F)$ cho mỗi mặt trong chín mặt khác rỗng của nó.
2. Cho $P = \{ x \in \mathbb{R}^2 : x_1 \ge 0 \}$. Tập này có những mặt nào, và những vectơ $c$ nào cho các mặt đó?
3. Trong @ex:lpcx-volume-program, giá trị nào của $t$ cho vectơ giá $(2, 0, 1)$, và giá trị nào cho $(0, \frac23, \frac73)$?
:::
