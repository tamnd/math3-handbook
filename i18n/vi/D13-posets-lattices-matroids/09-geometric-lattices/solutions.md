---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/solutions.md
source_hash: "10c54c59"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:glt-opening

1. Phẳng $\{13, 24\}$ có các thành phần liên thông $\{1, 3\}$ và $\{2, 4\}$, nên nó tương ứng với $13|24$. Phân hoạch $14|2|3$ tương ứng với phẳng $\{14\}$.
2. Các cạnh $12$, $13$ và $24$ nối liền cả bốn đỉnh. Vậy bao đóng là tập gồm cả sáu cạnh, và phân hoạch là $1234$.
3. Các tập đó là $\{12, 13\}$, $\{12, 23\}$, $\{13, 23\}$ và $\{12, 13, 23\}$. Chỉ có tam giác $\{12, 13, 23\}$ là một phẳng.
:::

::: answer chk:glt-flats

1. Hội là bao đóng của $\{12, 34, 13, 24\}$, tức là $E$, và giao là $\{12, 34\} \cap \{13, 24\} = \emptyset$. Bất đẳng thức về hạng trở thành $2 + 2 \ge 3 + 0$.
2. Các phẳng là $\emptyset$, năm điểm, các đường thẳng $abc$, $cde$, $ad$, $ae$, $bd$, $be$, và $E$. Vậy số phẳng có hạng $0, 1, 2, 3$ lần lượt là $1, 5, 6, 1$.
3. Một nguyên tử phủ $\hat{0}$, nên $\rho(a) = 1$ và $r(\{a\}) = \rho(a) = 1$. Hạng của $\hat{0}$ là độ dài của xích dài nhất đi từ $\hat{0}$ đến $\hat{0}$, tức là $0$.
:::

::: answer chk:glt-examples

1. Đường đi không có chu trình, nên mỗi tập cạnh là một phẳng. Dàn lát cắt gồm các phân hoạch $1|2|3$, $12|3$, $1|23$ và $123$, và nó là $B_2$.
2. Dàn $L_2(3)$ có $(9 - 1)/(3 - 1) = 4$ không gian con có số chiều 1. Matroid $N$ có $8$ phần tử là các vectơ khác không, mỗi phẳng nói trên chứa hai vectơ.
3. Các nguyên tử của $[x, \hat{1}]$ là $123|4$, $124|3$ và $12|34$. Coi khối $12$ như một điểm: khi đó các phân hoạch nằm trên $x$ là các phân hoạch của ba điểm $12$, $3$, $4$, nên $[x, \hat{1}] \cong \Pi_3$.
:::

::: answer chk:glt-characteristic

1. Mỗi tập là một phẳng của $U_{n,n}$, và $\mu(\emptyset, S) = (-1)^{\lvert S \rvert}$. Vậy $\chi(B_n, t) = \sum_{S} (-1)^{\lvert S \rvert} t^{n - \lvert S \rvert} = (t - 1)^n$.
2. Bốn tập con cho $t - 1 - 1 + 1 = t - 1$. Các phẳng là $\emptyset$ và $E$, với $\mu(E) = -1$, và một lần nữa $\chi = t - 1$.
3. Một cây không có chu trình, nên $M(T) = U_{m,m}$, và $\chi(M(T), t) = (t - 1)^m$ theo câu 1.
:::

::: answer chk:glt-broken-circuits

1. Mạch duy nhất là $\{a, b, c\}$, nên mạch khuyết duy nhất là $\{b, c\}$. Các tập NBC là $\emptyset$, ba điểm, $\{a, b\}$ và $\{a, c\}$, nên $N = (1, 3, 2)$. Điều này khớp với $\chi = (t - 1)(t - 2) = t^2 - 3t + 2$.
2. Tam giác $\{23, 24, 34\}$ có phần tử nhỏ nhất $23$, nên $\{24, 34\}$ là một mạch khuyết. Các tập NBC có bao đóng này là $\{23, 24\}$ và $\{23, 34\}$.
3. Mỗi mạch chứa một mạch khuyết, nên một tập NBC là độc lập và có nhiều nhất $r$ phần tử.
:::

