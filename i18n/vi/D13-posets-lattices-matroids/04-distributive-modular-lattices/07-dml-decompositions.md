---
title: "Phân tích và phần bù"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/07-dml-decompositions.md
source_hash: "63f0990d"
translator: agent
reviewed_by: ""
---

Mỗi số nguyên dương là tích của các lũy thừa của các số nguyên tố khác nhau theo đúng một cách. Trong dàn ước $D_n$, các lũy thừa $p^k$ của số nguyên tố với $k \ge 1$ là các phần tử khác 1 không phải là hội của hai phần tử nhỏ hơn. Mỗi phần tử là hội của các phần tử như vậy. Mục này đặt cùng câu hỏi đó trong mỗi dàn hữu hạn. Trong một dàn môđula, số các hạng tử không đổi, và trong một dàn phân phối, chính các hạng tử không đổi. Sau đó ta hỏi khi nào một phần tử có một phần bù, như một tập con có phần bù trong $B_n$. Mọi dàn trong mục này đều hữu hạn.

## Phần tử bất khả quy đối với hội

::: definition def:dml-join-irreducible (Phần tử bất khả quy đối với hội) {lean="none: Mathlib has this definition as `SupIrred`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn. Một phần tử $j \in L$ là một **phần tử bất khả quy đối với hội** nếu $j \ne \hat{0}$, và $j = x \vee y$ kéo theo $j = x$ hoặc $j = y$. Ta viết $\operatorname{Irr}(L)$ cho tập các phần tử bất khả quy đối với hội. Đối ngẫu lại, một phần tử $m \ne \hat{1}$ là *bất khả quy đối với giao* nếu $m = x \wedge y$ kéo theo $m = x$ hoặc $m = y$.
:::

Trong $D_{12}$, các phần tử bất khả quy đối với hội là $2$, $3$ và $4$. Số 6 thì không, vì $6 = 2 \vee 3$. Trong $B_n$, chúng là các tập có một phần tử. Trong $M_3$ và trong $\Pi_3$, chúng là ba phần tử ở giữa. Trong $N_5$, với các tên của @ex:dml-five-lattices, chúng là $a$, $b$ và $c$.

::: proposition prop:dml-irreducible-join (Hội của các phần tử bất khả quy) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn.

1. Một phần tử $j$ là bất khả quy đối với hội khi và chỉ khi nó phủ đúng một phần tử $j_*$. Khi đó mỗi $y < j$ thỏa mãn $y \le j_*$.
2. Mỗi $x \in L$ là hội của các phần tử bất khả quy đối với hội nằm dưới nó.
:::

::: proof
Phần 1. Vì $L$ hữu hạn, mỗi $y < j$ nằm dưới một phần tử mà $j$ phủ: hãy lấy một phần tử tối đại của tập $\{w : y \le w < j\}$. Phần tử $\hat{0}$ không phủ phần tử nào. Cho $j \ne \hat{0}$. Nếu $j$ phủ hai phần tử khác nhau $p$ và $q$, thì $p < p \vee q \le j$, nên $p \vee q = j$, và $j$ không bất khả quy đối với hội. Nếu $j$ phủ đúng một phần tử $j_*$, thì mỗi $y < j$ thỏa mãn $y \le j_*$. Vậy $x, y < j$ cho $x \vee y \le j_* < j$, và $j$ là bất khả quy đối với hội.

Phần 2. Với $x \in L$, gọi $s(x)$ là hội của các phần tử của $\operatorname{Irr}(L)$ nằm dưới $x$, với $s(x) = \hat{0}$ nếu không có phần tử nào như vậy. Khi đó $s(x) \le x$. Giả sử có một $x$ với $s(x) \ne x$, và lấy một $x$ tối tiểu như vậy. Khi đó $x \ne \hat{0}$, và $x \notin \operatorname{Irr}(L)$, vì nếu không thì $x$ là một trong các hạng tử của $s(x)$. Vậy $x = y \vee z$ với $y, z < x$. Theo tính tối tiểu, $y = s(y) \le s(x)$ và $z = s(z) \le s(x)$. Vậy $x \le s(x)$, và $x = s(x)$, mà điều này sai.
:::

Vậy các phần tử bất khả quy đối với hội là đủ để làm các điểm của một hệ tập đóng. Cho $x$ tương ứng với $J_x = \{ j \in \operatorname{Irr}(L) : j \le x \}$. Theo phần 2, $x = \bigvee J_x$, nên $x \le y$ khi và chỉ khi $J_x \subseteq J_y$. Ngoài ra $J_x \cap J_y = J_{x \wedge y}$ và $J_{\hat{1}} = \operatorname{Irr}(L)$. Vậy các tập $J_x$ lập thành một hệ tập đóng trên $\operatorname{Irr}(L)$, và dàn các tập đóng của nó đẳng cấu với $L$.

Một *phân tích* của $x$ là một tập $P \subseteq \operatorname{Irr}(L)$ với $x = \bigvee P$. Nó là *không thừa* nếu không tập con thực sự nào của $P$ có hội bằng $x$, tức là nếu $\bigvee (P \setminus \{p\}) < x$ với mỗi $p \in P$. Theo @prop:dml-irreducible-join, mỗi $x$ có một phân tích, và ta được một phân tích không thừa khi bỏ dần từng hạng tử một, chừng nào hội vẫn bằng $x$.

::: pitfall pit:dml-sizes (Số hạng tử có thể thay đổi)
Trong một dàn không phải là dàn môđula, hai phân tích không thừa của cùng một phần tử có thể có kích thước khác nhau. Lấy $B_3$ với các nguyên tử $c$, $d$, $e$, và thêm hai phần tử mới $a$ và $b$ với $\hat{0} < a, b < \hat{1}$, không so sánh được với phần tử nào khác. Kết quả là một dàn có 10 phần tử, và $a$, $b$, $c$, $d$, $e$ là bất khả quy đối với hội. Ở đây $\hat{1} = a \vee b = c \vee d \vee e$, và cả hai phân tích đều không thừa. Dàn con $\{\hat{0}, c, c \vee d, a, \hat{1}\}$ của nó là một ngũ giác $N_5$.
:::

## Định lý Kurosh và Ore

Định lý tiếp theo dành cho các dàn môđula hữu hạn. Đẳng thức giữa hai kích thước cũng đúng với các phân tích hữu hạn trong mọi dàn môđula [@eommodular2026] (trang đó phát biểu định lý đối ngẫu, cho giao). Chứng minh của chúng ta không bao gồm trường hợp đó, vì nó dùng giả thiết $L$ hữu hạn trong Phần 1 của @prop:dml-irreducible-join.

::: theorem thm:dml-kurosh-ore (Kurosh và Ore) {lean="none: Mathlib has no theorem of Kurosh and Ore at commit fc4f59e577f; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ là một dàn môđula hữu hạn, và cho $P$ và $Q$ là hai phân tích không thừa của cùng một phần tử $x$. Khi đó $|P| = |Q|$. Nếu $L$ là dàn phân phối, thì $P = Q$.
:::

::: proof
Kế hoạch: một phần tử bất khả quy đối với hội $j$ là phần tử duy nhất của đoạn $[b \wedge j, j]$ không nằm dưới $j_*$. Phép chuyển vị đưa sự kiện này lên đoạn $[b, b \vee j]$. Sau đó ta đổi các hạng tử của $P$ lấy các hạng tử của $Q$, từng hạng tử một.

Bước 1. Cho $j \in \operatorname{Irr}(L)$ và $b \in L$ với $j \not\le b$. Ta chỉ ra rằng mỗi $y$ với $b \le y < b \vee j$ thỏa mãn $y \le b \vee j_*$, và rằng $b \vee j_* < b \vee j$. Theo @thm:dml-transposition, $y \mapsto y \wedge j$ là một đẳng cấu từ $[b, b \vee j]$ lên $[b \wedge j, j]$, với ánh xạ ngược $w \mapsto w \vee b$. Vì $y \ne b \vee j$, ta được $y \wedge j \ne j$, nên $y \wedge j \le j_*$ theo @prop:dml-irreducible-join. Do đó $y = (y \wedge j) \vee b \le j_* \vee b$. Ngoài ra $b \wedge j < j$, nên $b \wedge j \le j_*$, và $j_*$ nằm trong $[b \wedge j, j]$ và khác $j$. Vậy $j_* \vee b \ne j \vee b$. Nói riêng, hội của hai phần tử của $[b, b \vee j]$ cùng nằm ngặt dưới $b \vee j$ thì lại nằm ngặt dưới $b \vee j$.

Bước 2 (phép đổi). Cho $p \in P$ và $\hat{p} = \bigvee (P \setminus \{p\})$. Khi đó $\hat{p} < x$, và $\hat{p} \vee p = x$. Ta chỉ ra rằng có một $q \in Q$ với $q \vee \hat{p} = x$. Nếu không, thì mỗi $q \vee \hat{p}$ nằm trong $[\hat{p}, x]$ và nằm ngặt dưới $x$, nên $q \le \hat{p} \vee p_*$ theo Bước 1 với $j = p$ và $b = \hat{p}$. Khi đó $x = \bigvee Q \le \hat{p} \vee p_* < x$, mà điều này sai. Vậy $R = (P \setminus \{p\}) \cup \{q\}$ là một phân tích của $x$. Vì $\hat{p} < x$, phần tử $q$ không thuộc $P \setminus \{p\}$, và $|R| = |P|$.

Bước 3. Phân tích $R$ là không thừa. Hạng tử $q$ là cần thiết, vì các hạng tử khác có hội $\hat{p} < x$. Giả sử một hạng tử $p' \in P \setminus \{p\}$ là không cần thiết, tức là $x = q \vee r$ với $r = \bigvee (P \setminus \{p, p'\})$. Khi đó $q \not\le r$, vì $r < x$. Hai phần tử $p \vee r$ và $p' \vee r$ nằm trong $[r, q \vee r]$. Cả hai đều nằm ngặt dưới $x$, vì $P$ không thừa. Bước 1 với $j = q$ và $b = r$ nói rằng hội của chúng nằm ngặt dưới $x$. Nhưng hội của chúng là $\bigvee P = x$. Điều này sai, nên $R$ không thừa.

