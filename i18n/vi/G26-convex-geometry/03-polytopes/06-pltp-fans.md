---
title: "Quạt pháp tuyến và tổng"
source: content/G26-convex-geometry/03-polytopes/06-pltp-fans.md
source_hash: "216499d8"
translator: agent
reviewed_by: ""
---

## Quạt pháp tuyến

Lấy tam giác $T = \operatorname{conv}\{(1, 0), (0, 1), (-1, -1)\}$. Các cạnh của nó có các pháp tuyến ngoài $(1, 1)$, $(-2, 1)$ và $(1, -2)$. Một vectơ $u$ chọn ra đỉnh $(1, 0)$ khi $\langle (1, 0), u \rangle$ là số lớn nhất trong ba giá trị, và điều này xảy ra khi và chỉ khi $u$ nằm trong nón $\operatorname{pos}\{(1, 1), (1, -2)\}$ của các pháp tuyến của hai cạnh tại $(1, 0)$. Ba nón của các đỉnh, ba tia của các cạnh và $\{0\}$ phủ mặt phẳng. @fig:pltp-fan cho thấy chúng.

::: figure fig:pltp-fan {fig=g26-pltp-fan}
(a) Tam giác $T$, với nón pháp tuyến của mỗi đỉnh được vẽ tại đỉnh đó. (b) Các nón đó được vẽ tại $0$: ba tia của $(1, 1)$, $(-2, 1)$ và $(1, -2)$ chia mặt phẳng thành ba nón của các đỉnh.
:::

