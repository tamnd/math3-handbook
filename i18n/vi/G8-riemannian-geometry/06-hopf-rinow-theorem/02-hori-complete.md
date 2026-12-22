---
title: "Đa tạp đầy đủ"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/02-hori-complete.md
source_hash: "8a118ada"
translator: agent
reviewed_by: ""
---

Với $v \in T_pM$, gọi $\gamma_v$ là đường trắc địa với $\gamma_v'(0) = v$ trên khoảng lớn nhất của nó (@thm:rgeo-geodesic-flow).

::: definition def:hori-complete (Đa tạp đầy đủ trắc địa)
Một **đa tạp đầy đủ trắc địa** là một đa tạp Riemann $M$ mà mỗi đường trắc địa trên đó xác định với mọi thời gian. Nói cách khác, với mỗi $v \in TM$, đường cong $\gamma_v$ xác định trên $\mathbb{R}$. Khi đó ta cũng nói rằng $M$, hoặc mêtric của nó, là đầy đủ.
:::

Điều này tương đương với việc $\exp_p$ xác định trên cả $T_pM$ với mỗi $p \in M$. Ta không đòi hỏi $M$ liên thông. Đa tạp này đầy đủ khi và chỉ khi mỗi thành phần của nó đầy đủ.

Các không gian $\mathbb{R}^n$, $S^n$ và $\mathbb{H}^n$ là đầy đủ, vì @prop:rgeo-model-geodesics cho mọi đường trắc địa của chúng. Mỗi đa tạp Riemann compact là đầy đủ theo @thm:rgeo-geodesic-flow.

Từ “đầy đủ” nói về mêtric chứ không nói về đa tạp.

::: example ex:hori-powers (Các mêtric với một lũy thừa của $y$)
Trên $H = \{(x, y) \in \mathbb{R}^2 : y > 0\}$, lấy $g_a = (dx^2 + dy^2)/y^{2a}$ với $a \in \mathbb{R}$. Ta khẳng định rằng $g_a$ đầy đủ khi và chỉ khi $a = 1$.

Với $a = 1$, đây là mặt phẳng hyperbolic, vốn đầy đủ. Cho $a \ne 1$. Phép phản xạ $x \mapsto 2x_0 - x$ là một phép đẳng cự, và nó cố định đường thẳng $x = x_0$. Theo @prop:rgeo-fixed-set, đường thẳng này là một đường trắc địa khi tham số của nó có tốc độ không đổi. Độ dài của nó từ độ cao $y_1$ đến $y_2 > y_1$ là
$$ \int_{y_1}^{y_2} \frac{dy}{y^a} = \frac{y_2^{1 - a} - y_1^{1 - a}}{1 - a} . $$ {#eq:hori-power-length}
Nếu $a < 1$, độ dài này có giới hạn hữu hạn khi $y_1 \to 0$. Đường trắc địa có tốc độ đơn vị đi xuống sẽ đến biên $y = 0$ sau một thời gian hữu hạn và dừng lại ở đó. Nếu $a > 1$, có một giới hạn hữu hạn khi $y_2 \to \infty$, và đường trắc địa đi lên dừng lại sau một thời gian hữu hạn. Trong cả hai trường hợp, $g_a$ không đầy đủ.

Với $a = 1$, độ dài là $\log(y_2/y_1)$, và cả hai giới hạn đều vô hạn.
:::

Ví dụ tiếp theo là một mặt nón. Theo @ex:rmet-cone, mêtric $dr^2 + a^2 r^2 \, d\theta^2$ với $0 < a < 1$ và $r > 0$ là mêtric phẳng của một mặt nón trong $\mathbb{R}^3$ bỏ đi đỉnh. Các đường sinh của mặt nón là đường trắc địa, và chúng đến đỉnh sau một thời gian hữu hạn.

Mặt phẳng bỏ đi một điểm là một tập con mở của mặt phẳng. Bạn có thể nghĩ rằng mỗi đa tạp không đầy đủ là một phần của một đa tạp lớn hơn. Mặt nón cho thấy điều này sai.

::: proposition prop:hori-extension (Đa tạp đầy đủ và đa tạp lớn hơn)
1. Cho $M$ đầy đủ và khác rỗng. Khi đó $M$ không đẳng cự với một tập con mở $U \ne N$ nào của một đa tạp Riemann liên thông $N$.
2. Mặt nón bỏ đi đỉnh, với $0 < a < 1$, cũng không đẳng cự với một tập con như vậy, mặc dù nó không đầy đủ.
:::

::: proof
Với phần 1, giả sử $M = U$ mở trong $N$ và $U \ne N$. Vì $N$ liên thông nên có một điểm $q \in N \setminus U$ nằm trong bao đóng của $U$. Theo @lem:rgeo-uniformly-normal, có một điểm $x \in U$ gần $q$ và một đường trắc địa $c \colon [0, 1] \to N$ từ $x$ đến $q$. Trong $M$, đường trắc địa với vận tốc $c'(0)$ xác định với mọi thời gian. Do tính duy nhất, nó trùng với $c$, nên $c(1) = q \in U$. Đây là một mâu thuẫn.

Với phần 2, gọi $M$ là mặt nón, mở trong một đa tạp liên thông $N \ne M$. Như trước, có một đường trắc địa $c \colon [0, 1] \to N$ từ một điểm của $M$ đến một điểm ngoài $M$. Gọi $t_1$ là thời điểm đầu tiên với $q = c(t_1) \notin M$. Trên $[0, t_1)$, đường cong có độ dài hữu hạn, và $|dr(c')| \le |c'|$. Vậy $r(c(t))$ có một giới hạn $r_1 \ge 0$ khi $t \to t_1$. Nếu $r_1 > 0$, thì $c(t)$ nằm mãi trong một tập compact $\{r_1/2 \le r \le 2r_1\}$ của $M$, nên $q \in M$, mâu thuẫn. Vậy $r_1 = 0$.

Đường tròn qua $c(t)$ quanh đỉnh có độ dài $2\pi a \, r(c(t)) \to 0$. Vậy khi $t \to t_1$, các vòng kín này nằm trong một bản đồ của $N$ quanh $q$, và độ dài của chúng tiến đến $0$. Phương trình của phép vận chuyển song song trong bản đồ này cho thấy phép vận chuyển quanh các vòng kín tiến đến ánh xạ đồng nhất. Nhưng trên mặt nón, phép vận chuyển quanh mỗi đường tròn là một phép quay góc $2\pi a$, như @fig:lcc-cone cho thấy với $a = \frac{1}{2}$. Phép quay này không phụ thuộc vào $r$, và nó không phải là ánh xạ đồng nhất khi $0 < a < 1$. Đây là một mâu thuẫn.
:::

::: check chk:hori-complete
1. Đĩa mở với mêtric của mặt phẳng có đầy đủ không? Với mêtric của mô hình đĩa của $\mathbb{H}^2$ thì nó có đầy đủ không?
2. Với những $a$ nào thì mêtric $dr^2 + a^2 r^2 \, d\theta^2$ trên $r > 0$ cho một mặt đẳng cự với một tập con mở thực sự của mặt phẳng?
3. Cho $M$ đầy đủ, và bỏ một điểm khỏi $M$. Phần còn lại có thể đầy đủ với cùng mêtric đó không?
:::
