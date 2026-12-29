---
title: "Định lý Minkowski-Weyl"
source: content/G26-convex-geometry/03-polytopes/03-pltp-main.md
source_hash: "c624b3e1"
translator: agent
reviewed_by: ""
---

## Nón và tập cực

Một nón lồi là một tập khác rỗng $C$ sao cho $\lambda x + \mu y \in C$ với mọi $x, y \in C$ và $\lambda, \mu \ge 0$. Với một tập hữu hạn $W$, nón $\operatorname{pos} W$ gồm mọi tổ hợp của các điểm của $W$ với các hệ số $\ge 0$ là một nón như vậy, và $\operatorname{pos} \emptyset = \{0\}$ (@cor:cvxh-caratheodory-cone). Ta gọi một nón có dạng này là *hữu hạn sinh*.

::: definition def:pltp-polyhedral-cone (Nón đa diện và tập cực) {lean="none: Mathlib có đối ngẫu của một tập hữu hạn dưới tên PointedCone.DualFG, còn LinearMap.polar dùng giá trị tuyệt đối của phép ghép cặp"}
Một **nón đa diện** là một tập $\{ x \in \mathbb{R}^n : \langle a_i, x \rangle \le 0 \text{ với } i = 1, \dots, m \}$, trong đó $m \ge 0$. *Tập cực* của một tập $K \subseteq \mathbb{R}^n$ là
$$ K^\circ = \{ y \in \mathbb{R}^n : \langle x, y \rangle \le 1 \text{ với mọi } x \in K \} . $$
:::

Nếu $K$ là một nón, thì $K^\circ = \{ y : \langle x, y \rangle \le 0 \text{ với mọi } x \in K \}$. Thật vậy, nếu $\langle x, y \rangle > 0$ với một $x \in K$ nào đó, thì $\langle tx, y \rangle > 1$ với $t$ đủ lớn, và $tx \in K$. Trong mặt phẳng, nón $\operatorname{pos}\{(1, 0), (1, 2)\}$ là nón đa diện của các hàng $-x_2 \le 0$ và $x_2 - 2x_1 \le 0$. Tập cực của nó là nón đa diện $\{ y : y_1 \le 0, \ y_1 + 2y_2 \le 0 \}$, và nón này là $\operatorname{pos}\{(0, -1), (-2, 1)\}$. Các vectơ sinh của tập cực là các pháp tuyến của các hàng của nón.

## Nón

::: theorem thm:pltp-cone (Định lý Minkowski-Weyl cho nón) {lean="none: Mathlib có PointedCone.DualFG và không có bổ đề nói rằng một nón hữu hạn sinh là DualFG"}
Một tập $C \subseteq \mathbb{R}^n$ là một nón hữu hạn sinh khi và chỉ khi nó là một nón đa diện.
:::

Kế hoạch của chứng minh:

1. Một nón hữu hạn sinh là một ảnh tuyến tính của một góc tọa độ không âm, nên phép khử cho các hàng của nó.
2. Tập cực của $\operatorname{pos} W$ là nón đa diện có các hàng $\langle w, y \rangle \le 0$, $w \in W$.
3. Một nón hữu hạn sinh $E$ thỏa mãn $E^{\circ\circ} = E$, nhờ định lý tách.
4. Một nón đa diện là tập cực của một nón hữu hạn sinh, và nón này lại là tập cực của một nón hữu hạn sinh khác. Bước 3 kết thúc chứng minh.

