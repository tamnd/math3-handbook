---
title: "Tổng và phân tích"
source: content/G27-dimension-and-continua/05-inductive-dimensions/04-indd-sums.md
source_hash: "87e5c43f"
translator: agent
reviewed_by: ""
---

Một không gian có chiều $n$ là hợp của $n + 1$ mảnh 0 chiều, và một hợp đếm được của các mảnh đóng có chiều không quá $n$ thì có chiều không quá $n$. Mục này chứng minh cả hai điều ấy cùng một lúc.

## Tách bằng một vách ngăn không giao với một tập

Mọi không gian đều là không gian mêtric khả li. Một không gian như vậy là chuẩn tắc: hai tập đóng rời nhau $A$ và $B$ nằm trong các tập mở $U_A \supseteq A$ và $U_B \supseteq B$ với $\overline{U_A} \cap \overline{U_B} = \varnothing$. Ta đặt $d(x, \varnothing) = 1$, để $x \mapsto d(x, F)$ liên tục với mỗi $F$, và hàm này bằng $0$ tại một điểm khi và chỉ khi điểm ấy thuộc $\overline{F}$.

::: lemma lem:indd-separation (Bổ đề tách) {lean="none: Mathlib has HasSmallInductiveDimensionLE; partitions are not yet tied"}
Cho $X$ là một không gian mêtric khả li, $Z \subseteq X$ với $\operatorname{ind} Z \le 0$, và $A, B$ là hai tập đóng rời nhau của $X$. Khi đó có một vách ngăn $L$ giữa $A$ và $B$ với $L \cap Z = \varnothing$.
:::

::: proof
Chọn các tập mở $U_A \supseteq A$ và $U_B \supseteq B$ có bao đóng rời nhau. Các tập $Z \cap \overline{U_A}$ và $Z \cap \overline{U_B}$ rời nhau và đóng trong $Z$. Theo @prop:indd-zero, phần 3, $\operatorname{Ind} Z \le 0$, nên có một tập vừa mở vừa đóng $Z_A$ của $Z$ với $Z \cap \overline{U_A} \subseteq Z_A \subseteq Z \setminus \overline{U_B}$. Đặt $Z_B = Z \setminus Z_A$; khi đó $Z_B \cap \overline{U_A} = \varnothing$. Cho $P = A \cup Z_A$ và $Q = B \cup Z_B$.

Ta chỉ ra rằng $\overline{P} \cap Q = \varnothing$. Trước hết $A \cap B = \varnothing$, và $A \cap Z_B = \varnothing$ vì $A \subseteq U_A$. Tập mở $U_B$ không giao với $Z_A$, nên nó không giao với $\overline{Z_A}$, và $\overline{Z_A} \cap B = \varnothing$. Vì $Z_A$ đóng trong $Z$, ta có $\overline{Z_A} \cap Z = Z_A$, và tập này không giao với $Z_B$. Vậy $\overline{P} = A \cup \overline{Z_A}$ không giao với $Q$. Cũng như vậy, $P \cap \overline{Q} = \varnothing$: tập mở $U_A$ không giao với $Z_B$, nên $\overline{Z_B} \cap A = \varnothing$; $Z_A \cap B = \varnothing$; và $\overline{Z_B} \cap Z = Z_B$.

Đặt $U = \{ x : d(x, P) < d(x, Q) \}$ và $W = \{ x : d(x, Q) < d(x, P) \}$. Chúng mở và rời nhau. Nếu $x \in P$ thì $d(x, P) = 0 < d(x, Q)$, vì $x \notin \overline{Q}$; vậy $P \subseteq U$. Cũng như vậy, $Q \subseteq W$. (Nếu $P = \varnothing$ thì $d(x, P) = 1$ và có thể xảy ra $U = \varnothing$, nhưng $P \subseteq U$ vẫn đúng.) Vậy $L = X \setminus (U \cup W)$ là một vách ngăn giữa $A$ và $B$. Vì $Z = Z_A \cup Z_B \subseteq P \cup Q \subseteq U \cup W$, nó không giao với $Z$.
:::

