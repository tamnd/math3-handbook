---
title: "Phép khử"
source: content/G26-convex-geometry/03-polytopes/02-pltp-elimination.md
source_hash: "99cd73ee"
translator: agent
reviewed_by: ""
---

## Hai loại đa diện lồi

::: definition def:pltp-v-h (V-đa diện và H-đa diện) {lean="none: Mathlib có convexHull và không có tên cho một giao hữu hạn các nửa không gian"}
Một **V-đa diện** trong $\mathbb{R}^n$ là bao lồi $\operatorname{conv} V$ của một tập hữu hạn $V \subseteq \mathbb{R}^n$. Một *H-tập đa diện* là một tập
$$ P = \{ x \in \mathbb{R}^n : \langle a_i, x \rangle \le b_i \text{ với } i = 1, \dots, m \} $$
trong đó $m \ge 0$, $a_i \in \mathbb{R}^n$ và $b_i \in \mathbb{R}$. Ở dạng ma trận, $P = \{ x : Ax \le b \}$, trong đó các hàng của $A$ là các $a_i$. Một **H-đa diện** là một H-tập đa diện bị chặn.
:::

Một đa diện lồi theo nghĩa của Chương 2 là một V-đa diện, và từ nay ta dùng từ này theo nghĩa đó. Một tập đa diện là tập nghiệm của hữu hạn bất đẳng thức tuyến tính, nên nó là một H-tập đa diện.

Định nghĩa bao gồm một số trường hợp nhỏ. Với $V = \emptyset$ ta được $\operatorname{conv} \emptyset = \emptyset$, và hàng $\langle 0, x \rangle \le -1$ cho thấy $\emptyset$ là một H-đa diện. Với $m = 0$, không có bất đẳng thức nào và $P = \mathbb{R}^n$; tập này không bị chặn khi $n \ge 1$. Trong $\mathbb{R}$, các H-tập đa diện là $\emptyset$, các đoạn đóng, các nửa đường thẳng đóng và $\mathbb{R}$. Một V-đa diện khác rỗng trong $\mathbb{R}$ là đoạn $[\min V, \max V]$, như @exr:pltp-lean-interval chứng minh trong Lean.

Một H-tập đa diện là tập đóng và lồi, vì mỗi nửa không gian là tập đóng và lồi. Một V-đa diện là tập lồi. Nó là tập compact, vì theo @prop:cvxh-combinations, nó là ảnh của đơn hình compact $\{ \lambda \in \mathbb{R}^k : \lambda_j \ge 0, \sum_j \lambda_j = 1 \}$ qua ánh xạ liên tục $\lambda \mapsto \sum_j \lambda_j v_j$.

## Phép khử Fourier-Motzkin

**Phép khử Fourier-Motzkin** loại một biến $t$ khỏi một hệ bất đẳng thức tuyến tính. Viết mỗi hàng dưới dạng $\langle a_i, x \rangle + c_i t \le b_i$, trong đó $x \in \mathbb{R}^n$ và $t \in \mathbb{R}$. Hàng này cho một cận trên của $t$ nếu $c_i > 0$ và một cận dưới nếu $c_i < 0$. Nếu $c_i = 0$, hàng này không chứa $t$.

::: theorem thm:pltp-fourier-motzkin (Phép khử Fourier-Motzkin) {lean="none: Mathlib chỉ có phép khử Fourier-Motzkin bên trong tactic linarith, không có dưới dạng định lý"}
Cho $P \subseteq \mathbb{R}^n \times \mathbb{R}$ là tập nghiệm của các hàng $\langle a_i, x \rangle + c_i t \le b_i$, $i = 1, \dots, m$. Gọi $I_+$, $I_-$ và $I_0$ lần lượt là tập các chỉ số $i$ có $c_i > 0$, $c_i < 0$ và $c_i = 0$, và gọi $p$, $q$ và $r$ là số phần tử của chúng. Khi đó hình chiếu $\{ x : (x, t) \in P \text{ với ít nhất một } t \}$ là tập nghiệm của các hàng
$$ \langle a_k, x \rangle \le b_k \ (k \in I_0) , \qquad \langle |c_j| a_i + c_i a_j , x \rangle \le |c_j| b_i + c_i b_j \ (i \in I_+, \ j \in I_-) . $$
Đó là $pq + r$ hàng. Nếu $p = 0$ hoặc $q = 0$, chỉ còn lại $r$ hàng với $k \in I_0$. Mỗi hàng mới là tổng của $|c_j|$ lần hàng $i$ và $c_i$ lần hàng $j$. Vậy nó là một tổ hợp của các hàng cũ với các hệ số $\ge 0$, trong đó $t$ bị triệt tiêu.
:::

