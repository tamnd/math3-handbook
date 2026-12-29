---
title: "Hệ thức Euler"
source: content/G26-convex-geometry/04-face-numbers/04-fltc-euler.md
source_hash: "216dff7e"
translator: agent
reviewed_by: ""
---

## Số đếm đan dấu

Cho $P$ là một đa diện lồi, và cho $U$ là một hợp các mặt của $P$. Đặt
$$ \chi(U) = \sum_{H} (-1)^{\dim H}, $$
trong đó tổng lấy trên các mặt khác rỗng $H$ của $P$ có $H \subseteq U$. Ta gọi $\chi(U)$ là *số đếm đan dấu* của $U$. Nếu $G$ là một mặt có số chiều $e$, thì các mặt của $P$ nằm trong $G$ là các mặt của $G$ (@lem:fltc-faces-of-face), nên $\chi(G) = f_0(G) - f_1(G) + \dots + (-1)^e f_e(G)$. Cũng vì lý do đó, $\chi(U)$ không đổi nếu ta đếm các mặt của một mặt $G \supseteq U$ thay cho các mặt của $P$.

Ta đếm dọc theo thứ tự bóc vỏ theo đường thẳng $z_+, x_+, y_+, x_-, y_-, z_-$ của hình lập phương trong @sec:fltc-shelling. Sau $j$ mặt tối đa, hợp chứa số các mặt như sau:

| $j$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| đỉnh | $4$ | $6$ | $7$ | $8$ | $8$ | $8$ |
| cạnh | $4$ | $7$ | $9$ | $11$ | $12$ | $12$ |
| hình vuông | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| $\chi$ | $1$ | $1$ | $1$ | $1$ | $1$ | $2$ |

Số đếm giữ nguyên bằng $1$ cho tới khi mặt tối đa cuối cùng khép kín bề mặt, và khi đó nó nhảy lên $2$. Lý do là nguyên lý bao hàm và loại trừ.

::: lemma lem:fltc-chi-additive (Số đếm đan dấu có tính cộng) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $U$ và $V$ là các hợp mặt của một đa diện lồi $P$. Khi đó $U \cap V$ là một hợp các mặt, và $\chi(U \cup V) = \chi(U) + \chi(V) - \chi(U \cap V)$.
:::

::: proof
Một mặt khác rỗng $H \subseteq U \cup V$ nằm trong một trong các mặt $K$ tạo nên $U$ hoặc $V$. Thật vậy, một điểm của $\operatorname{relint} H$ nằm trong một mặt $K$ nào đó, và khi đó $H \cap K$ là một mặt của $H$ cắt $\operatorname{relint} H$, nên $H \cap K = H$ theo @prop:pltp-faces, phần 3. Vậy các mặt nằm trong $U \cup V$ là các mặt nằm trong $U$ cùng với các mặt nằm trong $V$, và các mặt nằm trong cả hai là các mặt nằm trong $U \cap V$. Ngoài ra, $U \cap V$ là hợp của các mặt $K \cap K'$ với $K$ thuộc $U$ và $K'$ thuộc $V$. Bây giờ ta đếm có kể dấu.
:::

Với một đa diện lồi $G$ có số chiều $e \ge 1$, gọi $\partial G$ là hợp các mặt tối đa của nó. Theo @thm:pltp-facets, phần 3, mỗi mặt thực sự khác rỗng của $G$ nằm trong một mặt tối đa, còn chính $G$ thì không, theo bước đầu của chứng minh vừa rồi. Vậy $\chi(\partial G) = f_0(G) - f_1(G) + \dots + (-1)^{e-1} f_{e-1}(G)$.

## Hệ thức Euler trong mọi số chiều

::: theorem thm:fltc-euler (Hệ thức Euler) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi có số chiều $d \ge 1$. Khi đó **hệ thức Euler** đúng:
$$ f_0 - f_1 + f_2 - \dots + (-1)^{d-1} f_{d-1} = 1 - (-1)^d. $$
Với $f_{-1} = f_d = 1$, hệ thức này có dạng $\sum_{i=-1}^{d} (-1)^i f_i = 0$.
:::

