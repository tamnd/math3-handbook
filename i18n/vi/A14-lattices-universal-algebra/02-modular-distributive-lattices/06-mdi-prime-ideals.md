---
title: "Iđêan nguyên tố"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/06-mdi-prime-ideals.md
source_hash: "96de23ea"
translator: agent
reviewed_by: ""
---

Trong một vành, một iđêan nguyên tố chứa $a$ hoặc $b$ khi nó chứa $ab$. Trong một dàn, phép giao đóng vai trò của phép nhân. Một dàn phân phối có rất nhiều iđêan nguyên tố, và ở @sec:mdi-representation các iđêan này sẽ cho thấy mỗi dàn phân phối là một dàn các tập.

## Iđêan nguyên tố và lọc nguyên tố

::: definition def:mdi-prime (Iđêan nguyên tố và lọc nguyên tố) {lean="none: Mathlib has Order.Ideal.IsPrime and Order.PFilter.IsPrime at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Cho $L$ là một dàn. Một **iđêan nguyên tố của dàn** $L$ là một iđêan thực sự $P$ của $L$ sao cho $a \wedge b \in P$ kéo theo $a \in P$ hoặc $b \in P$. Một **lọc nguyên tố** của $L$ là một lọc thực sự $F$ của $L$ sao cho $a \vee b \in F$ kéo theo $a \in F$ hoặc $b \in F$.
:::

::: lemma lem:mdi-prime-complement (Phần bù của các iđêan nguyên tố) {lean="none: Mathlib defines Order.Ideal.IsPrime by the field compl_filter, which says that the complement is a filter, at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Cho $L$ là một dàn. Một tập con $P$ của $L$ là một iđêan nguyên tố khi và chỉ khi phần bù $L \setminus P$ của nó là một lọc nguyên tố.
:::

::: proof
Ta chứng minh một chiều; chiều kia là đối ngẫu. Cho $P$ là một iđêan nguyên tố, và đặt $F = L \setminus P$. Khi đó $F$ khác rỗng và thực sự, vì $P$ thực sự và khác rỗng. Nếu $a \in F$ và $a \le b$, thì $b \notin P$, vì $P$ là một tập dưới; vậy $F$ là một tập trên. Nếu $a, b \in F$, thì $a \wedge b \notin P$, vì $P$ nguyên tố; vậy $F$ đóng đối với phép giao. Nếu $a \vee b \in F$, thì $a$ và $b$ không cùng thuộc $P$, vì $P$ đóng đối với phép hội; vậy $F$ nguyên tố.
:::

Stone chứng minh bổ đề cho các dàn phân phối [@stone1938, Theorem 4]. Cùng chứng minh đó dùng được trong mỗi dàn.

::: example ex:mdi-sixty-prime (Một lọc nguyên tố của các ước của 60)
Trong các ước của $60$, sắp thứ tự theo quan hệ chia hết, hội là bội chung nhỏ nhất và giao là ước chung lớn nhất. Cho $F$ là tập các ước là bội của $4$, vậy $F = \mathord{\uparrow} 4 = \{4, 12, 20, 60\}$. Đây là một lọc thực sự. Lọc này nguyên tố: lũy thừa của $2$ trong $\operatorname{lcm}(a, b)$ là lũy thừa lớn hơn trong hai lũy thừa tương ứng của $a$ và $b$, nên $4 \mid \operatorname{lcm}(a, b)$ kéo theo $4 \mid a$ hoặc $4 \mid b$. Phần bù của nó là iđêan nguyên tố $\mathord{\downarrow} 30$ gồm các ước của $30$. @fig:mdi-prime-filter vẽ cả hai.
:::

::: figure fig:mdi-prime-filter {fig=a14-mdi-prime-filter width=0.7}
Mười hai ước của $60$, sắp thứ tự theo quan hệ chia hết. Bốn ước được đánh dấu lập thành lọc nguyên tố gồm các bội của $4$. Tám ước còn lại lập thành iđêan nguyên tố gồm các ước của $30$.
:::

## Định lý iđêan nguyên tố

Kết quả sau đây là **định lý iđêan nguyên tố cho dàn phân phối**. Chứng minh của nó dùng bổ đề Zorn (@thm:cho-zorn). Bổ đề này nói rằng một tập sắp thứ tự bộ phận trong đó mỗi xích có một cận trên thì có một phần tử tối đại.

::: theorem thm:mdi-prime-ideal (Định lý iđêan nguyên tố cho dàn phân phối) {lean="none: Mathlib has DistribLattice.prime_ideal_of_disjoint_filter_ideal at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Cho $L$ là một dàn phân phối, cho $I$ là một iđêan và cho $F$ là một lọc của $L$ với $I \cap F = \varnothing$. Khi đó có một iđêan nguyên tố $P$ của $L$ với $I \subseteq P$ và $P \cap F = \varnothing$.
:::

::: proof
Cho $\mathcal{J}$ là tập các iđêan $J$ của $L$ với $I \subseteq J$ và $J \cap F = \varnothing$, sắp thứ tự theo quan hệ bao hàm. Tập này chứa $I$. Cho $\mathcal{C}$ là một xích khác rỗng trong $\mathcal{J}$. Hợp của xích là một tập dưới khác rỗng. Hợp này đóng đối với phép hội, vì hai phần tử bất kỳ của nó nằm trong cùng một thành viên của $\mathcal{C}$. Nó chứa $I$ và rời nhau với $F$. Vậy nó là một cận trên của $\mathcal{C}$ trong $\mathcal{J}$, và $I$ là một cận trên của xích rỗng. Theo bổ đề Zorn, $\mathcal{J}$ có một phần tử tối đại $P$. Iđêan này là thực sự, vì $F$ khác rỗng.

Giả sử rằng $a \wedge b \in P$ nhưng $a \notin P$ và $b \notin P$. Iđêan $P \vee \mathord{\downarrow} a$ của @eq:ltc-ideal-join là tập các $x$ với $x \le p \vee a$ với ít nhất một $p \in P$. Iđêan này chứa $P$ và $a$, nên nó không thuộc $\mathcal{J}$, và nó có giao khác rỗng với $F$. Vậy có $f \in F$ và $p_1 \in P$ với $f \le p_1 \vee a$. Tương tự, có $f' \in F$ và $p_2 \in P$ với $f' \le p_2 \vee b$. Đặt $p = p_1 \vee p_2 \in P$. Theo luật phân phối thứ hai của @prop:mdi-distributive-dual,
$$ f \wedge f' \le (p \vee a) \wedge (p \vee b) = p \vee (a \wedge b) . $$
Vế phải nằm trong $P$, nên $f \wedge f' \in P$. Nhưng $f \wedge f' \in F$, điều này mâu thuẫn với $P \cap F = \varnothing$. Vậy $P$ nguyên tố.
:::

Stone chứng minh định lý bằng quy nạp siêu hạn, và ông viết rằng về những nét chính, chứng minh này là của Birkhoff [@stone1938, Theorem 6]. Chú thích của ông dẫn Định lý 21.1 trong bài báo năm 1933 của Birkhoff [@birkhoff1933]. Chứng minh ở trên dùng bổ đề Zorn thay cho phép quy nạp.

Phần sau dùng hai trường hợp riêng của định lý này. Thứ nhất, cho $a \not\le b$. Khi đó $\mathord{\downarrow} b$ và $\mathord{\uparrow} a$ rời nhau, nên có một iđêan nguyên tố chứa $b$ và không chứa $a$. Theo @lem:mdi-prime-complement, phần bù của nó là một lọc nguyên tố chứa $a$ và không chứa $b$. Thứ hai, một dàn phân phối có ít nhất hai phần tử thì có một iđêan nguyên tố. Định lý không đúng nếu thiếu tính phân phối: $M_3$ không có iđêan nguyên tố nào (@exr:mdi-prime-m3).

::: example ex:mdi-n5-prime (Các iđêan nguyên tố của ngũ giác)
Trong một dàn hữu hạn, mỗi iđêan là iđêan chính (@sec:ltc-maps-ideals). Vậy các iđêan thực sự của $N_5$ là $\mathord{\downarrow} 0$, $\mathord{\downarrow} a$, $\mathord{\downarrow} b$ và $\mathord{\downarrow} c$. Hai iđêan đầu không nguyên tố: chúng chứa $b \wedge c = 0$, nhưng không chứa $b$ và cũng không chứa $c$. Phần bù của $\mathord{\downarrow} b = \{0, a, b\}$ là $\{c, 1\}$, và phần bù của $\mathord{\downarrow} c = \{0, c\}$ là $\{a, b, 1\}$. Mỗi phần bù trong hai phần bù này là một tập trên và đóng đối với phép giao. Một hội thuộc phần bù đó chỉ khi một trong hai số hạng của hội thuộc nó, nên phần bù đó là một lọc nguyên tố. Theo @lem:mdi-prime-complement, các iđêan nguyên tố của $N_5$ là $\mathord{\downarrow} b$ và $\mathord{\downarrow} c$.

Hai iđêan này không tách $a$ khỏi $b$. Ta có $b \not\le a$, nhưng không có iđêan nguyên tố nào chứa $a$ mà không chứa $b$: iđêan $\mathord{\downarrow} b$ chứa cả hai, còn $\mathord{\downarrow} c$ không chứa phần tử nào trong hai phần tử đó. Vậy @thm:mdi-prime-ideal không đúng trong $N_5$ với iđêan $\mathord{\downarrow} a = \{0, a\}$ và lọc $\mathord{\uparrow} b = \{b, 1\}$, là hai tập rời nhau. Mỗi lọc nguyên tố của $N_5$ hoặc chứa cả $a$ và $b$, hoặc không chứa phần tử nào trong hai phần tử đó. Vậy ánh xạ $\sigma$ của @sec:mdi-representation không phân biệt được $a$ với $b$.
:::

::: check chk:mdi-prime-ideals

1. Tìm mọi lọc nguyên tố của xích $0 < 1 < 2$.
2. Trong các ước của $60$, lọc $\mathord{\uparrow} 6$ có nguyên tố không?
:::
