---
title: "Lời giải"
source: content/G26-convex-geometry/01-helly/solutions.md
source_hash: "f0f11202"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cvxh-opening

1. Đầu mút trái lớn nhất là $4$, và đầu mút phải nhỏ nhất là $4.5$. Phần chung của cả năm khoảng là $[4, 4.5]$.
2. Một điểm nằm trong cả hai khoảng khi và chỉ khi $\max(a, c) < x < \min(b, d)$. Vậy phần chung là khoảng mở $(\max(a, c), \min(b, d))$. Khoảng này khác rỗng vì hai khoảng cắt nhau. Chứng minh sai ngay ở bước đầu tiên: đầu mút trái lớn nhất $\max(a, c)$ không nằm trong các khoảng mở.
3. Lấy $x \ge 0$, $y \ge 0$ và $x + y \le -1$. Các điểm $(0, 0)$, $(0, -1)$ và $(-1, 0)$ cho thấy hai tập bất kỳ cắt nhau. Nếu $x \ge 0$ và $y \ge 0$ thì $x + y \ge 0 > -1$, nên ba tập không có điểm chung.
:::

::: answer chk:cvxh-hulls

1. $(2, 1) = \frac12 (4, 0) + \frac14 (0, 4) + \frac14 (0, 0)$, và $\frac12 + \frac14 + \frac14 = 1$.
2. Không. Các số $1, -2, 1$ cho $(0, 0) - 2(1, 1) + (2, 2) = 0$ và $1 - 2 + 1 = 0$. Bao lồi là đoạn thẳng từ $(0, 0)$ đến $(2, 2)$, có số chiều $1$.
3. Tập $\Delta$ nằm trong mặt phẳng $x_1 + x_2 + x_3 = 1$, nên $\operatorname{int}\Delta = \varnothing$. Bao afin là mặt phẳng này, và $\operatorname{relint}\Delta$ là tập các điểm $\lambda_1 e_1 + \lambda_2 e_2 + \lambda_3 e_3$ với mọi $\lambda_i > 0$ và $\lambda_1 + \lambda_2 + \lambda_3 = 1$.
:::

::: answer chk:cvxh-caratheodory

1. Hệ thức là $(0, 0) - (2, 0) - (0, 2) + (2, 2) = 0$. Trừ $t$ lần hệ thức này khỏi các trọng số $\frac14, \frac14, \frac14, \frac14$. Các trọng số $\frac14 - t$ tại $(0, 0)$ và $(2, 2)$ bằng $0$ trước tiên, tại $t = \frac14$. Vậy $(1, 1) = \frac12 (2, 0) + \frac12 (0, 2)$.
2. Ba đoạn thẳng nằm trên các đường thẳng $x = 0$, $y = 0$ và $x + y = 1$. Điểm đã cho có $x = y = \frac13 \ne 0$ và $x + y = \frac23 \ne 1$.
3. Bao lồi là dải $0 \le y \le 1$: một điểm $(x, y)$ của dải là $(1 - y)(x, 0) + y(x, 1)$, và dải là tập lồi. Bao lồi này là tập đóng.
:::

::: answer chk:cvxh-radon-helly

1. Hệ thức $3 \cdot 0 - 5 \cdot 2 + 2 \cdot 5 = 0$ có $3 - 5 + 2 = 0$. Phân hoạch là $\{0, 5\}$ và $\{2\}$, và điểm Radon là $(3 \cdot 0 + 2 \cdot 5)/5 = 2$.
2. Trong mặt phẳng, định lý đòi hỏi ba tập bất kỳ cắt nhau. Với ba tập, đó là cả họ, và ba cạnh không có điểm chung. Vậy giả thiết không thỏa mãn.
3. Các nửa đường thẳng là tập đóng và lồi, và hữu hạn nửa đường thẳng bất kỳ trong số đó có điểm chung, nhưng không nửa đường thẳng nào là tập compact.
:::

::: answer chk:cvxh-uses

1. Độ sâu là $1$. Mỗi nửa mặt phẳng đóng chứa $(2, 2)$ đều chứa đỉnh này, và nửa mặt phẳng $x + y \ge 4$ không chứa đỉnh nào khác.
2. Với $D = 2$ và $n = 2$, bán kính là $2\sqrt{2/6} = 2/\sqrt{3} \approx 1.1547$.
3. Một đường thẳng thẳng đứng cắt nhiều nhất một trong các đoạn thẳng. Một đường thẳng $y = mx + h$ cắt hai đoạn thẳng đầu tiên thì có $0 \le h \le 1$ và $0 \le m + h \le 1$. Tại $x = 2$, độ cao của nó là $2(m + h) - h \le 2 < 5$.
:::

