---
title: "Lời giải"
source: content/G27-dimension-and-continua/05-inductive-dimensions/solutions.md
source_hash: "568bcd3f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:indd-opening
1. Với $a < b$, biên của $(a, b)$ trong $\mathbb{R}$ là $\{ a, b \}$. Cho $a$ và $b$ vô tỉ và $U = (a, b) \cap \mathbb{Q}$. Bao đóng của nó trong $\mathbb{Q}$ nằm trong $[a, b] \cap \mathbb{Q}$, và tập này bằng $U$, vì $a, b \notin \mathbb{Q}$. Vậy $U$ đóng trong $\mathbb{Q}$, và biên của nó trong $\mathbb{Q}$ là $\varnothing$.
2. Tập $(-\infty, \sqrt{2}) \cap \mathbb{Q}$ mở trong $\mathbb{Q}$. Phần bù của nó trong $\mathbb{Q}$ là $(\sqrt{2}, \infty) \cap \mathbb{Q}$, cũng là một tập mở. Vậy nó vừa mở vừa đóng, khác rỗng, và khác $\mathbb{Q}$.
3. Một điểm của một cạnh thẳng đứng có tọa độ thứ nhất là $s$ hoặc $s'$, và một điểm của một cạnh nằm ngang có tọa độ thứ hai là $t$ hoặc $t'$. Các số này vô tỉ, nên điểm ấy không nằm trong $\mathbb{Q}^2$.
:::

::: answer chk:indd-definitions
1. Không gian $\mathbb{Q}$ là mêtric, nên nó chính quy, và nó khác rỗng. Cho $q \in \mathbb{Q}$ và cho $V \ni q$ là một tập mở. Chọn $\varepsilon > 0$ với $(q - \varepsilon, q + \varepsilon) \cap \mathbb{Q} \subseteq V$, và các số vô tỉ $a, b$ với $q - \varepsilon < a < q < b < q + \varepsilon$. Theo Câu 1 của phần tự kiểm tra đầu tiên, $U = (a, b) \cap \mathbb{Q}$ có $\partial U = \varnothing$, nên $\operatorname{ind} \partial U = -1$. Vậy $\operatorname{ind} \mathbb{Q} \le 0$, và $\operatorname{ind} \mathbb{Q} = 0$ vì $\mathbb{Q} \ne \varnothing$.
2. Theo định nghĩa, $\operatorname{ind} X \le 0$ khi mỗi $x$ và mỗi tập mở $V \ni x$ có một tập mở $U$ với $x \in U \subseteq V$ và $\operatorname{ind} \partial U \le -1$, tức là $\partial U = \varnothing$. Với một tập mở $U$, $\partial U = \overline{U} \setminus U$ rỗng khi và chỉ khi $\overline{U} = U$, tức là khi $U$ vừa mở vừa đóng. Vậy điều kiện ấy nói rằng các tập vừa mở vừa đóng chứa $x$ tạo thành một cơ sở lân cận tại $x$.
3. Điều kiện $\operatorname{Ind} \partial U \le n - 1$ áp dụng định nghĩa của $\operatorname{Ind}$ cho không gian $\partial U$. Định nghĩa này chỉ được đặt ra cho các không gian chuẩn tắc. Tập $\partial U$ đóng trong $X$, nên nó chuẩn tắc, và phép đệ quy có nghĩa.
:::

::: answer chk:indd-zero-dimensional
1. Các tập trụ là $[00]$, $[01]$, $[10]$ và $[11]$. Ánh xạ $h$ biến $[w]$ thành $C \cap [l, l + \frac19]$, trong đó $l = 2 w_0 / 3 + 2 w_1 / 9$. Vậy các đoạn là $[0, \frac19]$, $[\frac29, \frac13]$, $[\frac23, \frac79]$ và $[\frac89, 1]$.
2. Không gian này compact và mêtric, và có $\operatorname{ind} = 0$ theo @exr:indd-countable. Nhưng mỗi điểm $1/n$ là điểm cô lập: tập $\{ 1/n \}$ là giao của không gian với khoảng mở $(\frac{1}{n+1}, \frac{1}{n-1})$, trong đó ta đọc $\frac10$ là $\infty$. Vậy giả thiết “không có điểm cô lập” không được thỏa. Không gian này cũng đếm được, còn $C$ thì không.
3. Điểm $p^{k-1}$ có $0$ ở vị trí $k$, nên $q_k = p^{k-1} + e_k$ có $1$ ở vị trí $k$ và $\lVert q_k \rVert \ge 1$. Vậy $q_k \notin U$, vì $U$ nằm trong hình cầu đơn vị mở. Vậy $j = k - 1$ có $q_{j+1} \notin U$, và $j$ nhỏ nhất như vậy tồn tại.
:::

::: answer chk:indd-sums
1. Lấy các tập một điểm $\{ 0 \}$ và $\{ 1/n \}$ với $n \ge 1$. Các tập này tạo thành một họ đếm được, chúng đóng, và mỗi tập có $\operatorname{ind} = 0$.
2. Mỗi điểm $x \in X$ nằm trong một $F_i$ nào đó với $i \ge 1$, và $F_i \subseteq G_i \cup H_i \subseteq U \cup W$.
3. Trục $x$ đồng phôi với $\mathbb{R}$, nên $\operatorname{ind}$ của nó bằng $1$, và $\operatorname{ind} \mathbb{Q}^2 = 0$. Vậy hợp có $\operatorname{ind} \le 1 + 0 + 1 = 2$. Hợp chứa trục $x$, nên nó có $\operatorname{ind} \ge 1$ theo @lem:indd-subspace.
:::

