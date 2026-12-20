---
title: Hình cầu, tập bị chặn và đường kính
source: content/N3-real-analysis/01-metric-spaces/06-ms-balls.md
source_hash: "b797ad10"
translator: agent
reviewed_by: ""
---

Trong N1, giới hạn được định nghĩa bằng các khoảng: $a_n \to L$ khi mỗi khoảng $(L - \varepsilon, L + \varepsilon)$ chứa $a_n$ với mọi $n$ đủ lớn. Khoảng đó là tập các số có khoảng cách tới $L$ nhỏ hơn $\varepsilon$. Trong một không gian mêtric, cùng tập đó là một hình cầu.

::: definition def:ms-ball (Hình cầu mở và hình cầu đóng)
Cho $(X, d)$ là một không gian mêtric, $x \in X$ và $r > 0$. **Hình cầu mở** bán kính $r$ quanh $x$ là
$$ B(x, r) = \{ y \in X : d(x, y) < r \} , $$
và **hình cầu đóng** bán kính $r$ quanh $x$ là
$$ \overline{B}(x, r) = \{ y \in X : d(x, y) \le r \} . $$
:::

::: lean def:ms-ball
:::

Mỗi hình cầu chứa tâm $x$ của nó, vì $d(x, x) = 0 < r$. Trong $\mathbb{R}$, hình cầu mở $B(x, r)$ là khoảng $(x - r, x + r)$ và hình cầu đóng là $[x - r, x + r]$. Trong mặt phẳng, các hình cầu bán kính 1 quanh gốc tọa độ là ba tập của @fig:ms-opening, mỗi tập ứng với một trong các mêtric $d_1$, $d_2$ và $d_\infty$. Trong một không gian con $Y$ của $X$, hình cầu quanh một điểm $y$ của $Y$ là hình cầu của $X$ thu hẹp lại trên $Y$: nó là $B(y, r) \cap Y$. Ví dụ, trong $[0, 1]$ xem như một không gian con của $\mathbb{R}$, hình cầu mở bán kính $\tfrac12$ quanh $0$ là $[0, \tfrac12)$.

## Một bộ sưu tập hình cầu

Với các mêtric khác, hình cầu có những hình dạng khác xa hình tròn, và các hình dạng đó cho biết nhiều điều về một mêtric.

::: example ex:ms-ball-gallery (Hình cầu theo nhiều mêtric)
1. Theo mêtric rời rạc, $B(x, r) = \{x\}$ khi $r \le 1$ và $B(x, r) = X$ khi $r > 1$. Hình cầu đóng $\overline{B}(x, 1)$ là toàn bộ $X$, trong khi hình cầu mở cùng bán kính là $\{x\}$.
2. Theo khoảng cách 3-adic trên $\mathbb{Z}$, hình cầu mở $B(0, 1)$ là tập các số nguyên $n$ với $|n|_3 < 1$, tức là các bội của 3. Nó chứa $-6$, $-3$, 0, 3 và 6, và không chứa số nguyên nào nằm giữa chúng.
:::

Để có thêm một ví dụ, hãy hình dung một đất nước trong đó mỗi tuyến đường sắt đều chạy qua thủ đô, như người ta từng nói các tuyến đường sắt của Pháp đều chạy qua Paris. Đặt thủ đô tại gốc tọa độ $P$ của mặt phẳng, và viết $\lVert x \rVert$ cho độ dài Euclid của một điểm $x$. Nếu hai điểm $x$ và $y$ nằm trên cùng một đường thẳng qua $P$, một chuyến tàu đi thẳng từ điểm này tới điểm kia, và khoảng cách là $\lVert x - y \rVert$. Trong trường hợp ngược lại, chuyến đi phải qua thủ đô, và khoảng cách là $\lVert x \rVert + \lVert y \rVert$. Đây là [mêtric đường sắt Pháp]{.idx}, và @exr:ms-railway chứng minh rằng nó là một mêtric.

Cho $x$ là một điểm với $\lVert x \rVert = 1$, và lấy bán kính $r = 2$. Một điểm $y$ không nằm trên đường thẳng qua $P$ và $x$ thuộc $B(x, 2)$ khi $1 + \lVert y \rVert < 2$, tức là khi $\lVert y \rVert < 1$. Một điểm trên đường thẳng đó thuộc hình cầu khi $\lVert y - x \rVert < 2$. Vậy hình cầu là hình tròn mở bán kính 1 quanh $P$ cùng với một đoạn của đường thẳng, từ khoảng cách 1 phía sau $P$ tới khoảng cách 3 phía trước nó, như trong @fig:ms-balls-gallery (b).