::: answer chk:cvxh-separation

1. Các điểm gần nhất là $(1, 0.5)$ và $(1, 1)$. Với điểm thứ hai, $\langle (2, 3) - (1, 1), y - (1, 1) \rangle = (y_1 - 1) + 2(y_2 - 1) \le 0$ trên hình vuông, nên có thể áp dụng @prop:cvxh-nearest.
2. Trên hình tròn, $x + y$ có giá trị lớn nhất là $\sqrt{2}$, và tại $(2, 2)$ nó bằng $4$. Vậy đường thẳng tách ngặt khi và chỉ khi $\sqrt{2} < c < 4$.
3. Không. Các phần trong tương đối $(0, 2) \times \{0\}$ và $(1, 3) \times \{0\}$ cắt nhau, nên chiều đảo trong @thm:cvxh-separation loại trừ một sự tách thực sự.
:::

::: answer chk:cvxh-extreme

1. Cho nửa mặt phẳng là $\{\langle u, x \rangle \ge c\}$ với $u \ne 0$, và lấy $v \ne 0$ với $\langle u, v \rangle = 0$. Với mỗi điểm $x$ của nửa mặt phẳng, các điểm $x \pm v$ cũng nằm trong nó, và $x$ là trung điểm của chúng.
2. Các giá trị tại các đỉnh là $0$, $2 - 3 = -1$ và $1 + 3 = 4$. Theo @cor:cvxh-linear-max, giá trị lớn nhất là $4$, đạt tại $(1, -1)$.
3. Gốc tọa độ là $\frac12 (0, 0, 1) + \frac12 (0, 0, -1)$.
:::

::: answer chk:cvxh-tverberg

1. Lấy $\{1, 5\}$, $\{2, 4\}$ và $\{3\}$. Cả ba bao lồi đều chứa $3$.
2. Các cặp $\{-2, 3\}$ và $\{1, -1\}$ có $0$ trong bao lồi của chúng, còn các cặp $\{-2, -1\}$ và $\{1, 3\}$ thì không.
3. Số $s$ là tổng trọng số của mỗi phần. Vì $s > 0$, mỗi phần có một điểm, và ta có thể chia cho $s$ để được một tổ hợp lồi cho mỗi phần.
:::

## Bài tập

::: solution exr:cvxh-five-hulls

1. Đoạn thẳng từ $(0, 0)$ đến $(2, 1)$, vì một đoạn thẳng là tập lồi.
2. Hình tròn đơn vị đóng. Nó là tập lồi theo bất đẳng thức tam giác. Một điểm $x$ với $0 < |x| \le 1$ là $\frac{1 + |x|}{2} \frac{x}{|x|} + \frac{1 - |x|}{2} \frac{-x}{|x|}$, và $0$ là trung điểm của $(1, 0)$ và $(-1, 0)$.
3. Đoạn thẳng từ $(0, 0)$ đến $(2, 0)$.
4. Tập $\{y \ge x^2\}$. Nó là tập lồi, vì $x^2$ là một hàm lồi. Nếu $y > x^2$, đặt $d = \sqrt{y - x^2}$. Khi đó $(x, y)$ là trung điểm của $(x - d, (x - d)^2)$ và $(x + d, (x + d)^2)$.
5. Cả mặt phẳng, vì $(a, b) = \frac12 (2a, 0) + \frac12 (0, 2b)$.
:::

::: solution exr:cvxh-relint
Một đoạn thẳng $[p, q]$ với $p \ne q$ có bao afin là đường thẳng $pq$. Phần trong tương đối của nó là đoạn thẳng mở, và phần trong của nó trong $\mathbb{R}^2$ là tập rỗng. Một hình tròn đóng nằm trong một mặt phẳng của $\mathbb{R}^3$ có bao afin là mặt phẳng này. Phần trong tương đối của nó là hình tròn mở trong mặt phẳng đó, và phần trong của nó trong $\mathbb{R}^3$ là tập rỗng. Một điểm $\{p\}$ là bao afin của chính nó và là phần trong tương đối của chính nó. Phần trong của nó là tập rỗng khi $n \ge 1$, và bằng $\{p\} = \mathbb{R}^0$ khi $n = 0$.
:::

::: solution exr:cvxh-radon-four
Hệ thức $2(0, 0) + (4, 0) + (0, 4) - 4(1, 1) = 0$ có $2 + 1 + 1 - 4 = 0$. Các hệ số dương cho phần $\{(0, 0), (4, 0), (0, 4)\}$, và hệ số âm cho phần $\{(1, 1)\}$. Chia cho $4$: $(1, 1) = \frac12 (0, 0) + \frac14 (4, 0) + \frac14 (0, 4)$. Điểm Radon là $(1, 1)$, nằm trong tam giác. Chương trình in ra `[3] [0 1 2] (1, 1)`, với các chỉ số đếm từ $0$. Đó là cùng một phân hoạch.
:::

