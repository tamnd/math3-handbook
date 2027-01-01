---
title: "ind và Ind"
source: content/G27-dimension-and-continua/05-inductive-dimensions/02-indd-definitions.md
source_hash: "617cc49c"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa chiều quy nạp nhỏ qua biên của các lân cận của điểm, và chiều quy nạp lớn qua biên của các lân cận của tập đóng. Ở chiều $0$, cả hai đều trùng với $\dim$.

## Biên và vách ngăn

Trong cuốn sách này, các không gian chính quy và các không gian chuẩn tắc đều là $T_1$ (@def:sax-regular, @def:sax-normal). Với một tập mở $U$ của một không gian $X$, biên của $U$ là $\partial U = \overline{U} \setminus U$. Đó là một tập đóng. Với một không gian con $M$ và một tập $U$ mở trong $M$, ta viết $\partial_M U$ cho biên của $U$ trong $M$.

::: definition def:indd-partition (Vách ngăn giữa hai tập) {lean="none: Mathlib has no partition between two sets; not yet tied"}
Cho $A$ và $B$ là hai tập rời nhau của một không gian $X$. Một **vách ngăn giữa hai tập** $A$ và $B$ là một tập $L \subseteq X$ sao cho $X \setminus L = U \cup W$ với $U$ và $W$ mở và rời nhau, $A \subseteq U$ và $B \subseteq W$.
:::

Một vách ngăn $L$ là một tập đóng, vì $X \setminus L$ mở. Tập rỗng là một vách ngăn giữa $A$ và $B$ khi và chỉ khi có một tập vừa mở vừa đóng chứa $A$ và không giao với $B$. Biên và vách ngăn là hai khái niệm rất gần nhau (@fig:indd-partition).

::: lemma lem:indd-boundary (Biên và vách ngăn) {lean="none: Mathlib has frontier and IsClopen; partitions are not yet tied"}
Cho $A$ và $B$ là hai tập rời nhau của một không gian $X$.

1. Nếu $U$ mở, $A \subseteq U$ và $\overline{U} \cap B = \varnothing$, thì $\partial U$ là một vách ngăn giữa $A$ và $B$.
2. Nếu $L$ là một vách ngăn giữa $A$ và $B$ với $X \setminus L = U \cup W$ như trong @def:indd-partition, thì $\partial U \subseteq L$.
:::

::: proof
1. Ta có $X \setminus \partial U = U \cup (X \setminus \overline{U})$. Hai tập này mở và rời nhau, $A \subseteq U$ và $B \subseteq X \setminus \overline{U}$.

2. Tập $X \setminus W$ đóng và chứa $U$, nên $\overline{U} \subseteq X \setminus W$. Vậy $\partial U = \overline{U} \setminus U$ không giao với $U$ và cũng không giao với $W$, nên nó nằm trong $L$.
:::

::: figure fig:indd-partition {fig=g27-indd-partition width=0.8}
Một vách ngăn $L$ giữa hai tập đóng $A$ và $B$ trong một hình vuông. Phần bù của $L$ là hợp của hai tập mở rời nhau $U \supseteq A$ và $W \supseteq B$. Biên của $U$ là phần của $L$ tiếp giáp với $U$.
:::

## Hai chiều quy nạp

Một không gian con của một không gian chính quy là chính quy, và một không gian con đóng của một không gian chuẩn tắc là chuẩn tắc. Nhờ đó hai định nghĩa sau có thể dùng phép đệ quy.

::: definition def:indd-ind (Chiều quy nạp nhỏ) {lean="none: Mathlib has HasSmallInductiveDimensionLE and smallInductiveDimension; the tie waits for Math3/G27/Ch05Inductive.lean"}
Cho $X$ là một không gian chính quy. Ta định nghĩa $\operatorname{ind} X \le n$ với các số nguyên $n \ge -1$ bằng đệ quy.

1. $\operatorname{ind} X \le -1$ khi $X = \varnothing$.
2. Với $n \ge 0$, $\operatorname{ind} X \le n$ khi với mỗi điểm $x \in X$ và mỗi tập mở $V \ni x$, có một tập mở $U$ với $x \in U \subseteq V$ và $\operatorname{ind} \partial U \le n - 1$.

