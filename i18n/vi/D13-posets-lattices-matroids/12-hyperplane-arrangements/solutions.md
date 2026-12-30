---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/solutions.md
source_hash: "8e2bae1d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:har-opening

1. Mặt phẳng có $\mu = 1$, mỗi đường thẳng trong hai đường thẳng có $\mu = -1$, và điểm chung của chúng có $\mu = 1$. Đa thức là $t^2 - 2t + 1$, và giá trị $4$ tại $t = -1$ là số phần.
2. Các điểm là $abd$, $ac$, $bc$ và $cd$. Điểm $abd$ nằm trên ba đường thẳng, nên nó có $\mu = 2$. Đa thức là $t^2 - 4t + (2 + 1 + 1 + 1) = t^2 - 4t + 5$, với giá trị $10$ tại $t = -1$.
3. Một điểm $(x, y)$ không nằm trên đường thẳng nào khi $x \notin \{0, 1, 2\}$. Ba giá trị này khác nhau với $p \ge 3$, nên số đếm là $(p - 3) p = p^2 - 3p$. Đây là đa thức $t^2 - 3t$ của trường hợp 4 tại $t = p$.
:::

::: answer chk:har-arrangements

1. Cả hai vectơ pháp tuyến đều là $1$, nên hạng là $1$. Giao là tập rỗng, nên sắp xếp này không phải là sắp xếp tâm. Nó là cốt yếu, vì hạng là $1 = n$.
2. Phương trình $2x + 2y = 2$ là hai lần phương trình $x + y = 1$, nên hai phương trình này xác định cùng một đường thẳng. Đường thẳng $x + y = 2$ song song với nó. Sắp xếp có hai đường thẳng.
3. Các vectơ pháp tuyến $(1, -1, 0)$ và $(0, 1, -1)$ cho $W = \{ w : w_1 = w_2 = w_3 \}$, đường thẳng sinh bởi $(1, 1, 1)$. Lấy $U = \{ x : x_3 = 0 \}$ và $\varphi(y_1, y_2) = (y_1, y_2, 0)$. Dạng cốt yếu gồm các đường thẳng $y_1 = y_2$ và $y_2 = 0$ của $\mathbb{K}^2$.
:::

::: answer chk:har-intersections

1. Hai điểm khác nhau có giao là tập rỗng, nên ba cặp điểm không có cận trên. Một điểm và đường thẳng không đi qua nó cũng rời nhau: $ab$ và $c$, $ac$ và $b$, $bc$ và $a$. Hai đường thẳng cắt nhau tại một điểm, và điểm đó là một cận trên.
2. Tập sắp thứ tự $L(\mathcal{A})$ gồm $\mathbb{K}$ nằm dưới $m$ điểm. Mỗi điểm có $\mu = -1$, nên $\chi(\mathcal{A}, t) = t - m$.
3. Mỗi $x \in L(\mathcal{A})$ chứa $\bigcap \mathcal{A}$, và tập này có số chiều $n - r$ theo @eq:har-dim. Vậy mỗi số mũ $\dim x$ ít nhất là $n - r$. Giá trị $\chi(\mathcal{A}, 1)$ là tổng của $\mu(\hat{0}, x)$ trên dàn $L(\mathcal{A})$. Nếu $\mathcal{A}$ khác rỗng, thì $\hat{1} \neq \hat{0}$, và tổng này bằng $0$ theo @eq:mob-recursion.
:::

::: answer chk:har-recursion

1. Ba đường thẳng song song, nên các tập con tâm là $\emptyset$ và ba tập gồm một đường thẳng. Từ đó ta được $t^2 - 3t$.
2. Phép xóa cho đường thẳng $x_2 = 0$ trong $\mathbb{K}^2$, với $\chi = t^2 - t$. Phép hạn chế tại $H$ cho một điểm của một đường thẳng, với $\chi = t - 1$. Vậy $\chi = t^2 - t - (t - 1) = (t - 1)^2$.
3. Nón là $\{H_0\}$ với $H_0 = \{ x_1 = 0 \}$ trong $\mathbb{K}^1$, và $\chi = t - 1$. Sắp xếp rỗng trong $\mathbb{K}^0$ có $\chi = t^0 = 1$, và $(t - 1) \cdot 1 = t - 1$.
:::

::: answer chk:har-finite-field