Với $d = 3$ hệ thức là $V - E + F = 2$, và với $d = 4$ nó là $f_0 - f_1 + f_2 - f_3 = 0$, như trong @sec:fltc-opening. Với một đa giác, nó nói rằng $f_0 = f_1$.

::: proof
Ta chứng minh bằng quy nạp theo $d \ge 0$ rằng mỗi đa diện lồi $P$ có số chiều $d$ có các tính chất sau.

(a) $\chi(P) = 1$.

(b) Nếu $d \ge 1$, $F_1, \dots, F_m$ là một thứ tự bóc vỏ theo đường thẳng của $P$ và $1 \le j < m$, thì $\chi(F_1 \cup \dots \cup F_j) = 1$.

(c) Nếu $d \ge 1$, thì $\chi(\partial P) = 1 - (-1)^d$.

Một điểm có $\chi = 1$. Một đoạn thẳng có $\chi = 2 - 1 = 1$, các mặt tối đa của nó là hai điểm, $\chi(F_1) = 1$ và $\chi(\partial P) = 2$. Vậy các khẳng định đúng với $d = 0$ và $d = 1$. Cho $d \ge 2$, và giả thiết chúng đúng với $d - 1$. Lấy một thứ tự bóc vỏ theo đường thẳng $F_1, \dots, F_m$ của $P$, thứ tự này tồn tại theo @sec:fltc-shelling, và đặt $V_j = F_1 \cup \dots \cup F_j$ và $U_j = F_j \cap V_{j-1}$.

Theo (a) cho $F_1$, ta có $\chi(V_1) = 1$. Cho $1 < j < m$. Theo @thm:fltc-line-shelling, phần 3 và phần 4, $U_j$ là hợp của $r_j$ mặt tối đa đầu tiên trong một thứ tự bóc vỏ theo đường thẳng của $F_j$, với $1 \le r_j$ và $r_j$ nhỏ hơn số các mặt tối đa của $F_j$. Vậy theo (b) cho $F_j$, ta có $\chi(U_j) = 1$. Theo @lem:fltc-chi-additive và (a) cho $F_j$,
$$ \chi(V_j) = \chi(V_{j-1}) + \chi(F_j) - \chi(U_j) = 1 + 1 - 1 = 1. $$
Điều này chứng minh (b). Với $j = m$, tập $U_m$ là $\partial F_m$, nên theo (c) cho $F_m$, ta có $\chi(U_m) = 1 - (-1)^{d-1}$, và
$$ \chi(\partial P) = \chi(V_m) = 1 + 1 - (1 - (-1)^{d-1}) = 1 - (-1)^d. $$
Điều này chứng minh (c). Các mặt khác rỗng của $P$ là các mặt nằm trong $\partial P$ và chính $P$, nên $\chi(P) = \chi(\partial P) + (-1)^d = 1$. Điều này chứng minh (a). Hệ thức Euler là (c), viết theo số các mặt.
:::

## Đồ thị các mặt tối đa

Một *đồ thị* là một tập hữu hạn các nút cùng với một tập các cặp nút, gọi là các *liên kết*. Đồ thị là *liên thông* nếu hai nút bất kỳ được nối với nhau bởi một dãy liên kết nối tiếp nhau. *Đồ thị các mặt tối đa* của một đa diện lồi $P$ có số chiều $d \ge 2$ có các nút là các mặt tối đa của $P$, và nó liên kết hai mặt tối đa nếu giao của chúng là một gờ, tức là một mặt có số chiều $d - 2$.

::: corollary cor:fltc-facet-graph (Đồ thị các mặt tối đa liên thông) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi có số chiều $d \ge 2$. Khi đó đồ thị các mặt tối đa của $P$ liên thông. Chính xác hơn, trong mỗi thứ tự bóc vỏ theo đường thẳng $F_1, \dots, F_m$, mỗi mặt tối đa $F_j$ với $j \ge 2$ cắt một mặt tối đa trước nó theo một gờ.
:::