::: answer chk:glt-modular-flats

1. Dàn $L_3(3)$ là môđula, nên một xích tối đại gồm các không gian con là một xích môđula, và $e_i = 3^{i-1}$. Vậy $\chi = (t - 1)(t - 3)(t - 9)$. Tổng $1 + 3 + 9 = 13$ là $W_1$, tức là số điểm.
2. Không. Đường thẳng $\{12, 34\}$ cắt $\{13, 24\}$ theo $\emptyset$, và tiêu chuẩn cho hạng 3 không được thỏa mãn.
3. Thứ tự $1, 2, 3$ là một thứ tự khử hoàn hảo với $d = (1, 1, 0)$. Vậy $P = (t - 1)(t - 1) t = t (t - 1)^2$.
:::

::: answer chk:glt-levels

1. Chứng minh của @thm:glt-levels cho $\tau(\emptyset) = E$. Với một điểm $x$, ta có $\rho(\tau(x)) \ge 3 - 1 = 2$, và $\tau(x) \ne E$ vì $\tau$ là một song ánh. Vậy $\rho(\tau(x)) = 2$.
2. Lấy $\tau(x) = E \setminus x$. Đây là một song ánh, và $x \cup (E \setminus x) = E$.
3. Không. Phần tử $y$ duy nhất có $\hat{0} \vee y = \hat{1}$ là $\hat{1}$, và phần tử $y$ duy nhất có $a \vee y = \hat{1}$ cũng là $\hat{1}$. Một hoán vị không thể gửi cả $\hat{0}$ và $a$ đến $\hat{1}$.
:::

::: answer chk:glt-coefficients

1. $8^2 = 64 \ge 1 \cdot 24$, $24^2 = 576 \ge 8 \cdot 31 = 248$ và $31^2 = 961 \ge 24 \cdot 14 = 336$.
2. Ở đây $r = 5$. Trường hợp $k = 2$, $W_2 = 36 \le 57 = W_3$, là trường hợp mới. @thm:glt-levels chỉ cho $W_1 + W_2 = 45 \le 81 = W_3 + W_4$.
3. Tỉ số $\binom{n}{k+1} / \binom{n}{k} = (n - k)/(k + 1)$ giảm khi $k$ tăng. Dàn $B_n$ có $\lvert w_k \rvert = \binom{n}{k}$, vì $\chi(B_n, t) = (t - 1)^n$.
:::

## Bài tập

::: solution exr:glt-uniform
Các phẳng là các tập có ít hơn $k$ phần tử và $E$. Vậy $W_i = \binom{n}{i}$ với $0 \le i \le k - 1$, và $W_k = 1$. Với $U_{3,6}$, điều này cho $W = (1, 6, 15, 1)$, và $W_1 = 6 \le 15 = W_2$.
:::

::: solution exr:glt-line
Các phẳng là $\emptyset$, $n$ điểm $\{e\}$ và $E$. Vậy $\mu(\emptyset) = 1$, $\mu(\{e\}) = -1$ và $\mu(E) = -(1 - n) = n - 1$. Do đó $\chi = t^2 - n t + n - 1 = (t - 1)(t - n + 1)$.
:::

::: solution exr:glt-diamond
Các phẳng được liệt kê trong câu trả lời cho @chk:glt-flats. Ta có $\mu(\emptyset) = 1$ và $\mu = -1$ trên năm điểm. Mỗi đường thẳng gồm ba điểm có $\mu = -(1 - 3) = 2$, và mỗi đường thẳng gồm hai điểm có $\mu = 1$. Vậy $\mu(E) = -(1 - 5 + 2 \cdot 2 + 4 \cdot 1) = -4$, và
$$ \chi(M, t) = t^3 - 5t^2 + 8t - 4 = (t - 1)(t - 2)^2 . $$
Đồ thị này liên thông, nên đa thức sắc độ của nó là $t (t - 1)(t - 2)^2$. Điều này khớp với một phép đếm trực tiếp: tô màu tam giác trên $1, 2, 3$, rồi tô đỉnh $4$ bằng một màu khác với màu của $2$ và của $3$.
:::

