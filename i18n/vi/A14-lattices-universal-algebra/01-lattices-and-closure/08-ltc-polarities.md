---
title: "Phép đối cực và bổ sung đầy đủ Dedekind-MacNeille"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/08-ltc-polarities.md
source_hash: "141e1693"
translator: agent
reviewed_by: ""
---

Nhiều toán tử bao đóng trong toán học đến từ một quan hệ giữa hai tập. Một tập các đối tượng xác định tập các tính chất mà tất cả chúng đều có. Một tập các tính chất xác định tập các đối tượng có tất cả các tính chất đó. Mục này chứng minh rằng hai bước này cùng nhau cho một toán tử bao đóng. Mục này dùng điều đó để đặt mỗi tập sắp thứ tự bộ phận vào trong một dàn đầy đủ.

## Phép đối cực

::: definition def:ltc-polarity (Phép đối cực) {lean="none: Mathlib has upperPolar and lowerPolar at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Cho $X$ và $Y$ là các tập, và cho $R \subseteq X \times Y$ là một quan hệ. Với $A \subseteq X$ và $B \subseteq Y$, đặt
$$ \begin{aligned} A^{\to} &= \{y \in Y : x \mathrel{R} y \text{ với mỗi } x \in A\}, \\ B^{\gets} &= \{x \in X : x \mathrel{R} y \text{ với mỗi } y \in B\}. \end{aligned} $$ {#eq:ltc-polarity}
Cặp ánh xạ $A \mapsto A^{\to}$ và $B \mapsto B^{\gets}$ là **phép đối cực** của $R$.
:::

Chú ý hai trường hợp biên. Tập rỗng đi tới mọi thứ: $\varnothing^{\to} = Y$ và $\varnothing^{\gets} = X$. Một tập lớn hơn phải thỏa mãn nhiều điều kiện hơn, nên nó có ảnh nhỏ hơn.

::: definition def:ltc-galois-connection (Liên thông Galois) {lean="none: Mathlib has GaloisConnection at commit fc4f59e577f, in the form with two order-preserving maps; the tie waits for Math3/A14/Ch01Lattices.lean"}
Cho $P$ và $Q$ là các tập sắp thứ tự bộ phận. Một cặp ánh xạ $f : P \to Q$ và $g : Q \to P$ là một *liên thông Galois* giữa $P$ và $Q$ khi với mọi $p \in P$ và $q \in Q$
$$ p \le g(q) \iff q \le f(p) . $$ {#eq:ltc-galois}
:::

Ở dạng này, cả hai ánh xạ đều đảo ngược thứ tự. Mathlib dùng dạng $l(p) \le q \iff p \le u(q)$, trong đó cả hai ánh xạ đều bảo toàn thứ tự. Hai dạng này là một: hãy lật ngược thứ tự của $Q$.

::: theorem thm:ltc-polarity (Phép đối cực cho toán tử bao đóng) {lean="none: Mathlib has gc_upperPolar_lowerPolar and extentClosure at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Cho $R \subseteq X \times Y$ là một quan hệ, cùng với phép đối cực của nó. Khi đó với mọi $A, A' \subseteq X$ và $B, B' \subseteq Y$:

1. $A \subseteq B^{\gets}$ khi và chỉ khi $B \subseteq A^{\to}$, nên phép đối cực là một liên thông Galois giữa $\mathcal{P}(X)$ và $\mathcal{P}(Y)$;
2. nếu $A \subseteq A'$ thì $A'^{\to} \subseteq A^{\to}$, và nếu $B \subseteq B'$ thì $B'^{\gets} \subseteq B^{\gets}$;
3. $A \subseteq A^{\to\gets}$ và $B \subseteq B^{\gets\to}$;
4. $A^{\to\gets\to} = A^{\to}$ và $B^{\gets\to\gets} = B^{\gets}$;
5. các ánh xạ $A \mapsto A^{\to\gets}$ và $B \mapsto B^{\gets\to}$ là các toán tử bao đóng trên $X$ và trên $Y$. Ánh xạ $A \mapsto A^{\to}$ là một song ánh từ các tập đóng của $X$ lên các tập đóng của $Y$ đảo ngược bao hàm, với ánh xạ ngược $B \mapsto B^{\gets}$;
6. các tập đóng của $X$, sắp thứ tự theo bao hàm, tạo thành một dàn đầy đủ, và các tập đóng của $Y$ cũng vậy. Ánh xạ $A \mapsto A^{\to}$ là một đẳng cấu từ dàn thứ nhất lên dàn đối ngẫu của dàn thứ hai;
7. cho $L$ là một dàn đầy đủ, và cho $R$ là quan hệ $\le$ trên $X = Y = L$. Khi đó các tập đóng của $X$ là các tập $\mathord{\downarrow} a$ với $a \in L$. Ánh xạ $a \mapsto \mathord{\downarrow} a$ là một đẳng cấu từ $L$ lên dàn các tập này.
:::

::: proof
*Phần 1.* Cả hai điều kiện đều nói rằng $x \mathrel{R} y$ với mỗi $x \in A$ và mỗi $y \in B$.

*Phần 2.* Cho $A \subseteq A'$. Nếu $y$ có quan hệ với mỗi phần tử của $A'$ thì nó có quan hệ với mỗi phần tử của $A$. Vậy $A'^{\to} \subseteq A^{\to}$. Khẳng định thứ hai có cùng chứng minh.

*Phần 3.* Đặt $B = A^{\to}$ trong phần 1. Khi đó $B \subseteq A^{\to}$ đúng, nên $A \subseteq A^{\to\gets}$. Tương tự, khẳng định thứ hai suy ra từ phần 1 với $A = B^{\gets}$.

*Phần 4.* Phần 3 cho tập $A^{\to}$ của $Y$ cho $A^{\to} \subseteq A^{\to\gets\to}$. Phần 3 cho $A \subseteq A^{\to\gets}$, và khi đó phần 2 cho $A^{\to\gets\to} \subseteq A^{\to}$. Khẳng định thứ hai có cùng chứng minh.

*Phần 5.* Ánh xạ $A \mapsto A^{\to\gets}$ có tính mở rộng theo phần 3. Nó bảo toàn bao hàm, vì nó áp dụng hai ánh xạ đảo ngược bao hàm. Theo phần 4, $(A^{\to\gets})^{\to\gets} = (A^{\to\gets\to})^{\gets} = A^{\to\gets}$. Vậy nó là một toán tử bao đóng, và cùng lập luận đó đúng trên $Y$. Theo phần 4, $A^{\to}$ là tập đóng trong $Y$ với mỗi $A \subseteq X$, và $B^{\gets}$ là tập đóng trong $X$ với mỗi $B \subseteq Y$. Nếu $A$ là tập đóng thì $(A^{\to})^{\gets} = A$. Nếu $B$ là tập đóng thì $(B^{\gets})^{\to} = B$. Vậy hai ánh xạ là các song ánh ngược nhau giữa các tập đóng, và cả hai đều đảo ngược bao hàm theo phần 2.

*Phần 6.* Theo phần 5 và phần 4 của @thm:ltc-closure-correspondence, các tập đóng ở mỗi phía tạo thành một dàn đầy đủ. Theo phần 5, $A \mapsto A^{\to}$ là một song ánh giữa chúng, và nó cùng ánh xạ ngược của nó đều đảo ngược bao hàm. Vậy nó là một đẳng cấu lên dàn đối ngẫu theo @prop:ltc-order-iso.

*Phần 7.* Với $A \subseteq L$, đặt $a = \bigvee A$. Các cận trên của $A$ là các phần tử nằm trên $a$, nên $A^{\to} = \mathord{\uparrow} a$. Các phần tử nằm dưới mỗi phần tử của $\mathord{\uparrow} a$ là các phần tử nằm dưới $a$, nên $A^{\to\gets} = \mathord{\downarrow} a$. Vậy mỗi tập đóng có dạng $\mathord{\downarrow} a$. Ngược lại, $\bigvee \mathord{\downarrow} a = a$, nên $\mathord{\downarrow} a$ là tập đóng. Do đó ánh xạ $a \mapsto \mathord{\downarrow} a$ là toàn ánh lên các tập đóng. Ngoài ra $a \le b$ khi và chỉ khi $\mathord{\downarrow} a \subseteq \mathord{\downarrow} b$, theo tính bắc cầu và vì $a \in \mathord{\downarrow} a$. Vậy ánh xạ này là một đẳng cấu theo @prop:ltc-order-iso.
:::

Phần 7 nói rằng mỗi dàn đầy đủ là dàn các tập đóng của một phép đối cực. Chương 7 dùng quan hệ "đồng nhất thức đúng trong đại số" giữa các đồng nhất thức và các đại số. Các tập đóng của nó là các lý thuyết đẳng thức và các đa tạp. Chương 11 dùng quan hệ "phép toán bảo toàn quan hệ" giữa các phép toán và các quan hệ trên một tập hữu hạn.

::: example ex:ltc-divisibility-polarity (Phép đối cực của quan hệ chia hết)
Cho $X = Y = \{1, 2, 3, \dots\}$, và cho $x \mathrel{R} y$ có nghĩa là $x$ chia hết $y$. Với một tập $A$ các số nguyên dương, $A^{\to}$ là tập các bội chung của $A$, và $B^{\gets}$ là tập các ước chung của $B$. Cho $A$ hữu hạn và khác rỗng, với bội chung nhỏ nhất $l$. Khi đó $A^{\to}$ là tập các bội của $l$, và $A^{\to\gets}$ là tập các ước của $l$. Ví dụ, bao đóng của $\{4, 6\}$ là tập các ước của $12$. Nếu $A$ vô hạn thì $A$ không có bội chung, nên $A^{\to} = \varnothing$ và $A^{\to\gets} = X$. Các tập con đóng của $X$ là các tập, mỗi tập gồm các ước của một số $l \ge 1$, và chính $X$.
:::

## Bổ sung đầy đủ Dedekind-MacNeille

Cho $P$ là một tập sắp thứ tự bộ phận, và lấy $X = Y = P$ cùng quan hệ $\le$. Khi đó $A^{\to}$ là tập $A^u$ các cận trên của $A$ trong $P$, và $B^{\gets}$ là tập $B^l$ các cận dưới của $B$. Một tập $A \subseteq P$ là một *lát cắt* của $P$ khi $A^{ul} = A$, tức là khi $A$ đóng đối với toán tử bao đóng $A \mapsto A^{ul}$.

::: proposition prop:ltc-macneille (Bổ sung đầy đủ Dedekind-MacNeille) {lean="none: Mathlib has DedekindCut, DedekindCut.principalEmbedding and DedekindCut.principalIso at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Cho $P$ là một tập sắp thứ tự bộ phận, và cho $\operatorname{DM}(P)$ là tập các lát cắt của $P$, sắp thứ tự theo bao hàm. Đây là **bổ sung đầy đủ Dedekind-MacNeille** của $P$.

1. $\operatorname{DM}(P)$ là một dàn đầy đủ, với $\bigwedge \mathcal{S} = \bigcap \mathcal{S}$ và $\bigvee \mathcal{S} = (\bigcup \mathcal{S})^{ul}$.
2. Với mỗi $p \in P$, tập $\mathord{\downarrow} p$ là một lát cắt, và $p \le q$ khi và chỉ khi $\mathord{\downarrow} p \subseteq \mathord{\downarrow} q$.
3. Nếu $S \subseteq P$ có cận trên đúng $s$ trong $P$ thì $\mathord{\downarrow} s = \bigvee \{\mathord{\downarrow} a : a \in S\}$ trong $\operatorname{DM}(P)$. Nếu $S$ có cận dưới đúng $t$ trong $P$ thì $\mathord{\downarrow} t = \bigwedge \{\mathord{\downarrow} a : a \in S\}$.
4. Với mỗi lát cắt $A$, $A = \bigvee \{\mathord{\downarrow} a : a \in A\} = \bigwedge \{\mathord{\downarrow} b : b \in A^u\}$ trong $\operatorname{DM}(P)$.
5. Nếu $P$ là một dàn đầy đủ thì $p \mapsto \mathord{\downarrow} p$ là một đẳng cấu từ $P$ lên $\operatorname{DM}(P)$.
:::

::: proof
*Phần 1.* Đây là phần 5 của @thm:ltc-polarity cùng với phần 4 của @thm:ltc-closure-correspondence.

*Phần 2.* Các cận trên của $\{p\}$ tạo thành tập $\mathord{\uparrow} p$. Một phần tử $x$ nằm dưới mỗi phần tử của $\mathord{\uparrow} p$ khi và chỉ khi $x \le p$, vì $p \in \mathord{\uparrow} p$ và thứ tự có tính bắc cầu. Vậy $\{p\}^{ul} = (\mathord{\uparrow} p)^l = \mathord{\downarrow} p$, và $\mathord{\downarrow} p$ là một lát cắt theo phần 4 của @thm:ltc-polarity. Nếu $p \le q$ thì $\mathord{\downarrow} p \subseteq \mathord{\downarrow} q$ theo tính bắc cầu. Nếu $\mathord{\downarrow} p \subseteq \mathord{\downarrow} q$ thì $p \in \mathord{\downarrow} q$, nên $p \le q$.

*Phần 3.* Cho $s$ là cận trên đúng của $S$. Một phần tử là cận trên của $\bigcup_{a \in S} \mathord{\downarrow} a$ khi và chỉ khi nó là cận trên của $S$, nên hợp này có tập các cận trên là $\mathord{\uparrow} s$. Theo phần 1, hội của các lát cắt $\mathord{\downarrow} a$ là $(\mathord{\uparrow} s)^l = \mathord{\downarrow} s$. Bây giờ cho $t$ là cận dưới đúng của $S$. Một phần tử nằm trong mỗi $\mathord{\downarrow} a$ với $a \in S$ khi và chỉ khi nó là cận dưới của $S$, tức là khi và chỉ khi nó nằm trong $\mathord{\downarrow} t$. Vậy $\bigcap_{a \in S} \mathord{\downarrow} a = \mathord{\downarrow} t$.

*Phần 4.* Cho $A$ là một lát cắt, và cho $a \in A$. Nếu $x \le a$ thì $x$ nằm dưới mỗi cận trên của $A$, nên $x \in A^{ul} = A$. Vậy $\mathord{\downarrow} a \subseteq A$, và $A = \bigcup_{a \in A} \mathord{\downarrow} a$. Theo phần 1, hội của các lát cắt $\mathord{\downarrow} a$ là $A^{ul} = A$. Về giao, một phần tử $x$ nằm trong $\mathord{\downarrow} b$ với mỗi $b \in A^u$ khi và chỉ khi $x \in A^{ul}$. Vậy $\bigcap_{b \in A^u} \mathord{\downarrow} b = A^{ul} = A$. Khi $A^u$ rỗng, cả hai vế đều là $P$.

*Phần 5.* Các lát cắt của $P$ là các tập đóng của phép đối cực của $\le$ trên $P$. Vậy đây là phần 7 của @thm:ltc-polarity.
:::

Phần 2 và phần 3 đặt $P$ vào trong $\operatorname{DM}(P)$ và giữ lại mỗi cận trên đúng và mỗi cận dưới đúng tồn tại trong $P$. Theo phần 4, mỗi phần tử mới là hội của các phần tử cũ và là giao của các phần tử cũ. Phép bổ sung đầy đủ này mang tên MacNeille, theo bài báo năm 1937 của ông [@macneille1937]. Burris và Sankappanavar yêu cầu tìm bổ sung đầy đủ của $\mathbb{Q}$ [@burrissankappanavar1981, Exercise I.5.4]. Ví dụ tiếp theo cho kết quả đó.

::: example ex:ltc-rationals-completion (Bổ sung đầy đủ của tập số hữu tỉ)
Lấy $P = \mathbb{Q}$ với thứ tự thông thường. Tập rỗng là một lát cắt, vì $\varnothing^u = \mathbb{Q}$ và $\mathbb{Q}^l = \varnothing$. Tập $\mathbb{Q}$ là một lát cắt, vì $\mathbb{Q}^u = \varnothing$ và $\varnothing^l = \mathbb{Q}$.

Bây giờ cho $A$ là một lát cắt khác $\varnothing$ và $\mathbb{Q}$. Nếu $A^u$ rỗng thì $A = A^{ul} = \mathbb{Q}$. Vậy $A$ khác rỗng và có một cận trên, và $r = \sup A$ tồn tại trong $\mathbb{R}$ (@def:reals-complete-field). Một số hữu tỉ $q$ là cận trên của $A$ khi và chỉ khi $q \ge r$. Nếu $q \le r$ thì $q$ nằm dưới mỗi cận trên hữu tỉ của $A$, nên $q \in A^{ul}$. Nếu $q > r$ thì có một số hữu tỉ $s$ với $r < s < q$ (@thm:reals-rationals-dense). Khi đó $s$ là một cận trên của $A$ và $q \not\le s$, nên $q \notin A^{ul}$. Vậy
$$ A = \{q \in \mathbb{Q} : q \le r\} . $$ {#eq:ltc-rational-cut-r}
Mỗi số thực $r$ cho một lát cắt. Tập $A_r = \{q \in \mathbb{Q} : q \le r\}$ khác rỗng và có một cận trên hữu tỉ (@thm:reals-archimedean), và cận trên đúng của nó là $r$ theo tính trù mật. Phép tính $A^{ul}$ ở trên chỉ dùng các sự kiện này, nên $A_r^{ul} = A_r$. Các $r$ khác nhau cho các lát cắt khác nhau, vì $\sup A_r = r$, và $r \le r'$ khi và chỉ khi $A_r \subseteq A_{r'}$. Vậy $\operatorname{DM}(\mathbb{Q})$ đẳng cấu với đường thẳng thực mở rộng $\overline{\mathbb{R}} = [-\infty, +\infty]$, với $\varnothing$ ứng với $-\infty$ và $\mathbb{Q}$ ứng với $+\infty$.
:::

N1 xây dựng $\mathbb{R}$ từ các lát cắt Dedekind (@def:reals-dedekind-cut), các lát cắt này dùng tập các $q < r$ thay cho tập các $q \le r$.

## Một bổ sung đầy đủ hữu hạn

::: example ex:ltc-six-subsets (Bổ sung đầy đủ của sáu tập con)
Cho $P$ là tập gồm sáu tập con của $\{1, 2, 3\}$ khác rỗng và khác toàn bộ $\{1, 2, 3\}$, sắp thứ tự theo bao hàm. Tập rỗng là một lát cắt: mỗi phần tử của $P$ là một cận trên của $\varnothing$, và không có phần tử nào của $P$ nằm dưới cả sáu phần tử, vì $\{1\} \cap \{2\} = \varnothing$. Tập $P$ là một lát cắt, vì không có phần tử nào nằm trên cả $\{1, 2\}$ và $\{1, 3\}$. Cùng với sáu lát cắt $\mathord{\downarrow} p$, ta có tám lát cắt.

Không có lát cắt nào khác. Cho $A$ là một lát cắt khác $\varnothing$ và $P$. Khi đó $A^u$ khác rỗng, vì $A^u = \varnothing$ cho $A = P$. Nếu $A$ có một phần tử lớn nhất $a$ thì $A^u = \mathord{\uparrow} a$ và $A = \mathord{\downarrow} a$. Nếu không, $A$ chứa hai phần tử tối đại khác nhau $a$ và $b$. Mỗi phần tử của $A^u$ nằm trên cả hai. Hai tập khác nhau có cỡ $2$, hoặc một tập có cỡ $2$ và một điểm nằm ngoài nó, không có cận trên trong $P$. Vậy $a$ và $b$ là các tập một điểm $\{i\}$ và $\{j\}$, và $\{i, j\}$ là cận trên duy nhất của chúng. Vậy $A^u = \{\{i, j\}\}$, và $A = A^{ul} = \mathord{\downarrow} \{i, j\}$, tập này có một phần tử lớn nhất. Mâu thuẫn này chứng minh rằng tám lát cắt trên là tất cả.

@fig:ltc-polarity cho thấy $P$ và $\operatorname{DM}(P)$. Phép bổ sung đầy đủ thêm một phần tử nhỏ nhất và một phần tử lớn nhất, và nó đẳng cấu với $\mathcal{P}(\{1, 2, 3\})$.
:::

::: figure fig:ltc-polarity {fig=a14-ltc-polarity width=0.8}
Trái: sáu tập con thực sự khác rỗng của $\{1, 2, 3\}$, sắp thứ tự theo bao hàm. Tập sắp thứ tự này không là dàn: $\{1\}$ và $\{2\}$ không có giao. Phải: bổ sung đầy đủ Dedekind-MacNeille của nó. Sáu lát cắt $\mathord{\downarrow} p$ giữ nguyên vị trí, và hai lát cắt mới $\varnothing$ và $P$ là một phần tử nhỏ nhất mới và một phần tử lớn nhất mới.
:::

Chương trình `completion.go` trong `examples/A14/lattices/` kiểm tra mỗi tập con của $P$ và giữ lại các tập con với $A^{ul} = A$. Nó tìm ra tám lát cắt của ví dụ này. Nó tìm ra $n + 2$ lát cắt cho một phản xích có $n \ge 2$ phần tử, và $12$ lát cắt cho các ước của $60$, vì dàn đó là dàn đầy đủ.

::: check chk:ltc-polarities

1. Cho $X = Y = \{1, 2, 3\}$, và cho $x \mathrel{R} y$ có nghĩa là $x \ne y$. Hãy tìm $A^{\to}$ với mỗi $A \subseteq X$. Những tập nào là tập đóng?
2. Trong @ex:ltc-divisibility-polarity, hãy tìm bao đóng của $\{6, 10\}$.
3. Cho $P$ là xích $\{0, 1, 2\}$. Tập $\varnothing$ có là một lát cắt của $P$ không? Hãy tìm $\operatorname{DM}(P)$.
:::