Bước 4. Ta chứng minh $|P| = |Q|$ bằng quy nạp theo $|P \setminus Q|$. Nếu $P \subseteq Q$, thì $P = Q$, vì $\bigvee P = x$ và $Q$ không thừa. Nếu không, lấy $p \in P \setminus Q$, và gọi $R$ là phân tích như trong Bước 2 và Bước 3. Khi đó $R$ không thừa, $|R| = |P|$, và $R \setminus Q = (P \setminus Q) \setminus \{p\}$ nhỏ hơn. Theo giả thiết quy nạp $|R| = |Q|$, nên $|P| = |Q|$.

Bước 5. Cho $L$ là dàn phân phối. Mỗi $j \in \operatorname{Irr}(L)$ là nguyên tố đối với hội: nếu $j \le y \vee z$, thì $j = j \wedge (y \vee z) = (j \wedge y) \vee (j \wedge z)$, nên $j = j \wedge y$ hoặc $j = j \wedge z$, tức là $j \le y$ hoặc $j \le z$. Bằng quy nạp theo số các hạng tử, $j \le \bigvee Q$ cho $j \le q$ với một $q \in Q$ nào đó. Cho $p \in P$. Khi đó $p \le x = \bigvee Q$, nên $p \le q$ với một $q \in Q$ nào đó, và theo cùng cách $q \le p'$ với một $p' \in P$ nào đó. Nếu $p \ne p'$, thì $p < p'$, và $p$ không cần thiết trong $P$. Vậy $p = p' = q \in Q$. Do đó $P \subseteq Q$, và theo tính đối xứng $P = Q$.
:::