::: solution exr:glt-non-fano
Trên $\mathbb{Q}$, sáu đường thẳng của $F_7$ khác với đường tròn vẫn phụ thuộc, vì các hệ thức của chúng có các hệ số $\pm 1$. Một bộ ba độc lập trên $\mathbb{F}_2$ có định thức lẻ, nên nó vẫn độc lập. Ba cặp điểm của đường tròn trở thành các đường thẳng có hai điểm. Mỗi cặp trong 21 cặp điểm nằm trên đúng một đường thẳng, và $21 = 6 \cdot 3 + 3 \cdot 1$. Vậy $W = (1, 7, 9, 1)$. Mỗi đường thẳng gồm ba điểm có $\mu = 2$ và mỗi đường thẳng gồm hai điểm có $\mu = 1$, nên $w_2 = 15$ và $\mu(E) = -(1 - 7 + 15) = -9$. Do đó $\chi(F_7^-, t) = t^3 - 7t^2 + 15t - 9 = (t - 1)(t - 3)^2$. Matroid Fano có $W = (1, 7, 7, 1)$ và $\chi = (t - 1)(t - 2)(t - 4)$. Các nghiệm của cả hai đa thức đều là số nguyên dương.
:::

::: solution exr:glt-chain
Trong xích, không có hai phần tử khác nhau nào cùng phủ một phần tử, nên điều kiện về quan hệ phủ @eq:dml-cover-condition đúng. Nguyên tử duy nhất là $a$, và $\hat{1}$ không phải là một hội của các nguyên tử. Trong dàn thứ hai, cho $c = a \vee b$ là phần tử lớn nhất của $B_2$ và $d > c$ là phần tử mới. Chỉ có $a$ và $b$ cùng phủ một phần tử, và $a \vee b = c$ phủ cả hai. Vậy dàn này nửa môđula. Hội của mọi nguyên tử là $c$, nên $d$ không phải là một hội của các nguyên tử.
:::

::: solution exr:glt-value-one
Vì $E$ khác rỗng và không có phần tử khuyên, $r \ge 1$ và $\hat{0} \ne \hat{1}$. Khi đó $\chi(M, 1) = \sum_{F} \mu(\hat{0}, F) = 0$ theo dạng thứ nhất của @eq:mob-recursion. Theo @prop:glt-subsets, $\chi(M, 1) = \sum_{A \subseteq E} (-1)^{\lvert A \rvert} = (1 - 1)^{\lvert E \rvert} = 0$. Một đa thức có nghiệm $1$ thì có nhân tử $t - 1$.
:::

::: solution exr:glt-nbc-pure
Nếu $B \subseteq A$ và $B$ chứa một mạch khuyết, thì $A$ cũng chứa mạch khuyết đó. Điều này chứng minh khẳng định thứ nhất. Cho $A$ là một tập NBC với $\lvert A \rvert < r$. Tập này độc lập, nên $r(\operatorname{cl}(A)) = \lvert A \rvert < r$ và $\operatorname{cl}(A) \ne E$. Cho $e$ là phần tử nhỏ nhất của $E \setminus \operatorname{cl}(A)$.

Giả sử $A \cup \{e\}$ chứa một mạch khuyết $C \setminus \{c\}$, trong đó $c$ là phần tử nhỏ nhất của mạch $C$. Vì $A$ không chứa mạch khuyết nào, $e \in C \setminus \{c\}$, nên $c < e$. Theo cách chọn $e$, ta có $c \in \operatorname{cl}(A)$. Khi đó $C \setminus \{e\} \subseteq A \cup \{c\} \subseteq \operatorname{cl}(A)$. Theo tính chất trong @sec:mtd-closure, $e \in \operatorname{cl}(C \setminus \{e\}) \subseteq \operatorname{cl}(A)$. Đây là một mâu thuẫn, nên $A \cup \{e\}$ là một tập NBC.
:::

