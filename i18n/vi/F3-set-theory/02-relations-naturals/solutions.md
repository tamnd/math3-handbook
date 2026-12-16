---
title: Lời giải
source: content/F3-set-theory/02-relations-naturals/solutions.md
source_hash: "9dc7cb41"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:zrel-pairs
1. $(1, 1) = \{\{1\}\} = \{\{\{\emptyset\}\}\}$, và $(0, \{1\}) = \{\{0\}, \{0, \{1\}\}\} = \{\{\emptyset\}, \{\emptyset, \{\{\emptyset\}\}\}\}$.
2. Nếu $a = b$ thì cả hai tập đều là $\{\{a\}\}$. Ngược lại, giả sử $\{\{b\}, \{a, b\}\} = \{\{a\}, \{a, b\}\}$. Khi đó $\{b\}$ là $\{a\}$ hoặc $\{a, b\}$. Trong trường hợp thứ nhất $b = a$. Trong trường hợp thứ hai $a \in \{b\}$, nên $a = b$.
3. Không. Với một cặp $p = (a, b)$, tập $\bigcap p = \{a\}$ khác rỗng. Ở đây $\bigcap \{\{0\}, \{1\}\} = \{0\} \cap \{1\} = \emptyset$.
:::

::: answer chk:zrel-relations
1. $\{0, 1\} \times \{1\} = \{(0, 1), (1, 1)\} = \{\{\{0\}, \{0, 1\}\}, \{\{1\}\}\}$.
2. $R = \{\{\{0\}, \{0, 1\}\}, \{\{1\}\}\}$, nên $\bigcup R = \{\{0\}, \{0, 1\}, \{1\}\}$ và $\bigcup \bigcup R = \{0, 1\}$. Ngoài ra $\operatorname{dom} R = \{0, 1\}$ và $R^{-1} = \{(1, 0), (1, 1)\}$.
3. Trong $\operatorname{dom} R \times \operatorname{ran} R$. Đây là một tập theo @prop:zrel-product-set, vì $\operatorname{dom} R$ và $\operatorname{ran} R$ được tách ra từ $\bigcup \bigcup R$ bằng tiên đề tách.
:::

::: answer chk:zrel-functions
1. Tập thứ nhất không phải là một hàm, vì $0$ có hai giá trị $1$ và $0$. Tập thứ hai là một hàm từ $\{0, 1\}$ vào bất kỳ tập nào chứa $1$. Nó là hàm hằng có giá trị $1$.
2. Có $3^2 = 9$ hàm. Hai trong số đó là $\{(0, 0), (1, 0)\}$ và $\{(0, 2), (1, 1)\}$.
3. Tích là tập các hàm $f$ trên $\{0, 1\}$ với $f(0) = 0$ và $f(1) \in \{0, 1\}$. Nó là $\{\{(0, 0), (1, 0)\}, \{(0, 0), (1, 1)\}\}$.
:::

::: answer chk:zrel-von-neumann
1. $3 = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$. Ba phần tử này khác nhau, vì chúng có $0$, $1$ và $2$ phần tử.
2. Nó bắc cầu. Phần tử $\{\emptyset\}$ có phần tử $\emptyset$, và $\{\{\emptyset\}\}$ có phần tử $\{\emptyset\}$, và cả hai đều thuộc tập. Nó không phải là một số tự nhiên. Phần tử $\{\{\emptyset\}\} = \{1\}$ của nó khác $0$ và không chứa $0$. Theo câu hỏi thứ nhất của @chk:zrel-recursion, $\{1\}$ không phải là một số tự nhiên. Nhưng mỗi phần tử của một số tự nhiên là một số tự nhiên (@exr:zrel-transitive-subsets).
3. $\bigcup S(n) = \bigcup (n \cup \{n\}) = \bigcup n \cup n$. Vì $n$ bắc cầu nên $\bigcup n \subseteq n$, do đó $\bigcup S(n) = n$.
:::