::: lemma lem:indd-addition (Thêm một tập 0 chiều) {lean="none: Mathlib has HasSmallInductiveDimensionLE; the addition lemma is not yet tied"}
Cho $X$ là một không gian mêtric khả li và $n \ge 0$. Nếu $X = Y \cup Z$ với $\operatorname{ind} Y \le n - 1$ và $\operatorname{ind} Z \le 0$, thì $\operatorname{ind} X \le n$.
:::

::: proof
Cho $x \in V$ với $V$ mở. Các tập $\{ x \}$ và $X \setminus V$ đóng và rời nhau. @lem:indd-separation cho một vách ngăn $L$ giữa chúng với $L \cap Z = \varnothing$, với $X \setminus L = U \cup W$, $x \in U$ và $X \setminus V \subseteq W$. Khi đó $U \subseteq V$, và $\partial U \subseteq L \subseteq Y$ theo @lem:indd-boundary. Vậy $\operatorname{ind} \partial U \le \operatorname{ind} Y \le n - 1$ theo @lem:indd-subspace.
:::

Định nghĩa của $\operatorname{ind}$ cho một cơ sở gồm các tập mở $U$ với $\operatorname{ind} \partial U \le n - 1$. Theo @lem:indd-countable-base, một không gian mêtric khả li với $\operatorname{ind} X \le n$ có một cơ sở đếm được $\{ B_1, B_2, \dots \}$ gồm các tập mở với $\operatorname{ind} \partial B_i \le n - 1$.

## Định lý tổng

::: theorem thm:indd-sum (Định lý tổng) {lean="none: Mathlib has HasSmallInductiveDimensionLE; the sum theorem is not yet tied"}
Cho $X$ là một không gian mêtric khả li và $n \ge -1$. Nếu $X = \bigcup_{i \ge 1} F_i$ với mỗi $F_i$ đóng và $\operatorname{ind} F_i \le n$, thì $\operatorname{ind} X \le n$.
:::

::: theorem thm:indd-decomposition (Định lý phân tích) {lean="none: Mathlib has HasSmallInductiveDimensionLE; the decomposition theorem is not yet tied"}
Cho $X$ là một không gian mêtric khả li và $n \ge 0$.

1. Nếu $\operatorname{ind} X \le n$, thì $X = Y \cup Z$ với $\operatorname{ind} Y \le n - 1$ và $\operatorname{ind} Z \le 0$.
2. $\operatorname{ind} X \le n$ khi và chỉ khi $X = Z_0 \cup Z_1 \cup \dots \cup Z_n$ sao cho $\operatorname{ind} Z_k \le 0$ với mỗi $k$.
:::

Ta chứng minh hai định lý cùng một lúc, theo Hurewicz và Wallman [@hurewicz1941, Chapter II, Theorem II 2; Chapter III, Theorems III 2 and III 3]. Viết $S_n$ cho @thm:indd-sum với số $n$, và $D_n$ cho phần 1 của @thm:indd-decomposition.

::: proof
Bước 1: $S_{-1}$ và $S_0$. Với $n = -1$, mỗi $F_i$ rỗng, nên $X$ rỗng. Cho $n = 0$. Theo @prop:indd-zero, phần 3, $\operatorname{Ind} F_i \le 0$ với mỗi $i$. Cho $A$ và $B$ là hai tập đóng rời nhau của $X$. Ta dựng các tập mở $G_0 \subseteq G_1 \subseteq \dots$ và $H_0 \subseteq H_1 \subseteq \dots$ với $\overline{G_i} \cap \overline{H_i} = \varnothing$, $A \subseteq G_0$, $B \subseteq H_0$, và $F_i \subseteq G_i \cup H_i$ khi $i \ge 1$.

Chọn $G_0$ và $H_0$ nhờ tính chuẩn tắc. Khi đã có $G_{i-1}$ và $H_{i-1}$, các tập $F_i \cap \overline{G_{i-1}}$ và $F_i \cap \overline{H_{i-1}}$ rời nhau và đóng trong $F_i$. Vậy có một tập vừa mở vừa đóng $K$ của $F_i$ chứa tập thứ nhất và không giao với tập thứ hai. Các tập $A_i = \overline{G_{i-1}} \cup K$ và $B_i = \overline{H_{i-1}} \cup (F_i \setminus K)$ đóng trong $X$, vì $K$ và $F_i \setminus K$ đóng trong tập đóng $F_i$. Chúng rời nhau: $\overline{G_{i-1}} \cap \overline{H_{i-1}} = \varnothing$, $\overline{G_{i-1}} \cap F_i \subseteq K$, và $K \cap \overline{H_{i-1}} = \varnothing$. Nhờ tính chuẩn tắc, chọn các tập mở $G_i \supseteq A_i$ và $H_i \supseteq B_i$ có bao đóng rời nhau.

