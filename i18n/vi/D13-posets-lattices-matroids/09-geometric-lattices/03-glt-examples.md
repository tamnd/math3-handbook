---
title: "Các ví dụ"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/03-glt-examples.md
source_hash: "1ade8709"
translator: agent
reviewed_by: ""
---

Theo @thm:glt-correspondence, mỗi matroid cho một dàn hình học. Mục này tìm các dàn của bốn họ matroid: matroid tự do, đồ thị, vectơ và các điểm của một không gian afin. Sau đó mục này chỉ ra rằng mỗi đoạn của một dàn hình học lại là một dàn hình học.

## Đồ thị và dàn lát cắt của chúng

Cho $G$ là một đa đồ thị với tập đỉnh $V$. Với một tập cạnh $F$, cho $\pi(F)$ là phân hoạch của $V$ thành các thành phần liên thông của đồ thị $(V, F)$. Với một phân hoạch $\sigma$ của $V$, cho $E(\sigma)$ là tập gồm các cạnh của $G$, kể cả các khuyên, có hai đầu mút nằm trong cùng một khối của $\sigma$.

::: definition def:glt-bond-lattice (Dàn lát cắt) {lean="none: Mathlib has `Finpartition`, but no bond lattices; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $G$ là một đa đồ thị với tập đỉnh $V$. **Dàn lát cắt** (bond lattice) $L_G$ là tập gồm các phân hoạch $\sigma$ của $V$ sao cho mỗi khối của $\sigma$ cảm sinh một đồ thị con liên thông của $G$, sắp theo quan hệ mịn hơn.
:::

Phân hoạch thành các điểm riêng lẻ nằm trong $L_G$, và $\pi(F)$ cũng vậy với mọi tập cạnh $F$, vì mỗi thành phần liên thông của $(V, F)$ được nối liền bởi các cạnh của $G$. Với đồ thị đầy đủ $K_n$, mỗi khối đều liên thông, nên $L_{K_n} = \Pi_n$. Với một đồ thị không có cạnh, $L_G$ có một phần tử. D2 gặp dàn lát cắt trong @exr:mob-rota-chromatic.

::: proposition prop:glt-examples (Bốn dàn các phẳng) {lean="none: Mathlib has `Matroid.IsFlat`, `Finpartition` and `Submodule`, but not these statements; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}

1. Dàn các phẳng của matroid tự do $U_{n,n}$ là dàn Boole $B_n$.
2. Với mọi đa đồ thị $G$, ánh xạ $F \mapsto \pi(F)$ là một đẳng cấu từ $L(M(G))$ lên $L_G$, với ánh xạ ngược $\sigma \mapsto E(\sigma)$. Nói riêng, $L(M(K_n)) \cong \Pi_n$.
3. Cho $p$ là một số nguyên tố và $n \ge 0$, và cho $N$ là matroid vectơ của các vectơ khác không của $\mathbb{F}_p^n$. Khi đó $U \mapsto U \setminus \{0\}$ là một đẳng cấu từ dàn $L_n(p)$ gồm các không gian con của $\mathbb{F}_p^n$ lên $L(N)$.
4. Cho $p$ là một số nguyên tố và $n \ge 0$, và cho $A_n(p)$ là matroid trên các điểm $x$ của $\mathbb{F}_p^n$, trong đó một tập là độc lập khi các vectơ $(1, x)$ tương ứng của $\mathbb{F}_p^{n+1}$ độc lập tuyến tính. Các phẳng của nó là các không gian con afin của $\mathbb{F}_p^n$ và tập rỗng.

Vậy $\Pi_n$, $L_G$ và $L_n(p)$ là các dàn hình học, và tập gồm các không gian con afin cùng với $\emptyset$, sắp theo quan hệ bao hàm, cũng là một dàn hình học.
:::

::: proof
Phần 1. Trong $U_{n,n}$, mỗi tập đều độc lập, nên $r(A) = \lvert A \rvert$ và mỗi tập đều là một phẳng.

Phần 2. Mỗi khối của $\pi(F)$ được nối liền bởi các cạnh của $F$, nên $\pi(F) \in L_G$. Theo @eq:mtd-graph-rank, một cạnh làm tăng hạng của một tập $A$ khi và chỉ khi nó nối hai thành phần liên thông của $(V, A)$. Cho $F$ là một phẳng. Mỗi cạnh của $F$ có hai đầu mút nằm trong cùng một thành phần liên thông, và các khuyên của $G$ nằm trong $\operatorname{cl}(\emptyset) \subseteq F$. Vậy $F \subseteq E(\pi(F))$. Một cạnh của $E(\pi(F))$ không nối hai thành phần liên thông của $(V, F)$, nên nó nằm trong $\operatorname{cl}(F) = F$. Do đó $E(\pi(F)) = F$.

Bây giờ cho $\sigma \in L_G$. Mỗi khối $B$ của $\sigma$ cảm sinh một đồ thị con liên thông, và mọi cạnh của đồ thị con này đều nằm trong $E(\sigma)$. Vậy các thành phần liên thông của $(V, E(\sigma))$ là các khối của $\sigma$, và $\pi(E(\sigma)) = \sigma$. Một cạnh nằm ngoài $E(\sigma)$ nối hai khối, mà hai khối này là hai thành phần liên thông, nên nó làm tăng hạng. Vậy $E(\sigma)$ là một phẳng. Hai ánh xạ này là các song ánh ngược của nhau. Chúng bảo toàn thứ tự: $F \subseteq F'$ cho $\pi(F) \le \pi(F')$, và $\sigma \le \tau$ cho $E(\sigma) \subseteq E(\tau)$.

Phần 3. Với một tập $A$ gồm các vectơ khác không và một vectơ khác không $e$, ta có $r(A \cup \{e\}) = r(A)$ khi và chỉ khi $e$ nằm trong bao tuyến tính của $A$. Vậy $\operatorname{cl}(A) = \operatorname{span}(A) \setminus \{0\}$. Các phẳng là các tập $U \setminus \{0\}$ với $U$ chạy qua các không gian con, và $U$ là bao tuyến tính của $U \setminus \{0\}$. Vậy ánh xạ này là một song ánh, và nó bảo toàn thứ tự theo cả hai chiều.

Phần 4. Viết $\hat{x} = (1, x)$. Các vectơ này khác không, nên tập rỗng là phẳng $\operatorname{cl}(\emptyset)$. Cho $A \neq \emptyset$. Theo tọa độ thứ nhất, một vectơ $\hat{x}$ nằm trong bao tuyến tính của các vectơ $\hat{a}$, $a \in A$, khi và chỉ khi $x = \sum_{a} \lambda_a a$ với $\sum_a \lambda_a = 1$. Một điểm $x$ như vậy là một *tổ hợp afin* của $A$. Với một $a_0 \in A$ cố định, đó là các điểm
$$ x = a_0 + \sum_{a \in A} \lambda_a (a - a_0) , $$
nên chúng lập thành không gian con afin $a_0 + \operatorname{span}\{ a - a_0 : a \in A \}$. Do đó $\operatorname{cl}(A)$ là một không gian con afin. Ngược lại, một không gian con afin $X = x_0 + W$ chứa mọi tổ hợp afin của các điểm của nó, vì $\sum_a \lambda_a a = x_0 + \sum_a \lambda_a (a - x_0)$. Vậy $\operatorname{cl}(X) = X$ với mọi không gian con afin khác rỗng $X$.
:::

Trong phần 3, một không gian con có số chiều $k$ là một phẳng có hạng $k$. Với $p > 2$ và $n \ge 1$, matroid $N$ không đơn: một vectơ $v$ và bội $2v$ của nó song song. Matroid đơn $M_{L(N)}$ của @thm:glt-correspondence giữ lại một vectơ trên mỗi đường thẳng đi qua $0$. Trong phần 4, một không gian con afin có số chiều $k$ là một phẳng có hạng $k + 1$. Một điểm đơn lẻ là một phẳng có hạng 1, nên $A_n(p)$ không có phần tử khuyên và không có phần tử song song, và nó là matroid đơn. Với $n = 2$, các phẳng có hạng 2 là các đường thẳng của mặt phẳng $\mathbb{F}_p^2$.

::: example ex:glt-four-cycle-bond (Dàn lát cắt của một chu trình độ dài 4)
Cho $C_4$ là chu trình độ dài 4 với các đỉnh $1, 2, 3, 4$ và các cạnh $12, 23, 34, 14$. Dàn lát cắt của nó gồm các phân hoạch của $\{1, 2, 3, 4\}$ có các khối liên thông trong $C_4$. Các phân hoạch $13|2|4$, $24|1|3$ và $13|24$ của $\Pi_4$ không có mặt, vì $13$ và $24$ không phải là cạnh. Vậy số phần tử có hạng $0, 1, 2, 3$ của $L_{C_4}$ lần lượt là $1, 4, 6, 1$ (@fig:glt-bond). Theo @prop:glt-examples, mỗi cặp cạnh lập thành một phẳng: với hai cạnh có chung một đầu mút, chẳng hạn $12$ và $23$, cạnh thứ ba $13$, cạnh lẽ ra khép kín một tam giác, không có mặt.
:::

::: figure fig:glt-bond {fig=d13-glt-bond width=0.95}
Bên trái: chu trình $C_4$ có độ dài 4. Bên phải: dàn lát cắt $L_{C_4}$ của chu trình đó. Mỗi phần tử là một phân hoạch của tập đỉnh. Số bên phải mỗi phân hoạch $\sigma$ là giá trị Möbius $\mu(\hat{0}, \sigma)$, tính bằng hệ thức truy hồi @eq:mob-recursion.
:::

## Các đoạn

::: proposition prop:glt-intervals (Các đoạn là dàn hình học) {lean="none: Mathlib has `Set.Icc` and `IsAtomistic`, but not this statement; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $L$ là một dàn hình học, và cho $x \le y$ trong $L$. Khi đó đoạn $[x, y]$ là một dàn hình học. Các nguyên tử của nó là các phần tử phủ $x$ và nằm dưới $y$.
:::

::: proof
Đoạn $[x, y]$ là một dàn với phép giao và phép hội của $L$. Một phần tử $v$ phủ $u$ trong $[x, y]$ khi và chỉ khi nó phủ $u$ trong $L$, vì mỗi phần tử nằm giữa $u$ và $v$ đều thuộc $[x, y]$. Vậy điều kiện về quan hệ phủ @eq:dml-cover-condition của $L$ đúng trong $[x, y]$, và $[x, y]$ nửa môđula. Các nguyên tử của nó là các phần tử của $[x, y]$ phủ $x$.

Cho $z \in [x, y]$, và cho $S$ là tập gồm các nguyên tử $a$ của $L$ với $a \le z$ và $a \not\le x$. Với $a \in S$, ta có $x < x \vee a$, và $\rho(x \vee a) \le \rho(x) + 1$ theo @eq:glt-atom-step. Vậy $x \vee a$ phủ $x$, và $x \vee a \le z \le y$. Vì $L$ là dàn nguyên tử, $z$ là hội của các nguyên tử nằm dưới nó. Những nguyên tử trong số đó nằm dưới $x$ không thêm gì vào một hội với $x$, nên
$$ z = x \vee \textstyle\bigvee S = \bigvee_{a \in S} (x \vee a) . $$
Nếu $S$ là tập rỗng, thì $z = x$, và $x$ là hội của tập rỗng các nguyên tử trong $[x, y]$. Vậy $z$ là một hội của các nguyên tử của $[x, y]$, và $[x, y]$ là dàn nguyên tử.
:::

Với $L = L(M)$ và một phẳng $F$, đoạn $[F, E]$ là dàn các phẳng của một matroid trên $E \setminus F$, tức là matroid nhận được khi co $F$. Chương 10 định nghĩa matroid này. Trong $\Pi_n$, đoạn $[\sigma, \hat{1}]$ là $\Pi_k$, trong đó $k$ là số khối của $\sigma$ (@prop:mob-partition-intervals).

::: check chk:glt-examples

1. Liệt kê các phần tử của dàn lát cắt của đường đi có các cạnh $12$ và $23$. Đó là dàn nào?
2. Trong $L_2(3)$, có bao nhiêu phẳng có hạng 1, và matroid $N$ của @prop:glt-examples, phần 3, có bao nhiêu phần tử?
3. Trong $\Pi_4$, lấy $x = 12|3|4$. Tìm các nguyên tử của $[x, \hat{1}]$, và kiểm tra rằng $[x, \hat{1}] \cong \Pi_3$.
:::
