---
title: "Vách ngăn và mặt cầu"
source: content/G27-dimension-and-continua/04-covering-dimension/05-covd-partitions.md
source_hash: "8cd7c5ca"
translator: agent
reviewed_by: ""
---

Có hai phép thử chiều không dùng đến phủ. Phép thử thứ nhất cắt không gian giữa các cặp tập đóng, và phép thử thứ hai mở rộng các ánh xạ vào mặt cầu. Cả hai đều dựa trên các ánh xạ vào khối lập phương mà ta đẩy ra khỏi một điểm (@fig:covd-partitions, @fig:covd-spheres).

Cho $A$ và $B$ là các tập đóng rời nhau của một không gian $X$. Một tập đóng $L \subseteq X$ là một *vách ngăn* giữa $A$ và $B$ khi $X \setminus L = U \cup W$ với $U$ và $W$ mở và rời nhau, $A \subseteq U$ và $B \subseteq W$. Chương sau nghiên cứu kỹ các vách ngăn. Với một tập mở $V$, biên của nó là $\operatorname{Fr} V = \overline{V} \setminus V$. Nếu $A \subseteq V$ và $\overline{V} \cap B = \varnothing$ thì $\operatorname{Fr} V$ là một vách ngăn giữa $A$ và $B$, với $U = V$ và $W = X \setminus \overline{V}$.

::: figure fig:covd-partitions {fig=g27-covd-partitions width=0.9}
(a) Trong hình vuông, một vách ngăn $L_1$ giữa cạnh trái và cạnh phải, và một vách ngăn $L_2$ giữa cạnh dưới và cạnh trên. Mỗi cặp vách ngăn như vậy đều gặp nhau. (b) Trong $[0, 1]$, điểm $L = \{ \tfrac12 \}$ là một vách ngăn giữa $A = \{ 0 \}$ và $B = \{ 1 \}$.
:::

Trong hình vuông, mỗi hai vách ngăn như vậy đều gặp nhau, như chương về các không gian Euclid chứng minh. Định lý về vách ngăn ở dưới nói rằng đây là lý do vì sao hình vuông có chiều $2$ chứ không phải $1$.

## Đẩy ánh xạ ra khỏi một điểm

::: lemma lem:covd-avoid (Các không gian con afin không lấp đầy một tập mở) {lean="none: Mathlib has affine subspaces but this lemma is not yet tied"}
Cho $k \ge 1$, cho $P_1, \dots, P_r$ là các không gian con afin của $\mathbb{R}^k$ có chiều nhỏ hơn $k$, và cho $O \subseteq \mathbb{R}^k$ là một tập mở khác rỗng. Khi đó $O \not\subseteq P_1 \cup \dots \cup P_r$.
:::

::: proof
Viết $P_j = p_j + L_j$ với $L_j$ là một không gian con tuyến tính có chiều nhỏ hơn $k$. Chọn $a_j \ne 0$ trực giao với $L_j$, và đặt $b_j = a_j \cdot p_j$. Khi đó $P_j$ nằm trong siêu phẳng $H_j = \{ y : a_j \cdot y = b_j \}$. Với $t \in \mathbb{R}$, đặt $v(t) = (1, t, t^2, \dots, t^{k-1})$. Mỗi $q_j(t) = a_j \cdot v(t)$ là một đa thức khác $0$, vì các hệ số của nó là các tọa độ của $a_j$, nên tích $q_1 \cdots q_r$ có hữu hạn nghiệm. Chọn $t$ không phải là nghiệm, và đặt $v = v(t)$. Khi đó $a_j \cdot v \ne 0$ với mỗi $j$.

Chọn $y_0 \in O$. Điểm $y_0 + s v$ nằm trong $H_j$ chỉ khi $a_j \cdot y_0 + s \, a_j \cdot v = b_j$, và đẳng thức này chỉ xảy ra với một giá trị của $s$. Vậy chỉ có hữu hạn giá trị $s$ đưa $y_0 + s v$ vào $H_1 \cup \dots \cup H_r$. Vì $O$ mở, nó chứa $y_0 + s v$ với mọi $\lvert s \rvert$ đủ nhỏ, và một trong các điểm này nằm ngoài mọi $H_j$, nên nằm ngoài mọi $P_j$.
:::

Ta dùng chuẩn sup $\lVert y \rVert_\infty = \max_i \lvert y_i \rvert$ trên $\mathbb{R}^m$.