::: solution exr:cvxh-closed-plus-compact
Tập này là tập lồi, vì $(1 - t)(a + b) + t(a' + b') = ((1 - t)a + ta') + ((1 - t)b + tb')$. Cho $a_k + b_k \to z$ với $a_k \in A$ và $b_k \in B$. Theo @def:compact-rn, một dãy con của $(b_k)$ tiến tới một điểm $b \in B$. Dọc theo dãy con đó, $a_k \to z - b$, và $z - b \in A$ vì $A$ là tập đóng. Vậy $z = (z - b) + b \in A + B$.

Với ví dụ, $xy \ge 1$ và $x > 0$ cho $y > 0$. Ngược lại, một điểm $(s, y)$ với $y > 0$ là $(1/y, y) + (s - 1/y, 0)$. Vậy tổng là nửa mặt phẳng mở $y > 0$. Nó không phải là tập đóng, vì $(0, 1/k) \to (0, 0)$.
:::

::: solution exr:cvxh-intervals
Với mỗi cặp $i \ne j$, chọn một điểm $x_{ij} = x_{ji}$ trong $I_i \cap I_j$. Gọi $J_i$ là khoảng đóng từ điểm nhỏ nhất đến điểm lớn nhất trong các điểm $x_{ij}$ với $j \ne i$. Vì $I_i$ là tập lồi nên $J_i \subseteq I_i$. Các khoảng $J_i$ và $J_j$ đều chứa $x_{ij}$, nên hai khoảng bất kỳ trong số đó cắt nhau. Theo @prop:cvxh-intervals, chúng có một điểm chung, và điểm này nằm trong mọi $I_i$.

Các khoảng $(0, 1/k]$ với $k = 1, 2, \dots$ lồng nhau, nên hữu hạn khoảng bất kỳ trong số đó có điểm chung. Một điểm chung $x$ sẽ có $0 < x \le 1/k$ với mọi $k$, và điều đó không thể xảy ra.
:::

::: solution exr:cvxh-ten-points
Chương trình in ra `(71/15, 71/15) 4`: điểm $q = (\frac{71}{15}, \frac{71}{15})$ có độ sâu $4$. Bằng tay, ta tìm bốn tập rời nhau gồm các điểm đã cho sao cho bao lồi của mỗi tập chứa $q$.

1. $q = \frac{71}{120} x_{10}$ nằm trên đoạn thẳng từ $x_1 = (0, 0)$ đến $x_{10} = (8, 8)$.
2. $q = \frac{7}{15} x_2 + \frac{8}{15} x_5$, vì $7 \cdot 9 + 8 \cdot 1 = 71$ và $7 \cdot 1 + 8 \cdot 8 = 71$.
3. Trung điểm của $x_3$ và $x_4$ là $(8, 8)$, và $x_6 = (3, 3)$. Đoạn thẳng nối hai điểm này nằm trong tam giác $x_3 x_4 x_6$ và chứa $q$, vì $3 \le \frac{71}{15} \le 8$.
4. Trung điểm của $x_7$ và $x_9$ là $(4.5, 4.5)$, và trung điểm của $x_7$ và $x_8$ là $(5.5, 5.5)$. Đoạn thẳng nối hai điểm này nằm trong tam giác $x_7 x_8 x_9$ và chứa $q$, vì $4.5 \le \frac{71}{15} \le 5.5$.

Cho $H$ là một nửa mặt phẳng đóng với $q \in H$. Nếu $H$ không chứa điểm nào của một trong bốn tập, thì nửa mặt phẳng mở bên ngoài $H$ sẽ chứa bao lồi của tập đó, và do đó chứa $q$. Vậy $H$ chứa ít nhất $4$ điểm, và $q$ có độ sâu ít nhất là $4$, đúng như chương trình cho biết. Đây là cận $\lceil 10/3 \rceil = 4$ của @thm:cvxh-centerpoint, và bốn tập tạo thành một phân hoạch Tverberg với $r = 4$, như trong @thm:cvxh-tverberg với $N = 3 \cdot 3 + 1 = 10$.
:::

::: solution exr:cvxh-translates
Nếu $K = \varnothing$ thì mọi $v$ đều thỏa mãn. Trong trường hợp còn lại, đặt $D_i = \{v : v + K \subseteq C_i\}$. Tập này là tập lồi. Thật vậy, nếu $v, w \in D_i$, $k \in K$ và $0 \le t \le 1$, thì $(1 - t)v + tw + k = (1 - t)(v + k) + t(w + k) \in C_i$. Giả thiết nói rằng mỗi $n + 1$ tập trong số các tập $D_i$ có điểm chung. Theo @thm:cvxh-helly, có một vectơ $v$ nằm trong tất cả các tập đó, và $v + K$ nằm trong mọi $C_i$.
:::