::: answer chk:zrel-recursion
1. Đặt $A = \{n \in \omega : n = 0 \text{ hoặc } 0 \in n\}$. Khi đó $0 \in A$. Cho $n \in A$. Nếu $n = 0$ thì $0 \in \{n\} \subseteq S(n)$. Nếu $0 \in n$ thì $0 \in n \subseteq S(n)$. Vậy $S(n) \in A$, và $A = \omega$ theo @thm:zrel-omega-induction.
2. Các giá trị là $f(0) = 0$, $f(1) = 2$ và $f(2) = 4$. Vậy $f_0 = \{(0, 0)\}$, $f_1 = \{(0, 0), (1, 2)\}$ và $f_2 = \{(0, 0), (1, 2), (2, 4)\}$.
3. Trong chứng minh rằng $s$ là đơn ánh. Từ $m \in n$ và $n \in m$ chứng minh suy ra $m \in m$: vì $m$ bắc cầu, $n \in m$ cho $n \subseteq m$, và do đó $m \in n \subseteq m$.
:::

::: answer chk:zrel-arithmetic
1. Trước hết $0 + 2 = 0 + S(1) = S(0 + 1) = S(S(0 + 0)) = S(S(0)) = 2$. Sau đó
$$ 2 \cdot 2 = 2 \cdot S(1) = 2 \cdot 1 + 2 = 2 \cdot S(0) + 2 = (2 \cdot 0 + 2) + 2 = (0 + 2) + 2 = 2 + 2 = 4 , $$
với $2 + 2 = 4$ lấy từ @ex:zrel-two-plus-two.
2. $2 < 4$, nên $2 \in 4$. Vì $4 < 2$ sai nên $4 \notin 2$.
3. Tiên đề chính quy cho một phần tử $y \in X$ với $y \cap X = \emptyset$. Ở đây $2 \cap X = \emptyset$, còn $3 \cap X = \{2\}$ và $5 \cap X = \{2, 3\}$. Vậy $y = 2$, phần tử nhỏ nhất của $X$.
:::

::: answer chk:zrel-number-sets
1. Số nguyên $0$ là lớp $[(0, 0)] = \{(a, a) : a \in \omega\}$. Ba phần tử của nó là $(0, 0)$, $(1, 1)$ và $(2, 2)$.
2. Tiên đề tập lũy thừa, cho $\mathcal{P}(\mathbb{Q})$, và tiên đề tách, cho các lát cắt trong đó.
3. Đặt $C = \{q \in \mathbb{Q} : q < 1\}$. Khi đó $0 \in C$ và $1 \notin C$, nên $C \ne \emptyset$ và $C \ne \mathbb{Q}$. Nếu $q < 1$ và $r < q$ thì $r < 1$. Nếu $q \in C$ thì $q < \frac{q + 1}{2} < 1$, nên $C$ không có phần tử lớn nhất.
:::

::: answer chk:zrel-lean
1. `example (A B a b : ZFSet) : ZFSet.pair a b ∈ ZFSet.prod A B ↔ a ∈ A ∧ b ∈ B := ZFSet.pair_mem_prod`.
2. Tiên đề tách. `ZFSet.sep` tách các hàm ra từ $\mathcal{P}(A \times B)$.
3. `Ordinal.toZFSet 2` là `{∅, {∅}}`, tức tập $2 = \{0, 1\}$.
:::

## Bài tập

::: solution exr:zrel-pairs-small
1. $(0, 0) = \{\{0\}\} = \{1\}$, có một phần tử. $(0, 1) = \{\{0\}, \{0, 1\}\} = \{1, 2\}$, có hai phần tử. $(1, 0) = \{\{1\}, \{1, 0\}\} = \{\{1\}, 2\}$, có hai phần tử.
2. $(1, 2) = \{\{1\}, \{1, 2\}\}$ và $(2, 1) = \{\{2\}, \{1, 2\}\}$. Mỗi cặp có hai phần tử.
3. Vì $\{0\} = 1$ nên cặp $(\{0\}, 0)$ là $(1, 0) = \{\{1\}, 2\}$.
:::

::: solution exr:zrel-three-four
$3 = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$ và $4 = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}, \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}\}$.

$\bigcup 4 = 0 \cup 1 \cup 2 \cup 3 = 3$, $3 \cap 4 = 3$ và $4 \setminus 3 = \{3\}$. Ngoài ra $3 \in 4$ và $3 \subseteq 4$. Nhưng $4 \not\subseteq 3$, vì $3 \in 4$ và $3 \notin 3$.
:::