::: figure fig:ms-balls-gallery {fig=n3-ms-balls-gallery width=0.95}
Các hình cầu mở theo ba mêtric. (a) Theo mêtric rời rạc trên mặt phẳng, $B(x, 1)$ là điểm $x$ và $B(x, 2)$ là toàn bộ mặt phẳng $X$. (b) Theo mêtric đường sắt Pháp với đầu mối $P$, hình cầu $B(x, 2)$ quanh một điểm $x$ với $\lVert x \rVert = 1$ là một hình tròn mở quanh $P$ cùng một đoạn của đường thẳng qua $P$ và $x$. Các đầu mút rỗng không thuộc hình cầu. (c) Theo khoảng cách 3-adic trên $\mathbb{Z}$, hình cầu $B(0, 1)$ là tập $3\mathbb{Z}$ các bội của 3.
:::

## Tập bị chặn và đường kính

::: definition def:ms-bounded (Tập bị chặn)
Một tập $A$ của một không gian mêtric $X$ là một **tập bị chặn** khi nó nằm trong một hình cầu nào đó: có một điểm $x \in X$ và một bán kính $r > 0$ với $A \subseteq B(x, r)$. Tập rỗng là bị chặn.
:::

::: lean def:ms-bounded
:::

Vậy $A$ là một **tập bị chặn** khi các khoảng cách từ một điểm tới các điểm của $A$ có một cận trên. Việc chọn điểm nào không quan trọng. Nếu $A \subseteq B(x, r)$ và $z$ là một điểm bất kỳ khác, thì mỗi $a \in A$ có $d(z, a) \le d(z, x) + d(x, a) < d(z, x) + r$, nên $A \subseteq B(z, r + d(z, x))$. Trong $\mathbb{R}$, các tập bị chặn là các tập của N1 có một cận dưới và một cận trên (@def:reals-bounded).

Một tập có bị chặn hay không phụ thuộc vào mêtric. Đường thẳng $\mathbb{R}$ không bị chặn theo mêtric thông thường. Theo mêtric $|\arctan x - \arctan y|$ của @ex:ms-metric-from-injection, nó nằm trong hình cầu bán kính 4 quanh 0, nên nó bị chặn. Theo mêtric rời rạc, mọi tập đều bị chặn. Một kích thước của một tập không phụ thuộc vào tâm là đường kính của nó.

::: definition def:ms-diameter (Đường kính)
**Đường kính** của một tập khác rỗng $A$ của một không gian mêtric là
$$ \operatorname{diam} A = \sup \{ d(x, y) : x, y \in A \} , $$
một số không âm hoặc $\infty$. Đường kính của tập rỗng bằng 0.
:::

::: lean def:ms-diameter
:::

Một tập khác rỗng là bị chặn khi và chỉ khi đường kính của nó hữu hạn. Nếu $A \subseteq B(x, r)$ thì $d(a, b) \le d(a, x) + d(x, b) < 2r$ với mọi $a$ và $b$ thuộc $A$, nên $\operatorname{diam} A \le 2r$. Ngược lại, nếu $\operatorname{diam} A = D$ hữu hạn và $a \in A$, thì mỗi điểm của $A$ có khoảng cách tới $a$ không quá $D$, nên $A \subseteq B(a, D + 1)$.

::: example ex:ms-diameters (Đường kính)
1. Trong $\mathbb{R}^n$ với $d_2$, hình cầu $B(x, r)$ có đường kính $2r$: các điểm $x \pm t\,e$ với một vectơ đơn vị $e$ và $t < r$ có khoảng cách $2t$, tiến gần $2r$ tùy ý. Đường kính của một khoảng mở $(a, b)$ là $b - a$, mặc dù không có hai điểm nào của nó có khoảng cách đó.
2. Hình vuông $[0, 1]^2$ có đường kính $\sqrt{2}$ theo $d_2$, $2$ theo $d_1$ và $1$ theo $d_\infty$, mỗi giá trị đạt được tại hai đỉnh đối diện.
3. Theo mêtric rời rạc, một tập có ít nhất hai điểm có đường kính 1. Đặc biệt $B(x, 2) = X$ có đường kính 1, nhỏ hơn nhiều so với hai lần bán kính của nó.
4. Trong một không gian siêu mêtric, $\operatorname{diam} \overline{B}(x, r) \le r$, vì hai điểm $y$ và $z$ của hình cầu có $d(y, z) \le \max(d(y, x), d(x, z)) \le r$.
:::

## Khoảng cách từ một điểm đến một tập

Khoảng cách từ một thị trấn tới bờ biển, hay từ một điểm tới một đường thẳng trong mặt phẳng, là một khoảng cách từ một điểm đến một tập. Đó là khoảng cách nhỏ nhất từ điểm đó tới một điểm của tập, nếu có một khoảng cách nhỏ nhất.