::: lemma lem:covd-approx (Xấp xỉ bởi các ánh xạ vào các phẳng afin) {lean="none: Mathlib has PartitionOfUnity but no covering dimension; not yet tied"}
Cho $X$ là một không gian chuẩn tắc với $\dim X \le n$, cho $G \colon X \to \mathbb{R}^m$ là một ánh xạ liên tục và bị chặn, và cho $\delta > 0$. Khi đó có một ánh xạ liên tục $g \colon X \to \mathbb{R}^m$ sao cho $\lVert g(x) - G(x) \rVert_\infty < \delta$ với mọi $x$, và hữu hạn không gian con afin $P_1, \dots, P_r$ của $\mathbb{R}^m$ có chiều không quá $n$ với $g(X) \subseteq P_1 \cup \dots \cup P_r$.
:::

::: proof
Ảnh $G(X)$ nằm trong một khối lập phương $[-M, M]^m$, và khối này compact. Vậy có hữu hạn hình cầu mở theo chuẩn sup $B(y_1, \delta/2), \dots, B(y_p, \delta/2)$ phủ khối lập phương, và các nghịch ảnh của chúng qua $G$ tạo thành một phủ mở hữu hạn của $X$. Cho $(V_1, \dots, V_r)$ là một phủ mịn hơn mở hữu hạn có cấp không quá $n$, với mỗi $V_j$ khác rỗng, và cho $(t_1, \dots, t_r)$ là một phân hoạch đơn vị phụ thuộc phủ này (@thm:ury-partition). Chọn $x_j \in V_j$ và đặt
$$ g(x) = \sum_{j=1}^r t_j(x) \, G(x_j) . $$
Ánh xạ này liên tục. Nếu $t_j(x) > 0$ thì $x$ và $x_j$ nằm trong $V_j$, nên nằm trong cùng một nghịch ảnh $G^{-1}(B(y_l, \delta/2))$, và $\lVert G(x_j) - G(x) \rVert_\infty < \delta$. Vì các $t_j(x)$ không âm và có tổng bằng $1$,
$$ \lVert g(x) - G(x) \rVert_\infty \le \sum_j t_j(x) \lVert G(x_j) - G(x) \rVert_\infty < \delta . $$
Cho $J(x) = \{ j : t_j(x) > 0 \}$. Tập này khác rỗng, và $x \in V_j$ với mỗi $j \in J(x)$, nên $\lvert J(x) \rvert \le n + 1$. Điểm $g(x)$ nằm trong bao afin $P_{J(x)}$ của các điểm $G(x_j)$ với $j \in J(x)$, và $\dim P_{J(x)} \le \lvert J(x) \rvert - 1 \le n$. Có hữu hạn tập $J(x)$.
:::

Bổ đề tiếp theo cho các phủ co có biên với cấp nhỏ hơn chiều một đơn vị. Định lý Morita cho một dạng mạnh hơn với các họ hữu hạn địa phương [@engelking1978, Theorem 3.2.5].

::: lemma lem:covd-boundaries (Các phủ co có biên mỏng) {lean="none: Mathlib has no covering dimension; not yet tied"}
Cho $X$ là một không gian chuẩn tắc với $\dim X \le n$, trong đó $n \ge 0$. Cho $E_1, \dots, E_k$ là các tập đóng và $U_1, \dots, U_k$ là các tập mở với $E_i \subseteq U_i$. Khi đó có các tập mở $V_i$ với $E_i \subseteq V_i \subseteq \overline{V_i} \subseteq U_i$ và $\operatorname{ord}(\operatorname{Fr} V_1, \dots, \operatorname{Fr} V_k) \le n - 1$.
:::

::: proof
Theo @thm:ury-urysohn, có các ánh xạ liên tục $G_i \colon X \to [0, 1]$ với $G_i = 1$ trên $E_i$ và $G_i = 0$ trên $X \setminus U_i$ (lấy một hằng số nếu một trong hai tập là rỗng). Áp dụng @lem:covd-approx cho $G = (G_1, \dots, G_k)$ với $\delta = \tfrac13$. Bổ đề cho $g$ và các không gian con afin $P_1, \dots, P_r$ của $\mathbb{R}^k$ có chiều không quá $n$ với $g(X) \subseteq \bigcup_j P_j$.