::: solution exr:glt-rank-one
Cho $S$ là tập gồm các phần tử không phải là phần tử khuyên. Khi đó $S \ne \emptyset$, vì $r(E) = 1$, và $r(A) = 1$ khi và chỉ khi $A$ có phần tử chung với $S$. Vậy matroid được xác định bởi $S$, và sai khác một phép đẳng cấu thì được xác định bởi $\lvert S \rvert \in \{1, 2, 3\}$. Có ba lớp. Trong mỗi lớp, các phẳng là $\operatorname{cl}(\emptyset) = E \setminus S$ và $E$, nên dàn là xích có hai phần tử. Không có mâu thuẫn nào: @thm:glt-correspondence nói về các matroid đơn, và không matroid nào trong ba matroid đó là đơn. Mỗi matroid có một phần tử khuyên hoặc hai phần tử song song.
:::

::: solution exr:glt-complete-nbc
Các mạch là các chu trình. Cho $C$ là một chu trình, và cho $m$ là đỉnh lớn nhất của nó. Hai cạnh của $C$ có đầu mút $m$ đi xuống từ $m$, và đứng sau mọi cạnh khác của $C$. Một chu trình có ít nhất ba cạnh, nên cạnh nhỏ nhất của nó không có đầu mút $m$, và $C$ bỏ đi cạnh nhỏ nhất vẫn chứa hai cạnh đi xuống từ $m$. Vậy một tập có nhiều nhất một cạnh đi xuống từ mỗi đỉnh không chứa mạch khuyết nào. Ngược lại, cho $A$ chứa $im$ và $jm$ với $i < j < m$. Tam giác $\{ij, im, jm\}$ có cạnh nhỏ nhất là $ij$, nên $\{im, jm\}$ là một mạch khuyết nằm trong $A$.

Một tập NBC có $k$ cạnh chọn $k$ đỉnh $j \in \{2, \dots, n\}$ và chọn một trong $j - 1$ cạnh đi xuống từ mỗi đỉnh đó. Vậy số tập như vậy là $e_k(1, \dots, n - 1)$. Theo @thm:glt-broken-circuits, với $r = n - 1$,
$$ \chi(M(K_n), t) = \sum_{k} (-1)^k e_k(1, \dots, n - 1) \, t^{n-1-k} = (t - 1)(t - 2) \cdots (t - n + 1) . $$
:::

::: solution exr:glt-affine-plane
Ba điểm $x, y, z$ phụ thuộc khi các vectơ $(1, x)$, $(1, y)$, $(1, z)$ phụ thuộc, tức là khi $z = x + s(y - x)$ với một $s \in \mathbb{F}_3$ nào đó. Vậy đường thẳng đi qua hai điểm $x \ne y$ là $\{x + s(y - x) : s \in \mathbb{F}_3\}$, gồm ba điểm. Có $\binom{9}{2} / \binom{3}{2} = 12$ đường thẳng, nên $W = (1, 9, 12, 1)$. Mỗi đường thẳng có $\mu = 2$, nên $w_2 = 24$ và $\mu(E) = -(1 - 9 + 24) = -16$. Do đó $\chi = t^3 - 9t^2 + 24t - 16 = (t - 1)(t - 4)^2$.
:::

::: solution exr:glt-atoms
Cho $a$ là một nguyên tử và $y \in L$. Nếu $a \le y$, thì @eq:glt-modular đúng, như trong @sec:glt-modular-flats. Nếu $a \not\le y$, thì $a \wedge y = \hat{0}$ và $y < a \vee y$. Theo @eq:glt-atom-step, $\rho(a \vee y) = \rho(y) + 1$, và @eq:glt-modular trở thành $1 + \rho(y) = (\rho(y) + 1) + 0$. Trong một dàn có hạng 2, mỗi phần tử là $\hat{0}$, một nguyên tử hoặc $\hat{1}$.
:::

