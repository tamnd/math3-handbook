---
title: Tính compact địa phương
source: content/G1-topology/05-compact-spaces/05-tcpt-local.md
source_hash: "629c813a"
translator: agent
reviewed_by: ""
---

Đường thẳng $\mathbb{R}$ không compact, nhưng mỗi điểm của nó có lân cận compact $[x - 1, x + 1]$. Nhiều không gian của giải tích là compact theo nghĩa địa phương này.

::: definition def:tcpt-locally-compact (Không gian compact địa phương)
Một không gian tôpô $X$ là **compact địa phương** khi mỗi điểm $x$ của $X$ có một tập mở $U$ và một tập compact $K$ với $x \in U \subseteq K$.
:::

::: lean def:tcpt-locally-compact
:::

Mỗi không gian compact là compact địa phương, với $K = X$. Các không gian $\mathbb{R}^n$, mỗi không gian rời rạc, và mỗi tập con mở hay đóng của $\mathbb{R}^n$ cũng vậy. Không gian $\mathbb{Q}$ không compact địa phương. Giả sử $0 \in U \subseteq K$ với $U$ mở và $K$ compact. Khi đó $U$ chứa một tập $(-\varepsilon, \varepsilon) \cap \mathbb{Q}$. Lấy một số vô tỉ $\delta < \varepsilon$. Tập $[-\delta, \delta] \cap \mathbb{Q}$ đóng trong $\mathbb{Q}$ và nằm trong $K$, nên nó sẽ compact theo @thm:tcpt-closed-subset. Nhưng nó không compact: một dãy các điểm của nó tiến tới $\delta$ trong $\mathbb{R}$ không có dãy con nào hội tụ trong nó, trái với @thm:cpt-sequential-equivalence.

Một không gian Hausdorff compact địa phương mà không compact chỉ thiếu một chút. Ta thêm một điểm, gọi là $\infty$, và cho các lân cận của $\infty$ là phần bù của các tập compact.

::: definition def:tcpt-one-point (Compact hóa một điểm)
Cho $X$ là một không gian tôpô, và cho $\infty$ là một điểm không thuộc $X$. Trên $X^* = X \cup \{ \infty \}$, gọi một tập là mở khi nó là một tập mở của $X$, hoặc khi nó có dạng $X^* \setminus K$ với $K$ là một tập con đóng và compact của $X$. Không gian $X^*$ là **compact hóa một điểm** của $X$.
:::

::: lean def:tcpt-one-point
:::

::: theorem thm:tcpt-one-point (Compact hóa một điểm)
Cho $X$ là một không gian tôpô.

1. Các tập mở của @def:tcpt-one-point tạo thành một tôpô trên $X^*$. Không gian $X^*$ là compact, và $X$ là một không gian con mở của nó.
2. Nếu $X$ là một không gian Hausdorff compact địa phương thì $X^*$ là một không gian Hausdorff.
3. Cho $X$ là một không gian Hausdorff compact địa phương, cho $Y$ là một không gian Hausdorff compact, và cho $p \in Y$. Nếu $h \colon X \to Y \setminus \{ p \}$ là một phép đồng phôi thì $h$ cùng với $\infty \mapsto p$ cho một phép đồng phôi $X^* \to Y$.
:::

::: proof
1. Tập rỗng và $X^* = X^* \setminus \varnothing$ là mở. Với hai tập thuộc loại thứ hai, $(X^* \setminus K_1) \cap (X^* \setminus K_2) = X^* \setminus (K_1 \cup K_2)$, và một hợp hữu hạn các tập đóng và compact là đóng và compact. Với $U$ mở trong $X$ ta có $U \cap (X^* \setminus K) = U \setminus K$, tập này mở trong $X$. Với các hợp, một hợp các tập mở của $X$ là mở trong $X$. Một hợp các tập $X^* \setminus K_i$ là $X^* \setminus \bigcap_i K_i$, và $\bigcap_i K_i$ đóng trong mỗi $K_i$, nên compact theo @thm:tcpt-closed-subset. Cuối cùng $(X^* \setminus K) \cup U = X^* \setminus (K \setminus U)$, và $K \setminus U$ là đóng và compact. Một hợp các tập mở của cả hai loại quy về các trường hợp này. Các tập mở của $X^*$ nằm trong $X$ là các tập mở của $X$, nên $X$ là một không gian con mở. Cho một phủ mở của $X^*$, có một tập $X^* \setminus K$ của phủ chứa $\infty$, và thêm hữu hạn tập nữa là phủ được $K$.
2. Hai điểm của $X$ nằm trong hai tập mở rời nhau của $X$. Với $x \in X$ và $\infty$, lấy $U$ mở và $K$ compact với $x \in U \subseteq K$. Tập $K$ đóng theo @thm:tcpt-compact-closed, nên $U$ và $X^* \setminus K$ là hai tập mở rời nhau lần lượt chứa $x$ và $\infty$.
3. Cho $g \colon X^* \to Y$ là song ánh trong phát biểu. Một tập $V \subseteq Y$ với $p \notin V$ là mở trong $Y$ đúng khi nó mở trong $Y \setminus \{ p \}$, tức là đúng khi $g^{-1}(V)$ mở trong $X$. Cho $p \in V$, và cho $C = Y \setminus V$. Nếu $V$ mở thì $C$ đóng trong $Y$, nên nó compact, và $g^{-1}(C) = h^{-1}(C)$ là một tập con compact của $X$, đóng vì $X$ là một không gian Hausdorff. Nếu $g^{-1}(C)$ compact thì $C = h(g^{-1}(C))$ cũng vậy, và nó đóng trong không gian Hausdorff $Y$. Vậy $V$ mở đúng khi $g^{-1}(V) = X^* \setminus g^{-1}(C)$ mở, và $g$ là một phép đồng phôi.
:::