::: solution exr:cvxh-no-interior
Cho $C \subseteq \mathbb{R}^2$ là tập lồi với $\operatorname{int} C = \varnothing$. Giả sử $C$ có ba điểm không cùng nằm trên một đường thẳng. Tam giác $T$ của ba điểm đó nằm trong $C$, và $\operatorname{aff} T = \mathbb{R}^2$. Theo @prop:cvxh-relative-interior, tập $\operatorname{relint} T = \operatorname{int} T$ khác rỗng, và $\operatorname{int} T \subseteq \operatorname{int} C$. Điều này mâu thuẫn. Vậy nếu $C$ có hai điểm $p \ne q$ thì mọi điểm của $C$ nằm trên đường thẳng $pq$, và nếu $C$ có ít điểm hơn thì $C$ nằm trên mỗi đường thẳng đi qua điểm của nó.
:::

::: solution exr:cvxh-prescribed
Viết $x = \lambda_0 a + \sum_{i = 1}^{m} \lambda_i a_i$ với $a_i \in A$, mọi $\lambda_i \ge 0$, $\sum_{i = 0}^{m} \lambda_i = 1$, trong đó cho phép $\lambda_0 = 0$. Chọn một cách viết như vậy với $m$ nhỏ nhất, và giả sử $m \ge n + 1$. Khi đó mọi $\lambda_i > 0$ với $i \ge 1$. Theo @lem:cvxh-affine-relation, $m + 1 \ge n + 2$ điểm $a, a_1, \dots, a_m$ có một hệ thức afin $(\mu_0, \dots, \mu_m) \ne 0$. Đổi dấu hệ thức nếu cần để có $\mu_0 \le 0$. Vì $\sum_i \mu_i = 0$ và không phải mọi $\mu_i$ đều bằng $0$, có một $\mu_i$ với $i \ge 1$ là số dương. Gọi $t$ là tỉ số $\lambda_i/\mu_i$ nhỏ nhất trên các $i \ge 1$ có $\mu_i > 0$. Các trọng số $\lambda_i - t\mu_i$ lại cho $x$. Các trọng số này không âm, trọng số $\lambda_0 - t\mu_0 \ge \lambda_0$ vẫn ở tại $a$, và có một trọng số với $i \ge 1$ bằng $0$. Điều này mâu thuẫn với cách chọn $m$. Vậy $m \le n$.
:::

::: solution exr:cvxh-lean-radon
Khai triển: $(c - b)a - (c - a)b + (b - a)c = ca - ab - cb + ab + bc - ac = 0$, và $(c - b) - (c - a) + (b - a) = 0$. Nếu $a < c$, các hệ số $c - b \ge 0$ tại $a$ và $b - a \ge 0$ tại $c$ là phía dương, và $-(c - a) < 0$ tại $b$ là phía âm. Vậy phân hoạch là $\{a, c\}$ và $\{b\}$, với điểm Radon
$$b = \frac{c - b}{c - a}\, a + \frac{b - a}{c - a}\, c.$$
Nếu $a = c$, ba điểm bằng nhau, và phân hoạch này cũng thỏa mãn. Trong Lean, bao lồi của hai điểm là một đoạn thẳng, và trên đường thẳng thực, một đoạn thẳng là một khoảng đóng.

```lean
theorem radon_line (a b c : ℝ) (h1 : a ≤ b) (h2 : b ≤ c) :
    b ∈ convexHull ℝ ({a, c} : Set ℝ) := by
  rw [convexHull_pair, segment_eq_Icc (h1.trans h2)]
  exact ⟨h1, h2⟩

theorem radon_line_relation (a b c : ℝ) :
    (c - b) * a - (c - a) * b + (b - a) * c = 0 ∧ (c - b) - (c - a) + (b - a) = 0 := by
  constructor <;> ring
```
:::

::: solution exr:cvxh-unique-coordinates
Cho $\sum_i \lambda_i v_i = \sum_i \mu_i v_i$ với $\sum_i \lambda_i = \sum_i \mu_i = 1$. Khi đó $\sum_i (\lambda_i - \mu_i)v_i = 0$ và $\sum_i (\lambda_i - \mu_i) = 0$. Đây là một hệ thức afin của các điểm $v_i$, nên mọi $\lambda_i - \mu_i$ đều bằng $0$.
:::