::: solution exr:glt-chordal
Lấy thứ tự $2, 1, 3, 4, 5$. Đỉnh $2$ có các đỉnh kề $1$ và $3$, và $13$ là một cạnh. Trong $G - 2$, đỉnh $1$ có các đỉnh kề $3$ và $4$, và $34$ là một cạnh. Sau đó $3$ có các đỉnh kề đứng sau là $4$ và $5$, và $45$ là một cạnh. Vậy thứ tự này là một thứ tự khử hoàn hảo, và $G$ là đồ thị dây cung theo @thm:vcol-chordal-peo. Số đỉnh kề đứng sau là $d = (2, 2, 2, 1, 0)$. Vậy $P(G, t) = t (t - 1)(t - 2)^3$, và $\chi(M(G), t) = (t - 1)(t - 2)^3$, vì $G$ liên thông.

Với chu trình độ dài 4, $\chi = t^3 - 4t^2 + 6t - 3 = (t - 1)(t^2 - 3t + 3)$. Nhân tử $t^2 - 3t + 3$ có biệt thức $9 - 12 = -3 < 0$, nên nó không có nghiệm thực. Theo @cor:glt-supersolvable, mọi nghiệm của đa thức đặc trưng của một dàn siêu giải được đều là số nguyên dương.
:::

::: solution exr:glt-projective-space
Chương trình cho $W = (1, 15, 35, 15, 1)$ và $\lvert w \rvert = (1, 15, 70, 120, 64)$. Theo @prop:glt-examples, phần 3, $W_k$ là số không gian con có số chiều $k$ của $\mathbb{F}_2^4$. Có $15$ không gian con có số chiều 1, $15 \cdot 14 / (3 \cdot 2) = 35$ không gian con có số chiều 2, và $15$ không gian con có số chiều 3, đó là các hạt nhân của các dạng tuyến tính khác không. Dàn này là môđula, nên một xích tối đại gồm các không gian con là một xích môđula, với $e_i = 2^{i-1}$. Vậy $\chi = (t - 1)(t - 2)(t - 4)(t - 8)$, và sai khác về dấu, các hệ số của tích này là $1, 15, 70, 120, 64$.
:::

::: solution exr:glt-near-pencil
Cho $q_1, \dots, q_{n-1}$ là các điểm nằm trên $\ell$. Các đường thẳng chứa từ hai điểm trở lên là $\ell$ và các đường thẳng $p q_i$. Một đường thẳng đi qua $p$ chứa nhiều nhất một điểm $q_i$, vì một đường thẳng đi qua hai điểm trong số đó là $\ell$, và $p \notin \ell$. Vậy các đường thẳng $p q_i$ là $n - 1$ đường thẳng khác nhau, và một đường thẳng không đi qua $p$ mà chứa hai điểm thì là $\ell$. Tổng cộng có $n$ đường thẳng cho $n$ điểm.
:::

::: solution exr:glt-modular-symmetric
1. Cho $y$ là giao của các đối nguyên tử nằm trên $x$, với $y = \hat{1}$ nếu $x = \hat{1}$. Khi đó $x \le y$. Giả sử $x < y$. Vì $y$ là một hội của các nguyên tử, có một nguyên tử $a \le y$ với $a \not\le x$. Cho $c$ là một phần tử tối đại với $c \ge x$ và $a \not\le c$. Theo @eq:glt-atom-step, $c \vee a$ phủ $c$, và theo cách chọn $c$, mỗi $d > c$ đều nằm trên $c \vee a$. Nếu $c \vee a < \hat{1}$, thì có một nguyên tử $b$ với $b \not\le c \vee a$. Khi đó $c \vee b$ phủ $c$, nên $c \vee b \ge c \vee a$, và hai phần tử có hạng $\rho(c) + 1$ này bằng nhau. Điều này mâu thuẫn với $b \not\le c \vee a$. Vậy $c$ là một đối nguyên tử nằm trên $x$, và $a \le y \le c$, một mâu thuẫn.
2. Theo @cor:dml-both-sides, dàn đối ngẫu của một dàn môđula là nửa môđula. Các nguyên tử của $L^{*}$ là các đối nguyên tử của $L$, và các hội trong $L^{*}$ là các giao trong $L$. Vậy $L^{*}$ là dàn nguyên tử theo phần 1. Hàm hạng của nó là $r - \rho$, nên nó có $W_{r-k}$ phần tử có hạng $k$.
3. Với $1 \le k \le r - 1$, áp dụng @thm:glt-levels cho $L$, ta được $W_1 + \dots + W_k \le W_{r-k} + \dots + W_{r-1}$. Áp dụng cho $L^{*}$, định lý đó cho bất đẳng thức ngược lại. Vậy hai tổng bằng nhau với mọi $k$. Hiệu của các đẳng thức ứng với $k$ và $k - 1$ là $W_k = W_{r-k}$.
:::