::: answer chk:indd-separation
1. Lấy $L = \varnothing$, với $U = (-\infty, \frac{\sqrt{2}}{2}) \cap \mathbb{Q}$ và $W = (\frac{\sqrt{2}}{2}, \infty) \cap \mathbb{Q}$. Các tập này mở trong $\mathbb{Q}$ và rời nhau, và chúng phủ $\mathbb{Q}$, vì $\frac{\sqrt{2}}{2}$ vô tỉ. Ngoài ra $0 \in U$ và $1 \in W$. Tập rỗng có $\operatorname{ind} = -1$.
2. Mỗi $L_i$ với $i \le k$ không giao với $Z_i$. Vậy $L_1 \cap \dots \cap L_k$ không giao với $Z_1 \cup \dots \cup Z_k$. Các tập $Z_1, \dots, Z_{n+1}$ phủ $X$, nên phần bù của $Z_1 \cup \dots \cup Z_k$ nằm trong $Z_{k+1} \cup \dots \cup Z_{n+1}$.
3. Lấy $L_1 = \{ \frac12 \}$, với $U = (-\infty, \frac12) \ni 0$ và $W = (\frac12, \infty) \ni 2$. Lấy $L_2 = \{ \frac52 \}$, với $U = (-\infty, \frac52) \ni 1$ và $W = (\frac52, \infty) \ni 3$. Khi đó $L_1 \cap L_2 = \varnothing$, đúng như @prop:indd-partitions với $n = 1$ và $k = 2$ hứa hẹn.
:::

::: answer chk:indd-coincidence
1. Mục 5.1 chỉ ra rằng $\operatorname{ind} \mathbb{Q}^2 = 0$ bằng các hình vuông có các đỉnh với tọa độ vô tỉ. Không gian $\mathbb{Q}^2$ là không gian mêtric khả li, nên $\dim \mathbb{Q}^2 = 0$ theo @thm:indd-coincidence, hoặc ngay theo @prop:indd-zero.
2. Tập $\{ f \le 0 \}$ đóng, vì $f$ liên tục, và nó chứa $U_f$. Vậy $\overline{U_f} \subseteq \{ f \le 0 \}$. Vì $f = 1$ trên $B = X \setminus V$, tập $\{ f \le 0 \}$ không giao với $B$, nên nó nằm trong $V$.
3. Chứng minh dùng $\dim X \le n$ ở bước “Thay đổi mêtric”. Ở đó, phủ hữu hạn của $X$ bởi các hình cầu bán kính $2^{-k}$ có một phủ mịn hơn mở hữu hạn $\mathcal{V}_k$ có cấp không quá $n$. Khi đó phủ $(\operatorname{Ex}(V_i))_i$ của $\widetilde{X}$ cũng có cấp không quá $n$.
:::

::: answer chk:indd-examples
1. Ta có $\varphi(c, t) = (1 - t)(c, 0) + t (\frac12, 1)$, vì tọa độ thứ hai là $(1 - t) \cdot 0 + t \cdot 1 = t$. Đây là một tổ hợp lồi của $(c, 0)$ và $v$ với các trọng số $1 - t$ và $t$ trong $[0, 1]$, nên nó nằm trên đoạn thẳng ấy.
2. Tập $U$ vừa mở vừa đóng trong $C$, nên bao đóng của $U \times J$ trong $C \times [0, 1)$ là $U \times \overline{J}$, với bao đóng của $J$ lấy trong $[0, 1)$. Vậy biên là $U \times (\overline{J} \setminus J)$. Tập $\overline{J} \setminus J$ gồm các đầu mút của $J$ nằm trong $[0, 1)$ và không nằm trong $J$, và có nhiều nhất hai đầu mút như vậy.
3. Phần bù của nó là $(-\infty, 0) \cup [1, \infty)$. Tập này là hợp của các khoảng nửa mở $[-m, 0)$ và $[1, m)$ với $m \ge 2$, nên nó mở trong $\mathbb{R}_{\ell}$.
:::

::: answer chk:indd-differ
1. Với một không gian mêtric khả li, $\operatorname{ind} X = \operatorname{Ind} X$ theo @lem:indd-ind-eq-ind. Không gian của Roy là mêtric và có $\operatorname{ind} = 0$ và $\operatorname{Ind} = 1$, nên nó không thể khả li.
2. @prop:indd-ind-le-ind cho $\operatorname{ind} X \le \operatorname{Ind} X = 0$. Không gian này khác rỗng, vì $\operatorname{Ind} X \ne -1$, nên $\operatorname{ind} X = 0$.
:::

::: answer chk:indd-next
1. Hình vuông $I^2$ chứa đoạn $I \times \{ 0 \}$, đồng phôi với $I$. Theo @ex:indd-point-interval, $\operatorname{ind} I = 1$, nên $\operatorname{ind} I^2 \ge 1$ theo @lem:indd-subspace.
:::

## Bài tập

::: solution exr:indd-countable
Cho $x \in X$. Ánh xạ $y \mapsto d(x, y)$ biến tập đếm được $X$ thành tập $D_x$ các khoảng cách từ $x$, nên $D_x$ đếm được. Cho $V \ni x$ là một tập mở, và chọn $\varepsilon > 0$ với $B(x, \varepsilon) \subseteq V$. Khoảng $(0, \varepsilon)$ không đếm được, nên nó chứa một $r \notin D_x$ nào đó.