Với $T \subseteq \{ 1, \dots, k \}$ có $\lvert T \rvert = n + 1$, cho $\pi_T \colon \mathbb{R}^k \to \mathbb{R}^T$ là phép chiếu. Ảnh $\pi_T(P_j)$ là một không gian con afin có chiều không quá $n < \lvert T \rvert$, nên $Q_{T, j} = \pi_T^{-1}(\pi_T(P_j))$ là một không gian con afin của $\mathbb{R}^k$ có chiều không quá $n + (k - n - 1) = k - 1$. Theo @lem:covd-avoid, có $c \in (\tfrac13, \tfrac23)^k$ nằm ngoài mọi $Q_{T, j}$. Nếu $k < n + 1$ thì không có tập $T$ nào, và $c$ nào cũng được.

Đặt $V_i = \{ x : g_i(x) > c_i \}$, một tập mở. Trên $E_i$ ta có $g_i > \tfrac23 > c_i$, nên $E_i \subseteq V_i$. Ngoài $U_i$ ta có $g_i < \tfrac13 < c_i$, nên $\overline{V_i} \subseteq \{ g_i \ge c_i \} \subseteq U_i$. Do đó $\operatorname{Fr} V_i \subseteq \{ g_i \ge c_i \} \setminus \{ g_i > c_i \} = \{ g_i = c_i \}$. Giả sử $x \in \operatorname{Fr} V_i$ với mỗi $i$ trong một tập $T$ có $\lvert T \rvert = n + 1$. Khi đó $\pi_T(g(x)) = \pi_T(c)$. Vì $g(x) \in P_j$ với một $j$ nào đó, ta được $c \in Q_{T, j}$, điều này sai. Vậy không có điểm nào nằm trong $n + 1$ biên.
:::

## Định lý về vách ngăn

::: lemma lem:covd-n-plus-two (Các phủ bởi $n + 2$ tập) {lean="none: Mathlib has no covering dimension; not yet tied"}
Cho $X$ là một không gian chuẩn tắc và $n \ge -1$. Khi đó $\dim X \le n$ khi và chỉ khi mỗi phủ mở $(U_1, \dots, U_{n+2})$ của $X$ bởi $n + 2$ tập có một phủ mịn hơn mở $(V_1, \dots, V_{n+2})$ với $V_i \subseteq U_i$ và $V_1 \cap \dots \cap V_{n+2} = \varnothing$.
:::

::: proof
Nếu $\dim X \le n$ thì phần 3 của @lem:covd-shrink-order cho một phủ co mở có cấp không quá $n$, và $n + 2$ tập của nó có giao rỗng.

Ngược lại, cho $(U_1, \dots, U_k)$ là một phủ mở hữu hạn. Với mỗi phủ mở $\mathcal{V} = (V_1, \dots, V_k)$ với $V_i \subseteq U_i$, gọi $N(\mathcal{V})$ là số các tập $T \subseteq \{ 1, \dots, k \}$ có $\lvert T \rvert \ge n + 2$ và $\bigcap_{i \in T} V_i \ne \varnothing$. Chọn $\mathcal{V}$ với $N(\mathcal{V})$ nhỏ nhất. Ta chỉ ra rằng $N(\mathcal{V}) = 0$, để có $\operatorname{ord}(\mathcal{V}) \le n$.