Trong một dàn phân phối, Bước 5 còn cho biết đó là phân tích nào: $P$ là tập các phần tử tối đại của $\operatorname{Irr}(L)$ nằm dưới $x$. Trong $D_{12}$, phân tích không thừa duy nhất của 12 là $\{4, 3\}$. Trong hình thoi $M_3$, phần tử $\hat{1}$ có ba phân tích không thừa, $\{p, q\}$, $\{p, r\}$ và $\{q, r\}$, tất cả đều có kích thước 2.

## Phần bù

::: definition def:dml-complement (Phần bù, dàn nguyên tử) {lean="none: Mathlib has `IsCompl`, `ComplementedLattice` and `IsAtomistic`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn. Một **phần bù** của $x \in L$ là một phần tử $y$ với $x \wedge y = \hat{0}$ và $x \vee y = \hat{1}$. Dàn $L$ là *dàn có phần bù* nếu mỗi phần tử có một phần bù. Nó là *dàn có phần bù tương đối* nếu mỗi đoạn $[u, v]$ của $L$ là dàn có phần bù. Một *nguyên tử* là một phần tử phủ $\hat{0}$. Dàn $L$ là một **dàn nguyên tử** nếu mỗi phần tử là một hội của các nguyên tử, trong đó ta coi $\hat{0}$ là hội của tập rỗng các nguyên tử.
:::

Trong $B_n$, phần bù của một tập $X$ là tập $\{1, \dots, n\} \setminus X$, và đó là phần bù duy nhất. Trong $M_3$, mỗi phần tử ở giữa có hai phần tử ở giữa còn lại làm phần bù. Một xích có ít nhất ba phần tử không phải là dàn có phần bù: một phần tử ở giữa $x$ chỉ có $x \wedge y = \hat{0}$ với $y = \hat{0}$, và khi đó $x \vee y = x$. Trong một dàn phân phối, một phần tử có nhiều nhất một phần bù: hai phần bù $y$ và $y'$ của $x$ thỏa mãn $x \wedge y = x \wedge y'$ và $x \vee y = x \vee y'$, nên $y = y'$ theo @cor:dml-cancellation.

Các nguyên tử là bất khả quy đối với hội, vì chúng chỉ phủ $\hat{0}$. Trong một dàn nguyên tử, một phần tử bất khả quy đối với hội là một hội của các nguyên tử, nên nó là một trong các nguyên tử đó. Vậy ở đó $\operatorname{Irr}(L)$ là tập các nguyên tử. Các dàn $B_n$, $M_3$ và $\Pi_n$ là các dàn nguyên tử. Dàn ước $D_{12}$ thì không, vì 4 không phải là một hội của các nguyên tử 2 và 3.

::: proposition prop:dml-atomistic (Phần bù và nguyên tử) {lean="none: Mathlib has `ComplementedLattice` and `IsAtomistic`; the equivalence is planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Một dàn môđula hữu hạn là dàn có phần bù khi và chỉ khi nó là dàn nguyên tử. Khi đó nó cũng là dàn có phần bù tương đối.
:::

::: proof
Cho $L$ là dàn có phần bù. Trước hết ta chỉ ra rằng nó là dàn có phần bù tương đối. Cho $u \le z \le v$, và cho $z'$ là một phần bù của $z$ trong $L$. Đặt $w = (z' \vee u) \wedge v$, một phần tử của $[u, v]$. Vì $u \le z \le v$, luật môđula cho

$$ \begin{aligned} z \wedge w &= z \wedge (z' \vee u) = u \vee (z' \wedge z) = u \vee \hat{0} = u , \\ z \vee w &= (z \vee z' \vee u) \wedge v = \hat{1} \wedge v = v . \end{aligned} $$

Vậy $w$ là một phần bù của $z$ trong $[u, v]$. Bây giờ cho $x \in L$, và gọi $s$ là hội của các nguyên tử nằm dưới $x$. Khi đó $s \le x$. Cho $w$ là một phần bù của $s$ trong $[\hat{0}, x]$. Nếu $w \ne \hat{0}$, thì có một nguyên tử $p$ nằm dưới $w$, vì $L$ hữu hạn. Khi đó $p \le w \le x$, nên $p \le s$ và $p \le s \wedge w = \hat{0}$, mà điều này sai. Vậy $w = \hat{0}$, và $x = s \vee w = s$. Vậy $L$ là dàn nguyên tử.

Ngược lại, cho $L$ là dàn nguyên tử, và cho $x \in L$. Trong các tập $A$ gồm các nguyên tử với $(\bigvee A) \wedge x = \hat{0}$, lấy một tập tối đại. Tập rỗng là một tập như vậy, nên tập tối đại tồn tại. Đặt $y = \bigvee A$, nên $x \wedge y = \hat{0}$. Giả sử $x \vee y < \hat{1}$. Vì $\hat{1}$ là một hội của các nguyên tử, có một nguyên tử $p$ không nằm dưới $x \vee y$, và do đó $p \wedge (x \vee y) = \hat{0}$. Vì $y \le x \vee y$, luật môđula cho

$$ (y \vee p) \wedge x \le (y \vee p) \wedge (x \vee y) = y \vee \bigl( p \wedge (x \vee y) \bigr) = y . $$

Vậy $(y \vee p) \wedge x \le y \wedge x = \hat{0}$. Nguyên tử $p$ không thuộc $A$, vì $p \not\le y$. Vậy $A \cup \{p\}$ mâu thuẫn với cách chọn $A$. Do đó $x \vee y = \hat{1}$, và $y$ là một phần bù của $x$.
:::

Tính môđula là cần thiết cho cả hai chiều. Ngũ giác $N_5$ là dàn có phần bù: $b$ có các phần bù $a$ và $c$, còn $a$ và $c$ có phần bù $b$. Nhưng $N_5$ không phải là dàn nguyên tử, vì các nguyên tử của nó là $a$ và $b$, và $c$ không phải là một hội của chúng. Theo chiều kia, các tập con lồi của ba điểm trên một đường thẳng lập thành một dàn nguyên tử không phải là dàn có phần bù (@exr:dml-convex). Với các dàn nửa môđula, @exr:dml-relative chỉ ra rằng tính nguyên tử vẫn cho các phần bù tương đối.

::: corollary cor:dml-boolean (Dàn Boole) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ là một dàn phân phối hữu hạn có phần bù, và gọi $A$ là tập các nguyên tử của nó. Khi đó ánh xạ $f(x) = \{ p \in A : p \le x \}$ là một đẳng cấu từ $L$ lên dàn gồm mọi tập con của $A$. Vậy $L \cong B_n$ với $n = |A|$, và $|L| = 2^n$.
:::

::: proof
Theo @prop:dml-two-laws, $L$ là dàn môđula, nên nó là dàn nguyên tử theo @prop:dml-atomistic. Vậy $x = \bigvee f(x)$ với mỗi $x$: phần tử $x$ là một hội của một số nguyên tử, tất cả đều thuộc $f(x)$, và $\bigvee f(x) \le x$. Nếu $x \le y$, thì $f(x) \subseteq f(y)$. Nếu $f(x) \subseteq f(y)$, thì $x = \bigvee f(x) \le \bigvee f(y) = y$. Vậy $f$ bảo toàn thứ tự theo cả hai chiều, và nó là đơn ánh.

Nó là toàn ánh. Cho $S \subseteq A$ và $x = \bigvee S$. Khi đó $S \subseteq f(x)$. Cho $p \in f(x)$. Theo Bước 5 của chứng minh của @thm:dml-kurosh-ore, nguyên tử $p$ là nguyên tố đối với hội, nên $p \le s$ với một $s \in S$ nào đó. Cả hai đều là nguyên tử, nên $p = s \in S$. Do đó $f(x) = S$. Một song ánh bảo toàn thứ tự theo cả hai chiều là một đẳng cấu, theo @sec:dml-operations.
:::

Vậy trong các dàn hữu hạn, các dàn Boole chính là các dàn phân phối có phần bù. Dàn $D_n$ là một tích của các xích, mỗi số nguyên tố chia hết $n$ cho một xích, và một tích là dàn có phần bù khi và chỉ khi mỗi nhân tử là dàn có phần bù. Vậy $D_n$ là dàn có phần bù khi và chỉ khi $n$ không có ước chính phương nào lớn hơn 1, và khi đó $D_n \cong B_k$, trong đó $k$ là số các số nguyên tố chia hết $n$.

::: check chk:dml-decompositions

1. Liệt kê các phần tử bất khả quy đối với hội của $D_{36}$, và phân tích không thừa của 36.
2. Trong $\Pi_4$, nêu hai phân tích không thừa của $\hat{1}$ thành các nguyên tử. Chúng có bao nhiêu hạng tử?
3. Những phần tử nào của $D_{30}$ có một phần bù? Những phần tử nào của $D_{12}$?
:::