::: solution exr:cvxh-exposed
Cho $H = \{\langle u, x \rangle = c\}$ với $\langle u, y \rangle \ge c$ trên $C$ và $C \cap H = \{x\}$. Nếu $x = (1 - t)y + tz$ với $y, z \in C$ và $0 < t < 1$, thì như trong @sec:cvxh-extreme, cả $y$ và $z$ đều nằm trong $C \cap H$, nên $y = z = x$. Vậy $x$ là điểm cực biên.

Cho $K = \operatorname{conv} P$ với $P$ hữu hạn, và cho $x \in \operatorname{ext} K$. Theo @sec:cvxh-extreme, $x \in P$. Nếu $P = \{x\}$ thì mỗi siêu phẳng đi qua $x$ đều làm lộ $x$. Trong trường hợp còn lại, đặt $Q = P \setminus \{x\}$. Nếu $x \in \operatorname{conv} Q$ thì $x$ là một điểm cực biên của $\operatorname{conv} Q$, nên $x \in Q$, điều này sai. Vậy $x \notin \operatorname{conv} Q$, và bao lồi này là tập compact theo @cor:cvxh-hull-compact. Phần 1 của @thm:cvxh-separation cho $u$ và $c$ với $\langle u, x \rangle > c > \langle u, y \rangle$ với mọi $y \in \operatorname{conv} Q$. Một điểm của $K$ có dạng $\lambda x + (1 - \lambda)y$ với $y \in \operatorname{conv} Q$. Giá trị của $\langle u, \cdot \rangle$ tại điểm đó nhỏ hơn $\langle u, x \rangle$, trừ khi $\lambda = 1$. Vậy siêu phẳng $\langle u, \cdot \rangle = \langle u, x \rangle$ tựa vào $K$ và chỉ cắt $K$ tại $x$.

Cho $K$ là bao lồi của hai hình tròn $D_\pm$ có tâm $(\pm 1, 0)$, và $x = (1, 1)$. Mọi điểm của hai hình tròn có $y \le 1$, và chỉ có $(\pm 1, 1)$ là có $y = 1$. Một điểm của $K$ là một tổ hợp lồi của các điểm của hai hình tròn, và nó có $y = 1$ chỉ khi mọi điểm có trọng số dương đều có $y = 1$. Vậy $K \cap \{y = 1\}$ là đoạn thẳng từ $(-1, 1)$ đến $(1, 1)$. Nếu $x = (1 - t)p + tq$ với $p, q \in K$ và $0 < t < 1$, thì $p$ và $q$ nằm trên đoạn thẳng này, và $x$ là đầu mút của nó, nên $p = q = x$. Do đó $x$ là điểm cực biên. Một siêu phẳng $\langle u, \cdot \rangle = \langle u, x \rangle$ tựa vào $K$ tại $x$ cũng tựa vào $D_+$ tại $x$. Trên $D_+$, hàm $\langle u, \cdot \rangle$ chỉ đạt giá trị lớn nhất tại $(1, 0) + u/|u|$, nên $u/|u| = (0, 1)$. Đường thẳng tựa duy nhất tại $x$ là $y = 1$, và nó cắt $K$ theo một đoạn thẳng. Vậy $x$ không phải là điểm lộ.
:::

::: solution exr:cvxh-hexagon
Bao đóng của $A$ có cùng đường kính, và nó là tập compact theo @thm:heine-borel, nên ta lấy $A$ là tập compact. Với một vectơ đơn vị $u$, gọi $M(u)$ và $m(u)$ là giá trị lớn nhất và giá trị nhỏ nhất của $\langle u, a \rangle$ trên $A$, và $c(u) = (M(u) + m(u))/2$. Với $a, b \in A$ ta có $\langle u, a - b \rangle \le |a - b| \le 1$, nên $M(u) - m(u) \le 1$ và
$$A \subseteq S(u) = \{x : \lvert \langle u, x \rangle - c(u) \rvert \le \tfrac12\}.$$
Gọi $R$ là chuẩn lớn nhất trên $A$. Khi đó $\langle u, a \rangle \le \langle v, a \rangle + R|u - v|$, nên $\lvert M(u) - M(v) \rvert \le R|u - v|$, và điều tương tự đúng với $m$. Vậy $c$ liên tục. Ngoài ra $M(-u) = -m(u)$, nên $c(-u) = -c(u)$.