Khi đó $\operatorname{ind} X = n$ khi $\operatorname{ind} X \le n$ nhưng không có $\operatorname{ind} X \le n - 1$, và $\operatorname{ind} X = \infty$ khi không có $n$ nào để $\operatorname{ind} X \le n$. Số $\operatorname{ind} X$ là **chiều quy nạp nhỏ** của $X$.
:::

::: definition def:indd-ind-large (Chiều quy nạp lớn) {lean="none: (new) Mathlib has no large inductive dimension; the TODO of Mathlib.Topology.InductiveDimension.Classes names it"}
Cho $X$ là một không gian chuẩn tắc. Ta định nghĩa $\operatorname{Ind} X \le n$ với các số nguyên $n \ge -1$ bằng đệ quy.

1. $\operatorname{Ind} X \le -1$ khi $X = \varnothing$.
2. Với $n \ge 0$, $\operatorname{Ind} X \le n$ khi với mỗi tập đóng $A \subseteq X$ và mỗi tập mở $V \supseteq A$, có một tập mở $U$ với $A \subseteq U \subseteq V$ và $\operatorname{Ind} \partial U \le n - 1$.

Các giá trị $\operatorname{Ind} X = n$ và $\operatorname{Ind} X = \infty$ được định nghĩa như với $\operatorname{ind}$. Số $\operatorname{Ind} X$ là **chiều quy nạp lớn** của $X$.
:::

Trong cả hai định nghĩa, $\partial U$ là một không gian con thuộc đúng loại cần có: một không gian con của một không gian chính quy, và một không gian con đóng của một không gian chuẩn tắc. Cả hai chiều nhận giá trị trong $\{ -1, 0, 1, \dots, \infty \}$. Mỗi chiều bằng $-1$ khi và chỉ khi không gian là không gian rỗng. Một phép đồng phôi mang các tập mở thành các tập mở và biên thành biên, nên phép quy nạp theo $n$ cho thấy hai không gian đồng phôi có cùng $\operatorname{ind}$ và cùng $\operatorname{Ind}$. Mathlib định nghĩa $\operatorname{ind} X \le n$ qua một cơ sở gồm các tập mở có biên nhỏ, và đó là cùng một điều kiện. Urysohn và Menger làm việc với $\operatorname{ind}$, còn Čech định nghĩa $\operatorname{Ind}$ cho các không gian chuẩn tắc.

Chiều quy nạp nhỏ chỉ có thể giảm khi ta chuyển sang một không gian con. Mathlib phát biểu điều này là `smallInductiveDimension_subtype_le`.

::: lemma lem:indd-subspace (Không gian con) {lean="none: Mathlib has smallInductiveDimension_subtype_le; the tie waits for Math3/G27/Ch05Inductive.lean"}
Cho $X$ là một không gian chính quy và $M \subseteq X$. Khi đó $\operatorname{ind} M \le \operatorname{ind} X$.
:::

::: proof
Ta chứng minh bằng quy nạp theo $n \ge -1$ rằng $\operatorname{ind} X \le n$ kéo theo $\operatorname{ind} M \le n$ với mỗi không gian chính quy $X$ và mỗi $M \subseteq X$. Với $n = -1$, $X$ rỗng, và $M$ cũng vậy.

Cho $n \ge 0$, và giả sử khẳng định đúng với $n - 1$. Cho $x \in M$, và cho $V'$ là một tập mở trong $M$ với $x \in V'$. Viết $V' = V \cap M$ với $V$ mở trong $X$. Có một tập mở $U$ của $X$ với $x \in U \subseteq V$ và $\operatorname{ind} \partial U \le n - 1$. Tập $U \cap M$ mở trong $M$, và $x \in U \cap M \subseteq V'$. Bao đóng của nó trong $M$ là $\overline{U \cap M} \cap M \subseteq \overline{U} \cap M$, nên
$$ \partial_M (U \cap M) \subseteq (\overline{U} \cap M) \setminus U = \partial U \cap M . $$
Vậy $\partial_M (U \cap M)$ là một không gian con của $\partial U$, và giả thiết quy nạp cho $\operatorname{ind} \partial_M (U \cap M) \le n - 1$. Vậy $\operatorname{ind} M \le n$.
:::