Đặt $U = \bigcup_i G_i$ và $W = \bigcup_i H_i$. Chúng mở. Chúng rời nhau, vì $G_i \cap H_j \subseteq G_k \cap H_k = \varnothing$ với $k = \max(i, j)$. Chúng phủ $X$, vì mỗi điểm nằm trong một $F_i$ nào đó. Vậy $U$ vừa mở vừa đóng, $A \subseteq U$ và $U \cap B = \varnothing$. Với $A = \{ x \}$ và $B = X \setminus V$ cho một tập mở $V \ni x$, điều này cho $\operatorname{ind} X \le 0$.

Bước 2: $S_{n-1}$ kéo theo $D_n$, với $n \ge 0$. Cho $\operatorname{ind} X \le n$, và lấy một cơ sở đếm được $\{ B_i \}$ với $\operatorname{ind} \partial B_i \le n - 1$. Đặt $Y = \bigcup_i \partial B_i$ và $Z = X \setminus Y$. Mỗi $\partial B_i$ đóng trong $X$, nên đóng trong $Y$, và $S_{n-1}$ cho $\operatorname{ind} Y \le n - 1$. Cho $z \in Z$ và $V \ni z$ là một tập mở. Chọn $B_i$ với $z \in B_i \subseteq V$. Theo lập luận của @lem:indd-subspace, $\partial_Z (B_i \cap Z) \subseteq \partial B_i \cap Z = \varnothing$. Vậy $B_i \cap Z$ vừa mở vừa đóng trong $Z$, và $\operatorname{ind} Z \le 0$.

Bước 3: $S_0$ và $S_{n-1}$ kéo theo $S_n$, với $n \ge 1$. Cho $X = \bigcup_i F_i$ như trong $S_n$. Theo cách dựng của Bước 2 áp dụng cho $F_i$, có một họ đếm được các tập $M_{ij}$, đóng trong $F_i$ nên đóng trong $X$, với $\operatorname{ind} M_{ij} \le n - 1$, sao cho $F_i \setminus \bigcup_j M_{ij}$ có $\operatorname{ind} \le 0$. Đặt $Y = \bigcup_{i, j} M_{ij}$ và $Z = X \setminus Y$. Theo $S_{n-1}$, $\operatorname{ind} Y \le n - 1$. Tập $Z$ là hợp của các tập $F_i \cap Z$, và các tập này đóng trong $Z$. Mỗi tập trong số đó nằm trong $F_i \setminus \bigcup_j M_{ij}$, nên có $\operatorname{ind} \le 0$ theo @lem:indd-subspace. Theo $S_0$ áp dụng cho không gian $Z$, $\operatorname{ind} Z \le 0$. Khi đó @lem:indd-addition cho $\operatorname{ind} X \le n$.

Bước 1 và phép quy nạp theo $n$ với Bước 2 và Bước 3 chứng minh $S_n$ và $D_n$ với mọi $n$.

Phần 2 của @thm:indd-decomposition. Nếu $\operatorname{ind} X \le n$, áp dụng $D_n$, rồi $D_{n-1}$ cho $Y$, và cứ thế, $n$ lần. Điều này cho $n + 1$ tập với $\operatorname{ind} \le 0$. Ngược lại, cho $X = Z_0 \cup \dots \cup Z_n$. Theo @lem:indd-addition và phép quy nạp theo $k$, $\operatorname{ind} (Z_0 \cup \dots \cup Z_k) \le k$ với mỗi $k \le n$.
:::