Hình cầu $B(x, r)$ mở. Bao đóng của nó nằm trong tập đóng $\{ y : d(x, y) \le r \}$. Không có $y \in X$ nào có $d(x, y) = r$, nên tập này bằng $B(x, r)$. Vậy $B(x, r)$ đóng, và biên của nó rỗng. Như vậy mỗi điểm có những lân cận vừa mở vừa đóng nhỏ tùy ý. Một không gian mêtric là chính quy, nên $\operatorname{ind} X \le 0$ theo Câu 2 của phần tự kiểm tra ở Mục 5.2.
:::

::: solution exr:indd-rational-plane
Cho $a \in \mathbb{Q}^n$ và $V \ni a$ mở trong $\mathbb{Q}^n$. Chọn $\varepsilon > 0$ sao cho $V$ chứa các điểm của $\mathbb{Q}^n$ nằm trong $\prod_i (a_i - \varepsilon, a_i + \varepsilon)$. Chọn các số vô tỉ $s_i, s_i'$ với $a_i - \varepsilon < s_i < a_i < s_i' < a_i + \varepsilon$. Đặt $U = \mathbb{Q}^n \cap \prod_i (s_i, s_i')$.

Tập $U$ mở trong $\mathbb{Q}^n$ và $a \in U \subseteq V$. Bao đóng của nó trong $\mathbb{Q}^n$ nằm trong $\mathbb{Q}^n \cap \prod_i [s_i, s_i']$. Một điểm của $\mathbb{Q}^n$ không có tọa độ nào bằng một $s_i$ hay một $s_i'$, nên tập này bằng $U$. Vậy $U$ vừa mở vừa đóng trong $\mathbb{Q}^n$. Như vậy các tập vừa mở vừa đóng tạo thành một cơ sở, và $\operatorname{ind} \mathbb{Q}^n \le 0$. Không gian này khác rỗng, nên $\operatorname{ind} \mathbb{Q}^n = 0$.

Với $\mathbb{P}^n$, cùng lập luận ấy dùng được với các số hữu tỉ $s_i, s_i'$, vì một điểm của $\mathbb{P}^n$ không có tọa độ hữu tỉ nào. Không gian $\mathbb{P}^n$ khác rỗng, nên $\operatorname{ind} \mathbb{P}^n = 0$.
:::

::: solution exr:indd-open-union
Theo @lem:indd-subspace, $\operatorname{ind} X_i \le \operatorname{ind} X$ với $i = 1, 2$. Với bất đẳng thức kia, cho $n = \max(\operatorname{ind} X_1, \operatorname{ind} X_2)$, và giả sử $n$ hữu hạn. Nếu $n = -1$, cả hai tập đều rỗng, và $X$ cũng vậy. Cho $n \ge 0$.

Cho $x \in X$ và $V \ni x$ mở trong $X$, và giả sử $x \in X_1$. Tập $V \cap X_1$ mở trong $X_1$, nên có một tập mở $U$ của $X_1$ với $x \in U \subseteq V \cap X_1$ và $\operatorname{ind} \partial_{X_1} U \le n - 1$. Vì $X_1$ mở trong $X$, tập $U$ mở trong $X$. Tập $X_1 = X \setminus X_2$ cũng đóng trong $X$, nên bao đóng của $U$ trong $X$ nằm trong $X_1$ và bằng bao đóng của $U$ trong $X_1$. Vậy $\partial U = \partial_{X_1} U$, và $\operatorname{ind} \partial U \le n - 1$. Vậy $\operatorname{ind} X \le n$.
:::

::: solution exr:indd-ind-closed
Một tập đóng của một không gian chuẩn tắc là chuẩn tắc, nên $\operatorname{Ind} F$ được định nghĩa. Ta chứng minh bằng quy nạp theo $n \ge -1$: nếu $X$ chuẩn tắc với $\operatorname{Ind} X \le n$, thì mỗi tập đóng $F \subseteq X$ có $\operatorname{Ind} F \le n$. Với $n = -1$, $X$ rỗng, và $F$ cũng vậy.

Cho $n \ge 0$, và giả sử khẳng định đúng với $n - 1$. Cho $A'$ đóng trong $F$ và $V'$ mở trong $F$ với $A' \subseteq V'$. Vì $F$ đóng trong $X$, $A'$ đóng trong $X$. Viết $V' = V'' \cap F$ với $V''$ mở trong $X$, và đặt $V = V'' \cup (X \setminus F)$. Tập này mở trong $X$, chứa $A'$, và $V \cap F = V'$. Vậy có một tập mở $U$ của $X$ với $A' \subseteq U \subseteq V$ và $\operatorname{Ind} \partial U \le n - 1$.

Đặt $U' = U \cap F$. Tập này mở trong $F$, và $A' \subseteq U' \subseteq V \cap F = V'$. Như trong chứng minh của @lem:indd-subspace, $\partial_F U' \subseteq \partial U \cap F$. Tập $\partial_F U'$ đóng trong $F$, nên nó đóng trong $X$ và trong $\partial U$. Không gian $\partial U$ chuẩn tắc, vì nó đóng trong $X$, và $\operatorname{Ind} \partial U \le n - 1$. Áp dụng giả thiết quy nạp cho $\partial U$ và tập đóng $\partial_F U'$ của nó, ta được $\operatorname{Ind} \partial_F U' \le n - 1$. Vậy $\operatorname{Ind} F \le n$.
:::

::: solution exr:indd-irrationals-nn
1. Với $k \in \mathbb{Z}$, đặt $a_k = 2^k / (2^k + 1)$. Các số này hữu tỉ. Chúng tăng theo $k$, vì $t \mapsto t / (t + 1)$ tăng trên $(0, \infty)$, và $a_k \to 0$ khi $k \to -\infty$ và $a_k \to 1$ khi $k \to \infty$. Cho $f$ là ánh xạ với $f(x) = a_k + (x - k)(a_{k+1} - a_k)$ khi $x \in [k, k + 1]$. Hai công thức trùng nhau tại các số nguyên, nên $f$ liên tục. Nó tăng ngặt, và $f([k, k+1]) = [a_k, a_{k+1}]$, nên $f$ là một song ánh từ $\mathbb{R}$ lên $(0, 1)$. Trên $[a_k, a_{k+1}]$, ánh xạ ngược là $y \mapsto k + (y - a_k)/(a_{k+1} - a_k)$, một ánh xạ liên tục. Mọi số trong các công thức này đều hữu tỉ, nên $f$ ánh xạ số hữu tỉ thành số hữu tỉ, và $f^{-1}$ cũng vậy. Vậy $f(\mathbb{Q}) = \mathbb{Q} \cap (0, 1)$.
2. Ánh xạ $f$ là một song ánh, nên nó ánh xạ phần bù $\mathbb{P}$ của $\mathbb{Q}$ lên phần bù $\mathbb{P} \cap (0, 1)$ của $\mathbb{Q} \cap (0, 1)$ trong $(0, 1)$. Thu hẹp của nó là một phép đồng phôi từ $\mathbb{P}$ lên $\mathbb{P} \cap (0, 1)$. Theo @thm:cplt-nn-irrationals, $\mathbb{P} \cap (0, 1)$ đồng phôi với $\mathcal{N}$, nên $\mathbb{P}$ cũng vậy.
3. Tôpô tích có cơ sở gồm các tập $\prod_i U_i$ với $U_i \subseteq \mathbb{N}$ và $U_i = \mathbb{N}$ với mọi $i$ trừ hữu hạn chỉ số. Mỗi $U_i$ mở, vì $\mathbb{N}$ rời rạc. Một tập trụ $N_s$ với $s$ có độ dài $k$ là một tập như vậy, với $U_i = \{ s_i \}$ khi $i < k$, nên nó mở. Phần bù của nó là hợp của các tập trụ $N_t$ với $t \ne s$ có độ dài $k$, nên nó đóng. Cho $x \in \prod_i U_i$, và cho $k$ lớn hơn mỗi $i$ với $U_i \ne \mathbb{N}$. Khi đó $x \in N_{x_0 \cdots x_{k-1}} \subseteq \prod_i U_i$. Vậy các tập trụ tạo thành một cơ sở gồm các tập vừa mở vừa đóng. Không gian $\mathcal{N}$ khả mêtric theo @thm:metz-countable-product, nên nó chính quy, và $\operatorname{ind} \mathcal{N} = 0$ vì $\mathcal{N} \ne \varnothing$.
:::

::: solution exr:indd-cantor-square-brouwer
Không gian $C \times C$ khác rỗng. Nó compact vì là tích của hai không gian compact (@thm:cpt-countable-product), và nó là mêtric với mêtric $\max(\lvert x - x' \rvert, \lvert y - y' \rvert)$.

Cơ sở vừa mở vừa đóng. Các tập vừa mở vừa đóng của $C$ tạo thành một cơ sở, vì $\operatorname{ind} C = 0$. Vậy các tập $U \times V$ với $U$ và $V$ vừa mở vừa đóng trong $C$ tạo thành một cơ sở của $C \times C$. Một tập như vậy mở. Phần bù của nó là $((C \setminus U) \times C) \cup (C \times (C \setminus V))$, một tập mở. Vậy nó vừa mở vừa đóng, và $\operatorname{ind} (C \times C) \le 0$.

Không có điểm cô lập. Một tập mở khác rỗng của $C \times C$ chứa một tập khác rỗng $U \times V$ với $U, V$ mở trong $C$. Điểm $c$ của $U$ không phải là điểm cô lập trong $C$, nên $U$ có một điểm thứ hai $c'$. Với $b \in V$, các điểm $(c, b)$ và $(c', b)$ khác nhau và nằm trong $U \times V$. Vậy không điểm nào của $C \times C$ là điểm cô lập.

Theo @prop:indd-cantor-unique, $C \times C$ đồng phôi với $C$.
:::

::: solution exr:indd-rn-pieces
1. Một điểm $x \in Z_k$ có đúng $k$ tọa độ hữu tỉ. Nếu $x_i = q_i$ hữu tỉ với mỗi $i \in S$, và $\lvert S \rvert = k$, thì các tọa độ $x_j$ với $j \notin S$ đều vô tỉ. Ngược lại, một điểm với $x_S = q$ và $x_j \in \mathbb{P}$ khi $j \notin S$ nằm trong $Z_k$. Vậy $Z_{S, q} = \{ x \in \mathbb{R}^n : x_S = q, \ x_j \in \mathbb{P} \text{ với } j \notin S \}$. Tập $Z_{S, q} = Z_k \cap \{ x : x_i = q_i \text{ với } i \in S \}$ là giao của $Z_k$ với một tập đóng của $\mathbb{R}^n$, nên nó đóng trong $Z_k$. Phép chiếu lên các tọa độ ngoài $S$ ánh xạ $Z_{S, q}$ lên $\mathbb{P}^{n-k}$. Nó liên tục, và ánh xạ ngược của nó chèn các tọa độ $q_i$ vào các vị trí $i \in S$, cũng là một ánh xạ liên tục. Vậy $Z_{S, q}$ đồng phôi với $\mathbb{P}^{n-k}$. Với $k = n$, đây là một điểm duy nhất.
2. Mỗi $x \in Z_k$ nằm trong $Z_{S, q}$ với $S$ là tập các chỉ số của các tọa độ hữu tỉ của nó và $q = x_S$. Có hữu hạn tập $S$, và với mỗi $S$ các $q \in \mathbb{Q}^S$ tạo thành một tập đếm được, nên $Z_k$ là một hợp đếm được của các tập đóng $Z_{S, q}$. Mỗi tập có $\operatorname{ind} \le 0$, theo @exr:indd-rational-plane khi $k < n$, và vì nó là một điểm khi $k = n$. Theo @thm:indd-sum, $\operatorname{ind} Z_k \le 0$. Khi đó $\mathbb{R}^n = Z_0 \cup Z_1 \cup \dots \cup Z_n$, và @thm:indd-decomposition, phần 2, cho $\operatorname{ind} \mathbb{R}^n \le n$.
:::

::: solution exr:indd-two-pieces
Đường thẳng là hợp $\mathbb{R} = \mathbb{Q} \cup \mathbb{P}$. Ở đây $\operatorname{ind} \mathbb{Q} = 0$ và $\operatorname{ind} \mathbb{P} = 0$ theo @exr:indd-rational-plane với $n = 1$. Ngoài ra $\operatorname{ind} \mathbb{R} \le 1$ theo @ex:indd-cubes. Nếu $\operatorname{ind} \mathbb{R} \le 0$, thì một tập vừa mở vừa đóng $U$ với $0 \in U \subseteq (-1, 1)$ sẽ khác rỗng và khác $\mathbb{R}$, điều này sai vì $\mathbb{R}$ liên thông. Vậy $\operatorname{ind} \mathbb{R} = 1$.

Giả sử $\mathbb{R} = \bigcup_i F_i$ với một họ đếm được các tập đóng $F_i$ có $\operatorname{ind} F_i \le 0$. Khi đó @thm:indd-sum với $n = 0$ cho $\operatorname{ind} \mathbb{R} \le 0$, điều này sai. Vậy không có hợp nào như vậy.

Trong hợp thứ nhất, các mảnh $\mathbb{Q}$ và $\mathbb{P}$ không đóng trong $\mathbb{R}$, vì mỗi mảnh trù mật và không phải là toàn bộ $\mathbb{R}$. Lập luận trên cũng cho thấy $\mathbb{P}$ không phải là một hợp đếm được của các tập đóng của $\mathbb{R}$. Thật vậy, các tập như vậy sẽ có $\operatorname{ind} \le 0$ theo @lem:indd-subspace, và cùng với các tập một điểm $\{ q \}$, $q \in \mathbb{Q}$, là một họ đếm được các tập đóng, chúng sẽ phủ $\mathbb{R}$.
:::

::: solution exr:indd-exactly-one
1. Cho $x + y = r$ với $r$ hữu tỉ. Nếu $x$ hữu tỉ thì $y = r - x$ hữu tỉ, và điểm ấy có hai tọa độ hữu tỉ. Nếu $x$ vô tỉ thì $y = r - x$ vô tỉ, và điểm ấy không có tọa độ hữu tỉ nào. Vậy đường thẳng này không chứa điểm nào của $Z_1$. Cùng lập luận ấy dùng được cho $x - y = r$, với $y = x - r$.
2. Không gian $Z_1$ là mêtric, nên nó chính quy. Cho $p = (a, b) \in Z_1$ và $\varepsilon > 0$. Chọn các số hữu tỉ $r_1 < a + b < r_2$ và $r_3 < a - b < r_4$ với $r_2 - r_1 < \varepsilon$ và $r_4 - r_3 < \varepsilon$. Cho $Q$ là hình chữ nhật mở, được xoay một góc $45^\circ$, gồm các điểm $(x, y)$ với $r_1 < x + y < r_2$ và $r_3 < x - y < r_4$. Với $(x, y) \in Q$,
$$ \lvert x - a \rvert \le \tfrac12 \big( \lvert (x + y) - (a + b) \rvert + \lvert (x - y) - (a - b) \rvert \big) < \varepsilon , $$
và cũng như vậy $\lvert y - b \rvert < \varepsilon$. Vậy $Q$ nằm trong hình vuông mở tâm $p$ cạnh $2\varepsilon$. Đặt $U = Q \cap Z_1$. Tập này mở trong $Z_1$ và chứa $p$. Bao đóng của nó trong $Z_1$ nằm trong $\overline{Q} \cap Z_1$, và $\overline{Q} \setminus Q$ nằm trên bốn đường thẳng $x + y = r_1, r_2$ và $x - y = r_3, r_4$. Theo phần 1, các đường thẳng này không giao với $Z_1$, nên $\overline{Q} \cap Z_1 = U$ và $U$ vừa mở vừa đóng trong $Z_1$. Vậy $\operatorname{ind} Z_1 \le 0$.
3. Cho $Z_2 = \mathbb{Q}^2$. Khi đó $Z_1 \cup Z_2$ là tập các điểm có ít nhất một tọa độ hữu tỉ. Mục 5.1 chỉ ra rằng $\operatorname{ind} Z_2 \le 0$, và phần 2 cho $\operatorname{ind} Z_1 \le 0$. Vậy $\operatorname{ind} (Z_1 \cup Z_2) \le 1$ theo @lem:indd-addition với $n = 1$. Tập này chứa trục $x$, đồng phôi với $\mathbb{R}$, và $\operatorname{ind} \mathbb{R} = 1$. Vậy $\operatorname{ind} (Z_1 \cup Z_2) \ge 1$ theo @lem:indd-subspace, và $\operatorname{ind} (Z_1 \cup Z_2) = 1$.
:::

::: solution exr:indd-erdos-clopen
Cho $U$ là một tập vừa mở vừa đóng khác rỗng của $E$, và giả sử nó bị chặn. Lấy $x \in U$. Khi đó $U$ nằm trong một hình cầu $B(x, R_0)$, và ta chọn một số hữu tỉ $R \ge R_0$. Định nghĩa $T(z) = (z - x)/R$.

Ánh xạ $T$ ánh xạ $E$ lên $E$: các tọa độ của $x$ và số $1/R$ đều hữu tỉ, nên $T(z)$ có các tọa độ hữu tỉ khi $z$ có các tọa độ hữu tỉ, và $T^{-1}(w) = R w + x$ cũng có tính chất ấy. Cả $T$ lẫn $T^{-1}$ đều liên tục, vì $\lVert T(z) - T(z') \rVert = \lVert z - z' \rVert / R$. Vậy $T$ là một phép đồng phôi từ $E$ lên $E$.

Vậy $T(U)$ vừa mở vừa đóng trong $E$, và $0 = T(x) \in T(U)$. Với $z \in U$, $\lVert T(z) \rVert = \lVert z - x \rVert / R < R_0 / R \le 1$. Vậy $T(U)$ nằm trong hình cầu đơn vị mở. Phần cuối của chứng minh của @prop:indd-erdos cho thấy không có tập vừa mở vừa đóng nào của $E$ có hai tính chất này. Đây là một mâu thuẫn, nên $U$ không bị chặn.
:::

::: solution exr:indd-cantor-compute
1. `Cover(6)` liệt kê $2^6 = 64$ từ có độ dài $6$. Với mỗi từ $w$, $h$ ánh xạ $[w]$ lên $C \cap [l, l + 3^{-6}]$, với $l = \sum_{k < 6} 2 w_k 3^{-(k+1)}$. Vậy có $64$ đoạn có độ dài $3^{-6}$, và tổng độ dài của chúng là $64/729 = (2/3)^6$. Mỗi $a$ nằm trong đúng một tập trụ có độ dài $6$, nên các tập $C \cap$ `Interval(w)` rời nhau và phủ $C$. Chúng vừa mở vừa đóng trong $C$, vì các tập trụ vừa mở vừa đóng và $h$ là một phép đồng phôi.
2. Với $w = 010011$, đầu mút trái là $2 (3^{-2} + 3^{-5} + 3^{-6}) = 2 \cdot 85 / 729 = 170/729$, nên `Interval(w)` là $[\frac{170}{729}, \frac{171}{729}]$. Các chữ cái ở vị trí chẵn $w_0 w_2 w_4$ cho $001$ và các chữ cái ở vị trí lẻ $w_1 w_3 w_5$ cho $101$. Các đoạn của chúng là $[\frac{2}{27}, \frac{3}{27}]$ và $[\frac{20}{27}, \frac{21}{27}]$, vì $2 \cdot 3^{-3} = \frac{2}{27}$ và $2 (3^{-1} + 3^{-3}) = \frac{20}{27}$. Một dãy $a$ nằm trong $[w]$ khi và chỉ khi phần chẵn của nó nằm trong $[001]$ và phần lẻ của nó nằm trong $[101]$. Vậy $\alpha([w]) = [001] \times [101]$. Qua $h$ và $h \times h$, $\alpha$ ánh xạ $C \cap [\frac{170}{729}, \frac{171}{729}]$ lên $(C \cap [\frac{2}{27}, \frac{3}{27}]) \times (C \cap [\frac{20}{27}, \frac{21}{27}])$.
3. Như trong phần 2, $\alpha([w]) = [x] \times [y]$ với mỗi $w$ có độ dài $12$, trong đó $(x, y)$ = `Split(w)`. Phép kiểm thử cho thấy `Split` là đơn ánh trên $4096$ từ có độ dài $12$. Có $64 \cdot 64 = 4096$ cặp từ có độ dài $6$, nên `Split` là một song ánh lên các cặp này. Vậy $\alpha$ ánh xạ $4096$ tập trụ ở tầng $12$ một đối một lên $4096$ tích các tập trụ ở tầng $6$.
:::

::: solution exr:indd-cantor-products
Không gian $C^{\mathbb{N}}$. Nó khác rỗng, và nó compact theo @thm:cpt-countable-product và khả mêtric theo @thm:metz-countable-product. Các tập mở cơ bản là các tích $\prod_i U_i$ với $U_i$ mở trong $C$, và $U_i = C$ với mọi $i$ trừ hữu hạn chỉ số. Vì các tập vừa mở vừa đóng của $C$ tạo thành một cơ sở, các tích với $U_i$ vừa mở vừa đóng cũng tạo thành một cơ sở. Một tích như vậy là giao của hữu hạn tập $p_i^{-1}(U_i)$, trong đó $p_i$ là phép chiếu. Mỗi $p_i^{-1}(U_i)$ vừa mở vừa đóng, vì $p_i$ liên tục. Vậy $C^{\mathbb{N}}$ có một cơ sở gồm các tập vừa mở vừa đóng, và $\operatorname{ind} C^{\mathbb{N}} \le 0$. Một tập cơ bản khác rỗng để tự do một tọa độ $j$ nào đó, với $U_j = C$. Thay đổi điểm ở tọa độ $j$ cho một điểm thứ hai trong tập ấy. Vậy không điểm nào là điểm cô lập, và @prop:indd-cantor-unique cho $C^{\mathbb{N}} \cong C$.

Không gian $\{ 0, 1, 2 \}^{\mathbb{N}}$. Ở đây $\{ 0, 1, 2 \}$ rời rạc, nên tích compact và khả mêtric theo cùng hai kết quả ấy. Các tập trụ, tức là các tập gồm các dãy bắt đầu bằng một từ hữu hạn cho trước, tạo thành một cơ sở. Một tập trụ mở, và phần bù của nó là một hợp hữu hạn các tập trụ có cùng độ dài, nên nó vừa mở vừa đóng. Mỗi tập trụ của một từ $u$ chứa ba tập trụ của các từ $u0$, $u1$ và $u2$, nên nó có nhiều hơn một điểm, và không điểm nào là điểm cô lập. Theo @prop:indd-cantor-unique, $\{ 0, 1, 2 \}^{\mathbb{N}} \cong C$.
:::

::: solution exr:indd-erdos-square
Viết $\iota(x, y) = (x_1, y_1, x_2, y_2, \dots)$ với $x, y \in \ell^2$. Khi đó $\lVert \iota(x, y) \rVert^2 = \lVert x \rVert^2 + \lVert y \rVert^2$, nên $\iota(x, y) \in \ell^2$. Mỗi $z \in \ell^2$ là $\iota(x, y)$ với đúng một cặp, với $x_i = z_{2i-1}$ và $y_i = z_{2i}$. Vậy $\iota$ là một song ánh từ $\ell^2 \times \ell^2$ lên $\ell^2$. Mọi tọa độ của $\iota(x, y)$ đều hữu tỉ khi và chỉ khi mọi tọa độ của $x$ và của $y$ đều hữu tỉ. Vậy $\iota$ ánh xạ $E \times E$ lên $E$.

Trên $E \times E$, dùng mêtric $\rho((x, y), (x', y')) = (\lVert x - x' \rVert^2 + \lVert y - y' \rVert^2)^{1/2}$. Nó nằm giữa giá trị lớn nhất của hai khoảng cách và $\sqrt{2}$ lần giá trị lớn nhất ấy, nên nó cho tôpô tích. Vì $\iota$ tuyến tính,
$$ \lVert \iota(x, y) - \iota(x', y') \rVert = \lVert \iota(x - x', y - y') \rVert = \rho((x, y), (x', y')) . $$
Vậy $\iota$ là một phép đẳng cự từ $(E \times E, \rho)$ lên $E$, và nó là một phép đồng phôi.

Hai không gian đồng phôi có cùng $\operatorname{ind}$, nên $\operatorname{ind} (E \times E) = \operatorname{ind} E = 1$ theo @prop:indd-erdos. Mỗi nhân tử có $\operatorname{ind} = 1$, và tích cũng có $\operatorname{ind} = 1 < 1 + 1$.
:::

::: solution exr:indd-fan-vertex
Với $c \in C$, viết $S_c$ cho đoạn thẳng từ $(c, 0)$ đến $v$.

1. Mỗi $S_c$ liên thông, vì là một ảnh liên tục của $[0, 1]$, và mỗi $S_c$ chứa $v$. Một hợp của các tập liên thông có một điểm chung là liên thông. Vậy $F$ liên thông.

2. Không gian $F$ là mêtric, nên nó chính quy. Trước hết cho $p \in F$ với $p \ne v$, và $V \ni p$ mở trong $F$. Đặt $r = \lvert p - v \rvert / 2$. Tập $F \setminus \{ v \}$ mở trong $F$, và $\operatorname{ind} (F \setminus \{ v \}) \le 1$ theo @ex:indd-fan. Vậy có một tập $U$, mở trong $F \setminus \{ v \}$ nên mở trong $F$, với $p \in U \subseteq V \cap B(p, r)$ và $\operatorname{ind} \partial_{F \setminus \{ v \}} U \le 0$. Bao đóng của $U$ trong $F$ nằm trong hình cầu đóng bán kính $r$ quanh $p$, và hình cầu ấy không chứa $v$. Vậy bao đóng ấy bằng bao đóng của $U$ trong $F \setminus \{ v \}$, và $\partial U = \partial_{F \setminus \{ v \}} U$ có $\operatorname{ind} \le 0$.

   Bây giờ cho $p = v$, và $V \ni v$ mở trong $F$. Với $0 < s < 1$, đặt $U_s = \{ (x, y) \in F : y > 1 - s \}$. Tập này mở trong $F$ và chứa $v$. Một điểm của $U_s$ là $\varphi(c, t)$ hoặc $v$, với $t > 1 - s$, và $\lvert \varphi(c, t) - v \rvert = (1 - t) \lvert (c - \frac12, -1) \rvert < 2 s$. Vậy $U_s \subseteq V$ khi $s$ đủ nhỏ. Bao đóng của $U_s$ nằm trong $\{ y \ge 1 - s \}$, nên $\partial U_s \subseteq F \cap \{ y = 1 - s \}$. Tập này là $\varphi(C \times \{ 1 - s \})$, ảnh của $C$ qua ánh xạ afin đơn ánh $c \mapsto (s c + (1 - s)/2, 1 - s)$, nên nó đồng phôi với $C$. Vậy $\operatorname{ind} \partial U_s \le 0$ theo @lem:indd-subspace.

   Vậy $\operatorname{ind} F \le 1$. Nếu $\operatorname{ind} F \le 0$, thì $v$ sẽ có một lân cận vừa mở vừa đóng nằm trong $B(v, \frac12)$. Lân cận ấy sẽ khác rỗng và khác $F$, vì điểm $(0, 0) \in F$ cách $v$ hơn $1$. Điều này sai, vì $F$ liên thông. Vậy $\operatorname{ind} F = 1$.

3. Cho $U$ mở với $v \in U$ và $\operatorname{diam} U < \frac12$. Với mỗi $c \in C$, $\lvert (c, 0) - v \rvert \ge 1$, nên $(c, 0) \notin U$. Giả sử $S_c$ không giao với $\partial U$. Khi đó $S_c \cap \overline{U} = S_c \cap U$, nên tập này vừa mở vừa đóng trong $S_c$. Nó chứa $v$ và không chứa $(c, 0)$, điều này sai, vì $S_c$ liên thông. Vậy mỗi $S_c$ giao với $\partial U$. Điểm $v$ nằm trong tập mở $U$, nên $v \notin \partial U$. Hai đoạn thẳng khác nhau chỉ giao nhau tại $v$, nên các đoạn thẳng $S_c$ giao với $\partial U$ theo những tập khác rỗng rời nhau. Tập $C$ không đếm được, nên $\partial U$ không đếm được.
:::

::: solution exr:indd-compact-zero
Nếu $\operatorname{ind} X \le 0$ thì $X$ hoàn toàn không liên thông. Cho $K \subseteq X$ liên thông và có hai điểm $x \ne y$. Có một tập vừa mở vừa đóng $U$ với $x \in U \subseteq X \setminus \{ y \}$. Khi đó $U \cap K$ vừa mở vừa đóng trong $K$, chứa $x$, và không chứa $y$. Điều này sai, vì $K$ liên thông. Vậy mỗi thành phần liên thông của $X$ là một điểm duy nhất.

Ngược lại, cho $X$ hoàn toàn không liên thông. Cố định $p \in X$, và cho $Q$ là giao của mọi tập vừa mở vừa đóng chứa $p$. Tập này đóng và chứa $p$.

$Q$ liên thông. Cho $Q = Q_1 \cup Q_2$ với $Q_1, Q_2$ rời nhau và đóng trong $Q$, và $p \in Q_1$. Vì $Q$ đóng, $Q_1$ và $Q_2$ đóng trong $X$. Không gian $X$ là mêtric, nên nó chuẩn tắc, và có các tập mở rời nhau $G_1 \supseteq Q_1$ và $G_2 \supseteq Q_2$. Tập $X \setminus (G_1 \cup G_2)$ đóng, nên nó compact. Nó không giao với $Q$, nên các tập mở $X \setminus K$, với $K \ni p$ vừa mở vừa đóng, phủ nó. Chọn hữu hạn tập trong số đó phủ được nó, chẳng hạn $X \setminus K_1, \dots, X \setminus K_m$. Khi đó $K = K_1 \cap \dots \cap K_m$ vừa mở vừa đóng, $p \in K$, và $K \subseteq G_1 \cup G_2$.

Tập $K \cap G_1$ mở. Nó bằng $K \setminus G_2$, vì $K \subseteq G_1 \cup G_2$ và $G_1 \cap G_2 = \varnothing$, nên nó cũng đóng. Nó vừa mở vừa đóng và chứa $p$, nên $Q \subseteq K \cap G_1$. Khi đó $Q_2 \subseteq G_1 \cap G_2 = \varnothing$. Vậy $Q$ liên thông. Nó nằm trong thành phần liên thông của $p$, tức là $\{ p \}$. Vậy $Q = \{ p \}$.

Một tập vừa mở vừa đóng quanh $p$. Cho $V \ni p$ là một tập mở, và đặt $B = X \setminus V$. Với mỗi $q \in B$, ta có $q \notin Q$, nên có một tập vừa mở vừa đóng $K_q$ chứa $p$ và không chứa $q$. Khi đó $X \setminus K_q$ vừa mở vừa đóng, chứa $q$ và không chứa $p$. Tập đóng $B$ compact, nên có hữu hạn tập $X \setminus K_{q_1}, \dots, X \setminus K_{q_r}$ phủ nó. Hợp $W$ của chúng vừa mở vừa đóng, chứa $B$ và không chứa $p$. Vậy $U = X \setminus W$ vừa mở vừa đóng và $p \in U \subseteq V$. Một không gian mêtric là chính quy, nên $\operatorname{ind} X \le 0$ theo Câu 2 của phần tự kiểm tra ở Mục 5.2.
:::

::: solution exr:indd-lean-discrete
Mathlib phát biểu rằng một không gian là một `ZeroDimensionalSpace` khi và chỉ khi các tập vừa mở vừa đóng của nó tạo thành một cơ sở tôpô, dưới tên `zeroDimensionalSpace_iff_isTopologicalBasis_isClopen`. Trong một không gian rời rạc, các tập một điểm tạo thành một cơ sở, `isTopologicalBasis_singletons`, và mỗi tập đều vừa mở vừa đóng, `isClopen_discrete`. Một họ các tập vừa mở vừa đóng chứa một cơ sở và gồm các tập mở là một cơ sở, theo `IsTopologicalBasis.of_isOpen_of_subset`.

```lean
import Mathlib

example (X : Type*) [TopologicalSpace X] [DiscreteTopology X] :
    ZeroDimensionalSpace X := by
  rw [zeroDimensionalSpace_iff_isTopologicalBasis_isClopen]
  exact (isTopologicalBasis_singletons X).of_isOpen_of_subset
    (fun s hs => hs.isOpen) (by rintro _ ⟨x, rfl⟩; exact isClopen_discrete _)
```
:::