::: proof
*Bước 1.* Cho $W = \{w_1, \dots, w_k\}$. Nếu $k = 0$, thì $\operatorname{pos} W = \{0\}$, và đây là nón đa diện của các hàng $\pm \langle e_i, x \rangle \le 0$. Cho $k \ge 1$, và gọi $M$ là ma trận cỡ $n \times k$ có các cột là các $w_j$. Khi đó $\operatorname{pos} W$ là ảnh qua $M$ của góc tọa độ không âm $\{ \lambda \in \mathbb{R}^k : -\lambda_j \le 0 \}$. Theo @cor:pltp-image, $\operatorname{pos} W = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$ với các $a_i$ và $b_i$ nào đó. Vì $0 \in \operatorname{pos} W$, mỗi $b_i \ge 0$. Nếu $x \in \operatorname{pos} W$, thì $tx \in \operatorname{pos} W$ với mọi $t > 0$, nên $t \langle a_i, x \rangle \le b_i$ với mọi $t > 0$, và do đó $\langle a_i, x \rangle \le 0$. Vậy $\operatorname{pos} W = \{ x : \langle a_i, x \rangle \le 0 \text{ với mọi } i \}$.

*Bước 2.* Vì $W \subseteq \operatorname{pos} W$, mỗi $y \in (\operatorname{pos} W)^\circ$ thỏa mãn $\langle w, y \rangle \le 0$ với $w \in W$. Ngược lại, nếu $\langle w_j, y \rangle \le 0$ với mọi $j$, thì $\langle \sum_j \lambda_j w_j, y \rangle \le 0$ với mọi $\lambda_j \ge 0$.

*Bước 3.* Cho $E$ là một nón hữu hạn sinh. Với $x \in E$ và $y \in E^\circ$ ta có $\langle x, y \rangle \le 0$, nên $E \subseteq E^{\circ\circ}$. Cho $z \notin E$. Theo bước 1, $E$ là tập đóng. Nó cũng lồi và khác rỗng. Theo @thm:cvxh-separation, có một vectơ $u$ sao cho $\sup_{x \in E} \langle x, u \rangle < \langle z, u \rangle$. Vì $E$ là một nón, cận trên đúng này bằng $0$, nên $u \in E^\circ$ và $\langle z, u \rangle > 0$. Vậy $z \notin E^{\circ\circ}$.

*Bước 4.* Cho $C = \{ x : \langle a_i, x \rangle \le 0, \ i = 1, \dots, m \}$ và $D = \operatorname{pos}\{a_1, \dots, a_m\}$. Theo bước 2, $C = D^\circ$. Theo bước 1, $D = \{ y : \langle w_j, y \rangle \le 0, \ j = 1, \dots, k \}$ với các vectơ $w_j$ nào đó. Đặt $E = \operatorname{pos}\{w_1, \dots, w_k\}$. Theo bước 2, $E^\circ = D$, nên theo bước 3, $C = D^\circ = E^{\circ\circ} = E$. Khi $m = 0$, điều này cho $C = \mathbb{R}^n$, và đó là $\operatorname{pos}\{\pm e_1, \dots, \pm e_n\}$.
:::

::: corollary cor:pltp-farkas (Bổ đề Farkas) {lean="none: Mathlib có một dạng cho nón đóng dưới tên ProperCone.hyperplane_separation_point"}
Cho $a_1, \dots, a_m, b \in \mathbb{R}^n$. Khi đó đúng một trong hai điều sau xảy ra:

1. $b = \sum_i \lambda_i a_i$ với các số $\lambda_1, \dots, \lambda_m \ge 0$ nào đó;
2. có một $y \in \mathbb{R}^n$ sao cho $\langle a_i, y \rangle \le 0$ với mọi $i$ và $\langle b, y \rangle > 0$.
:::

::: proof
Nếu cả hai điều xảy ra, thì $\langle b, y \rangle = \sum_i \lambda_i \langle a_i, y \rangle \le 0$, và điều này sai. Đặt $D = \operatorname{pos}\{a_1, \dots, a_m\}$, và giả sử phần 1 không xảy ra, tức là $b \notin D$. Theo bước 3 của chứng minh trước, $b \notin D^{\circ\circ}$, nên có một $y \in D^\circ$ sao cho $\langle b, y \rangle > 0$. Theo bước 2, $y \in D^\circ$ nghĩa là $\langle a_i, y \rangle \le 0$ với mọi $i$.
:::