::: corollary cor:indd-union (Hợp của hai tập) {lean="none: Mathlib has HasSmallInductiveDimensionLE; not yet tied"}
Cho $X = Y \cup Z$ là một không gian mêtric khả li với $\operatorname{ind} Y$ và $\operatorname{ind} Z$ hữu hạn. Khi đó $\operatorname{ind} X \le \operatorname{ind} Y + \operatorname{ind} Z + 1$.
:::

::: proof
Nếu $Y$ hoặc $Z$ rỗng, đây là @lem:indd-subspace. Trong trường hợp còn lại, theo @thm:indd-decomposition, $Y$ là hợp của $\operatorname{ind} Y + 1$ tập với $\operatorname{ind} \le 0$, và $Z$ là hợp của $\operatorname{ind} Z + 1$ tập như vậy. Vậy $X$ là hợp của $\operatorname{ind} Y + \operatorname{ind} Z + 2$ tập như vậy, và phần 2 của @thm:indd-decomposition cho cận cần có.
:::

## Các khối lập phương và mặt phẳng

::: example ex:indd-cubes (Các khối lập phương và không gian Euclid)
Ta chỉ ra rằng $\operatorname{ind} I^n \le n$ bằng quy nạp theo $n$, với $I^0$ là một điểm. Cho $n \ge 1$, $x \in I^n$ và $\varepsilon > 0$. Tập $U = I^n \cap \prod_k (x_k - \varepsilon, x_k + \varepsilon)$ mở trong $I^n$, và biên của nó nằm trong hợp của $2n$ tập $\{ y \in I^n : y_k = x_k \pm \varepsilon \}$. Mỗi tập trong số đó đóng, và hoặc rỗng hoặc đồng phôi với $I^{n-1}$. Theo giả thiết quy nạp và @thm:indd-sum, hợp của chúng có $\operatorname{ind} \le n - 1$, và $\partial U$ cũng vậy, theo @lem:indd-subspace. Vậy $\operatorname{ind} I^n \le n$.

Không gian $\mathbb{R}^n$ là hợp của một họ đếm được các khối lập phương đóng $[-m, m]^n$, nên $\operatorname{ind} \mathbb{R}^n \le n$ theo @thm:indd-sum.
:::

Định lý phân tích cho một cách nhìn thứ hai. Với $0 \le k \le 2$, cho $Z_k$ là tập các điểm của mặt phẳng có đúng $k$ tọa độ hữu tỉ (@fig:indd-decomposition). Mục 5.1 đã chỉ ra rằng $\operatorname{ind} Z_0 \le 0$ và $\operatorname{ind} Z_2 \le 0$, còn $\operatorname{ind} Z_1 \le 0$ là @exr:indd-exactly-one. Vậy $\mathbb{R}^2 = Z_0 \cup Z_1 \cup Z_2$ là hợp của ba mảnh 0 chiều. Điều tương tự đúng với $\mathbb{R}^n$ với $n + 1$ mảnh (@exr:indd-rn-pieces).

::: figure fig:indd-decomposition {fig=g27-indd-decomposition width=0.9}
Một phần của mặt phẳng. Các điểm đậm có hai tọa độ hữu tỉ, các điểm trên những đường mảnh có đúng một tọa độ hữu tỉ, và mọi điểm khác không có tọa độ hữu tỉ nào. Mỗi tập trong ba tập ấy là 0 chiều. Hình vuông có các đỉnh vô tỉ không có điểm nào của tập thứ nhất trên biên của nó.
:::

Không thể bỏ tính đóng của các $F_i$ trong @thm:indd-sum. Đường thẳng $\mathbb{R}$ là hợp của $\mathbb{Q}$ và tập các số vô tỉ, hai tập 0 chiều, và $\operatorname{ind} \mathbb{R} = 1$ (@exr:indd-two-pieces).

::: check chk:indd-sums
1. Cho $X = \{ 0 \} \cup \{ 1/n : n \ge 1 \}$. Viết $X$ thành một hợp đếm được của các tập đóng với $\operatorname{ind} \le 0$.
2. Trong Bước 1 của chứng minh, vì sao các tập $U$ và $W$ phủ $X$?
3. Dùng @cor:indd-union để chặn $\operatorname{ind}$ của hợp của trục $x$ và tập $\mathbb{Q}^2$ trong mặt phẳng.
:::