1. Ở đây $\chi(\mathcal{A}, t) = t - 3$. Mỗi cặp $\{0, 2\}$ và $\{0, 6\}$ chỉ có một định thức con cỡ $2 \times 2$, lần lượt là $2$ và $6$. Vậy $2$ và $3$ chia hết $N$ với mọi cách chọn. Với $p = 2$, ba điểm trở thành một điểm, và số đếm là $1 \neq \chi(\mathcal{A}, 2) = -1$. Với $p = 3$, chúng trở thành $0$ và $2$, và số đếm là $1 \neq 0$. Với $p \ge 5$, ba điểm vẫn khác nhau, và số đếm là $p - 3$.
2. Một điểm không nằm trên đường thẳng nào khi $x \neq 0$ và $y \notin \{0, -x\}$. Hai giá trị này khác nhau, nên số đếm là $(p - 1)(p - 2)$ với mọi số nguyên tố. Mỗi tập con của ba đường thẳng này có một định thức con $\pm 1$ với cỡ thích hợp, và mọi $b_H$ đều bằng $0$, nên định thức con đó dùng được cho cả hai ma trận. Vậy có thể có $N = 1$.
3. Có. Cặp $\{x = y, x = -y\}$ có định thức con $2$, mỗi tập con khác của bốn đường thẳng này có một định thức con $\pm 1$ với cỡ thích hợp, và mọi $b_H$ đều bằng $0$. Vậy $N$ có thể là một lũy thừa của $2$. Số đếm tại $p = 3$ là $(3 - 1)(3 - 3) = 0 = \chi(\mathcal{A}, 3)$.
:::

::: answer chk:har-graphs

1. Đường đi này là một cây, nên $\chi = P(G, t) = t (t - 1)^2$. Dạng cốt yếu của nó là hai đường thẳng cắt nhau, như trong @chk:har-arrangements.
2. Sắp xếp $\mathcal{A}_G$ là tập rỗng, và $\chi(\mathcal{A}_G, t) = t^n = P(G, t)$.
3. Bốn tọa độ phải khác nhau: có $5 \cdot 4 \cdot 3 \cdot 2 = 120$ điểm của $\mathbb{F}_5^4$, và $3 \cdot 2 \cdot 1 \cdot 0 = 0$ điểm của $\mathbb{F}_3^4$.
:::

::: answer chk:har-deformations

1. Sắp xếp $\mathcal{C}_2$ gồm ba đường thẳng song song, như trong trường hợp 4 của @sec:har-opening, nên $\chi = t (t - 3)$. Công thức @eq:har-catalan với $n = 2$ cũng là $t (t - 3)$.
2. Theo chứng minh của @thm:har-shi, ghế $x_1 - 1$ của một điểm thuộc $X$ là ghế trống. Khi $p = n$, cả $n$ người ngồi kín mọi ghế, nên $X$ là tập rỗng. Công thức cho $n (n - n)^{n-1} = 0$ với $n \ge 2$.
3. Điểm mới là $(0, 1, 4)$. Người $1$ và người $2$ ngồi ở các ghế $0$ và $1$ theo thứ tự tăng, nên điểm này thuộc $X$. Các khối của nó là $\{1, 2\}$, $\emptyset$, $\{3\}$ và $\emptyset$.
:::

::: answer chk:har-supersolvable

1. Sắp xếp này là sắp xếp tâm có hạng $2$. Xích $\hat{0} \lessdot H \lessdot \{0\}$ cho $e_1 = 1$ và $e_2 = m - 1$, nên $\chi = (t - 1)(t - m + 1)$.
2. Thứ tự $4, 1, 2, 3$ là một thứ tự khử hoàn hảo, với $d = (1, 2, 1, 0)$. Theo @prop:glt-chordal và @prop:har-graphical, $\chi = t (t - 1)^2 (t - 2)$.
3. Điều kiện là $x_1$ chia hết $p_1$. Vậy $(x_1, 0)$ và $(0, 1)$ tạo thành một cơ sở có các bậc $1$ và $0$, và $(t - 1) t = t^2 - t$ là $\chi$ của một đường thẳng trong $\mathbb{K}^2$.
:::

## Bài tập