Với chiều quy nạp lớn, một không gian con đóng có $\operatorname{Ind} F \le \operatorname{Ind} X$ (@exr:indd-ind-closed). Với mọi không gian chuẩn tắc, hai chiều này so sánh được theo một hướng.

::: proposition prop:indd-ind-le-ind (ind không quá Ind) {lean="none: (new) Mathlib has no large inductive dimension; the tie waits for Math3/G27/Ch05Inductive.lean"}
Cho $X$ là một không gian chuẩn tắc. Khi đó $\operatorname{ind} X \le \operatorname{Ind} X$.
:::

::: proof
Một không gian chuẩn tắc là chính quy, nên $\operatorname{ind} X$ được định nghĩa. Ta chứng minh bằng quy nạp theo $n \ge -1$ rằng $\operatorname{Ind} X \le n$ kéo theo $\operatorname{ind} X \le n$ với mỗi không gian chuẩn tắc $X$. Nếu $\operatorname{Ind} X = \infty$ thì không có gì phải chứng minh. Với $n = -1$, $X$ rỗng.

Cho $n \ge 0$, và giả sử khẳng định đúng với $n - 1$. Cho $x \in X$, và cho $V$ là một tập mở với $x \in V$. Tập $A = \{ x \}$ đóng, vì $X$ là $T_1$. Vậy có một tập mở $U$ với $x \in U \subseteq V$ và $\operatorname{Ind} \partial U \le n - 1$. Tập $\partial U$ đóng trong $X$, nên nó là một không gian chuẩn tắc, và giả thiết quy nạp cho $\operatorname{ind} \partial U \le n - 1$. Vậy $\operatorname{ind} X \le n$.
:::

Mục 5.6 chứng minh đẳng thức với các không gian mêtric khả li. Mục 5.8 kể về những không gian chuẩn tắc, và cả những không gian mêtric, có $\operatorname{ind} X < \operatorname{Ind} X$.

## Các ví dụ đầu tiên

::: example ex:indd-point-interval (Một điểm, đoạn thẳng và đường tròn)
Một không gian chỉ có một điểm có $\operatorname{ind} = 0$: nó khác rỗng, và $U = X$ có $\partial U = \varnothing$.

Một không gian $T_1$ hữu hạn $X$ là rời rạc, vì mỗi tập hữu hạn đều đóng, do đó mỗi tập đều vừa mở vừa đóng. Mỗi tập mở $U$ có $\partial U = \varnothing$. Vậy $\operatorname{ind} X = 0$ khi $X \ne \varnothing$.

Với đoạn $I = [0, 1]$, cho $x \in I$ và cho $V \ni x$ là một tập mở. Chọn $\varepsilon > 0$ với $(x - \varepsilon, x + \varepsilon) \cap I \subseteq V$, và đặt $U = (x - \varepsilon/2, x + \varepsilon/2) \cap I$. Biên của nó trong $I$ có nhiều nhất hai điểm, nên $\operatorname{ind}$ của biên ấy không quá $0$. Vậy $\operatorname{ind} I \le 1$. Giả sử $\operatorname{ind} I \le 0$. Khi đó $0$ có một lân cận $U \subseteq [0, \frac12)$ với $\partial U = \varnothing$, nên $U$ mở, đóng, khác rỗng và khác $I$. Điều này sai, vì $I$ liên thông. Vậy $\operatorname{ind} I = 1$.

Đường tròn $S^1$ có $\operatorname{ind} S^1 = 1$ theo cùng lập luận ấy với các cung mở nhỏ, mà biên của mỗi cung gồm hai điểm. Đường tròn liên thông, nên $\operatorname{ind} S^1 \ne 0$.
:::

## Các không gian 0 chiều