::: lean thm:tcpt-one-point
:::

Khi $X$ compact, tập $X^* \setminus X = \{ \infty \}$ là mở, và $\infty$ là một điểm cô lập. Vì vậy cách dựng này chỉ đáng quan tâm với các không gian không compact. Khi đó $X$ trù mật trong $X^*$, vì mỗi tập mở chứa $\infty$ đều giao với $X$.

::: proposition prop:tcpt-sphere (Mặt cầu)
Với $n \ge 1$, compact hóa một điểm của $\mathbb{R}^n$ đồng phôi với mặt cầu $S^n = \{ (u, v) \in \mathbb{R}^n \times \mathbb{R} : |u|^2 + v^2 = 1 \}$.
:::

::: proof
Cho $N = (0, 1)$ là cực bắc. Ánh xạ $\sigma(u, v) = u / (1 - v)$ từ $S^n \setminus \{ N \}$ vào $\mathbb{R}^n$ là liên tục. Như trong @prop:tmap-stereographic, nơi xét trường hợp $n = 1$, một phép tính trực tiếp cho thấy nó là một song ánh, với ánh xạ ngược liên tục
$$ \tau(t) = \Big( \frac{2 t}{|t|^2 + 1}, \frac{|t|^2 - 1}{|t|^2 + 1} \Big) . $$
Mặt cầu đóng và bị chặn trong $\mathbb{R}^{n + 1}$, nên nó compact và Hausdorff. Phần 3 của @thm:tcpt-one-point áp dụng được cho $\tau$.
:::

::: lean prop:tcpt-sphere
:::

@fig:tcpt-sphere vẽ ánh xạ này khi $n = 2$. Các điểm của mặt phẳng ở xa $0$ đi tới các điểm của mặt cầu ở gần $N$, nên điểm ở vô cùng đi tới $N$. Khi $n = 2$, đây là mặt cầu Riemann của giải tích phức.

::: figure fig:tcpt-sphere {fig=g1-tcpt-sphere width=0.8}
Phép chiếu nổi từ cực bắc $N$. Đường thẳng đi qua $N$ và một điểm $t$ của mặt phẳng cắt mặt cầu tại thêm một điểm $\tau(t)$. Các đường tròn bán kính $1/2$, $1$ và $2$ tâm $0$ đi tới các đường tròn trên mặt cầu ngày càng gần $N$.
:::

Ví dụ thứ hai là $\mathbb{N}$ với tôpô rời rạc. Các tập compact của nó là các tập hữu hạn, nên các tập mở chứa $\infty$ là các tập chứa $\infty$ và mọi số trừ hữu hạn số. Không gian con $L = \{ 1/n : n \ge 1 \} \cup \{ 0 \}$ của $\mathbb{R}$ là compact và Hausdorff, và $n \mapsto 1/(n + 1)$ là một phép đồng phôi từ $\mathbb{N}$ lên $L \setminus \{ 0 \}$. Theo phần 3 của định lý, $\mathbb{N}^*$ đồng phôi với $L$, như @fig:tcpt-onepoint-n cho thấy.

::: figure fig:tcpt-onepoint-n {fig=g1-tcpt-onepoint-n width=0.9}
Trên: không gian rời rạc $\mathbb{N}$, với điểm $\infty$ thêm vào ở bên phải. Dưới: không gian con $\{ 1/n \} \cup \{ 0 \}$ của $\mathbb{R}$. Ánh xạ $n \mapsto 1/(n + 1)$ và $\infty \mapsto 0$ là một phép đồng phôi; một tập mở chứa $\infty$ chứa mọi điểm trừ hữu hạn điểm.
:::

::: check chk:tcpt-local
1. Tập $[0, 1) \cup \{ 2 \}$, với tư cách là không gian con của $\mathbb{R}$, có compact địa phương không?
2. Mô tả compact hóa một điểm của $[0, 1)$.
3. Chứng minh trực tiếp từ @def:tcpt-one-point rằng $\mathbb{N}^*$ là một không gian Hausdorff.
:::