Đặt $u(\theta) = (\cos\theta, \sin\theta)$. Các công thức cộng cho $u(\theta + \frac{\pi}{3}) = u(\theta) + u(\theta + \frac{2\pi}{3})$. Đặt
$$g(\theta) = c(u(\theta)) - c(u(\theta + \tfrac{\pi}{3})) + c(u(\theta + \tfrac{2\pi}{3})).$$
Vì $u(\theta + \pi) = -u(\theta)$, ta được $g(\theta + \frac{\pi}{3}) = c(u(\theta + \frac{\pi}{3})) - c(u(\theta + \frac{2\pi}{3})) - c(u(\theta)) = -g(\theta)$. Hàm liên tục $g$ nhận các giá trị $g(0)$ và $-g(0)$ tại hai đầu mút của $[0, \frac{\pi}{3}]$. Theo @thm:intermediate-value, có $\theta$ với $g(\theta) = 0$.

Cố định $\theta$ này, và gọi $u_0, u_1, u_2$ là $u(\theta)$, $u(\theta + \frac{\pi}{3})$, $u(\theta + \frac{2\pi}{3})$, với các số $c_0, c_1, c_2$ tương ứng. Các vectơ $u_0$ và $u_2$ độc lập tuyến tính, nên các đường thẳng $\langle u_0, x \rangle = c_0$ và $\langle u_2, x \rangle = c_2$ cắt nhau tại đúng một điểm $p$. Khi đó $\langle u_1, p \rangle = c_0 + c_2 = c_1$, vì $g(\theta) = 0$. Vậy
$$A \subseteq p + \{x : \lvert \langle u_k, x \rangle \rvert \le \tfrac12 \text{ với } k = 0, 1, 2\}.$$
Sáu đường thẳng $\langle \pm u_k, x \rangle = \frac12$ tiếp xúc với đường tròn bán kính $\frac12$ tâm $0$ tại các điểm $\pm\frac12 u_k$, và các điểm này cách nhau $60$ độ. Vậy tập trên là lục giác đều có bán kính đường tròn nội tiếp $\frac12$, và các cạnh đối cách nhau một khoảng $1$.

Bán kính đường tròn ngoại tiếp của lục giác này là $\frac12/\cos 30^\circ = 1/\sqrt{3} \approx 0.5774$. Đây là bán kính của @thm:cvxh-jung với $n = 2$ và $D = 1$, nên lục giác cho một chứng minh thứ hai của định lý Jung trong mặt phẳng.
:::

::: solution exr:cvxh-arcs
Đặt $e(\varphi) = (\cos\varphi, \sin\varphi)$. Một cung đóng có độ dài $\ell$ với $0 \le \ell < 2\pi$ là một tập $e([\beta, \beta + \ell])$.

Giả sử mọi cung đều ngắn hơn $2\pi/3$, và cho $A_1 = e([\alpha, \alpha + \ell_1])$. Một cung khác $A_i$ cắt $A_1$ tại một điểm $e(\varphi)$ với $\alpha \le \varphi \le \alpha + \ell_1$. Chọn $\beta_i$ với $A_i = e(J_i)$, $J_i = [\beta_i, \beta_i + \ell_i]$ và $\varphi \in J_i$. Khi đó $J_i$ nằm trong khoảng mở $U = (\alpha - \frac{2\pi}{3}, \alpha + \ell_1 + \frac{2\pi}{3})$, có độ dài nhỏ hơn $2\pi$. Trên $U$, ánh xạ $e$ là đơn ánh. Vậy nếu $A_i$ và $A_j$ cắt nhau thì $J_i$ và $J_j$ cắt nhau. Theo @prop:cvxh-intervals, các khoảng $J_i$ có một điểm chung $\varphi^\ast$, và $e(\varphi^\ast)$ nằm trong mọi cung.

Các cung $e([0, \frac{2\pi}{3}])$, $e([\frac{2\pi}{3}, \frac{4\pi}{3}])$ và $e([\frac{4\pi}{3}, 2\pi])$ có độ dài $2\pi/3$. Hai cung bất kỳ trong số đó cắt nhau tại một đầu mút chung, và đầu mút đó không nằm trong cung thứ ba. Vậy ba cung không có điểm chung.

Cho $m \ge 3$ và $0 < \varepsilon < \pi/m$. Gọi $I_k$ là cung mở $e((\frac{2\pi k}{m} - \varepsilon, \frac{2\pi(k + 1)}{m} + \varepsilon))$ với $k = 0, \dots, m - 1$, và gọi $A_k$ là phần bù của nó trên đường tròn, một cung đóng có độ dài $2\pi - \frac{2\pi}{m} - 2\varepsilon > 0$. Các cung $I_k$ phủ đường tròn, nên các cung $A_k$ không có điểm chung. Điểm $e(\frac{2\pi(j + 1/2)}{m})$ có khoảng cách dọc theo đường tròn ít nhất là $\pi/m > \varepsilon$ đến mỗi cung $e([\frac{2\pi k}{m}, \frac{2\pi(k+1)}{m}])$ với $k \ne j$. Vậy điểm này không nằm trong $I_k$ nào với $k \ne j$, và nó nằm trong mọi $A_k$ với $k \ne j$. Do đó không có số lượng cung cần kiểm tra nào dùng được cho mọi họ cung.
:::