Giả sử $T = \{ i_1, \dots, i_{n+2} \}$ có $\bigcap_{i \in T} V_i \ne \varnothing$. Có $n + 2$ tập mở $O_l = V_{i_l}$ với $l \le n + 1$ và $O_{n+2} = V_{i_{n+2}} \cup \bigcup_{j \notin T} V_j$, và chúng phủ $X$. Theo điều kiện, có một phủ mở $(O'_l)$ với $O'_l \subseteq O_l$ và $O'_1 \cap \dots \cap O'_{n+2} = \varnothing$. Đặt $V'_{i_l} = O'_l$ với $l \le n + 1$, và $V'_j = V_j \cap O'_{n+2}$ với $j = i_{n+2}$ và với $j \notin T$. Các tập $V'_i$ mở và $V'_i \subseteq V_i \subseteq U_i$. Chúng phủ $X$: một điểm của $O'_l$ với $l \le n + 1$ nằm trong $V'_{i_l}$, và một điểm của $O'_{n+2}$ nằm trong $V_{i_{n+2}}$ hoặc trong một $V_j$ nào đó với $j \notin T$. Vì $V'_i \subseteq V_i$, mỗi giao rỗng đối với $\mathcal{V}$ cũng rỗng đối với $\mathcal{V}'$. Hơn nữa, $\bigcap_{i \in T} V'_i \subseteq O'_1 \cap \dots \cap O'_{n+2} = \varnothing$. Vậy $N(\mathcal{V}') < N(\mathcal{V})$, mâu thuẫn với cách chọn $\mathcal{V}$. Nếu một tập $T$ có nhiều hơn $n + 2$ phần tử có giao khác rỗng thì mỗi tập con có $n + 2$ phần tử của nó cũng vậy. Vậy $N(\mathcal{V}) = 0$.
:::

::: theorem thm:covd-partitions (Định lý về vách ngăn) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Cho $X$ là một không gian chuẩn tắc và $n \ge 0$. Khi đó $\dim X \le n$ khi và chỉ khi với mỗi $n + 1$ cặp $(A_1, B_1), \dots, (A_{n+1}, B_{n+1})$ gồm các tập đóng rời nhau của $X$, có các vách ngăn $L_i$ giữa $A_i$ và $B_i$ với $L_1 \cap \dots \cap L_{n+1} = \varnothing$.
:::

Kế hoạch chứng minh: nếu $\dim X \le n$, ta chọn các tập mở $V_i \supseteq A_i$ với $\overline{V_i} \cap B_i = \varnothing$ sao cho các biên của chúng không có điểm chung (@lem:covd-boundaries). Các tập này đến từ một ánh xạ vào một khối lập phương tránh một điểm. Ngược lại, với một phủ bởi $n + 2$ tập mở, $n + 1$ vách ngăn cho ta các tập đóng có giao rỗng, và @lem:covd-n-plus-two hoàn tất chứng minh.

::: proof
Cho $\dim X \le n$. Áp dụng @lem:covd-boundaries cho $E_i = A_i$ và $U_i = X \setminus B_i$ với $i \le n + 1$. Bổ đề cho các tập mở $V_i$ với $A_i \subseteq V_i$ và $\overline{V_i} \cap B_i = \varnothing$, sao cho không có điểm nào nằm trong cả $n + 1$ biên. Vậy các tập $L_i = \operatorname{Fr} V_i$ là các vách ngăn có giao rỗng.

Ngược lại, giả sử điều kiện đúng, và cho $(U_1, \dots, U_{n+2})$ là một phủ mở. Ta dùng @lem:covd-n-plus-two. Theo @lem:ury-shrinking, có một phủ mở $(V'_i)$ với $\overline{V'_i} \subseteq U_i$, và các tập đóng $F_i = \overline{V'_i}$ phủ $X$. Với $i \le n + 1$, các tập $F_i$ và $X \setminus U_i$ đóng và rời nhau. Lấy các vách ngăn $L_i$ giữa chúng có giao rỗng, và viết $X \setminus L_i = V_i \cup W_i$ với $V_i, W_i$ mở và rời nhau, $F_i \subseteq V_i$ và $X \setminus U_i \subseteq W_i$. Đặt
$$ C_i = X \setminus W_i \ (i \le n + 1), \qquad C_{n+2} = X \setminus (V_1 \cup \dots \cup V_{n+1}) . $$
Các tập này đóng. Với $i \le n + 1$, ta có $C_i \subseteq U_i$. Một điểm của $C_{n+2}$ không nằm trong $V_i$ nào, nên không nằm trong $F_i$ nào với $i \le n + 1$, nên nó nằm trong $F_{n+2} \subseteq U_{n+2}$. Các tập $C_i$ phủ $X$, vì một điểm nằm ngoài $C_{n+2}$ thì nằm trong một $V_i \subseteq C_i$ nào đó. Một điểm nằm trong mọi $C_i$ thì không nằm trong $W_i$ nào và không nằm trong $V_i$ nào, nên nó nằm trong mọi $L_i$; không có điểm như vậy. Theo @lem:covd-swelling, có các tập mở $G_i$ với $C_i \subseteq G_i \subseteq U_i$ và $\bigcap_i \overline{G_i} = \varnothing$. Chúng phủ $X$ và có giao rỗng, nên @lem:covd-n-plus-two cho $\dim X \le n$.
:::

Với $n = 0$, định lý nói rằng $\dim X \le 0$ khi và chỉ khi với mọi tập đóng rời nhau $A$ và $B$, tập rỗng là một vách ngăn. Nói cách khác, $A$ và $B$ nằm trong các tập mở rời nhau phủ $X$ (@exr:covd-zero-dim).

## Ánh xạ vào mặt cầu

Chỉ trong mục này, $I = [-1, 1]$. Ta lấy biên của khối lập phương $I^{n+1}$ làm mặt cầu $n$ chiều,
$$ S^n = \{ y \in I^{n+1} : \lVert y \rVert_\infty = 1 \} . $$
Ánh xạ $y \mapsto y / \lvert y \rvert$ là một phép đồng phôi từ tập này lên mặt cầu tròn của $\mathbb{R}^{n+1}$, với ánh xạ ngược $z \mapsto z / \lVert z \rVert_\infty$. Một ánh xạ vào $S^n$ là $n + 1$ tọa độ trong $I$, và tại mỗi điểm, một trong các tọa độ đó bằng $\pm 1$.

Với $c \in \mathbb{R}^{n+1}$ có $\lVert c \rVert_\infty < 1$ và với $z \ne 0$, đặt
$$ \mu_c(z) = \max_{i} \max \Big( \frac{z_i}{1 - c_i}, \frac{-z_i}{1 + c_i} \Big), \qquad \rho_c(y) = c + \frac{y - c}{\mu_c(y - c)} \quad (y \ne c) . $$
Có một $z_i \ne 0$, nên $\mu_c(z) > 0$, và $\mu_c$ liên tục. Mỗi tọa độ của $\rho_c(y)$ nằm trong $I$, và chỉ số tại đó đạt cực đại cho một tọa độ bằng $\pm 1$. Vậy $\rho_c \colon \mathbb{R}^{n+1} \setminus \{ c \} \to S^n$ liên tục: nó chiếu từ $c$ lên biên của khối lập phương. Nếu $y \in S^n$ thì $\mu_c(y - c) = 1$ và $\rho_c(y) = y$.

::: theorem thm:covd-spheres (Mở rộng các ánh xạ vào mặt cầu) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Cho $X$ là một không gian chuẩn tắc và $n \ge 0$. Khi đó $\dim X \le n$ khi và chỉ khi với mỗi tập đóng $A \subseteq X$, mỗi ánh xạ liên tục $f \colon A \to S^n$ mở rộng được thành một ánh xạ liên tục $F \colon X \to S^n$.
:::

Kế hoạch chứng minh: mở rộng $f$ vào khối lập phương bằng định lý Tietze, đẩy ánh xạ mở rộng ra khỏi một điểm $c$ gần tâm bằng @lem:covd-approx và @lem:covd-avoid, rồi chiếu từ $c$. Ngược lại, một ánh xạ mở rộng cho các vách ngăn là các tập không điểm của các tọa độ của nó.

::: proof
Cho $\dim X \le n$ và $f \colon A \to S^n$. Theo @thm:ury-tietze, áp dụng cho từng tọa độ, có một ánh xạ liên tục $G \colon X \to I^{n+1}$ mở rộng $f$. @lem:covd-approx với $\delta = \tfrac14$ cho một $g$ với $\lVert g - G \rVert_\infty < \tfrac14$ và $g(X)$ nằm trong hữu hạn không gian con afin có chiều không quá $n < n + 1$. Theo @lem:covd-avoid, có $c$ với $\lVert c \rVert_\infty < \tfrac14$ và $c \notin g(X)$. Tập đóng $A' = \{ x : \lVert G(x) \rVert_\infty \le \tfrac12 \}$ không gặp $A$, vì trên $A$ ta có $\lVert G \rVert_\infty = 1$. Theo @thm:ury-urysohn, có một ánh xạ liên tục $\lambda \colon X \to [0, 1]$ với $\lambda = 1$ trên $A$ và $\lambda = 0$ trên $A'$. Đặt $h = \lambda G + (1 - \lambda) g$.

Ánh xạ $h$ không nhận giá trị $c$. Trên $A'$, $h = g \ne c$. Ngoài $A'$, ta có $\lVert G(x) \rVert_\infty > \tfrac12$ và $\lVert h(x) - G(x) \rVert_\infty = (1 - \lambda(x)) \lVert g(x) - G(x) \rVert_\infty < \tfrac14$, nên $\lVert h(x) \rVert_\infty > \tfrac14 > \lVert c \rVert_\infty$. Trên $A$, $h = G = f$. Vậy $F = \rho_c \circ h$ liên tục, $F(X) \subseteq S^n$, và $F = \rho_c \circ f = f$ trên $A$.

Ngược lại, giả sử tính chất mở rộng đúng, và cho $(A_1, B_1), \dots, (A_{n+1}, B_{n+1})$ là các cặp tập đóng rời nhau. Theo @thm:ury-urysohn, có các ánh xạ liên tục $v_i \colon X \to [0, 1]$ với $v_i = 0$ trên $A_i$ và $v_i = 1$ trên $B_i$. Đặt $u_i = 2 v_i - 1$, một ánh xạ liên tục vào $I$ với $u_i = -1$ trên $A_i$ và $u_i = 1$ trên $B_i$. Trên tập đóng $A = \bigcup_i (A_i \cup B_i)$, ánh xạ $f = (u_1, \dots, u_{n+1})$ nhận giá trị trong $S^n$, vì mỗi điểm của $A$ nằm trong một $A_i \cup B_i$ nào đó, nơi $u_i = \pm 1$. Cho $F$ mở rộng $f$, và đặt $L_i = F_i^{-1}(0)$. Khi đó $X \setminus L_i$ là hợp của hai tập mở rời nhau $\{ F_i < 0 \} \supseteq A_i$ và $\{ F_i > 0 \} \supseteq B_i$, nên $L_i$ là một vách ngăn giữa $A_i$ và $B_i$. Một điểm nằm trong mọi $L_i$ sẽ có $F(x) = 0 \notin S^n$. Vậy các vách ngăn có giao rỗng, và @thm:covd-partitions cho $\dim X \le n$.
:::

::: figure fig:covd-spheres {fig=g27-covd-spheres width=0.9}
(a) Một đĩa $X$ và một tập đóng $A$ gồm hai cung trên biên của nó. Ánh xạ $A \to S^0$ bằng $-1$ trên một cung và bằng $1$ trên cung kia không mở rộng được lên $X$, vì $X$ liên thông. (b) Mặt cầu $S^1$, vẽ thành biên của hình vuông $[-1, 1]^2$, và phép chiếu xuyên tâm $\rho_c$. Ánh xạ này đưa mỗi điểm $y \ne c$ theo tia từ $c$ qua $y$ tới biên.
:::

::: example ex:covd-s0 (Một ánh xạ vào S⁰ không mở rộng được)
Mặt cầu $S^0$ là tập hai điểm $\{ -1, 1 \}$. Cho $X = I = [-1, 1]$, $A = \{ -1, 1 \}$ và $f(\pm 1) = \pm 1$. Một ánh xạ mở rộng $F \colon I \to \{ -1, 1 \}$ sẽ là một ánh xạ liên tục từ không gian liên thông $I$ lên một không gian rời rạc có hai điểm, và ánh xạ như vậy không tồn tại (@prop:tcon-clopen). Vậy $\dim [-1, 1] \ne 0$. @ex:covd-interval đã chỉ ra điều này bằng các phủ cho không gian đồng phôi $[0, 1]$. Cùng lập luận đó dùng được cho đĩa của @fig:covd-spheres (a) và hai cung của nó. Đĩa có chiều $2$, như chương về các không gian Euclid chứng minh, nên theo định lý, không phải mọi ánh xạ vào $S^1$ đều mở rộng được lên đĩa. Ánh xạ đồng nhất của cả đường tròn biên là một ánh xạ như vậy: một ánh xạ mở rộng của nó sẽ là một phép co rút từ đĩa lên đường tròn biên, và không có phép co rút như vậy (@cor:fgrp-no-retraction).
:::

::: check chk:covd-partitions
1. Cho $X = [0, 1]$, $A = \{ 0 \}$ và $B = \{ 1 \}$. Hãy nêu ba vách ngăn khác nhau giữa $A$ và $B$, trong đó có một vách ngăn không phải là một điểm đơn.
2. Vì sao $\rho_c$ giữ cố định mỗi điểm của $S^n$?
3. Trong chứng minh của @thm:covd-spheres, vì sao ta không lấy $F = \rho_c \circ g$?
:::