Ví dụ, $b = (0, 1)$ không nằm trong $\operatorname{pos}\{(1, 0), (1, 2)\}$. Vectơ $y = (-2, 1)$ cho thấy điều này, vì $\langle (1, 0), y \rangle = -2$, $\langle (1, 2), y \rangle = 0$ và $\langle b, y \rangle = 1$.

## Tập đa diện

Lấy tập đa diện $P = \{ x \in \mathbb{R}^2 : x_1 \ge 0, \ x_2 \ge 0, \ x_1 + x_2 \ge 1 \}$. Thêm một tọa độ $t$ và lập nón $\hat C$ của các hàng
$$ -x_1 \le 0 , \quad -x_2 \le 0 , \quad t - x_1 - x_2 \le 0 , \quad -t \le 0 . $$
Khi đó $x \in P$ khi và chỉ khi $(x, 1) \in \hat C$. Chương trình của chúng tôi tìm được các vectơ sinh $(0, 1, 1)$ và $(1, 0, 1)$ ở độ cao $t = 1$, và $(1, 0, 0)$ và $(0, 1, 0)$ ở độ cao $0$. Từ định lý dưới đây ta đọc ra $P = \operatorname{conv}\{(0, 1), (1, 0)\} + \operatorname{pos}\{e_1, e_2\}$.

::: theorem thm:pltp-main (Định lý Minkowski-Weyl) {lean="none: Mathlib không có định lý của Minkowski và Weyl"}

1. Một tập khác rỗng $P \subseteq \mathbb{R}^n$ là một H-tập đa diện khi và chỉ khi $P = \operatorname{conv} V + \operatorname{pos} W$ với các tập hữu hạn $V$ và $W$ nào đó, trong đó $V \ne \emptyset$.
2. Một tập là một V-đa diện khi và chỉ khi nó là một H-đa diện.
:::

::: proof
Cho $P = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$ là một tập khác rỗng. Nón
$$ \hat C = \{ (x, t) \in \mathbb{R}^n \times \mathbb{R} : \langle a_i, x \rangle - b_i t \le 0 \text{ với mọi } i, \ -t \le 0 \} $$
là nón đa diện, và $x \in P$ khi và chỉ khi $(x, 1) \in \hat C$. Theo @thm:pltp-cone, $\hat C = \operatorname{pos}\{(z_1, s_1), \dots, (z_k, s_k)\}$, và $s_j \ge 0$ với mỗi $j$. Gọi $V$ là tập các điểm $z_j / s_j$ có $s_j > 0$, và $W$ là tập các $z_j$ có $s_j = 0$. Mỗi điểm $z_j / s_j$ nằm trong $P$, vì $(z_j / s_j, 1) \in \hat C$. Mỗi $w \in W$ thỏa mãn $\langle a_i, w \rangle \le 0$ với mọi $i$.

Cho $x \in P$, và viết $(x, 1) = \sum_j \mu_j (z_j, s_j)$ với $\mu_j \ge 0$. Khi đó $\sum_{s_j > 0} \mu_j s_j = 1$, nên có một $s_j$ dương và $V \ne \emptyset$. Ngoài ra
$$ x = \sum_{s_j > 0} \mu_j s_j \cdot \frac{z_j}{s_j} + \sum_{s_j = 0} \mu_j z_j \in \operatorname{conv} V + \operatorname{pos} W . $$
Ngược lại, cho $v = \sum_j \lambda_j v_j$ là một tổ hợp lồi của các điểm của $V$ và cho $w \in \operatorname{pos} W$. Khi đó $\langle a_i, v + w \rangle \le \sum_j \lambda_j b_i + 0 = b_i$, nên $v + w \in P$.