Cho $P \subseteq \mathbb{R}^n$ là một đa diện lồi khác rỗng với một danh sách hàng như trong @sec:pltp-faces. Với một mặt khác rỗng $F$ của $P$, đặt
$$ N(P, F) = \{ u \in \mathbb{R}^n : F \subseteq F(P, u) \} . $$ {#eq:pltp-normal-cone-face}
Khi $F = \{x\}$, đây là nón pháp tuyến $N(P, x)$ của @def:cbod-normal-cone. Nếu $w_1, \dots, w_k \in N(P, x)$ và $\mu_1, \dots, \mu_k > 0$, thì với $y \in P$ ta có $\langle y, \sum_i \mu_i w_i \rangle \le \sum_i \mu_i h_P(w_i)$, và dấu bằng xảy ra tại $x$. Vậy
$$ F\Big(P, \sum_i \mu_i w_i\Big) = F(P, w_1) \cap \dots \cap F(P, w_k) . $$ {#eq:pltp-face-meet}

::: proposition prop:pltp-fan (Nón pháp tuyến của các mặt) {lean="none: Mathlib không có quạt pháp tuyến"}

1. Với một mặt khác rỗng $F$ và $x \in \operatorname{relint} F$, ta có $N(P, F) = N(P, x) = \operatorname{pos}\{ a_i : i \in I(F) \}$. Vậy $N(P, F)$ là một nón đa diện.
2. Một vectơ $u$ nằm trong $N(P, F)$ khi và chỉ khi $N(P, F(P, u)) \subseteq N(P, F)$. Vậy $N(P, F(P, u))$ là nón nhỏ nhất chứa $u$ trong các nón $N(P, F)$, và các nón này phủ $\mathbb{R}^n$. Ngoài ra $N(P, G) \subseteq N(P, F)$ khi và chỉ khi $F \subseteq G$.
3. Ta có $\dim N(P, F) = n - \dim F$.
:::

::: proof

1. Nếu $F \subseteq F(P, u)$, thì $x \in F(P, u)$. Ngược lại, cho $x \in F(P, u)$. Tập $F \cap F(P, u) = F(F, u)$ là một mặt của $F$ chứa một điểm của $\operatorname{relint} F$, nên theo @prop:pltp-faces, phần 3, nó bằng $F$. Vậy $N(P, F) = N(P, x)$. Theo @lem:pltp-normal-cone và @prop:pltp-faces, phần 2, $N(P, x) = \operatorname{pos}\{ a_i : i \in I(F) \}$.
2. Nếu $F \subseteq G$, thì $N(P, G) \subseteq N(P, F)$ theo định nghĩa. Nếu $N(P, G) \subseteq N(P, F)$, viết $G = F(P, w)$. Khi đó $w \in N(P, G)$, nên $F \subseteq F(P, w) = G$. Khẳng định đầu tiên suy ra từ đây với $G = F(P, u)$, vì $u \in N(P, F)$ nghĩa là $F \subseteq F(P, u)$.
3. Không gian con sinh bởi một tập $W$ là bao afin của $\operatorname{pos} W$, vì bao afin này chứa $0$ và $W$. Vậy theo phần 1 và @prop:pltp-faces, phần 2, $\dim N(P, F) = \operatorname{rank}\{ a_i : i \in I(F) \} = n - \dim F$.
:::

::: definition def:pltp-normal-fan (Quạt pháp tuyến) {lean="none: Mathlib không có quạt pháp tuyến"}
**Quạt pháp tuyến** của một đa diện lồi khác rỗng $P$ là tập $\mathcal{N}(P) = \{ N(P, F) : F \text{ là một mặt khác rỗng của } P \}$. Nếu $\dim P = n$, quạt này được gọi là *đơn hình* khi mỗi nón $N(P, v)$, với $v$ là một đỉnh, bằng $\operatorname{pos}\{w_1, \dots, w_n\}$ với các vectơ $w_1, \dots, w_n$ độc lập tuyến tính nào đó.
:::

Theo phần 2, quạt xác định các mặt: $F(P, u) = F(P, w)$ khi và chỉ khi $u$ và $w$ có cùng một nón nhỏ nhất. Khi $\dim P = n$ và $F$ là một mặt tối đa có pháp tuyến ngoài $u_F$, phần 1, áp dụng cho các hàng của mặt tối đa trong @thm:pltp-facets, cho tia $N(P, F) = \operatorname{pos}\{u_F\}$.

::: lemma lem:pltp-simple-fan (Đa diện đơn có quạt đơn hình) {lean="none: Mathlib không có quạt pháp tuyến"}
Cho $P \subseteq \mathbb{R}^n$ là một đa diện lồi có điểm trong. Khi đó $P$ là đa diện đơn khi và chỉ khi quạt pháp tuyến của nó là quạt đơn hình.
:::

::: proof
Dùng các hàng của mặt tối đa. Tại một đỉnh $v$, gọi $F_1, \dots, F_k$ là các mặt tối đa đi qua $v$, và $u_1, \dots, u_k$ là các pháp tuyến của chúng. Theo @prop:pltp-fan, $N(P, v) = \operatorname{pos}\{u_1, \dots, u_k\}$, và nón này có số chiều $n$. Nếu $k = n$, các $u_j$ sinh ra $\mathbb{R}^n$, nên chúng độc lập.

Ngược lại, cho $N(P, v) = \operatorname{pos}\{w_1, \dots, w_n\}$, trong đó các $w_i$ độc lập. Viết $u_j = \sum_i \mu_i w_i$ với $\mu_i \ge 0$. Nếu $\mu_1, \mu_2 > 0$, thì theo @eq:pltp-face-meet, $F_j \subseteq F(P, w_1) \cap F(P, w_2)$. Mỗi $F(P, w_i)$ là một mặt thực sự, nên nó có số chiều không quá $n - 1$. Nó chứa mặt tối đa $F_j = F(P, u_j)$, nên $F_j = F(F(P, w_i), u_j)$. Mặt này của $F(P, w_i)$ có cùng số chiều với $F(P, w_i)$, nên theo @prop:pltp-faces, phần 3, hai tập bằng nhau. Khi đó $w_1, w_2 \in N(P, F_j) = \operatorname{pos}\{u_j\}$, và chúng không độc lập. Vậy mỗi $u_j$ là một bội dương của một $w_i$. Hai mặt tối đa có các pháp tuyến ngoài song song thì bằng nhau, nên $k \le n$, và $k \ge n$ theo phép thử hạng.
:::

## Tổng

::: proposition prop:pltp-sum (Các mặt và quạt của một tổng) {lean="none: Mathlib không có quạt pháp tuyến"}
Cho $P$ và $Q$ là các đa diện lồi khác rỗng trong $\mathbb{R}^n$, và cho $u, w \in \mathbb{R}^n$.

1. Ta có $F(P + Q, u) = F(P, u) + F(Q, u)$, và $P + Q$ là một đa diện lồi.
2. Bao hàm $F(P + Q, u) \subseteq F(P + Q, w)$ đúng khi và chỉ khi $F(P, u) \subseteq F(P, w)$ và $F(Q, u) \subseteq F(Q, w)$.
3. Ta có $N(P + Q, F(P + Q, u)) = N(P, F(P, u)) \cap N(Q, F(Q, u))$. Vậy nón nhỏ nhất của $\mathcal{N}(P + Q)$ chứa $u$ là giao của nón nhỏ nhất của $\mathcal{N}(P)$ chứa $u$ và nón nhỏ nhất của $\mathcal{N}(Q)$ chứa $u$.
4. Với các mặt khác rỗng $F$ của $P$ và $G$ của $Q$, giao $N(P, F) \cap N(Q, G)$ là một nón của $\mathcal{N}(P + Q)$.
:::

::: proof

1. Khi $u \ne 0$, đây là @cor:cbod-face-sum, và khi $u = 0$, cả hai vế đều là $P + Q$. Tổng là một đa diện lồi theo @cor:pltp-operations.
2. Một chiều suy ra từ phần 1. Để chứng minh chiều kia, cho $x \in F(P, u)$ và $y \in F(Q, u)$. Khi đó $x + y \in F(P + Q, w)$, nên theo @prop:cbod-support-rules, $\langle x, w \rangle + \langle y, w \rangle = h_P(w) + h_Q(w)$. Vì $\langle x, w \rangle \le h_P(w)$ và $\langle y, w \rangle \le h_Q(w)$, cả hai bất đẳng thức đều là đẳng thức, và $x \in F(P, w)$, $y \in F(Q, w)$.
3. Theo phần 2 và @eq:pltp-normal-cone-face, $w$ nằm trong vế trái khi và chỉ khi nó nằm trong cả hai nón ở vế phải. Khẳng định cuối suy ra từ @prop:pltp-fan, phần 2.
4. Đặt $C = N(P, F)$ và $D = N(Q, G)$. Chọn $u$ trong phần trong tương đối của nón $C \cap D$, nón này chứa $0$ (@prop:cvxh-relative-interior). Khi đó theo @prop:pltp-fan, phần 2, $N(P, F(P, u)) \subseteq C$ và $N(Q, F(Q, u)) \subseteq D$. Cho $w \in C \cap D$. Với $\varepsilon > 0$ đủ nhỏ, điểm $u' = u - \varepsilon (w - u)$ nằm trong $C \cap D$, và $(1 + \varepsilon) u = u' + \varepsilon w$. Với $x \in F$ ta có $u', w \in N(P, x)$, nên theo @eq:pltp-face-meet, $F(P, u) = F(P, u') \cap F(P, w)$, và do đó $w \in N(P, F(P, u))$. Tương tự, $w \in N(Q, F(Q, u))$. Vậy $C \cap D = N(P, F(P, u)) \cap N(Q, F(Q, u))$, và theo phần 3, đây là một nón của $\mathcal{N}(P + Q)$.
:::

Theo phần 3 và phần 4, các nón của $\mathcal{N}(P + Q)$ chính là các giao của một nón của quạt này với một nón của quạt kia. Vậy quạt này chỉ phụ thuộc vào hai quạt đã cho, và ta gọi nó là *quạt mịn chung* của chúng. Với $\lambda > 0$, đa diện lồi $\lambda P$ có cùng quạt với $P$, vì $F(\lambda P, u) = \lambda F(P, u)$.

Trong @fig:pltp-sum, hình vuông $C = [-1, 1]^2$ có các tia của $\pm e_1$ và $\pm e_2$, và tam giác $T$ có các tia của $(1, 1)$, $(-2, 1)$ và $(1, -2)$. Không có hai tia nào trong bảy tia này trùng nhau. Vậy $\mathcal{N}(T + C)$ có bảy tia và $T + C$ có bảy cạnh. Các đỉnh của nó là $(2, 1)$, $(1, 2)$, $(-1, 2)$, $(-2, 0)$, $(-2, -2)$, $(0, -2)$ và $(2, -1)$, và chương trình của chúng tôi tìm được đúng bảy đỉnh này.

::: figure fig:pltp-sum {fig=g26-pltp-sum}
(a) Hình bảy cạnh $T + C$ của tam giác $T$ và hình vuông $C = [-1, 1]^2$. Mỗi cạnh là một ảnh tịnh tiến của một cạnh của $T$ hoặc của $C$. (b) Quạt mịn chung của hai quạt: bốn tia nét liền của $C$ và ba tia nét đứt của $T$.
:::

## Đẳng cấu mạnh

::: definition def:pltp-strongly-isomorphic (Các đa diện đẳng cấu mạnh) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Hai đa diện lồi khác rỗng $P$ và $Q$ trong $\mathbb{R}^n$ là **các đa diện đẳng cấu mạnh** nếu $\dim F(P, u) = \dim F(Q, u)$ với mọi $u \in \mathbb{R}^n$.
:::

Trường hợp $u = 0$ cho $\dim P = \dim Q$. Một hình vuông và một hình chữ nhật có các cạnh song song, chẳng hạn $[0, 1]^2$ và $[0, 2] \times [0, 1]$, là đẳng cấu mạnh, còn một hình vuông và một tam giác thì không.

::: proposition prop:pltp-strong-fan (Đẳng cấu mạnh và quạt) {lean="none: Mathlib không có quạt pháp tuyến"}
Hai đa diện lồi khác rỗng $P$ và $Q$ là đẳng cấu mạnh khi và chỉ khi $\mathcal{N}(P) = \mathcal{N}(Q)$.
:::

::: proof
Cho $\mathcal{N}(P) = \mathcal{N}(Q)$. Theo @prop:pltp-fan, phần 2, các nón nhỏ nhất chứa $u$ trùng nhau, nên $N(P, F(P, u)) = N(Q, F(Q, u))$, và phần 3 cho $\dim F(P, u) = \dim F(Q, u)$.

Để chứng minh chiều ngược lại, trước hết ta chứng minh điều sau. Với mỗi $z_0$, có một lân cận $U$ của $z_0$ sao cho $F(Q, z) \subseteq F(Q, z_0)$ với $z \in U$. Thật vậy, lấy một đỉnh $v_0 \in F(Q, z_0)$. Mỗi đỉnh $v$ nằm ngoài $F(Q, z_0)$ thỏa mãn $\langle v_0 - v, z_0 \rangle > 0$, nên $\langle v_0 - v, z \rangle > 0$ với $z$ gần $z_0$, và khi đó $v \notin F(Q, z)$. Vì $F(Q, z)$ là bao lồi của các đỉnh của nó, $F(Q, z) \subseteq F(Q, z_0)$.

Bây giờ cho $P$ và $Q$ là đẳng cấu mạnh, và cho $F(P, u) \subseteq F(P, w)$. Đặt $z_\lambda = (1 - \lambda) u + \lambda w$. Theo @eq:pltp-face-meet, $F(P, z_\lambda) = F(P, u)$ với $0 \le \lambda < 1$, nên $\dim F(Q, z_\lambda) = \dim F(P, u)$ trên $[0, 1)$. Gọi $S$ là tập các $\lambda \in [0, 1)$ sao cho $F(Q, z_\lambda) = F(Q, u)$. Với $\lambda$ gần $\lambda_0$, mặt $F(Q, z_\lambda)$ nằm trong $F(Q, z_{\lambda_0})$ và có cùng số chiều, nên theo @prop:pltp-faces, phần 3, hai mặt này bằng nhau. Vậy $S$ và phần bù của nó trong $[0, 1)$ là các tập mở. Vì $0 \in S$ và $[0, 1)$ liên thông, $S = [0, 1)$. Với $\lambda$ gần $1$, ta cũng có $F(Q, u) = F(Q, z_\lambda) \subseteq F(Q, w)$.

Vậy $F(P, u) \subseteq F(P, w)$ kéo theo $F(Q, u) \subseteq F(Q, w)$, và chiều ngược lại cũng đúng theo cùng cách đó. Theo @eq:pltp-normal-cone-face, điều này cho $N(P, F(P, u)) = N(Q, F(Q, u))$ với mỗi $u$. Mỗi mặt khác rỗng có dạng $F(P, u)$, nên hai quạt bằng nhau.
:::

::: check chk:pltp-fans

1. Mô tả quạt pháp tuyến của hình vuông $[-1, 1]^2$ và của đoạn thẳng $[0, e_1]$ trong $\mathbb{R}^2$.
2. Với hình vuông $C = [-1, 1]^2$, tập $C + [0, e_1 + e_2]$ có bao nhiêu cạnh?
3. Hai tập $[0, 1]^2$ và $[0, 2] \times [0, 1]$ có đẳng cấu mạnh không? Hai tập $[0, 1]^2$ và $[0, 1] \times \{0\}$ thì sao?
:::