::: solution exr:har-coordinate
Với $S \subseteq [k]$, cho $x_S$ là giao của các siêu phẳng $x_i = 0$ với $i \in S$. Nó chứa $0$ và có số chiều $n - \lvert S \rvert$, và các tập $S$ khác nhau cho các không gian con khác nhau. Vậy $L(\mathcal{A}) = \{ x_S : S \subseteq [k] \}$, và $x_S \supseteq x_{S'}$ khi và chỉ khi $S \subseteq S'$. Do đó $S \mapsto x_S$ là một phép đẳng cấu từ $B_k$ lên $L(\mathcal{A})$. Theo @thm:mob-boolean, $\mu(x_S) = (-1)^{\lvert S \rvert}$, và định lý nhị thức cho
$$ \chi(\mathcal{A}, t) = \sum_{j=0}^{k} \binom{k}{j} (-1)^j t^{n-j} = t^{n-k} (t - 1)^k . $$
:::

::: solution exr:har-parallel
Hai siêu phẳng bất kỳ trong số này rời nhau, vì $a \cdot x$ không thể bằng cả $b_i$ lẫn $b_j$. Vậy các tập con tâm là $\emptyset$ và $m$ tập gồm một siêu phẳng, và @eq:har-whitney cho $t^n - m t^{n-1} = t^{n-1} (t - m)$.
:::

::: solution exr:har-square
Tập sắp thứ tự $L(\mathcal{A})$ gồm mặt phẳng, bốn đường thẳng và bốn điểm $(0, 0)$, $(0, 1)$, $(1, 0)$ và $(1, 1)$. Mỗi điểm nằm trên hai đường thẳng, nên nó có $\mu = 1$, và mỗi đường thẳng có $\mu = -1$. Vậy $\chi = t^2 - 4t + 4 = (t - 2)^2$, với giá trị $9$ tại $t = -1$. Các đường thẳng đứng chia mặt phẳng thành ba dải, và các đường thẳng nằm ngang chia mỗi dải thành ba phần: có $9$ phần.
:::

::: solution exr:har-product
Cho $\mathcal{C} \subseteq \mathcal{A}$ và $\mathcal{D} \subseteq \mathcal{B}$, và cho $\mathcal{E}$ là tập các siêu phẳng tương ứng của $\mathcal{A} \times \mathcal{B}$. Khi đó $\bigcap \mathcal{E} = (\bigcap \mathcal{C}) \times (\bigcap \mathcal{D})$. Tập này khác rỗng khi và chỉ khi cả hai nhân tử đều khác rỗng, và khi đó số chiều của nó là $\dim \bigcap \mathcal{C} + \dim \bigcap \mathcal{D}$. Với các tập khác rỗng, $x \times y \supseteq x' \times y'$ khi và chỉ khi $x \supseteq x'$ và $y \supseteq y'$. Vậy $(x, y) \mapsto x \times y$ là một phép đẳng cấu từ $L(\mathcal{A}) \times L(\mathcal{B})$ lên $L(\mathcal{A} \times \mathcal{B})$. Mỗi tập con $\mathcal{E}$ đến từ một cặp $(\mathcal{C}, \mathcal{D})$ duy nhất, với $\lvert \mathcal{E} \rvert = \lvert \mathcal{C} \rvert + \lvert \mathcal{D} \rvert$. Vậy tổng @eq:har-whitney của $\mathcal{A} \times \mathcal{B}$ là tích của hai tổng ứng với $\mathcal{A}$ và $\mathcal{B}$.
:::

::: solution exr:har-general
Theo @def:har-general-position, một tập con $\mathcal{B}$ là tập con tâm khi và chỉ khi $\lvert \mathcal{B} \rvert \le n$, và khi đó $\dim \bigcap \mathcal{B} = n - \lvert \mathcal{B} \rvert$. Có $\binom{m}{k}$ tập con gồm $k$ phần tử, nên @eq:har-whitney cho công thức này. Với $n = 2$, nó là $t^2 - m t + \binom{m}{2}$, như trong @ex:har-general-lines.
:::

::: solution exr:har-braid-zero
*Bằng phép đếm.* Cho $p > n$ là một số nguyên tố không chia hết $N$. Một điểm của $\mathbb{F}_p^n$ không nằm trên siêu phẳng nào khi $x_1 \neq 0$, $x_2 \notin \{0, x_1\}$, và cứ thế tiếp tục. Giá trị $x_k$ phải tránh $k$ giá trị khác nhau $0, x_1, \dots, x_{k-1}$, nên số đếm là $(p - 1)(p - 2) \cdots (p - n)$. Bây giờ @thm:har-finite-field cho công thức.

*Bằng một đồ thị.* Lấy sắp xếp bện $\mathcal{B}_{n+1}$ trong $\mathbb{Q}^{n+1}$, tức là sắp xếp của đồ thị $K_{n+1}$. Không gian con $W$ của nó sinh bởi $(1, \dots, 1)$. Lấy $U = \{ x_{n+1} = 0 \}$ và $\varphi(y) = (y, 0)$. Khi đó $x_i = x_j$ cho $y_i = y_j$, và $x_i = x_{n+1}$ cho $y_i = 0$. Vậy $\mathcal{A}$ là một dạng cốt yếu của $\mathcal{B}_{n+1}$. Theo @eq:har-essential và @eq:har-braid, ta có $t \, \chi(\mathcal{A}, t) = t (t - 1) \cdots (t - n)$.
:::

::: solution exr:har-type-b
Cho $p$ là một số nguyên tố lẻ không chia hết $N$, với $p > 2n$. Có $p - 1$ cách chọn $x_1 \neq 0$. Sau đó $x_k$ phải tránh các giá trị $0, \pm x_1, \dots, \pm x_{k-1}$. Có $2k - 1$ giá trị như vậy và chúng khác nhau: $x_j \neq -x_j$ vì $x_j \neq 0$ và $p$ lẻ, và $x_i \neq \pm x_j$ với $i < j < k$ theo các cách chọn trước đó. Vậy có $p - 2k + 1$ cách chọn $x_k$, và số đếm là $(p - 1)(p - 3) \cdots (p - 2n + 1)$. @thm:har-finite-field cho công thức.
:::

::: solution exr:har-linial
Với $n = 3$, hai vectơ bất kỳ trong các vectơ pháp tuyến $(1, -1, 0)$, $(1, 0, -1)$ và $(0, 1, -1)$ đều độc lập, nên mỗi cặp siêu phẳng là tập con tâm có hạng $2$. Phương trình thứ nhất và phương trình thứ ba cho $x_1 - x_3 = 2$, nên cả ba siêu phẳng không tạo thành một tập con tâm. @eq:har-whitney cho $t^3 - 3t^2 + 3t$. Chương trình cho kết quả sau.

| $n$ | $\chi(t)$ | $(-1)^n \chi(-1)$ |
| --- | --- | --- |
| $1$ | $t$ | $1$ |
| $2$ | $t^2 - t$ | $2$ |
| $3$ | $t^3 - 3t^2 + 3t$ | $7$ |
| $4$ | $t^4 - 6t^3 + 15t^2 - 14t$ | $36$ |
| $5$ | $t^5 - 10t^4 + 45t^3 - 100t^2 + 90t$ | $246$ |

Với $n = 4$, đa thức là $t (t - 2)(t^2 - 4t + 7)$. Các nhân tử $t^2 - 3t + 3$ và $t^2 - 4t + 7$ có biệt thức âm. Với $n = 5$, $f(t) = t^4 - 10t^3 + 45t^2 - 100t + 90$ dương với $t \le 0$, và $f(1) = 26$, $f(2) = 6$, $f(3) = 6$, $f(5) = 90$, $f(6) = 246$ và $f(9) = 2106$. Với $t \ge 10$, ta có $t^4 \ge 10t^3$ và $45t^2 \ge 100t$, nên $f(t) > 0$. Một nghiệm nguyên phải là ước của $90$, nên $f$ không có nghiệm nguyên. Chỉ các trường hợp $n = 1$ và $n = 2$ tách được thành các nhân tử như vậy.
:::

::: solution exr:har-four-cycle
Theo @thm:vcol-deletion-contraction với cạnh $14$, $P(G, t)$ là đa thức sắc độ của đường đi $1, 2, 3, 4$ trừ đi đa thức sắc độ của một tam giác:
$$ P(G, t) = t (t - 1)^3 - t (t - 1)(t - 2) = t (t - 1)(t^2 - 3t + 3) . $$
Theo @prop:har-graphical, đây là $\chi(\mathcal{A}_G, t)$. Nếu $\mathcal{A}_G$ siêu giải được, thì @thm:har-supersolvable chỉ cho các nghiệm nguyên. Nhưng $t^2 - 3t + 3$ có biệt thức $-3$ và không có nghiệm thực.
:::

::: solution exr:har-semiorder
Với mỗi cặp có thứ tự $(i, j)$ có $i \neq j$, siêu phẳng $x_j - x_i = 1$ thuộc $\mathcal{A}$, và mỗi $H \in \mathcal{A}$ có dạng này với một cặp có thứ tự duy nhất. Phương trình được chọn của nó là $x_j - x_i = 1$ hoặc $x_i - x_j = -1$, nên $a_H \cdot x - b_H$ là $\pm (x_j - x_i - 1)$, với một dấu cố định.

1. Gán cho $i$ đoạn $[x_i, x_i + 1]$. Khi đó $i <_x j$ khi và chỉ khi đầu mút phải của đoạn của $i$ nhỏ hơn đầu mút trái của đoạn của $j$. Quan hệ này không phản xạ, và từ $x_i + 1 < x_j$ và $x_j + 1 < x_k$ ta được $x_i + 1 < x_k$. Vậy $<_x$ là một thứ tự bộ phận có một biểu diễn bằng các đoạn có độ dài $1$, tức là một nửa thứ tự. Quan hệ $i <_x j$ nói rằng $x_j - x_i - 1 > 0$, và điều này chỉ phụ thuộc vào dấu của $a_H \cdot x - b_H$ với một $H$. Vậy nó chỉ phụ thuộc vào miền.
2. Cho $<_x \; = \; <_y$. Với mỗi cặp có thứ tự, $x_j - x_i - 1$ và $y_j - y_i - 1$ đều khác $0$, và số thứ nhất dương khi và chỉ khi số thứ hai dương. Vậy chúng có cùng dấu, và $x$ và $y$ thuộc cùng một miền.
3. Cho $D$ là tập hữu hạn các số $\ell(j) - \ell(i)$ với $i \neq j$. Chọn $c$ với $0 < c < 1$ sao cho $1/c \notin D$ và $1/c$ nhỏ hơn mỗi phần tử của $D$ lớn hơn $1$. Với $x = c \, \ell$, số $x_j - x_i = c (\ell(j) - \ell(i))$ khác $1$, nên $x$ không nằm trên siêu phẳng nào. Ngoài ra $x_i + 1 < x_j$ khi và chỉ khi $\ell(j) - \ell(i) > 1/c$. Không có phần tử nào của $D$ thuộc $(1, 1/c]$, nên điều này đúng khi và chỉ khi $\ell(j) - \ell(i) > 1$, tức là khi và chỉ khi $i <_P j$.
4. Theo các phần 1 đến 3, phép tương ứng miền của $x$ với $<_x$ là một song ánh lên tập các nửa thứ tự. Trên $[3]$, các tập sắp thứ tự là: phản xích ($1$), một quan hệ ($6$), một xích ($6$), một phần tử nằm dưới hai phần tử kia ($3$), và một phần tử nằm trên hai phần tử kia ($3$). Mỗi tập trong số này đều là một nửa thứ tự. Gán đầu mút trái $0$ cho mỗi phần tử của phản xích. Với $a < b$ và $c$ đứng riêng, gán cho $a, b, c$ các đầu mút trái $0, 2, 1$. Với $a < b < c$, dùng $0, 2, 4$. Với $a$ nằm dưới $b$ và $c$, dùng $0, 2, 2$, và với $a$ nằm trên $b$ và $c$, dùng $2, 0, 0$. Vậy có $19$ nửa thứ tự, và $(-1)^3 \chi(\mathcal{A}, -1) = 1 + 6 + 12 = 19$.

Các bài giảng của Stanley chứng minh cùng song ánh này cho các đoạn có độ dài tùy ý cho trước [@stanley2007, Proposition 5.16]. Với $n = 4$, chương trình cho $(-1)^4 \chi(\mathcal{A}, -1) = 183$.
:::

::: solution exr:har-chordal
Dùng quy nạp theo $\lvert E \rvert$. Nếu $r = 0$, thì $E = \emptyset$, vì mỗi cạnh của một đồ thị không có khuyên có hạng $1$, và $G$ là đồ thị dây cung. Giả sử $r \ge 1$, và cho $c$ là số thành phần của $G$.

1. Một đoạn của một dàn chứa hội và giao của hai phần tử bất kỳ thuộc nó. Vậy @eq:glt-modular với $x_i$ và mỗi $y \le X$ đúng trong $[\emptyset, X]$. Trong một đồ thị, $e \in \operatorname{cl}(F)$ khi và chỉ khi hai đầu mút của $e$ nằm trong cùng một thành phần của đồ thị có tập cạnh $F$, theo @def:mtd-closure và @eq:mtd-graph-rank. Với $F \subseteq X$, bao đóng này nằm trong $\operatorname{cl}(X) = X$, nên các bao đóng của $F$ trong $G$ và trong $G_X$ trùng nhau. Vậy các phẳng của $G_X$ là các phẳng của $G$ nằm trong $X$.
2. Theo @eq:mtd-graph-rank, $G_X$ có $c + 1$ thành phần. Mỗi $e \in D$ không thuộc phẳng $X$, nên hai đầu mút của nó nằm trong hai thành phần khác nhau của $G_X$. Nếu $e$ và $f$ trong $D$ nối hai cặp thành phần khác nhau, thì $X \cup \{e, f\}$ sẽ có hạng $r + 1$. Vậy mọi cạnh của $D$ đều nối cùng hai thành phần $S$ và $T$. Mỗi cạnh nối $S$ và $T$ không thuộc $X$, nên $D$ là tập các cạnh này, và $D \neq \emptyset$.
3. Giả sử $e = s_1 t_1$ và $f = s_2 t_2$ có bốn đầu mút khác nhau, với $s_i \in S$ và $t_i \in T$. Bao đóng $Y$ của $\{e, f\}$ là $\{e, f\}$, có hạng $2$. Vì $X \cup \{e\}$ có hạng $r$, ta có $X \vee Y = E$, và $X \wedge Y = X \cap Y = \emptyset$. Khi đó @eq:glt-modular trở thành $(r - 1) + 2 = r + 0$, và điều này sai.
4. Vậy hai cạnh bất kỳ của $D$ có một đầu mút chung. Nếu $D$ chỉ có một cạnh, cho $v$ là một đầu mút của cạnh đó, và không còn gì phải chứng minh. Nếu không, cho $e \neq f$ trong $D$ có đầu mút chung $v$, và giả sử $v \in S$. Khi đó $e = v t$ và $f = v t'$ với $t \neq t'$ thuộc $T$. Một cạnh $g \in D$ không có đầu mút $v$ sẽ phải chứa $t$ và $t'$, nhưng $g$ có một đầu mút thuộc $S$. Vậy $D = \{ v t_1, \dots, v t_k \}$. Với $i \neq j$, cho $Y$ là bao đóng của $\{ v t_i, v t_j \}$, có hạng $2$. Như ở bước 3, $X \vee Y = E$, nên @eq:glt-modular cho $r(X \cap Y) = 1$. Cạnh duy nhất của $Y$ có thể nằm ngoài $D$ là $t_i t_j$, nên $t_i t_j \in E$.
5. Theo bước 1 và @prop:har-graphical, $\mathcal{A}_{G_X}$ siêu giải được, và $\lvert X \rvert < \lvert E \rvert$. Theo giả thiết quy nạp, $G_X$ là đồ thị dây cung. Cho $C$ là một chu trình có độ dài ít nhất $4$ trong $G$. Nếu $C$ không có cạnh nào của $D$, thì nó là một chu trình của $G_X$ và có một dây cung. Nếu không, mỗi bước của $C$ dọc theo một cạnh của $D$ đi từ $S$ sang $T$ hoặc ngược lại, và $C$ quay về chỗ ban đầu, nên nó có một số chẵn cạnh như vậy. Mọi cạnh trong số đó đều chứa $v$, và đỉnh này có hai cạnh trong $C$. Vậy $C$ chứa $v t_i$ và $v t_j$ với $i \neq j$. Cạnh $t_i t_j$ nối hai đỉnh ở khoảng cách $2$ trên $C$, nên nó không phải là cạnh của $C$, và nó là một dây cung.

Các bài giảng của Stanley phát biểu cả hai chiều [@stanley2007, Corollary 4.10].
:::

::: solution exr:har-lean
Tập các điểm này tách thành một tích: tập các điểm có $x \neq 0$ nhân với tập các điểm có $y \neq 0$. Mỗi nhân tử là `univ.erase 0`, với $p - 1$ phần tử theo `ZMod.card`.

```lean
import Mathlib

theorem card_off_axes (p : ℕ) [NeZero p] :
    (Finset.univ.filter (fun v : ZMod p × ZMod p => v.1 ≠ 0 ∧ v.2 ≠ 0)).card
      = (p - 1) ^ 2 := by
  have h : Finset.univ.filter (fun v : ZMod p × ZMod p => v.1 ≠ 0 ∧ v.2 ≠ 0)
      = (Finset.univ.filter (fun x : ZMod p => x ≠ 0)) ×ˢ
        (Finset.univ.filter (fun y : ZMod p => y ≠ 0)) := by
    ext v
    simp [Finset.mem_product]
  have h1 : (Finset.univ.filter (fun x : ZMod p => x ≠ 0)).card = p - 1 := by
    rw [Finset.filter_ne' Finset.univ (0 : ZMod p),
      Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, ZMod.card]
  rw [h, Finset.card_product, h1, sq]
```
:::
