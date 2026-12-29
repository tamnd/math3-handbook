---
title: "Dàn các phẳng"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/02-glt-flats.md
source_hash: "6b362cc9"
translator: agent
reviewed_by: ""
---

Mục này đặt các phẳng của một matroid vào một dàn và tìm hai luật mà dàn này tuân theo. Sau đó mục này chứng minh chiều ngược lại: mỗi dàn hữu hạn có hai luật đó đều đến từ một matroid, và chỉ đến từ một matroid đơn duy nhất.

## Các phẳng như một dàn

::: definition def:glt-lattice-of-flats (Dàn các phẳng) {lean="none: Mathlib has `Matroid.IsFlat` and `Matroid.closure`; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $M$ là một matroid trên một tập hữu hạn $E$. **Dàn các phẳng** $L(M)$ là tập gồm các phẳng của $M$, sắp theo quan hệ bao hàm.
:::

Theo @prop:mtd-flats, phần 1, các phẳng lập thành một hệ tập đóng trên $E$ theo nghĩa của @def:dml-closure-system. Vậy $L(M)$ là một dàn. Giao của hai phẳng $F$ và $G$ là $F \wedge G = F \cap G$, và hội của chúng là phẳng nhỏ nhất chứa cả hai:
$$ F \vee G = \operatorname{cl}(F \cup G) . $$ {#eq:glt-join}
Phần tử nhỏ nhất là $\hat{0} = \operatorname{cl}(\emptyset)$, tập gồm các phần tử khuyên của $M$, và phần tử lớn nhất là $\hat{1} = E$. Hội thường lớn hơn hợp (@pit:mtd-flat-union). Trong $M(K_4)$, hội của các phẳng $\{12\}$ và $\{23\}$ là tam giác $\{12, 13, 23\}$.

Theo @prop:mtd-flats, phần 4, mọi xích tối đại gồm các phẳng đi từ $\operatorname{cl}(\emptyset)$ đến một phẳng $F$ đều có độ dài $r(F)$. Vậy $L(M)$ là phân bậc, và hàm hạng $\rho$ của nó là hạng của matroid: $\rho(F) = r(F)$ với mọi phẳng $F$. Ta dùng cả hai chữ cái cho hàm này. Một phẳng phủ một phẳng khác khi và chỉ khi nó chứa phẳng kia và có hạng lớn hơn hạng của phẳng kia đúng một đơn vị.

::: definition def:glt-geometric (Dàn hình học) {lean="none: Mathlib has `IsAtomistic` and `IsUpperModularLattice`, but no geometric lattices; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Một **dàn hình học** là một dàn hữu hạn vừa nửa môđula (@def:dml-semimodular) vừa là dàn nguyên tử (@def:dml-complement).
:::

Dàn Boole $B_n$ là dàn hình học: nó là dàn phân phối, nên nó nửa môđula, và mỗi tập là hợp của các tập con có một phần tử của nó. Dàn phân hoạch $\Pi_n$ là dàn hình học theo @prop:dml-partitions và @sec:dml-decompositions. Dàn có một phần tử là dàn hình học, vì phần tử duy nhất $\hat{0}$ của nó là hội của tập rỗng các nguyên tử.

::: pitfall pit:glt-two-laws (Cần cả hai luật)
Không luật nào suy ra luật kia. Dàn ước $D_{12}$ là dàn phân phối, nên nó nửa môđula, nhưng $4$ không phải là hội của các nguyên tử $2$ và $3$. Bây giờ lấy dàn có sáu phần tử $\hat{0}$, $a$, $b$, $c$, $x$, $\hat{1}$ và các quan hệ phủ $\hat{0} \lessdot a, b, c$, rồi $a, b \lessdot x$, rồi $x, c \lessdot \hat{1}$. Vậy $a \vee b = x$, và $a \vee c = b \vee c = x \vee c = \hat{1}$. Dàn này là dàn nguyên tử: $x = a \vee b$ và $\hat{1} = a \vee c$. Nó không nửa môđula. Ở đây $a \wedge c = \hat{0} \lessdot c$, nhưng $a \vee c = \hat{1}$ không phủ $a$, vì $a < x < \hat{1}$.
:::

## Sự tương ứng

Với một dàn $L$, ta viết $\operatorname{At}(L)$ cho tập các nguyên tử của nó, và với $x \in L$, ta viết $\operatorname{At}_x = \{ a \in \operatorname{At}(L) : a \le x \}$. Trong một dàn hình học, $x = \bigvee \operatorname{At}_x$ với mọi $x$. Thật vậy, $x$ là hội của một số nguyên tử, và tất cả các nguyên tử đó đều nằm trong $\operatorname{At}_x$, còn $\bigvee \operatorname{At}_x \le x$.

::: theorem thm:glt-correspondence (Các dàn các phẳng chính là các dàn hình học) {lean="none: Mathlib has `Matroid.IsFlat` and `IsAtomistic`, but not this theorem; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}

1. Với mọi matroid $M$, dàn $L(M)$ là dàn hình học, với hàm hạng $\rho(F) = r(F)$. Các nguyên tử của nó là các phẳng $\operatorname{cl}(\{e\})$ với $e$ chạy qua các phần tử không phải là phần tử khuyên.
2. Cho $L$ là một dàn hình học với hàm hạng $\rho$. Với $S \subseteq \operatorname{At}(L)$, đặt $r_L(S) = \rho(\bigvee S)$. Khi đó $r_L$ là hàm hạng của một matroid đơn $M_L$ trên $\operatorname{At}(L)$, và $x \mapsto \operatorname{At}_x$ là một đẳng cấu từ $L$ lên $L(M_L)$.
3. Nếu $M$ là matroid đơn, thì $e \mapsto \{e\}$ là một đẳng cấu từ $M$ lên $M_{L(M)}$.

Vậy $M \mapsto L(M)$ là một song ánh từ các matroid đơn, sai khác một phép đẳng cấu, lên các dàn hình học, sai khác một phép đẳng cấu.
:::

::: proof
Kế hoạch: bất đẳng thức về hạng của một dàn và luật (R3) của một matroid là cùng một bất đẳng thức, nên @thm:dml-semimodular chuyển cái này thành cái kia. Các nguyên tử của $L$ đóng vai trò của các phần tử.

Phần 1. Dàn $L(M)$ là phân bậc với hạng $r$, như ta đã thấy ở trên. Với các phẳng $F$ và $G$, @eq:glt-join và $r(\operatorname{cl}(A)) = r(A)$ cho $\rho(F \vee G) = r(F \cup G)$, và $\rho(F \wedge G) = r(F \cap G)$. Vậy luật (R3) của @thm:mtd-rank nói rằng
$$ \rho(F \vee G) + \rho(F \wedge G) \le \rho(F) + \rho(G) , $$
và $L(M)$ nửa môđula theo @thm:dml-semimodular. Các nguyên tử là các phẳng có hạng 1. Nếu $e$ không phải là phần tử khuyên, thì $r(\operatorname{cl}(\{e\})) = r(\{e\}) = 1$, nên $\operatorname{cl}(\{e\})$ là một nguyên tử. Ngược lại, một nguyên tử $F$ có hạng 1, nên nó chứa một tập độc lập $\{e\}$. Khi đó $\operatorname{cl}(\{e\}) \subseteq F$, cả hai đều là phẳng có hạng 1, và chúng bằng nhau theo @prop:mtd-flats, phần 2.

Cho $F$ là một phẳng, và cho $X$ là tập gồm các phần tử của $F$ không phải là phần tử khuyên. Hội của các nguyên tử $\operatorname{cl}(\{e\})$ với $e \in X$ là bao đóng của hợp của chúng, tức là $\operatorname{cl}(X)$, vì $X$ nằm trong hợp đó và hợp đó nằm trong $\operatorname{cl}(X)$. Các phần tử khuyên nằm trong $\operatorname{cl}(\emptyset) \subseteq \operatorname{cl}(X)$, nên $F \subseteq \operatorname{cl}(X) \subseteq \operatorname{cl}(F) = F$. Vậy $F$ là một hội của các nguyên tử. Với $F = \operatorname{cl}(\emptyset)$, tập $X$ là tập rỗng, và $F$ là hội của tập rỗng các nguyên tử.

Phần 2. Theo @thm:dml-semimodular, $L$ là phân bậc và $\rho$ thỏa mãn bất đẳng thức về hạng. Trong một dàn phân bậc, $x < y$ suy ra $\rho(x) < \rho(y)$. Ta kiểm tra các luật của @thm:mtd-rank cho $r = r_L$, với $\bigvee \emptyset = \hat{0}$. Trước hết, với $x \in L$ và một nguyên tử $a$, bất đẳng thức về hạng cho
$$ \rho(x \vee a) \le \rho(x) + \rho(a) - \rho(x \wedge a) \le \rho(x) + 1 . $$ {#eq:glt-atom-step}
(R1): $r(S) \ge 0$, và $r(S) \le \lvert S \rvert$ suy ra từ @eq:glt-atom-step bằng quy nạp theo $\lvert S \rvert$, mỗi lần thêm một nguyên tử. (R2): nếu $S \subseteq T$, thì $\bigvee S \le \bigvee T$, nên $r(S) \le r(T)$. (R3): $\bigvee (S \cup T) = \bigvee S \vee \bigvee T$, và $\bigvee (S \cap T) \le \bigvee S \wedge \bigvee T$. Vậy
$$ \begin{aligned} r(S \cup T) + r(S \cap T) &\le \rho\bigl(\textstyle\bigvee S \vee \bigvee T\bigr) + \rho\bigl(\textstyle\bigvee S \wedge \bigvee T\bigr) \\ &\le \rho\bigl(\textstyle\bigvee S\bigr) + \rho\bigl(\textstyle\bigvee T\bigr) = r(S) + r(T) . \end{aligned} $$
Theo @thm:mtd-rank, phần 2, $r_L$ là hàm hạng của một matroid $M_L$ trên $\operatorname{At}(L)$. Mỗi nguyên tử $a$ có $r(\{a\}) = \rho(a) = 1$. Với hai nguyên tử khác nhau $a$ và $b$, ta có $b \not\le a$, vì $\hat{0}$ là phần tử duy nhất nằm ngặt dưới $a$. Vậy $a < a \vee b$ và $r(\{a, b\}) \ge 2$. Do đó mỗi tập có nhiều nhất hai nguyên tử đều độc lập, và $M_L$ là matroid đơn.

Tiếp theo ta tìm bao đóng của $M_L$. Cho $S \subseteq \operatorname{At}(L)$ và $a \in \operatorname{At}(L)$. Nếu $a \le \bigvee S$, thì $\bigvee (S \cup \{a\}) = \bigvee S$, nên $a \in \operatorname{cl}(S)$. Nếu $a \not\le \bigvee S$, thì $\bigvee S < \bigvee S \vee a$, hạng tăng lên, và $a \notin \operatorname{cl}(S)$. Vậy $\operatorname{cl}(S) = \operatorname{At}_{\bigvee S}$. Do đó mỗi phẳng $F$ của $M_L$ có dạng $F = \operatorname{cl}(F) = \operatorname{At}_x$ với $x = \bigvee F$. Mỗi tập $\operatorname{At}_x$ là một phẳng, vì $\operatorname{cl}(\operatorname{At}_x) = \operatorname{At}_{\bigvee \operatorname{At}_x} = \operatorname{At}_x$. Ánh xạ $x \mapsto \operatorname{At}_x$ là đơn ánh, vì $x = \bigvee \operatorname{At}_x$. Nó bảo toàn thứ tự theo cả hai chiều: $x \le y$ cho $\operatorname{At}_x \subseteq \operatorname{At}_y$, và $\operatorname{At}_x \subseteq \operatorname{At}_y$ cho $x = \bigvee \operatorname{At}_x \le \bigvee \operatorname{At}_y = y$. Vậy nó là một đẳng cấu giữa các tập sắp thứ tự, và do đó là một đẳng cấu dàn.

Phần 3. Cho $M$ là matroid đơn. Với mọi $e$, ta có $\operatorname{cl}(\{e\}) = \{e\}$. Thật vậy, nếu có một phần tử $f \neq e$ trong $\operatorname{cl}(\{e\})$, thì ta sẽ có $r(\{e, f\}) = 1$, và $\{e, f\}$ sẽ phụ thuộc. Vậy theo phần 1, $e \mapsto \{e\}$ là một song ánh từ $E$ lên $\operatorname{At}(L(M))$. Với $S \subseteq E$, hội của các nguyên tử $\{e\}$ với $e \in S$ là $\operatorname{cl}(S)$, nên nó có hạng $r(\operatorname{cl}(S)) = r(S)$. Qua song ánh này, hai matroid có cùng một hàm hạng.

Cuối cùng là song ánh. Theo phần 1, $L(M)$ là dàn hình học. Theo phần 3, hai matroid đơn có các dàn đẳng cấu thì đẳng cấu với nhau, vì một đẳng cấu dàn biến nguyên tử thành nguyên tử và bảo toàn hạng của các hội. Theo phần 2, mỗi dàn hình học $L$ là $L(M_L)$, sai khác một phép đẳng cấu, với $M_L$ là matroid đơn.
:::

Với một matroid không đơn, phần 2 vẫn áp dụng được cho $L = L(M)$. Matroid $M_L$ có các phần tử là các phẳng $\operatorname{cl}(\{e\})$ có hạng 1. Vậy các phần tử khuyên và các phần tử song song không làm thay đổi dàn các phẳng: ta có thể xóa các phần tử khuyên và giữ lại một phần tử của mỗi lớp các phần tử song song.

::: example ex:glt-fano (Dàn các phẳng của matroid Fano)
Matroid Fano $F_7$ của @def:mtd-fano là matroid đơn có hạng 3. Đánh số các điểm của nó là $1, \dots, 7$ theo thứ tự các cột của ma trận. Ba điểm $u, v, w$ nằm trên một đường thẳng khi và chỉ khi $w = u + v$ trên $\mathbb{F}_2$. Điều này cho bảy đường thẳng $124$, $135$, $167$, $236$, $257$, $347$, $456$. Các phẳng là $\emptyset$, bảy điểm, bảy đường thẳng và $E$, nên số phẳng theo hạng là $1, 7, 7, 1$ (@fig:glt-fano). Mỗi điểm nằm trên ba đường thẳng, và mỗi đường thẳng chứa ba điểm. Hai đường thẳng khác nhau cắt nhau tại một điểm, nên với hai đường thẳng $\ell \neq \ell'$, ta có
$$ \rho(\ell) + \rho(\ell') = 4 = \rho(\ell \vee \ell') + \rho(\ell \wedge \ell') . $$
Với hai điểm $p \neq q$, hội là một đường thẳng, và $1 + 1 = 2 + 0$. Với một điểm $p$ không nằm trên một đường thẳng $\ell$, hội là $E$, và $1 + 2 = 3 + 0$. Với hai phẳng so sánh được, đẳng thức là hiển nhiên. Vậy trong $L(F_7)$, bất đẳng thức về hạng trở thành đẳng thức với mọi cặp, và $L(F_7)$ là dàn môđula. Trong $\Pi_4$, điều này không đúng (@prop:dml-partitions).
:::

::: figure fig:glt-fano {fig=d13-glt-fano width=0.8}
Dàn các phẳng của matroid Fano. Các điểm $1, \dots, 7$ là các cột $100, 010, 001, 110, 101, 011, 111$ của ma trận trong @def:mtd-fano, và mỗi đường thẳng được viết bằng ba điểm của nó. Mỗi điểm nằm trên ba đường thẳng.
:::

::: check chk:glt-flats

1. Trong $L(M(K_4))$, tìm hội và giao của $\{12, 34\}$ và $\{13, 24\}$. Kiểm tra bất đẳng thức về hạng cho chúng.
2. Cho $M$ là matroid của @sec:mtd-opening, với các đường thẳng $abc$ và $cde$. Vẽ $L(M)$ và đếm số phần tử ở từng hạng của nó.
3. Trong chứng minh của phần 2, vì sao $r(\{a\}) = 1$ với một nguyên tử $a$, và vì sao $\rho(\hat{0}) = 0$?
:::