::: solution exr:zrel-which-transitive
1. Không bắc cầu: $\emptyset \in \{\emptyset\}$, và $\{\emptyset\}$ là một phần tử, nhưng $\emptyset$ thì không.
2. Bắc cầu, như trong @chk:zrel-von-neumann.
3. Không bắc cầu: $\{\emptyset\} \in \{\{\emptyset\}\}$, nhưng $\{\emptyset\}$ không phải là một phần tử.
4. Không bắc cầu: $1 \in 2$, nhưng $1 \notin \{0, 2\}$.
5. $\mathcal{P}(2) = \{0, 1, \{1\}, 2\}$. Các phần tử của các phần tử của nó là $0$ và $1$, và cả hai đều thuộc $\mathcal{P}(2)$. Vậy nó bắc cầu. @exr:zrel-transitive-union cho điều này trong trường hợp tổng quát.
:::

::: solution exr:zrel-small-relation
$\operatorname{dom} R = \{0, 1, 2\}$, $\operatorname{ran} R = \{1, 2\}$ và $R^{-1} = \{(1, 0), (2, 1), (2, 2)\}$.

Với $R \circ R$, ta đi theo hai bước của $R$: $0 \to 1 \to 2$, $1 \to 2 \to 2$ và $2 \to 2 \to 2$. Vậy $R \circ R = \{(0, 2), (1, 2), (2, 2)\}$. Ngoài ra $R[\{0, 1\}] = \{1, 2\}$ và $R \restriction \{0\} = \{(0, 1)\}$.

$R$ là một hàm từ $A$ vào $A$, vì mỗi số $0$, $1$, $2$ là tọa độ thứ nhất của đúng một cặp. $R^{-1}$ thì không: $0$ không thuộc tập xác định của nó, và $2$ có hai giá trị $1$ và $2$.
:::

::: solution exr:zrel-pair-coordinates
1. Nếu $a = b$ thì $p = \{\{a\}\}$ và $\bigcap p = \{a\}$. Nếu $a \ne b$ thì $\bigcap p = \{a\} \cap \{a, b\} = \{a\}$.
2. $\bigcup p = \{a\} \cup \{a, b\} = \{a, b\}$. Nó có một phần tử khi và chỉ khi $a = b$. Nếu nó có hai phần tử thì $\bigcup p \setminus \bigcap p = \{a, b\} \setminus \{a\} = \{b\}$.

Bây giờ cho $p = (a, b) = (c, d)$. Theo phần 1, $\{a\} = \bigcap p = \{c\}$, nên $a = c$. Nếu $\bigcup p$ có một phần tử thì $b = a$ và $d = c$ theo phần 2, nên $b = d$. Nếu nó có hai phần tử thì $b$ và $d$ đều là phần tử của $\bigcup p \setminus \bigcap p$, nên $b = d$.
:::

::: solution exr:zrel-other-pair
Cho $\{a, \{a, b\}\} = \{c, \{c, d\}\}$.

Trước hết ta chứng tỏ $a = c$. Nếu $a \ne c$ thì $a \in \{c, \{c, d\}\}$ cho $a = \{c, d\}$, và $c \in \{a, \{a, b\}\}$ cho $c = \{a, b\}$. Khi đó $c \in a$ và $a \in c$. Vòng lặp này bị cấm bởi @thm:zfc-no-self-member.

Vậy $a = c$, và $\{a, \{a, b\}\} = \{a, \{a, d\}\}$. Phần tử $\{a, b\}$ của vế trái là $a$ hoặc $\{a, d\}$. Nếu $\{a, b\} = a$ thì $a \in a$, điều bị cấm. Vậy $\{a, b\} = \{a, d\}$. Nếu $b = a$ thì $\{a\} = \{a, d\}$ và $d = a = b$. Nếu $b \ne a$ thì $b \in \{a, d\}$ cho $b = d$.
:::

::: solution exr:zrel-union-pair
1. $\bigcup p = \{a, b\}$ và $\bigcup \bigcup p = a \cup b$. Theo @exr:zrel-pair-coordinates, $\bigcap p = \{a\}$, nên $\bigcap \bigcap p = a$.
2. $\bigcup \bigcap p = \bigcup \{a\} = a$. Nếu $a \ne b$ thì $\bigcup p \setminus \bigcap p = \{b\}$, nên $b = \bigcup (\bigcup p \setminus \bigcap p)$.
3. Cho $(x, y) \in R$. Khi đó $\{x, y\} \in (x, y) \in R$, nên $\{x, y\} \in \bigcup R$, và $x, y \in \bigcup \bigcup R$. Ngược lại, cho $z \in w \in p \in R$. Khi đó $p = (x, y)$ với $x$ và $y$ nào đó, và $w$ là $\{x\}$ hoặc $\{x, y\}$. Vậy $z = x \in \operatorname{dom} R$ hoặc $z = y \in \operatorname{ran} R$.
:::