::: proof
Tịnh tiến $P$ sao cho $0 \in \operatorname{int} P$. Theo @lem:fltc-general-point và @thm:fltc-line-shelling, $P$ có một thứ tự bóc vỏ theo đường thẳng $F_1, \dots, F_m$. Cho $j \ge 2$. Theo @thm:fltc-line-shelling, phần 4, tập $U_j = F_j \cap (F_1 \cup \dots \cup F_{j-1})$ chứa một mặt tối đa $G$ của $F_j$. Một điểm $y \in \operatorname{relint} G$ nằm trong một $F_i$ nào đó với $i < j$. Khi đó $G \cap F_i$ là một mặt của $G$ cắt $\operatorname{relint} G$, nên theo @prop:pltp-faces, phần 3, ta có $G \subseteq F_i$. Mặt $F_j \cap F_i$ chứa gờ $G$ và khác $F_j$, nên theo @thm:fltc-lattice, phần 2, nó bằng $G$. Vậy $F_j$ được liên kết với $F_i$. Bằng quy nạp theo $j$, mỗi $F_j$ được nối với $F_1$ bởi một dãy liên kết nối tiếp nhau.
:::

Với một đa giác, đồ thị các mặt tối đa là chu trình các cạnh của nó, và hai cạnh được liên kết nếu chúng có chung một đỉnh. Với hình lập phương, đó là đồ thị của khối bát diện.

## Không có hệ thức tuyến tính nào khác

Hệ thức Euler là một phương trình tuyến tính cho f-vectơ. Bây giờ ta chứng minh rằng các f-vectơ của các đa diện lồi có số chiều $d$ không thỏa mãn phương trình afin nào khác. Với $d = 3$, tứ diện, hình chóp đáy vuông và hình lăng trụ tam giác có các f-vectơ $(4, 6, 4)$, $(5, 8, 5)$ và $(6, 9, 5)$. Các hiệu $(1, 2, 1)$ và $(2, 3, 1)$ độc lập tuyến tính, nên ba điểm này sinh ra một mặt phẳng trong $\mathbb{R}^3$, và mặt phẳng đó là $V - E + F = 2$. Trong trường hợp tổng quát, ta so sánh một hình chóp và một hình lăng trụ trên cùng một đáy.

Với một đa diện lồi $Q \subseteq \mathbb{R}^{e}$ có số chiều $e \ge 0$, *hình chóp* trên $Q$ là $\operatorname{pyr} Q = \operatorname{conv}(Q \times \{0\} \cup \{(0, 1)\}) \subseteq \mathbb{R}^{e+1}$, và *hình lăng trụ* trên $Q$ là $Q \times [0, 1]$. Cả hai đều có số chiều $e + 1$.

::: lemma lem:fltc-pyramid-prism (Các mặt của hình chóp và hình lăng trụ) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $Q \subseteq \mathbb{R}^e$ là một đa diện lồi có số chiều $e \ge 0$, và đặt $f_{-1}(Q) = f_e(Q) = 1$.

1. Các mặt khác rỗng của $\operatorname{pyr} Q$ là các tập $F \times \{0\}$ với $F$ là mặt khác rỗng của $Q$, đỉnh chóp $\{(0, 1)\}$, và các tập $\operatorname{conv}(F \times \{0\} \cup \{(0, 1)\})$ có số chiều $\dim F + 1$ với $F$ là mặt khác rỗng. Vậy $f_k(\operatorname{pyr} Q) = f_k(Q) + f_{k-1}(Q)$ với $0 \le k \le e$.
2. Các mặt khác rỗng của $Q \times [0, 1]$ là các tập $F \times \{0\}$, $F \times \{1\}$ và $F \times [0, 1]$ với $F$ là mặt khác rỗng của $Q$. Vậy $f_0(Q \times [0, 1]) = 2 f_0(Q)$ và $f_k(Q \times [0, 1]) = 2 f_k(Q) + f_{k-1}(Q)$ với $1 \le k \le e$.
:::