::: solution exr:glt-greene
Viết $m = W_1 = W_{r-1}$, và cho $P$ là tập gồm các cặp $(a, h)$, với $a$ là một nguyên tử và $h$ là một đối nguyên tử, sao cho $a \not\le h$.

1. Vì $b \le h$ và $a \not\le h$, mỗi $a \vee b$ là một đường thẳng. Giả sử $b \ne b'$ là các nguyên tử nằm dưới $h$ với $a \vee b = a \vee b'$. Đường thẳng $b \vee b'$ nằm dưới đường thẳng này, nên bằng nó, và $a \le b \vee b' \le h$. Điều này không thể xảy ra. Vậy có ít nhất $p(h)$ đường thẳng nằm trên $a$. Theo @prop:glt-intervals, $[a, \hat{1}]$ là dàn hình học có hạng $r - 1 \ge 2$. Các nguyên tử của nó là các đường thẳng nằm trên $a$, và các đối nguyên tử của nó là các đối nguyên tử của $L$ nằm trên $a$. Trường hợp $k = 1$ của @thm:glt-levels cho $c(a) \ge p(h)$.
2. Với một $a$ cố định, có $m - c(a)$ đối nguyên tử $h$ với $a \not\le h$. Số này dương, theo phần 1 của @exr:glt-modular-symmetric với $x = \hat{0}$. Với một $h$ cố định, có $m - p(h) > 0$ nguyên tử $a \not\le h$, vì $\hat{1}$ là một hội của các nguyên tử. Vậy
$$ \sum_{(a, h) \in P} \frac{1}{m - c(a)} = m = \sum_{(a, h) \in P} \frac{1}{m - p(h)} . $$
Theo phần 1, mỗi hạng tử ở vế trái không nhỏ hơn hạng tử tương ứng ở vế phải. Hai tổng bằng nhau, nên $c(a) = p(h)$ với mọi cặp trong $P$.
3. Cho $\ell \not\le h$. Vì $\ell$ là một hội của các nguyên tử, có một nguyên tử $a \le \ell$ với $a \not\le h$. Trong phần 1, bây giờ đẳng thức xảy ra ở mọi chỗ. Vậy các đường thẳng nằm trên $a$ chính là các đường thẳng $a \vee b$ với $b \le h$, và $\ell = a \vee b$ với một $b$ như vậy. Khi đó $\hat{0} < b \le \ell \wedge h < \ell$, nên $\ell \wedge h$ là một nguyên tử.
4. Dùng quy nạp theo $k = \rho(x)$. Với $k = 1$, ta có $x \wedge h = \hat{0}$. Cho $k \ge 2$. Vì $x \wedge h < x$, ta có $\rho(x \wedge h) \le k - 1$. Mỗi nguyên tử nằm dưới $x$ đều nằm dưới một đối nguyên tử của $[\hat{0}, x]$, nên $x$ là hội của các đối nguyên tử này, và một trong số chúng, gọi là $y$, thỏa mãn $y \not\le h$. Theo giả thiết quy nạp, $\rho(y \wedge h) = k - 2$. Lấy một nguyên tử $b \le y$ với $b \not\le h$, và một nguyên tử $a \le x$ với $a \not\le y$. Đường thẳng $\ell = a \vee b$ nằm dưới $x$, và $\ell \not\le h$. Theo phần 3, $\ell \wedge h$ là một nguyên tử $c$. Nếu $c \le y$, thì $\ell = b \vee c \le y$ và $a \le y$, điều này sai. Vậy $c \le x \wedge h$ và $c \not\le y \wedge h$, và $\rho(x \wedge h) \ge \rho((y \wedge h) \vee c) = k - 1$. Với $x \not\le h$, ta có $x \vee h = \hat{1}$, và @eq:glt-modular cho $h$ trở thành $\rho(x) + r - 1 = r + \rho(x) - 1$.
5. Cho $h$ là một đối nguyên tử, $\ell \le h$ là một đường thẳng, và $g < h$ là một phần tử có hạng $r - 2$ với $\ell \not\le g$. Theo phần 1 của @exr:glt-modular-symmetric, có một đối nguyên tử $h' \ge g$ với $\ell \not\le h'$, và $h' \ne h$. Theo phần 4, $\rho(h \wedge h') = r - 2$, nên $g = h \wedge h'$, và $\ell \wedge g = \ell \wedge h'$ là một nguyên tử. Vậy phần 3 đúng trong $[\hat{0}, h]$. Phần 4 và phần 5 chỉ dùng phần 3, nên quy nạp theo $r$ cho thấy $[\hat{0}, h]$ là dàn môđula. Với $r = 2$, dùng @exr:glt-atoms. Mỗi $y \le h$ là môđula trong $[\hat{0}, h]$, và $h$ là môđula trong $L$, nên $y$ là môđula trong $L$ theo @lem:glt-transitive. Mỗi phần tử hoặc nằm dưới một đối nguyên tử, hoặc bằng $\hat{1}$. Vậy mọi phần tử đều là môđula, và $L$ là dàn môđula theo @cor:dml-both-sides.