::: solution exr:zrel-transitive-union
Tập $x$ bắc cầu khi $z \in y \in x$ kéo theo $z \in x$. Điều này nói rằng mỗi phần tử của $\bigcup x$ thuộc $x$, nên nó là điều kiện $\bigcup x \subseteq x$. Nó cũng nói rằng mỗi $y \in x$ là một tập con của $x$, nên nó là điều kiện $x \subseteq \mathcal{P}(x)$.

Cho $x$ bắc cầu. Một phần tử $y$ của $S(x) = x \cup \{x\}$ thuộc $x$ hoặc bằng $x$. Trong trường hợp thứ nhất $y \subseteq x \subseteq S(x)$, và trong trường hợp thứ hai $y = x \subseteq S(x)$. Vậy $S(x)$ bắc cầu. Tiếp theo cho $y \in \mathcal{P}(x)$ và $z \in y$. Khi đó $z \in x$, nên $z \subseteq x$ vì $x$ bắc cầu, và $z \in \mathcal{P}(x)$. Vậy $\mathcal{P}(x)$ bắc cầu.

Tập $T = \{n \in \omega : n \text{ bắc cầu}\}$ chứa $0 = \emptyset$, và chứa $S(n)$ khi nó chứa $n$. Vậy $T = \omega$ theo @thm:zrel-omega-induction.
:::

::: solution exr:zrel-no-self-member-nat
Đặt $A = \{n \in \omega : n \notin n\}$. Khi đó $0 \in A$, vì $0 = \emptyset$ không có phần tử nào. Cho $n \in A$, và giả sử $S(n) \in S(n) = n \cup \{n\}$. Khi đó $S(n) = n$ hoặc $S(n) \in n$. Nếu $S(n) = n$ thì $n \in S(n) = n$. Nếu $S(n) \in n$ thì $S(n) \subseteq n$ vì $n$ bắc cầu, và $n \in S(n)$ cho $n \in n$. Cả hai trường hợp đều mâu thuẫn với $n \in A$. Vậy $S(n) \in A$, và $A = \omega$.

Chứng minh rằng mỗi số tự nhiên đều bắc cầu là một phép quy nạp với bước của @exr:zrel-transitive-union. Nó không dùng tiên đề chính quy.
:::

::: solution exr:zrel-codes
1. Mã của $0$ tới $4$ là $0$, $1$, $3$, $11$ và $2059$. Mã của $5$ là $2059 + 2^{2059}$. Vì $2059 \log_{10} 2 \approx 619.8$ nên nó có $620$ chữ số thập phân.
2. Nếu $a \ne b$ thì mã của $(a, b)$ là $2^{2^{c(a)}} + 2^{2^{c(a)} + 2^{c(b)}}$, và mã của $(a, a)$ là $2^{2^{c(a)}}$. Vậy các mã là: $(0, 0)$: $2^1 = 2$; $(0, 1)$: $2^1 + 2^3 = 10$; $(1, 0)$: $2^2 + 2^3 = 12$; $(1, 1)$: $2^2 = 4$; $(0, 2)$: $2^1 + 2^9 = 514$.
3. $c(2) = 3$ và $c(3) = 11$. Vậy $\{2\}$ có mã $2^3 = 8$, và $\{2, 3\}$ có mã $2^3 + 2^{11} = 2056$. Cặp có mã $2^8 + 2^{2056}$. Vì $2056 \log_{10} 2 \approx 618.9$ nên nó có $619$ chữ số thập phân.
:::