::: proof
Cố định $x$. Với $i \in I_+$, hàng $i$ nói rằng $t \le U_i = (b_i - \langle a_i, x \rangle)/c_i$. Với $j \in I_-$, ta chia cho $c_j < 0$, nên hàng $j$ nói rằng $t \ge L_j = (\langle a_j, x \rangle - b_j)/|c_j|$. Vậy $(x, t) \in P$ khi và chỉ khi các hàng trong $I_0$ được thỏa mãn và
$$ \max_{j \in I_-} L_j \le t \le \min_{i \in I_+} U_i , $$
trong đó giá trị lớn nhất trên tập rỗng là $-\infty$ và giá trị nhỏ nhất trên tập rỗng là $+\infty$. Một số $t$ như vậy tồn tại khi và chỉ khi các hàng trong $I_0$ được thỏa mãn và $L_j \le U_i$ với mọi $i \in I_+$ và $j \in I_-$. Nếu $p = 0$ hoặc $q = 0$, không có cặp nào như vậy. Với một cặp, nhân $L_j \le U_i$ với $c_i |c_j| > 0$. Ta được $c_i (\langle a_j, x \rangle - b_j) \le |c_j| (b_i - \langle a_i, x \rangle)$, và đây là hàng mới của cặp $(i, j)$.
:::

Trong @fig:pltp-elimination, biến $t$ có hai cận dưới và hai cận trên. Bốn cặp cho bốn hàng đối với $x$, và hai hàng trong số đó là thừa. Chương trình của chúng tôi tìm được đúng bốn hàng này.

::: figure fig:pltp-elimination {fig=g26-pltp-elimination width=0.7}
Miền $P$ của các hàng $t \ge 0$, $t \ge x - 1$, $t \le 3 - x$ và $t \le 1 + x/2$, với các đỉnh $(-2, 0)$, $(1, 0)$, $(2, 1)$ và $(4/3, 5/3)$. Bốn cặp gồm một cận dưới và một cận trên cho $x \le 3$, $x \le 2$, $x \ge -2$ và $x \le 4$ (không vẽ). Hình chiếu của $P$ lên trục $x$ là đoạn $[-2, 2]$, được vẽ bên dưới $P$.
:::

Định lý này có một cái giá. Với $p = q = m/2$ và $r = 0$, một bước biến $m$ hàng thành $m^2/4$ hàng, nên $k$ bước có thể cho $4 (m/4)^{2^k}$ hàng. Nhiều hàng mới là thừa, nhưng phương pháp này không thấy được hàng nào thừa.

## Ảnh tuyến tính

::: corollary cor:pltp-image (Ảnh của các H-tập đa diện) {lean="none: Mathlib chỉ có phép khử Fourier-Motzkin bên trong tactic linarith, không có dưới dạng định lý"}
Cho $Q = \{ x \in \mathbb{R}^n : Ax \le b \}$ và cho $M$ là một ma trận thực cỡ $k \times n$. Khi đó $MQ = \{ Mx : x \in Q \}$ là một H-tập đa diện trong $\mathbb{R}^k$.
:::

::: proof
Tập $MQ$ là hình chiếu lên $k$ tọa độ đầu của H-tập đa diện gồm mọi $(y, x) \in \mathbb{R}^k \times \mathbb{R}^n$ sao cho $Ax \le b$, $y - Mx \le 0$ và $Mx - y \le 0$. Khử lần lượt từng biến $x_n, \dots, x_1$. Sau mỗi bước, @thm:pltp-fourier-motzkin cho một H-tập đa diện, và sau $n$ bước, tập đó là $MQ$.
:::

::: check chk:pltp-elimination

1. Khử $t$ khỏi $t \ge 0$, $t \le 1 - x$ và $t \le 1 + x$. Hình chiếu là gì?
2. Một hệ có $10$ hàng. Một bước khử có thể cho nhiều nhất bao nhiêu hàng?
3. Tập $\emptyset$ có phải là một V-đa diện không? Nó có phải là một H-đa diện không?
:::