::: proof
Cho $w = (u, \lambda)$ với $u \in \mathbb{R}^e$ và $\lambda \in \mathbb{R}$. Các điểm của $\operatorname{pyr} Q$ có dạng $(1 - \theta)(q, 0) + \theta (0, 1)$ với $q \in Q$ và $0 \le \theta \le 1$ (@prop:cvxh-combinations), và tại điểm đó $w$ nhận giá trị $(1 - \theta) \langle u, q \rangle + \theta \lambda$. Vậy $h(w) = \max(h_Q(u), \lambda)$. Nếu $h_Q(u) > \lambda$, thì $F(\operatorname{pyr} Q, w) = F(Q, u) \times \{0\}$. Nếu $h_Q(u) < \lambda$, thì mặt này là đỉnh chóp. Nếu hai số bằng nhau, thì nó là bao lồi của $F(Q, u) \times \{0\}$ và đỉnh chóp. Mỗi mặt khác rỗng $F$ của $Q$ có dạng $F(Q, u)$, và ta có thể chọn $\lambda$ trong mỗi trường hợp của ba trường hợp trên, nên mọi tập này đều xuất hiện. Chúng đôi một khác nhau, và bao lồi của $F \times \{0\}$ và đỉnh chóp có số chiều $\dim F + 1$, vì đỉnh chóp không thuộc $\operatorname{aff}(F \times \{0\})$. Ta đếm theo số chiều.

Với hình lăng trụ, $\langle w, (q, s) \rangle = \langle u, q \rangle + \lambda s$, và hai số hạng không phụ thuộc vào nhau. Vậy $F(Q \times [0, 1], w) = F(Q, u) \times F([0, 1], \lambda)$, và các mặt của $[0, 1]$ là $\{0\}$, $\{1\}$ và $[0, 1]$. Ta đếm theo số chiều.
:::

::: proposition prop:fltc-only-relation (Ngoài hệ thức Euler không có hệ thức nào khác) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $d \ge 1$. Bao afin của các f-vectơ của mọi đa diện lồi có số chiều $d$ là siêu phẳng của $\mathbb{R}^d$ cho bởi hệ thức Euler. Vậy bao afin này có số chiều $d - 1$, và mỗi phương trình afin đúng cho mọi f-vectơ đó là một bội của hệ thức Euler.
:::

::: proof
Gọi $W_d$ là bao afin này và $L_d$ là không gian tuyến tính các hiệu của các điểm của nó. Theo @thm:fltc-euler, $W_d$ nằm trong siêu phẳng đó, nên $\dim W_d \le d - 1$. Ta chứng minh $\dim L_d \ge d - 1$ bằng quy nạp theo $d$. Với $d = 1$, không có gì phải chứng minh. Cho $d \ge 2$ và cho $Q \subseteq \mathbb{R}^{d-1}$ là một đa diện lồi có số chiều $d - 1$. Theo @lem:fltc-pyramid-prism,
$$ D(Q) = f(Q \times [0, 1]) - f(\operatorname{pyr} Q) = (f_0(Q) - 1, f_1(Q), \dots, f_{d-2}(Q), 1). $$
Mỗi $D(Q)$ thuộc $L_d$. Với hai đa diện lồi như vậy, $D(Q) - D(Q') = (f(Q) - f(Q'), 0)$, và theo giả thiết quy nạp, các vectơ này sinh ra một không gian có số chiều ít nhất $d - 2$, với thành phần cuối bằng $0$. Vectơ $D(Q)$ có thành phần cuối bằng $1$, nên nó không thuộc không gian này. Vậy $\dim L_d \ge d - 1$. Một phương trình afin đúng trên $W_d$ thì đúng trên siêu phẳng đó, nên nó là một bội của hệ thức Euler.
:::

Với hình vuông $Q = [0, 1]^2$, ta được hình lập phương và hình chóp đáy vuông, và $D(Q) = (8, 12, 6) - (5, 8, 5) = (3, 4, 1)$, đúng như công thức.

::: check chk:fltc-euler

1. Một đa diện lồi có số chiều $3$ có $10$ đỉnh và $15$ cạnh. Nó có bao nhiêu mặt tối đa?
2. Tìm $f(\operatorname{pyr} Q)$ và $f(Q \times [0, 1])$ với hình lập phương $Q = [0, 1]^3$, và kiểm tra hệ thức Euler cho cả hai.
3. Vẽ đồ thị các mặt tối đa của hình chóp đáy vuông. Đồ thị này có liên thông không?
:::
