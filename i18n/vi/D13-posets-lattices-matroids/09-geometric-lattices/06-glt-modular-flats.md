---
title: "Phẳng môđula"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/06-glt-modular-flats.md
source_hash: "585a82b0"
translator: agent
reviewed_by: ""
---

Các đa thức $\chi(F_7, t) = (t - 1)(t - 2)(t - 4)$ và $\chi(\Pi_4, t) = (t - 1)(t - 2)(t - 3)$ chỉ có nghiệm nguyên. Với nhiều matroid, điều này không đúng. Mục này tìm lý do: đó là một phẳng có tính chất giống như một không gian con. Một phẳng như vậy tách ra một nhân tử của $\chi$, và một xích gồm các phẳng như vậy tách $\chi$ thành các nhân tử bậc nhất.

## Các phần tử môđula

Theo @thm:dml-semimodular, một dàn hình học $L$ với hàm hạng $\rho$ có $\rho(x) + \rho(y) \ge \rho(x \vee y) + \rho(x \wedge y)$ với mọi $x, y$. Theo @cor:dml-both-sides, đẳng thức đúng với mọi cặp khi và chỉ khi $L$ là dàn môđula. Định nghĩa tiếp theo đòi hỏi đẳng thức cho một $x$ và mọi $y$.

::: definition def:glt-modular-flat (Phần tử môđula, phẳng môđula) {lean="none: Mathlib has `IsModularLattice` for a whole lattice but no modular elements; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $L$ là một dàn hình học với hàm hạng $\rho$. Một phần tử $x \in L$ là *môđula* nếu
$$ \rho(x) + \rho(y) = \rho(x \vee y) + \rho(x \wedge y) \qquad \text{với mọi } y \in L . $$ {#eq:glt-modular}
Một **phẳng môđula** của một matroid $M$ là một phẳng đồng thời là một phần tử môđula của $L(M)$. Theo hàm hạng của $M$, một phẳng $X$ là môđula khi $r(X) + r(Y) = r(X \cup Y) + r(X \cap Y)$ với mọi phẳng $Y$.
:::

Câu cuối dùng $X \wedge Y = X \cap Y$ và $r(\operatorname{cl}(X \cup Y)) = r(X \cup Y)$.

Một số trường hợp là hiển nhiên. Các phần tử $\hat{0}$ và $\hat{1}$ là môđula trong mọi dàn hình học, vì $\hat{0} \vee y = y$ và $\hat{1} \wedge y = y$. Nếu $x \le y$, thì @eq:glt-modular đúng với $y$ này, vì $x \vee y = y$ và $x \wedge y = x$. Nếu $L$ là dàn môđula, thì mọi phần tử đều là môđula. Điều này đúng với $B_n$, một dàn phân phối, và với $L_n(p)$, theo @prop:dml-subspaces.

Trong một dàn có hạng 3, một đường thẳng $x$ là môđula khi và chỉ khi nó cắt mọi đường thẳng khác tại một điểm. Với một điểm $y \not\le x$, ta có $x \vee y = \hat{1}$, và cả hai vế của @eq:glt-modular đều bằng $3$. Với một đường thẳng $y \neq x$, ta cũng có $x \vee y = \hat{1}$, và @eq:glt-modular nói rằng $\rho(x \wedge y) = 1$.

::: example ex:glt-k4-modular (Hai đường thẳng của $M(K_4)$)
Trong $M(K_4)$, tam giác $x = \{12, 13, 23\}$ là một phẳng môđula. Mỗi tam giác khác có chung một cạnh với $x$. Mỗi đường thẳng $\{12, 34\}$, $\{13, 24\}$ và $\{14, 23\}$ chứa một cạnh của $x$, lần lượt là $12$, $13$ và $23$. Mặt khác, đường thẳng $x' = \{12, 34\}$ không môđula, xem @fig:glt-modular. Với $y = \{13, 24\}$, ta có $x' \cap y = \emptyset$ và $\operatorname{cl}(x' \cup y) = E$, nên
$$ r(x') + r(y) = 4 \neq 3 = r(E) + r(\emptyset) . $$
Trong $\Pi_4$, tam giác này là phân hoạch $123 | 4$, và $x'$ là $12 | 34$.
:::

::: figure fig:glt-modular {fig=d13-glt-modular width=0.95}
Matroid $M(K_4)$ dưới dạng sáu điểm; các đường thẳng có ba điểm là bốn tam giác. Bên trái: đường thẳng $\{12, 13, 23\}$, nét đậm, cắt mỗi đường thẳng khác tại một điểm, nên nó là môđula. Bên phải: đường thẳng đi qua $12$ và $34$, nét đậm, và đường thẳng đi qua $13$ và $24$, nét đứt, không có điểm chung. Vậy $\{12, 34\}$ không môđula.
:::

Nếu một phần tử nằm dưới một phần tử môđula và là môđula trong đoạn phía dưới phần tử đó, thì nó cũng là môđula trong cả dàn.

::: lemma lem:glt-transitive (Môđula trong một đoạn môđula) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $L$ là một dàn hình học, cho $x$ là môđula trong $L$, và cho $y \le x$ là môđula trong đoạn $[\hat{0}, x]$. Khi đó $y$ là môđula trong $L$.
:::

::: proof
Cho $z \in L$. Theo @thm:dml-semimodular, chỉ cần chỉ ra rằng $\rho(y \vee z) \ge \rho(y) + \rho(z) - \rho(y \wedge z)$. Áp dụng @eq:glt-modular cho $x$ với $y \vee z$ và với $z$. Vì $y \le x$, ta có $x \vee (y \vee z) = x \vee z$, và do đó
$$ \rho(y \vee z) = \rho(x \wedge (y \vee z)) + \rho(x \vee z) - \rho(x) = \rho(x \wedge (y \vee z)) + \rho(z) - \rho(x \wedge z) . $$
Đặt $u = x \wedge z$. Cả $y$ và $u$ đều nằm dưới $x$ và dưới $y \vee z$, nên $y \vee u \le x \wedge (y \vee z)$. Ngoài ra $y \wedge u = y \wedge z$, vì $y \le x$. Vì $y$ là môđula trong $[\hat{0}, x]$ và $u$ nằm trong đoạn đó, ta có $\rho(y \vee u) = \rho(y) + \rho(u) - \rho(y \wedge z)$. Do đó
$$ \rho(y \vee z) \ge \rho(y \vee u) + \rho(z) - \rho(u) = \rho(y) + \rho(z) - \rho(y \wedge z) . $$
:::

Theo chiều ngược lại, nếu $y \le x$ là môđula trong $L$, thì nó là môđula trong $[\hat{0}, x]$, vì @eq:glt-modular cho $L$ chứa các phương trình cho các phần tử của đoạn đó.

## Định lý nhân tử

::: theorem thm:glt-modular-factor (Phân tích thành nhân tử theo phần tử môđula) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $L$ là một dàn hình học có hạng $r$, và cho $x \in L$ là môđula. Khi đó
$$ \chi(L, t) = \chi([\hat{0}, x], t) \cdot \sum_{y \in L, \ y \wedge x = \hat{0}} \mu(y) \, t^{r - \rho(x) - \rho(y)} . $$ {#eq:glt-modular-factor}
:::

Các bài giảng của Stanley ghi công định lý này cho bài báo năm 1971 của ông, và ghi công bước đầu tiên của chứng minh cho một bổ đề của C. Greene [@stanley2007, Theorem 4.13 and Lemma 4.5]. Chứng minh dưới đây theo các bài giảng đó, với các tổng thay cho đại số Möbius.

::: proof
Kế hoạch: viết mỗi $\mu(u)$ thành một tổng theo các cặp $(v, y)$ với $v \le x$, $y \wedge x = \hat{0}$ và $v \vee y = u$. Sau đó chỉ ra rằng với mỗi cặp như vậy, hạng của $v \vee y$ bằng tổng các hạng của $v$ và $y$.

Bước 1, một bổ đề đúng trong mọi dàn hữu hạn. Với $u \in L$, đặt
$$ g(u) = \sum_{v \le x, \ y \wedge x = \hat{0}, \ v \vee y = u} \mu(v) \, \mu(y) . $$
Cho $w \in L$. Một cặp có $v \vee y \le w$ khi và chỉ khi $v \le w$ và $y \le w$. Vậy
$$ \sum_{u \le w} g(u) = \Bigl( \sum_{v \le x \wedge w} \mu(v) \Bigr) \Bigl( \sum_{y \le w, \ y \wedge x = \hat{0}} \mu(y) \Bigr) . $$
Theo @eq:mob-recursion, thừa số thứ nhất bằng $1$ nếu $x \wedge w = \hat{0}$ và bằng $0$ trong trường hợp còn lại. Nếu $x \wedge w = \hat{0}$, thì mỗi $y \le w$ có $y \wedge x = \hat{0}$, và thừa số thứ hai là $\sum_{y \le w} \mu(y)$, tổng này bằng $1$ với $w = \hat{0}$ và bằng $0$ trong trường hợp còn lại. Vậy $\sum_{u \le w} g(u)$ bằng $1$ với $w = \hat{0}$ và bằng $0$ với $w \neq \hat{0}$. Đây là các phương trình xác định $\mu(\hat{0}, \cdot)$, nên $g(u) = \mu(u)$ với mọi $u$.

Bước 2: nếu $v \le x$ và $y \wedge x = \hat{0}$, thì $\rho(v \vee y) = \rho(v) + \rho(y)$. Vì $v \wedge y \le x \wedge y = \hat{0}$, @eq:dml-rank-inequality cho $\rho(v \vee y) \le \rho(v) + \rho(y)$. Với bất đẳng thức còn lại, để ý rằng $x \vee (v \vee y) = x \vee y$, và $x \wedge (v \vee y) \ge v$. Theo @eq:dml-rank-inequality cho $x$ và $v \vee y$,
$$ \rho(x \vee y) \le \rho(x) + \rho(v \vee y) - \rho(x \wedge (v \vee y)) \le \rho(x) + \rho(v \vee y) - \rho(v) . $$
Vì $x$ là môđula, $\rho(x \vee y) = \rho(x) + \rho(y)$. Vậy $\rho(y) \le \rho(v \vee y) - \rho(v)$.

Bước 3. Theo Bước 1 và Bước 2,
$$ \chi(L, t) = \sum_{u} g(u) \, t^{r - \rho(u)} = \sum_{v \le x} \ \sum_{y \wedge x = \hat{0}} \mu(v) \, \mu(y) \, t^{r - \rho(v) - \rho(y)} . $$
Tổng kép này là tích của $\sum_{v \le x} \mu(v) \, t^{\rho(x) - \rho(v)}$ và tổng trong @eq:glt-modular-factor. Theo @prop:glt-intervals, $[\hat{0}, x]$ là một dàn hình học có hạng $\rho(x)$. Hàm Möbius $\mu(\hat{0}, v)$ của nó chính là hàm Möbius của $L$, vì @eq:mob-recursion chỉ dùng các phần tử nằm dưới $v$. Vậy thừa số thứ nhất là $\chi([\hat{0}, x], t)$.
:::

Các số mũ trong @eq:glt-modular-factor không âm, vì $\rho(x) + \rho(y) = \rho(x \vee y) \le r$. Vậy thừa số thứ hai là một đa thức, và $\chi([\hat{0}, x], t)$ chia hết $\chi(L, t)$.

Trường hợp hữu ích nhất là khi $x$ là một đối nguyên tử môđula. Khi đó một phần tử $y$ có $\rho(y) \ge 2$ thỏa mãn $\rho(x \wedge y) = \rho(x) + \rho(y) - \rho(x \vee y) \ge (r - 1) + 2 - r = 1$. Vậy các phần tử có $y \wedge x = \hat{0}$ là $\hat{0}$ và các nguyên tử không nằm dưới $x$, và
$$ \chi(L, t) = (t - e) \, \chi([\hat{0}, x], t) , \qquad e = \lvert \{ a \text{ là nguyên tử} : a \not\le x \} \rvert . $$ {#eq:glt-coatom}
Với tam giác môđula $x$ của @ex:glt-k4-modular, ba cạnh $14, 24, 34$ không nằm trong $x$, và $[\emptyset, x]$ là dàn của một tam giác, với $\chi = (t - 1)(t - 2)$. Vậy một lần nữa $\chi(M(K_4), t) = (t - 3)(t - 1)(t - 2)$.

## Dàn siêu giải được

::: definition def:glt-supersolvable (Dàn siêu giải được) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Một dàn hình học $L$ có hạng $r$ là một **dàn siêu giải được** (supersolvable lattice) nếu nó có một xích tối đại $\hat{0} = x_0 \lessdot x_1 \lessdot \dots \lessdot x_r = \hat{1}$ trong đó mỗi $x_i$ là môđula trong $L$. Một xích như vậy là một *xích môđula*.
:::

Định nghĩa này và hệ quả tiếp theo có trong các bài giảng của Stanley [@stanley2007, Definition 4.13 and Corollary 4.9]. Tên gọi này đến từ lý thuyết nhóm.

::: corollary cor:glt-supersolvable (Nghiệm nguyên) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $L$ là dàn siêu giải được với xích môđula $x_0 \lessdot \dots \lessdot x_r$. Với $1 \le i \le r$, cho $e_i$ là số nguyên tử nằm dưới $x_i$ và không nằm dưới $x_{i-1}$. Khi đó
$$ \chi(L, t) = (t - e_1)(t - e_2) \cdots (t - e_r) , $$ {#eq:glt-supersolvable}
mỗi $e_i$ là một số nguyên dương, và $e_1 + \dots + e_r = W_1$.
:::

::: proof
Dùng quy nạp theo $r$. Với $r = 0$, cả hai vế đều bằng $1$. Cho $r \ge 1$. Theo @prop:glt-intervals, $[\hat{0}, x_{r-1}]$ là một dàn hình học có hạng $r - 1$. Mỗi $x_i$ với $i \le r - 1$ là môđula trong đoạn đó, theo nhận xét sau @lem:glt-transitive. Vậy giả thiết quy nạp cho $\chi([\hat{0}, x_{r-1}], t) = (t - e_1) \cdots (t - e_{r-1})$. Các nguyên tử của đoạn này là các nguyên tử của $L$ nằm dưới $x_{r-1}$. Bây giờ áp dụng @eq:glt-coatom cho đối nguyên tử môđula $x_{r-1}$, ta được nhân tử $t - e_r$. Vì $x_{i-1} < x_i$ và $L$ là dàn nguyên tử, có một nguyên tử nằm dưới $x_i$ và không nằm dưới $x_{i-1}$, nên $e_i \ge 1$. Mỗi nguyên tử $a$ được đếm đúng một lần, ứng với chỉ số $i$ nhỏ nhất có $a \le x_i$, nên tổng bằng $W_1$.
:::

Ba ví dụ.

- Dàn $B_n$ là môđula, nên mỗi xích tối đại đều là xích môđula, và mỗi bước thêm một nguyên tử. Vậy $\chi(B_n, t) = (t - 1)^n$.
- Dàn $L_n(p)$ cũng là môđula. Một không gian con có số chiều $i$ chứa $(p^i - 1)/(p - 1)$ không gian con có số chiều 1, vì mỗi không gian con một chiều chứa đúng $p - 1$ vectơ khác không. Vậy $e_i = p^{i-1}$, và $\chi(L_n(p), t) = (t - 1)(t - p) \cdots (t - p^{n-1})$. Số hạng tự do $(-1)^n p^{n(n-1)/2}$ là giá trị của $\mu(\hat{0}, \hat{1})$ trong @thm:mob-subspace.
- Dàn $L(F_7)$ là môđula theo @ex:glt-fano. Một xích gồm một điểm, một đường thẳng và $E$ có $e = (1, 2, 4)$, và điều này cho @eq:glt-fano-char.

## Đồ thị dây cung

Nhắc lại từ D3 rằng một đỉnh là [[simplicial-vertex|đỉnh đơn hình]] khi các đỉnh kề với nó lập thành một clique. Một [[perfect-elimination-order|thứ tự khử hoàn hảo]] là một thứ tự $v_1, \dots, v_n$ của các đỉnh trong đó mỗi $v_i$ là đỉnh đơn hình trong đồ thị cảm sinh trên $v_i, \dots, v_n$ (@def:vcol-chordal). Theo @thm:vcol-chordal-peo, một đồ thị có một thứ tự như vậy khi và chỉ khi nó là [[chordal-graph|đồ thị dây cung]].

::: proposition prop:glt-chordal (Đồ thị dây cung là siêu giải được) {lean="none: Mathlib has no chordal graphs; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $G$ là một đồ thị đơn với một thứ tự khử hoàn hảo $v_1, \dots, v_n$, và cho $d_i$ là số đỉnh kề với $v_i$ trong số $v_{i+1}, \dots, v_n$. Khi đó $L(M(G))$ là dàn siêu giải được, và
$$ P(G, t) = (t - d_1)(t - d_2) \cdots (t - d_n) . $$ {#eq:glt-chordal}
:::

::: proof
Kế hoạch: các cạnh không có đầu mút là đỉnh đơn hình $v_1$ lập thành một đối nguyên tử môđula, và phần còn lại là quy nạp theo $n$. Với $n = 1$, dàn có một phần tử và $P(G, t) = t$.

Cho $n \ge 2$, viết $v = v_1$ và $d = d_1$, và cho $X$ là tập gồm các cạnh của $G$ không có đầu mút $v$. Thứ tự $v_2, \dots, v_n$ là một thứ tự khử hoàn hảo của $G - v$, với cùng các số $d_2, \dots, d_n$. Nếu $d = 0$, thì $v$ là đỉnh cô lập, $M(G)$ và $M(G - v)$ có cùng các phẳng, và $P(G, t) = t \, P(G - v, t)$. Từ đây ta cho $d \ge 1$.

Bước 1: $X$ là một đối nguyên tử. Mỗi cạnh $vw$ nối đỉnh cô lập $v$ của $(V, X)$ với một thành phần liên thông khác, nên nó làm tăng hạng, và $X$ là một phẳng. Cho $K$ là thành phần liên thông của $G$ chứa $v$. Mỗi đỉnh của $K - v$ có một đường đi đến $v$, và đỉnh cuối cùng trước $v$ trên đường đi đó là một đỉnh kề với $v$. Các đỉnh kề với $v$ đôi một kề nhau, nên $K - v$ liên thông. Do đó $(V, X)$ có nhiều hơn $G$ một thành phần liên thông, và $r(X) = r(E) - 1$ theo @eq:mtd-graph-rank.

Bước 2: $X$ là môđula. Với một phẳng $Y \subseteq X$, @eq:glt-modular đúng, như đã nhận xét ở trên. Cho $Y$ là một phẳng với $Y \not\subseteq X$. Khi đó $\operatorname{cl}(X \cup Y) = E$, nên ta phải chỉ ra rằng $r(Y) = r(X \cap Y) + 1$. Cho $vw_1, \dots, vw_k$ là các cạnh của $Y$ có đầu mút $v$, với $k \ge 1$. Với $i \neq j$, cạnh $w_i w_j$ tồn tại và khép kín một tam giác cùng với $vw_i$ và $vw_j$, nên nó nằm trong $\operatorname{cl}(Y) = Y$, và do đó nằm trong $X \cap Y$. Như vậy trong $(V, X \cap Y)$, các đỉnh $w_1, \dots, w_k$ nằm trong cùng một thành phần liên thông, và $v$ là đỉnh cô lập. Các cạnh $vw_i$ nối $v$ với thành phần liên thông duy nhất này, nên số thành phần liên thông giảm đúng $1$.

Bước 3. Đồ thị $G$ là đơn, nên mỗi cạnh là một nguyên tử của $L(M(G))$, và có đúng $d$ nguyên tử không nằm dưới $X$. Theo @eq:glt-coatom, $\chi(M(G), t) = (t - d) \, \chi([\emptyset, X], t)$. Một tập $A \subseteq X$ có cùng hạng trong $M(G)$ và trong $M(G - v)$, và $\operatorname{cl}(A) \subseteq X$ vì $X$ là một phẳng. Vậy các phẳng của $M(G)$ nằm trong $X$ chính là các phẳng của $M(G - v)$, và $[\emptyset, X] \cong L(M(G - v))$. Theo Bước 1, $G - v$ có số thành phần liên thông bằng số thành phần liên thông của $G$, và @eq:glt-chromatic cho $P(G, t) = (t - d) \, P(G - v, t)$. Theo giả thiết quy nạp, $L(M(G - v))$ có một xích môđula. Các phần tử của xích đó là môđula trong $L(M(G))$ theo @lem:glt-transitive. Thêm $E$ vào trên cùng, ta được một xích môđula của $L(M(G))$.
:::

Mọi đỉnh của $K_n$ đều là đỉnh đơn hình, nên thứ tự $n, n - 1, \dots, 1$ là một thứ tự khử hoàn hảo với $d_i = n - i$. Điều này cho $P(K_n, t) = t(t - 1) \cdots (t - n + 1)$ và một lần nữa cho @eq:glt-partition-char. Với $n = 4$, xích môđula của chứng minh là $\emptyset \subset \{12\} \subset \{12, 13, 23\} \subset E$. Trong $\Pi_4$, xích đó là
$$ \hat{0} \lessdot 12 | 3 | 4 \lessdot 123 | 4 \lessdot 1234 , $$
với số các nguyên tử mới $e = (1, 2, 3)$ và các nhân tử $t - 1$, $t - 2$, $t - 3$.

D3 tô màu tham lam một đồ thị dây cung theo cùng thứ tự đó (@thm:vcol-chordal-perfect), và cùng ý tưởng đó đếm các cách tô màu. Tô màu lần lượt $v_n, v_{n-1}, \dots, v_1$. Các đỉnh kề với $v_i$ đã được tô màu lập thành một clique, nên chúng dùng $d_i$ màu khác nhau, và còn lại $t - d_i$ màu cho $v_i$. Đây là một chứng minh thứ hai của @eq:glt-chordal. Chiều ngược lại của khẳng định thứ nhất của @prop:glt-chordal cũng đúng: nếu $L(M(G))$ là dàn siêu giải được, thì $G$ là đồ thị dây cung [@stanley2007, Corollary 4.10 and the note after it]. Ta không chứng minh điều đó ở đây.

::: check chk:glt-modular-flats

1. Viết ra $\chi(L_3(3), t)$ theo @cor:glt-supersolvable. Kiểm tra rằng $e_1 + e_2 + e_3$ là số không gian con có số chiều 1 của $\mathbb{F}_3^3$.
2. Trong $L(M(K_4))$, đường thẳng $\{13, 24\}$ có phải là một phẳng môđula không?
3. Tìm một thứ tự khử hoàn hảo của đường đi có các cạnh $12$ và $23$, và tìm đa thức @eq:glt-chordal.
:::