::: definition def:ms-distance-to-set (Khoảng cách từ một điểm đến một tập)
Cho $A$ là một tập khác rỗng của một không gian mêtric $X$, và $x \in X$. **Khoảng cách đến một tập** $A$ từ điểm $x$ là
$$ d(x, A) = \inf \{ d(x, a) : a \in A \} . $$
:::

::: lean def:ms-distance-to-set
:::

Cận dưới đúng tồn tại, vì các khoảng cách không nhỏ hơn 0 (@def:reals-infimum). Số $d(x, A)$ là bán kính của hình cầu mở lớn nhất quanh $x$ không chạm vào $A$. Hình cầu $B(x, d(x, A))$ không chứa điểm nào của $A$, vì mỗi $a \in A$ có $d(x, a) \ge d(x, A)$. Mỗi hình cầu lớn hơn $B(x, r)$ với $r > d(x, A)$ thì có chứa một điểm của $A$, vì $r$ không phải là một cận dưới của các khoảng cách (@fig:ms-distance-to-set).

::: figure fig:ms-distance-to-set {fig=n3-ms-distance-to-set width=0.65}
Khoảng cách $d(x, A)$ từ một điểm $x$ đến một tập $A$ của mặt phẳng. Đường tròn nét đứt bao quanh hình cầu mở lớn nhất quanh $x$ không chạm vào $A$, và nó tiếp xúc với $A$ tại điểm gần nhất $a$. Một điểm thứ hai $y$ có $d(y, A) \le d(y, x) + d(x, A)$: một đường đi từ $y$ tới $A$ qua $x$ không ngắn hơn đường đi tốt nhất.
:::

::: example ex:ms-distance-to-set (Khoảng cách đến các tập)
1. Trong $\mathbb{R}$, $d(x, \mathbb{Z})$ là khoảng cách từ $x$ tới số nguyên gần nhất. Vậy $d(2.3, \mathbb{Z}) = 0.3$ và $d(2.5, \mathbb{Z}) = 0.5$.
2. Trong $\mathbb{R}$, $d(\sqrt{2}, \mathbb{Q}) = 0$, vì mỗi khoảng quanh $\sqrt 2$ chứa các số hữu tỉ, mặc dù $\sqrt{2}$ không thuộc $\mathbb{Q}$. Tương tự, $d(0, (0, 1]) = 0$. Vậy $d(x, A) = 0$ không kéo theo $x \in A$, và cận dưới đúng không nhất thiết là giá trị nhỏ nhất. Chương 2 gọi tập các điểm với $d(x, A) = 0$ là bao đóng của $A$.
:::

Khoảng cách đến một tập thay đổi chậm khi điểm di chuyển.

::: proposition prop:ms-distance-to-set-lipschitz (Khoảng cách đến một tập là một hàm Lipschitz)
Cho $A$ là một tập khác rỗng của một không gian mêtric $X$. Với mọi $x$ và $y$ thuộc $X$,
$$ |d(x, A) - d(y, A)| \le d(x, y) . $$
:::

::: proof
Với mỗi $a \in A$, bất đẳng thức tam giác cho $d(x, A) \le d(x, a) \le d(x, y) + d(y, a)$. Vậy $d(x, A) - d(x, y)$ là một cận dưới của các số $d(y, a)$ với $a \in A$. Cận dưới đúng là cận dưới lớn nhất, nên $d(x, A) - d(x, y) \le d(y, A)$, tức là $d(x, A) - d(y, A) \le d(x, y)$. Đổi chỗ $x$ và $y$ ta được cận cho $d(y, A) - d(x, A)$.
:::

::: lean prop:ms-distance-to-set-lipschitz
:::

Với $A = \{z\}$, đây là @prop:ms-reverse-triangle. Trong ngôn ngữ của N1, hàm $x \mapsto d(x, A)$ thỏa mãn một điều kiện Lipschitz với hằng số 1. Chương 5 dùng hàm này để xây dựng các hàm liên tục nhận các giá trị cho trước trên hai tập đóng rời nhau.

::: check chk:ms-balls
1. Mô tả hình cầu mở $B(0, 1)$ của $\mathbb{R}$ với mêtric $|\arctan x - \arctan y|$.
2. Tính đường kính của tập $\{(0, 0), (3, 0), (0, 4)\}$ theo $d_1$, $d_2$ và $d_\infty$.
3. Trong mặt phẳng với $d_2$, tính khoảng cách từ điểm $(3, 4)$ tới hình tròn đóng $\overline{B}(0, 1)$, và tới đường tròn bán kính 1 quanh gốc tọa độ.
:::