Một không gian chính quy $X$ có $\operatorname{ind} X \le 0$ khi và chỉ khi mỗi điểm có những lân cận nhỏ tùy ý với biên rỗng, tức là những lân cận vừa mở vừa đóng. Ta gọi một tập có cả hai tính chất ấy là một tập vừa mở vừa đóng. Vậy $\operatorname{ind} X \le 0$ khi và chỉ khi các tập vừa mở vừa đóng của $X$ tạo thành một cơ sở của tôpô. Một không gian khác rỗng có tính chất này được gọi là không gian 0 chiều. Một không gian $T_1$ có một cơ sở gồm các tập vừa mở vừa đóng là chính quy: nếu $x \notin F$ với $F$ đóng, thì một tập vừa mở vừa đóng $U$ với $x \in U \subseteq X \setminus F$ cùng với phần bù của nó tách $x$ và $F$.

Bổ đề sau cho phép ta thay một cơ sở bằng một cơ sở đếm được.

::: lemma lem:indd-countable-base (Các cơ sở đếm được nằm trong một cơ sở) {lean="none: Mathlib has TopologicalSpace.IsTopologicalBasis and SecondCountableTopology; this lemma is not yet tied"}
Cho $X$ là một không gian thỏa tiên đề đếm được thứ hai và $\mathcal{B}$ là một cơ sở của $X$. Khi đó $\mathcal{B}$ chứa một cơ sở đếm được của $X$.
:::

::: proof
Cho $\{ C_1, C_2, \dots \}$ là một cơ sở đếm được. Với mỗi cặp $(i, j)$ sao cho có một $B \in \mathcal{B}$ với $C_i \subseteq B \subseteq C_j$, ta chọn một tập $B_{ij}$ như vậy. Họ các tập $B_{ij}$ là đếm được. Cho $x \in V$ với $V$ mở. Chọn $j$ với $x \in C_j \subseteq V$, rồi chọn $B \in \mathcal{B}$ với $x \in B \subseteq C_j$, rồi chọn $i$ với $x \in C_i \subseteq B$. Vậy $B_{ij}$ đã được định nghĩa, và $x \in C_i \subseteq B_{ij} \subseteq C_j \subseteq V$.
:::

Ở chiều $0$, ba chiều $\operatorname{ind}$, $\operatorname{Ind}$ và $\dim$ (@def:covd-dim) trùng nhau trên những không gian mà chúng được định nghĩa.

::: proposition prop:indd-zero (Chiều bằng 0) {lean="none: Mathlib has zeroDimensionalSpace_iff_isTopologicalBasis_isClopen for part 1; parts 2 and 3 need Ind and dim, which are (new)"}
1. Một không gian $X$ thỏa tiên đề đếm được thứ hai với $\operatorname{ind} X \le 0$ có một cơ sở đếm được gồm các tập vừa mở vừa đóng.
2. Một không gian chuẩn tắc $X$ có $\operatorname{Ind} X \le 0$ khi và chỉ khi $\dim X \le 0$.
3. Một không gian chính quy Lindelöf $X$ với $\operatorname{ind} X \le 0$ là chuẩn tắc và có $\operatorname{Ind} X \le 0$.

Vậy một không gian mêtric khả li có $\operatorname{ind} X = \operatorname{Ind} X = \dim X$ khi một trong ba số ấy không quá $0$.
:::

::: proof
1. Các tập vừa mở vừa đóng tạo thành một cơ sở, và @lem:indd-countable-base cho một cơ sở đếm được nằm trong cơ sở ấy.

