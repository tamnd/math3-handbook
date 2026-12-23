---
title: "Tâm và điểm bất động"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/03-catz-centres.md
source_hash: "8bba5a27"
translator: agent
reviewed_by: ""
---

Nếu hai hình cầu có cùng bán kính đều chứa một tập $Y$, thì một hình cầu nhỏ hơn quanh trung điểm của hai tâm cũng chứa tập này (@fig:catz-centre). Theo bất đẳng thức CN, nếu $Y \subseteq B(x, r) \cap B(x', r)$ và $m$ là trung điểm của $[x, x']$, thì
$$ d(m, y)^2 \leq r^2 - \tfrac14 d(x, x')^2 \qquad \text{với mọi } y \in Y . $$ {#eq:catz-smaller-ball}

::: figure fig:catz-centre {fig=g17-catz-centre width=0.8}
Hai đường tròn bán kính $1.5$ có các tâm $x, x'$ cách nhau một khoảng $1.8$, và một tập $Y$ nằm trong cả hai. Tập này cũng nằm trong hình cầu bán kính $1.2$ quanh trung điểm $m$.
:::

::: proposition prop:catz-centre (Tâm của một tập bị chặn)
Cho $X$ là một không gian CAT(0) đầy đủ, và cho $Y \subseteq X$ bị chặn và khác rỗng. Cho $r_Y$ là cận dưới đúng của mọi $r$ sao cho $Y \subseteq B(x, r)$ với một $x \in X$ nào đó. Có đúng một điểm $c_Y$ với $Y \subseteq B(c_Y, r_Y)$.
:::

::: proof
Nếu $Y \subseteq B(x, r) \cap B(x', r)$, thì @eq:catz-smaller-ball và cách chọn $r_Y$ cho $r_Y^2 \leq r^2 - \frac14 d(x, x')^2$, tức là
$$ d(x, x')^2 \leq 4(r^2 - r_Y^2) . $$
Với $r = r_Y$, điều này cho thấy có không quá một tâm. Bây giờ chọn các điểm $x_n$ và các bán kính $r_n$ với $Y \subseteq B(x_n, r_n)$ và $r_n \to r_Y$. Với $k, n \geq N$, ta có $d(x_k, x_n)^2 \leq 4(\max(r_k, r_n)^2 - r_Y^2)$, và số này nhỏ khi $N$ lớn. Vậy $(x_n)$ là một dãy Cauchy. Vì $X$ đầy đủ, dãy này có một giới hạn $c_Y$, và $d(c_Y, y) = \lim d(x_n, y) \leq r_Y$ với mọi $y \in Y$.
:::

Điểm $c_Y$ là **tâm ngoại tiếp của một tập bị chặn** $Y$, và $r_Y$ là bán kính ngoại tiếp của nó. Trong một không gian hyperbolic, các tâm chỉ là duy nhất sai khác một sai số bị chặn (@lem:hypg-quasi-centre). Ở đây, mỗi phép đối xứng của $Y$ phải cố định tâm.

::: theorem thm:catz-fixed-point (Định lý điểm bất động)
Cho một nhóm $G$ tác động lên một không gian CAT(0) đầy đủ $X$, và giả sử có một quỹ đạo $Gx$ bị chặn. Khi đó tập các điểm mà toàn bộ $G$ cố định là khác rỗng, đóng và lồi. Nói riêng, mỗi nhóm hữu hạn tác động lên $X$ đều có một điểm bất động.
:::

::: proof
Đặt $Y = Gx$ và cho $c$ là tâm của nó. Với $g \in G$, ta có $gY = Y$, nên $Y = gY \subseteq B(gc, r_Y)$. Theo tính duy nhất, $gc = c$. Tập các điểm bất động là đóng, vì mỗi $g$ là liên tục. Nếu $g$ cố định $y$ và $z$, thì nó biến đường trắc địa $[y, z]$ thành một đường trắc địa từ $y$ đến $z$. Đó chính là đường ban đầu, nên $g$ cố định mỗi điểm của nó.
:::

Tính đầy đủ là cần thiết. Không gian $X$ gồm mọi dãy số thực chỉ có hữu hạn số hạng khác $0$ có một tích trong, nhưng nó không đầy đủ. Cho $G$ là nhóm sinh bởi các ánh xạ $g_n$ thay số hạng $v_n$ bằng $2 \cdot 2^{-n} - v_n$. Quỹ đạo của $0$ bị chặn. Một điểm bất động sẽ có $v_n = 2^{-n}$ với mọi $n$, và dãy này không thuộc $X$.

::: lemma lem:catz-proper (Tác động hình học cần không gian mêtric riêng)
Nếu một nhóm $G$ tác động một cách hình học lên một không gian mêtric $X$, thì $X$ là riêng, và do đó cũng đầy đủ.
:::

::: proof
Cho $K$ là tập compact với $X = \bigcup_{g \in G} gK$, và cho $B$ là một hình cầu đóng. Có một hình cầu lớn hơn $B'$ chứa $B$ và $K$. Nếu $gK \cap B \neq \emptyset$, thì $gB' \cap B' \neq \emptyset$, và điều này chỉ đúng với hữu hạn $g$. Vậy $B$ là một tập con đóng của hợp của hữu hạn tập compact $gK$, và nó compact.
:::

::: corollary cor:catz-finite-subgroups (Các nhóm con hữu hạn)
Cho một nhóm $G$ tác động một cách hình học lên một không gian CAT(0) $X$. Khi đó $G$ chỉ có hữu hạn lớp liên hợp các nhóm con hữu hạn.
:::

::: proof
Cho $K$ là tập compact với $X = \bigcup gK$, và cho $B$ là một hình cầu chứa $K$. Tập $E = \{ g \in G : gB \cap B \neq \emptyset \}$ là hữu hạn. Theo @lem:catz-proper và @thm:catz-fixed-point, một nhóm con hữu hạn $F$ cố định một điểm $x \in X$ nào đó. Viết $x = gy$ với $g \in G$ và $y \in K$. Khi đó $g^{-1}Fg$ cố định $y$, nên $g^{-1}Fg \subseteq E$. Một tập hữu hạn chỉ có hữu hạn tập con.
:::

## Phép chiếu

Cũng lập luận đó cho ta điểm gần nhất với một điểm cho trước trong một tập lồi.

::: proposition prop:catz-projection (Điểm gần nhất)
Cho $X$ là một không gian CAT(0), và cho $C \subseteq X$ là một tập lồi, khác rỗng và đầy đủ.

1. Với mỗi $x \in X$, có đúng một điểm $\pi(x) \in C$ với $d(x, \pi(x)) = \inf_{y \in C} d(x, y)$.
2. Với $y \in C$, ta có $d(x, y)^2 \geq d(x, \pi(x))^2 + d(\pi(x), y)^2$.
3. Ta có $d(\pi(x), \pi(x')) \leq d(x, x')$ với mọi $x, x' \in X$.
:::

::: proof
1. Cho $\rho$ là cận dưới đúng đó. Nếu $y, y' \in C$ thỏa mãn $d(x, y), d(x, y') \leq r$, thì trung điểm của chúng nằm trong $C$. Vậy @eq:catz-cn cho $\rho^2 \leq r^2 - \frac14 d(y, y')^2$, và ta tiếp tục như với @prop:catz-centre.
2. Cho $c \colon [0, L] \to C$ là đường trắc địa từ $\pi(x)$ đến $y$, và đặt $f(s) = d(x, c(s))^2 - s^2$. Hàm này là lồi, và $f(s) \geq f(0) - s^2$ vì $\pi(x)$ là điểm gần nhất. Với $0 < s \leq L$, tính lồi cho $\frac{f(L) - f(0)}{L} \geq \frac{f(s) - f(0)}{s} \geq -s$. Cho $s \to 0$. Khi đó $f(L) \geq f(0)$, và đây là điều cần chứng minh.
3. Đặt $p = \pi(x)$ và $p' = \pi(x')$. Theo phần 2, các đường chéo của tứ giác $x, p, p', x'$ thỏa mãn
$$ d(x, p')^2 + d(x', p)^2 \geq d(x, p)^2 + d(x', p')^2 + 2d(p, p')^2 . $$
Theo @eq:catz-four-points, vế trái không quá $d(x, p)^2 + d(p, p')^2 + d(p', x')^2 + d(x', x)^2$. Vậy $d(p, p')^2 \leq d(x, x')^2$.
:::

Nếu $C$ là một không gian con đóng của một không gian Hilbert, thì @thm:hilb-decomposition chứa phần 1 và phần 2, và phần 2 là một đẳng thức.

::: check chk:catz-centres
1. Tìm tâm ngoại tiếp và bán kính ngoại tiếp của bốn đỉnh của một hình vuông trong mặt phẳng. Làm điều tương tự với ba đầu mút của một kiềng ba chân có các chân $1$, $2$ và $3$.
2. Cho $C$ là một đường trắc địa hai phía trong một cây và $x$ là một điểm nằm ngoài nó. Mô tả $\pi(x)$. Với những $y \in C$ nào thì phần 2 của @prop:catz-projection là một đẳng thức?
:::