::: solution exr:zrel-recursion-proof
1. Với $k = 0$, tập xác định là $S(0) = \{0\}$, và xấp xỉ duy nhất là $f_0 = \{(0, a)\}$. Bây giờ cho $f_k$ là xấp xỉ duy nhất có tập xác định $S(k)$, và đặt $h = f_k \cup \{(S(k), g(f_k(k)))\}$. Vì $S(k) \notin S(k)$ nên $h$ là một hàm có tập xác định $S(S(k))$. Nó thỏa quy tắc tại $j \in k$, nơi nó trùng với $f_k$, và tại $j = k$ theo định nghĩa của nó. Vậy $h$ là một xấp xỉ. Nếu $h'$ là một xấp xỉ khác có tập xác định $S(S(k))$ thì $h' \restriction S(k)$ là một xấp xỉ có tập xác định $S(k)$. Vậy $h' \restriction S(k) = f_k$, và $h'(S(k)) = g(h'(k)) = g(f_k(k))$. Vậy $h' = h$.
2. Cho $h$ và $h'$ có các tập xác định $S(j)$ và $S(k)$ với $j \le k$. Khi đó $S(j) \subseteq S(k)$ theo @prop:zrel-order-membership. Thu hẹp $h' \restriction S(j)$ là một xấp xỉ có tập xác định $S(j)$, nên nó là $h$ theo phần 1. Vậy $h \subseteq h'$.
3. Mỗi xấp xỉ là một tập con của $\omega \times X$, nên tiên đề tách cho $H = \{h \in \mathcal{P}(\omega \times X) : h \text{ là một xấp xỉ}\}$. Đặt $f = \bigcup H$. Nếu $(n, y)$ và $(n, y')$ thuộc $f$ thì chúng đến từ hai xấp xỉ, và hai xấp xỉ này trùng nhau tại $n$ theo phần 2. Vậy $f$ là một hàm. Tập xác định của nó là $\omega$, vì $n$ thuộc tập xác định của $f_n$. Các quy tắc được thỏa: $f(0) = f_0(0) = a$, và $f(S(n)) = f_{S(n)}(S(n)) = g(f_{S(n)}(n)) = g(f(n))$. Nếu $f'$ cũng thỏa hai quy tắc thì tập $\{n \in \omega : f(n) = f'(n)\}$ là tập quy nạp, nên $f' = f$.
:::

::: solution exr:zrel-subset-member
Cho $m \subsetneq n$. Thứ tự là toàn phần, nên $m < n$, $m = n$ hoặc $n < m$. Trường hợp $m = n$ bị loại. Nếu $n < m$ thì $n \in m$ theo @prop:zrel-order-membership, nên $n \in m \subseteq n$ và $n \in n$. Điều này mâu thuẫn với @thm:zfc-no-self-member. Vậy $m < n$, và $m \in n$ theo @prop:zrel-order-membership.
:::

::: solution exr:zrel-transitive-subsets
1. Cho $m \in n \in \omega$. Vì $\omega$ bắc cầu (@prop:zrel-nat-transitive) nên $m \in \omega$.
2. Cho $X \ne \omega$. Khi đó $\omega \setminus X$ khác rỗng, và nó có một phần tử nhỏ nhất $n$ theo @prop:zrel-omega-well-ordered. Nếu $m \in n$ thì $m < n$, nên $m \in X$ theo cách chọn $n$. Vậy $n \subseteq X$. Bây giờ cho $m \in X$. Khi đó $m \ne n$, vì $n \notin X$. Nếu $n < m$ thì $n \in m \subseteq X$ vì $X$ bắc cầu, mà $n \in X$ là sai. Vậy $m < n$ và $m \in n$. Do đó $X \subseteq n$, và $X = n$.
3. Mỗi số tự nhiên $n$ đều bắc cầu, và $n \subseteq \omega$ vì $\omega$ bắc cầu. Ngoài ra $n \ne \omega$, vì $n \in \omega$ và $n \notin n$. Ngược lại, phần 2 chỉ ra rằng một tập bắc cầu $x \subseteq \omega$ với $x \ne \omega$ thì thuộc $\omega$.
:::

::: solution exr:zrel-finite-sequences
1. Cho $f \colon n \to \omega$ với $n \in \omega$. Khi đó $n \subseteq \omega$, nên $f \subseteq n \times \omega \subseteq \omega \times \omega$. “$f$ là một hàm từ một $n \in \omega$ nào đó vào $\omega$” là một công thức có tham số $\omega$. Vậy tiên đề tách cho $\omega^{<\omega} = \{f \in \mathcal{P}(\omega \times \omega) : \exists n \in \omega \; f \text{ là một hàm từ } n \text{ vào } \omega\}$.
2. Với mỗi $n \in \omega$ có đúng một tập $y = \omega^n$, theo @prop:zrel-functions-set. Tiên đề thay thế cho tập $\{\omega^n : n \in \omega\}$, và tiên đề hợp cho $\omega^{<\omega} = \bigcup \{\omega^n : n \in \omega\}$.
3. Tập xác định $n$ là một tập con của $2$, nên $n$ là $0$, $1$ hoặc $2$, và các giá trị thuộc $2$. Có bảy dãy: $\emptyset$; $\{(0, 0)\}$ và $\{(0, 1)\}$; và $\{(0, i), (1, j)\}$ với bốn cách chọn $i, j \in 2$.
:::

::: solution exr:zrel-kuratowski-order
1. Không thành viên nào vừa chứa $x$ vừa không chứa $x$, nên $x < x$ sai. Hai phần tử phân biệt $x$ và $y$ so sánh được theo (b). Về tính bắc cầu, giả sử $x < y$ nhờ một thành viên $Y$ với $y \in Y$ và $x \notin Y$, và $y < z$ nhờ một thành viên $Z$ với $z \in Z$ và $y \notin Z$. Theo (a), $Y \subseteq Z$ hoặc $Z \subseteq Y$. Trường hợp thứ nhất không thể xảy ra, vì $y \in Y \setminus Z$. Vậy $Z \subseteq Y$. Khi đó $x \notin Z$ và $z \in Z$, nên $x < z$.
2. Đặt $F_x = \{y \in M : x \le y\}$. Nếu $x \le x'$ thì $F_{x'} \subseteq F_x$, nên hai đoạn cuối bất kỳ đều so sánh được, đó là (a). Nếu $x < y$ thì $F_y$ chứa $y$ và không chứa $x$, điều này cho (b) và chỉ ra rằng $x < y$ trong thứ tự mới. Ngược lại, giả sử $F_z$ chứa $y$ và không chứa $x$. Khi đó $z \le y$, và $z \le x$ sai, nên $x < z$ vì thứ tự là toàn phần. Vậy $x < z \le y$.
3. $\{\{a, b\}, \{a\}\} = \{\{a\}, \{a, b\}\} = (a, b)$. Với $a < b$, các đoạn đầu là $\{y : y \le a\} = \{a\}$ và $\{y : y \le b\} = \{a, b\}$.
:::

::: solution exr:zrel-dedekind-chains
1. Ánh xạ $s$ là đơn ánh, và $0 \notin s[\omega]$, theo @thm:zrel-omega-peano. Một xích chứa $0$ là một tập $K \subseteq \omega$ với $0 \in K$ và $s[K] \subseteq K$, tức là một tập con quy nạp của $\omega$. Theo @def:zrel-omega, mỗi tập quy nạp đều chứa $\omega$, nên $K = \omega$. Vậy xích của $\{0\}$ là $\omega$. Định nghĩa của $\omega$ lấy giao của mọi tập quy nạp, còn Dedekind lấy giao các xích nằm trong một tập cho trước.
2. Cho $\varphi \colon S \to S$ là đơn ánh, và cho $e \in S \setminus \varphi[S]$. Gọi $N$ là xích của $\{e\}$ trong $S$. Giao của các xích là một xích, nên $\varphi[N] \subseteq N$, và $\varphi$ thu hẹp trên $N$ là đơn ánh với $e \notin \varphi[N]$. Một xích $K \subseteq N$ với $e \in K$ là một xích trong $S$, nên $N \subseteq K$. Vậy $N$ cũng là xích của $\{e\}$ trong $N$, và $N$ là một hệ Dedekind. Ngược lại, cho $N \subseteq S$ là một hệ Dedekind với $\varphi$ và $e$. Gọi $\psi$ là ánh xạ bằng $\varphi$ trên $N$ và bằng ánh xạ đồng nhất trên $S \setminus N$. Khi đó $\psi$ là đơn ánh, và $e \notin \psi[S]$. Vậy $S$ vô hạn Dedekind.
3. Trong ZF không có tập của mọi tập (@thm:zfc-no-universal-set), và “có thể là đối tượng của tư duy” không phải là một công thức theo $\in$ và $=$. Tiên đề vô hạn thay thế cho lập luận này. Nó khẳng định rằng có một tập quy nạp.
:::