Để chứng minh chiều còn lại của phần 1, cho $V = \{v_1, \dots, v_k\} \ne \emptyset$ và $W = \{w_1, \dots, w_l\}$. Theo @thm:pltp-cone, nón $\operatorname{pos}\{(v_1, 1), \dots, (v_k, 1), (w_1, 0), \dots, (w_l, 0)\}$ có dạng $\{ (x, t) : \langle a_i, x \rangle + c_i t \le 0, \ i = 1, \dots, m \}$. Một điểm $(x, 1)$ nằm trong nón này khi và chỉ khi $x = \sum_j \lambda_j v_j + \sum_{r=1}^{l} \mu_r w_r$, trong đó $\lambda_j, \mu_r \ge 0$ và $\sum_j \lambda_j = 1$. Vậy $\operatorname{conv} V + \operatorname{pos} W = \{ x : \langle a_i, x \rangle \le -c_i \text{ với mọi } i \}$.

Để chứng minh phần 2, ta thấy $\emptyset$ thuộc cả hai loại tập. Một V-đa diện khác rỗng $\operatorname{conv} V$ là một H-tập đa diện theo phần 1 với $W = \emptyset$, và nó bị chặn. Ngược lại, cho $P$ là một H-đa diện khác rỗng, và viết $P = \operatorname{conv} V + \operatorname{pos} W$ theo phần 1. Nếu $w \in W$ và $w \ne 0$, thì $v + tw \in P$ với $v \in V$ và mọi $t \ge 0$, nên $P$ không bị chặn. Vậy $\operatorname{pos} W = \{0\}$ và $P = \operatorname{conv} V$.
:::

## Những gì định lý cho ta

::: corollary cor:pltp-operations (Các phép toán trên đa diện lồi) {lean="none: Mathlib không có định lý của Minkowski và Weyl"}
Cho $P \subseteq \mathbb{R}^n$, $P' \subseteq \mathbb{R}^n$ và $Q \subseteq \mathbb{R}^k$ là các đa diện lồi. Cho $L$ là một không gian con afin, $M$ là một ma trận cỡ $k \times n$, và $c \in \mathbb{R}^k$. Khi đó các tập sau là đa diện lồi: $P \cap P'$, $P \cap L$, ảnh $MP + c$, tổng $P + P'$ và tích $P \times Q$.
:::

::: proof
Với $P \cap P'$, ta gộp hai danh sách hàng. Tập này bị chặn, nên nó là một H-đa diện. Một không gian con afin $L = \{ x : Bx = d \}$ có các hàng $Bx \le d$ và $-Bx \le -d$, nên $P \cap L$ cũng là một H-đa diện. Một ánh xạ tuyến tính giữ nguyên các tổ hợp lồi, nên $M \operatorname{conv} V + c = \operatorname{conv}(MV + c)$. Với tổng, cho $P = \operatorname{conv} V$ và $P' = \operatorname{conv} V'$. Khi đó $V + V' \subseteq P + P'$, và $P + P'$ là tập lồi, nên $\operatorname{conv}(V + V') \subseteq P + P'$. Ngược lại, $\sum_i \lambda_i v_i + \sum_j \mu_j v'_j = \sum_{i, j} \lambda_i \mu_j (v_i + v'_j)$. Với $P \times Q$, ta dùng các hàng của $P$ trên $n$ tọa độ đầu và các hàng của $Q$ trên $k$ tọa độ cuối. Tích này bị chặn.
:::

::: check chk:pltp-main

1. Tìm hai vectơ sinh của nón $\{ x \in \mathbb{R}^2 : x_1 - x_2 \le 0, \ -x_1 - x_2 \le 0 \}$.
2. Dùng @cor:pltp-farkas để chứng minh rằng $(1, 1)$ không nằm trong $\operatorname{pos}\{(1, 0), (2, -1)\}$.
3. Viết nửa dải $\{ x : 0 \le x_1 \le 1, \ x_2 \ge 0 \}$ dưới dạng $\operatorname{conv} V + \operatorname{pos} W$.
:::