::: solution exr:cvxh-tverberg-sharp
Cho $r \ge 2$, và cho $v_0, \dots, v_n$ độc lập afin. Lấy mỗi $v_k$ đúng $r - 1$ lần. Ta được $(r - 1)(n + 1)$ điểm. Giả sử $r$ phần có các bao lồi với một điểm chung $p$. Theo @exr:cvxh-unique-coordinates, $p = \sum_k \beta_k v_k$ với các trọng số $\beta_k$ duy nhất. Với mỗi phần, $p$ là một tổ hợp lồi của các điểm của phần đó. Gộp các trọng số của các điểm bằng nhau. Ta viết được $p$ thành $\sum_k \gamma_k v_k$, trong đó $\gamma_k = 0$ nếu $v_k$ không nằm trong phần đó. Theo tính duy nhất, $\gamma_k = \beta_k$. Chọn $k$ với $\beta_k > 0$. Khi đó mỗi phần trong $r$ phần đều có một bản sao của $v_k$, nhưng chỉ có $r - 1$ bản sao.
:::

::: solution exr:cvxh-kirchberger-sharp
Đặt $v_0 = -(e_1 + \dots + e_n)$ và $v_k = e_k$ với $k = 1, \dots, n$. Như với các vectơ $w_j$ trong @sec:cvxh-tverberg, mọi hệ thức tuyến tính của chúng đều có các hệ số bằng nhau, nên chúng độc lập afin, và $\sum_k v_k = 0$. Đặt $P = \{0\}$ và $Q = \{v_0, \dots, v_n\}$.

Không tách ngặt được hai tập này. Nếu $\langle u, 0 \rangle < c < \langle u, v_k \rangle$ với mọi $k$, thì trung bình $\langle u, 0 \rangle$ của các giá trị $\langle u, v_k \rangle$ lớn hơn $c$, mâu thuẫn.

Bây giờ bỏ đi một điểm. Nếu bỏ $0$, chỉ còn các điểm của $Q$, và một siêu phẳng ở rất xa thỏa mãn. Nếu bỏ $v_j$, giả sử $0 = \sum_{k \ne j} \mu_k v_k$ với $\sum_{k \ne j}\mu_k = 1$. Trừ đi $\frac{1}{n + 1}\sum_k v_k = 0$. Ta được một hệ thức afin có hệ số $-\frac{1}{n + 1}$ tại $v_j$, điều này không thể xảy ra. Vậy $0$ không nằm trong tập compact $\operatorname{conv}\{v_k : k \ne j\}$, và phần 1 của @thm:cvxh-separation tách ngặt chúng. Các tập có ít điểm hơn được tách bởi cùng các siêu phẳng đó.
:::

::: solution exr:cvxh-steinitz
Thứ nhất, $0 \in \operatorname{int}\operatorname{conv} A$ cho $\operatorname{pos} A = \mathbb{R}^n$. Thật vậy, $\operatorname{conv} A$ chứa một hình cầu tâm $0$ với một bán kính $\varepsilon$ nào đó. Với $v \ne 0$, vectơ $\frac{\varepsilon}{2|v|}v$ nằm trong $\operatorname{conv} A \subseteq \operatorname{pos} A$, nên $v$ cũng vậy.

Thứ hai, nếu $\operatorname{pos} B = \mathbb{R}^n$ thì $0 \in \operatorname{int}\operatorname{conv} B$. Nếu không, @lem:cvxh-point-separation cho $u \ne 0$ với $\langle u, x \rangle \ge 0$ trên $\operatorname{conv} B$. Khi đó $\langle u, x \rangle \ge 0$ trên $\operatorname{pos} B = \mathbb{R}^n$, nhưng $\langle u, -u \rangle < 0$.

Bây giờ bao tuyến tính của $A$ là $\mathbb{R}^n$. Lấy một tập độc lập tuyến tính lớn nhất $y_1, \dots, y_k$ trong $A$. Bao tuyến tính của tập này chứa $A$, vì nếu một điểm của $A$ nằm ngoài bao tuyến tính đó thì có thể thêm điểm đó vào tập. Vậy $k = n$. Vectơ $w = -(y_1 + \dots + y_n)$ nằm trong $\operatorname{pos} A$. Theo @cor:cvxh-caratheodory-cone, $w$ là một tổ hợp với hệ số không âm của nhiều nhất $n$ điểm $z_l \in A$. Gọi $B$ là tập các điểm $y_i$ và $z_l$, gồm nhiều nhất $2n$ điểm. Một vectơ $v = \sum_i c_i y_i$ bằng
$$v = \sum_i (c_i + t) y_i + t w, \quad t = \max(0, -c_1, \dots, -c_n),$$
với các hệ số không âm. Vì $w \in \operatorname{pos} B$, ta được $v \in \operatorname{pos} B$. Vậy $\operatorname{pos} B = \mathbb{R}^n$, và $0 \in \operatorname{int}\operatorname{conv} B$.