2. Cho $\operatorname{Ind} X \le 0$. Ta chứng minh bằng quy nạp theo $k \ge 1$ khẳng định sau: với mỗi không gian chuẩn tắc $Y$ có $\operatorname{Ind} Y \le 0$ và mỗi phủ của $Y$ bởi $k$ tập mở $U_1, \dots, U_k$, có một phủ mịn hơn hữu hạn gồm các tập mở rời nhau. Với $k = 1$, lấy $\{ Y \}$. Cho $k \ge 2$. Tập $A = Y \setminus (U_2 \cup \dots \cup U_k)$ đóng và nằm trong $U_1$. Vậy có một tập mở $W_1$ với $A \subseteq W_1 \subseteq U_1$ và $\partial W_1 = \varnothing$; do đó $W_1$ vừa mở vừa đóng. Không gian $Y' = Y \setminus W_1$ vừa mở vừa đóng trong $Y$, nên nó chuẩn tắc. Nó có $\operatorname{Ind} Y' \le 0$: một tập đóng $A' \subseteq Y'$ nằm trong một tập mở $V' \subseteq Y'$ thì là một tập đóng trong $Y$ nằm trong một tập mở trong $Y$, và một tập vừa mở vừa đóng của $Y$ nằm giữa hai tập ấy thì vừa mở vừa đóng trong $Y'$. Các tập $U_i \cap Y'$ với $2 \le i \le k$ phủ $Y'$, vì $Y' \cap A = \varnothing$. Giả thiết quy nạp cho các tập mở rời nhau của $Y'$ phủ $Y'$ và mịn hơn phủ ấy. Chúng mở trong $Y$, và cùng với $W_1$ chúng tạo thành phủ mịn hơn cần tìm. Phủ mịn hơn này có cấp không quá $0$ (@def:covd-order), nên $\dim X \le 0$.

   Cho $\dim X \le 0$, và cho $A \subseteq V$ với $A$ đóng và $V$ mở. Phủ $\{ V, X \setminus A \}$ có một phủ mịn hơn hữu hạn $\{ W_1, \dots, W_m \}$ gồm các tập mở rời nhau. Cho $U$ là hợp của các $W_j$ giao với $A$. Một $W_j$ như vậy không nằm trong $X \setminus A$, nên $W_j \subseteq V$. Vậy $A \subseteq U \subseteq V$. Phần bù của $U$ là hợp của các $W_j$ còn lại, nên nó mở, và $U$ vừa mở vừa đóng với $\partial U = \varnothing$. Vậy $\operatorname{Ind} X \le 0$.

3. Một không gian chính quy Lindelöf là chuẩn tắc (@thm:sax-lindelof-normal). Cho $A \subseteq V$ với $A$ đóng và $V$ mở. Với mỗi $x \in X$, chọn một tập vừa mở vừa đóng $U_x \ni x$ với $U_x \subseteq V$ nếu $x \in A$, và $U_x \subseteq X \setminus A$ nếu $x \notin A$. Một họ đếm được các tập trong số đó, $U_1, U_2, \dots$, phủ $X$. Đặt $W_i = U_i \setminus (U_1 \cup \dots \cup U_{i-1})$. Các tập này vừa mở vừa đóng, rời nhau, và phủ $X$. Cho $U$ là hợp của các $W_i$ giao với $A$. Một $W_i$ như vậy nằm trong một $U_i$ giao với $A$, nên $U_i \subseteq V$. Vậy $A \subseteq U \subseteq V$. Cả $U$ lẫn phần bù của nó đều là hợp của các tập $W_i$, nên $U$ vừa mở vừa đóng. Vậy $\operatorname{Ind} X \le 0$.

Một không gian mêtric khả li thỏa tiên đề đếm được thứ hai và là không gian Lindelöf (@thm:sax-second-countable), và nó chuẩn tắc. Phần 2 và phần 3 cùng với @prop:indd-ind-le-ind cho thấy: $\operatorname{ind} X \le 0$, $\operatorname{Ind} X \le 0$ và $\dim X \le 0$ là tương đương. Cả ba số bằng $-1$ khi và chỉ khi không gian rỗng, nên chúng trùng nhau khi một trong số chúng không quá $0$.
:::

::: check chk:indd-definitions
1. Chỉ ra rằng $\operatorname{ind} \mathbb{Q} = 0$ bằng các khoảng có đầu mút vô tỉ.
2. Chỉ ra rằng một không gian chính quy $X$ có $\operatorname{ind} X \le 0$ khi và chỉ khi với mỗi $x \in X$, các tập vừa mở vừa đóng chứa $x$ tạo thành một cơ sở lân cận tại $x$.
3. Trong định nghĩa của $\operatorname{Ind}$, vì sao ta cần điều kiện một không gian con đóng của một không gian chuẩn tắc là chuẩn tắc?
:::