Chiều ngược lại, dàn môđula thì có $W_1 = W_{r-1}$, là nội dung của @exr:glt-modular-symmetric. Exercise 3.96(e) của [@stanley2012] phát biểu một điều mạnh hơn: đẳng thức trong @eq:glt-levels với một $k \le r/2$ suy ra rằng $L$ là dàn môđula. Stanley ghi công kết quả này cho T. A. Dowling và R. M. Wilson.
:::

::: solution exr:glt-lean
Với $F = \emptyset$ hoặc $F = E$, các điều kiện được kiểm tra trực tiếp. Cho $F$ là một phẳng khác rỗng. Với mỗi $e \in E$, các tập $F$ và $\{e\} \cup F$ đều khác rỗng, nên cả hai có hạng 1, và điều kiện của phẳng cho $e \in F$. Vậy $F = E$. Chứng minh trước hết mở định nghĩa `IsFlat1`, để hàm tạo vô danh nhìn thấy phép hội. Bổ đề `min_eq_right` tính giá trị của hai cực tiểu, và `simp` giải quyết trường hợp $F = \emptyset$.

```lean
import Mathlib

open Finset

/-- The rank function of the uniform matroid of rank 1: a finite set has rank 0 if it is empty and 1 otherwise. -/
def rk1 {α : Type*} (A : Finset α) : ℕ := min A.card 1

/-- A set `F ⊆ E` is a flat when each element of `E` whose addition keeps the rank is already in `F`. -/
def IsFlat1 {α : Type*} [DecidableEq α] (E F : Finset α) : Prop :=
  F ⊆ E ∧ ∀ e ∈ E, rk1 (insert e F) = rk1 F → e ∈ F

theorem isFlat1_iff {α : Type*} [DecidableEq α] (E F : Finset α) :
    IsFlat1 E F ↔ F = ∅ ∨ F = E := by
  unfold IsFlat1
  constructor
  · rintro ⟨hFE, hF⟩
    rcases F.eq_empty_or_nonempty with h | ⟨x, hx⟩
    · exact Or.inl h
    · refine Or.inr (Subset.antisymm hFE fun e he => hF e he ?_)
      have h1 : 1 ≤ (insert e F).card := card_pos.2 (insert_nonempty e F)
      have h2 : 1 ≤ F.card := card_pos.2 ⟨x, hx⟩
      show min (insert e F).card 1 = min F.card 1
      rw [min_eq_right h1, min_eq_right h2]
  · rintro (rfl | rfl)
    · refine ⟨empty_subset _, fun e _ h => ?_⟩
      simp [rk1] at h
    · exact ⟨Subset.refl _, fun e he _ => he⟩
```
:::