Với $A = \{\pm e_1, \dots, \pm e_n\}$, bao lồi là tập $\sum_i \lvert x_i \rvert \le 1$. Tập này chứa hình cầu bán kính $1/\sqrt{n}$ tâm $0$. Nếu $B \subseteq A$ có ít hơn $2n$ điểm, thì $B$ thiếu một điểm, chẳng hạn $e_1$. Khi đó mọi điểm của $B$ có $x_1 \le 0$, và $0$ không phải là điểm trong của $\operatorname{conv} B$. Các trường hợp còn lại cũng như vậy.
:::

::: solution exr:cvxh-fractional-helly
Viết $x <_{\mathrm{lex}} y$ nếu tọa độ đầu tiên mà tại đó $x$ và $y$ khác nhau có giá trị nhỏ hơn ở $x$. Một tập compact khác rỗng $K$ có đúng một điểm nhỏ nhất theo thứ tự này. Thật vậy, lấy tọa độ thứ nhất nhỏ nhất trên $K$, rồi lấy tọa độ thứ hai nhỏ nhất trên phần compact của $K$ mà tại đó tọa độ thứ nhất nhỏ nhất, và cứ tiếp tục như vậy.

Bước 1. Với mỗi $m$, tập $L_m = \{x : x <_{\mathrm{lex}} m\}$ là tập lồi. Cho $x, y \in L_m$ và $z = (1 - t)x + ty$ với $0 < t < 1$. Gọi $i$ là tọa độ đầu tiên mà tại đó $x$ hoặc $y$ khác $m$. Trước $i$, các tọa độ của $z$ và $m$ bằng nhau. Tại $i$ ta có $x_i \le m_i$ và $y_i \le m_i$, vì cả hai điểm đều nhỏ hơn $m$, và một trong hai bất đẳng thức là ngặt. Vậy $z_i < m_i$ và $z <_{\mathrm{lex}} m$.

Bước 2. Cho $S$ là một họ gồm $n + 1$ tập trong số các tập đã cho, sao cho các tập của $S$ có một điểm chung, và gọi $m$ là điểm nhỏ nhất của $\bigcap S$. Họ gồm $n + 2$ tập lồi là các tập của $S$ và $L_m$ không có điểm chung. Theo @thm:cvxh-helly, có $n + 1$ tập trong số đó không có điểm chung. Các tập này gồm cả $L_m$, vì các tập của $S$ có điểm chung. Vậy có $n$ tập của $S$ tạo thành một họ $T$ với $\bigcap T \cap L_m = \varnothing$. Vì $m \in \bigcap T$, điểm $m$ cũng là điểm nhỏ nhất của $\bigcap T$. Vậy $S = T \cup \{C_i\}$, trong đó $C_i$ chứa điểm nhỏ nhất của $\bigcap T$.

Bước 3. Gán cho mỗi họ $S$ trong số ít nhất $\alpha\binom{N}{n + 1}$ họ một họ $T$ như vậy. Có $\binom{N}{n}$ họ $T$, nên có một họ $T$ được gán cho ít nhất
$$\alpha\binom{N}{n + 1}\Big/\binom{N}{n} = \frac{\alpha(N - n)}{n + 1}$$
họ $S$. Các họ $S$ này có các tập $C_i$ khác nhau nằm ngoài $T$, và mỗi tập $C_i$ đó chứa điểm nhỏ nhất $p$ của $\bigcap T$. Vậy $p$ nằm trong ít nhất $n + \frac{\alpha(N - n)}{n + 1} \ge \frac{\alpha N}{n + 1}$ tập, vì $n \ge \frac{\alpha n}{n + 1}$.

Bài tổng quan [@deloera2019, Section 3.2, Fractional Helly theorem] phát biểu tỉ lệ mạnh hơn $1 - (1 - \alpha)^{1/(d + 1)}$ cho $N$ tập lồi trong $\mathbb{R}^d$. Bài này nêu Katchalski và Liu là những người đầu tiên chứng minh kết quả, mô tả cách họ dùng điểm nhỏ nhất theo thứ tự từ điển, và nói rằng tỉ lệ yếu $\alpha/(d + 1)$ suy ra được bằng cách đếm.
:::
