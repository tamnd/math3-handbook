---
title: Không gian con afin
source: content/G2-classical-geometry/05-affine-geometry/02-afg-subspaces.md
source_hash: "1d199b7c"
translator: agent
reviewed_by: ""
---

Một đường thẳng là một điểm cùng với một phương. Trong mục này, $\mathcal{A}$ là một không gian afin trên $V$, và một không gian con của $V$ là một [[subspace|không gian con]] theo nghĩa của A1.

::: definition def:afg-affine-subspace (Không gian con afin)
Một **không gian con afin** của $\mathcal{A}$ là một tập
$$ S = P + W = \{ P + w : w \in W \} , $$
trong đó $P$ là một điểm và $W$ là một không gian con của $V$. Không gian $W$ là phương của $S$, và $\dim S = \dim W$. Một không gian con afin có số chiều $0$, $1$ hoặc $2$ là một điểm, một đường thẳng hoặc một mặt phẳng. Nếu $\dim \mathcal{A} = n$, thì một không gian con afin có số chiều $n - 1$ là một [siêu phẳng]{.idx}.
:::

::: lean def:afg-affine-subspace
:::

Phương $W$ là tập các hiệu $Q - R$ với $Q, R \in S$. Các nghiệm của $Mx = b$, nếu có, tạo thành một không gian con afin của $F^n$ với phương $\{ x : Mx = 0 \}$.

::: proposition prop:afg-subspace-combinations (Không gian con và tổ hợp)
Một tập điểm khác rỗng $S$ là một không gian con afin khi và chỉ khi nó chứa mọi tổ hợp afin của mọi danh sách hữu hạn các điểm của nó.
:::

::: proof
Cho $S = P + W$ và $X_i = P + w_i$. Nếu $\sum_i \lambda_i = 1$, thì $\sum_i \lambda_i X_i = P + \sum_i \lambda_i w_i$ nằm trong $S$. Ngược lại, cho $S$ chứa các tổ hợp afin của các điểm của nó, cố định $P \in S$, và cho $W = \{ Q - P : Q \in S \}$. Với $Q, R \in S$ và $t \in F$,
$$ (Q - P) + (R - P) = (Q + R - P) - P , \qquad t (Q - P) = \bigl( t Q + (1 - t) P \bigr) - P . $$
Các điểm $Q + R - P$ và $tQ + (1 - t)P$ là các tổ hợp afin của các điểm của $S$, nên cả hai vectơ nằm trong $W$. Do đó $W$ là một không gian con, và $S = P + W$.
:::

::: lean prop:afg-subspace-combinations
:::

Vậy một giao của các không gian con afin hoặc rỗng hoặc là một không gian con afin.

## Không gian con song song

::: definition def:afg-parallel (Không gian con song song)
**Các không gian con afin song song** là hai không gian con afin có các phương $W$ và $U$ thỏa $W \subseteq U$ hoặc $U \subseteq W$.
:::

::: lean def:afg-parallel
:::

Hai đường thẳng song song khi chúng có cùng phương, như $\ell$ và $m$ trong @fig:afg-parallel. Các không gian con song song với $W \subseteq U$ hoặc rời nhau hoặc lồng nhau: nếu $X$ nằm trong cả hai, thì $X + W \subseteq X + U$. Qua mỗi điểm $Q$ có đúng một không gian con afin $Q + W$ với phương $W$. Vậy $F^2$ là một mặt phẳng afin theo nghĩa của @def:hax-affine-plane với mỗi trường $F$.

::: figure fig:afg-parallel {fig=g2-afg-parallel width=0.6}
Hai mặt phẳng song song. Các đường thẳng $\ell$ và $m$ trong hai mặt phẳng song song với nhau, còn các đường thẳng $\ell$ và $n$ chéo nhau.
:::

## Bao afin và tính độc lập afin

::: definition def:afg-span (Bao afin)
**Bao afin** $\operatorname{aff} X$ của một tập điểm khác rỗng $X$ là giao của mọi không gian con afin chứa $X$.
:::

::: lean def:afg-span
:::

Theo @prop:afg-subspace-combinations, $\operatorname{aff} X$ là tập các tổ hợp afin của các danh sách hữu hạn điểm của $X$. Nếu $X = \{ P_0, \dots, P_k \}$, thì $\operatorname{aff} X = P_0 + \operatorname{span}(P_1 - P_0, \dots, P_k - P_0)$, với [[span|bao tuyến tính]] của A1.

::: definition def:afg-affine-independent (Độc lập afin và cơ sở afin)
Các điểm $P_0, \dots, P_k$ là **độc lập afin** nếu các vectơ $P_1 - P_0, \dots, P_k - P_0$ độc lập tuyến tính. Một **cơ sở afin** của $\mathcal{A}$ là một danh sách các điểm độc lập afin có bao afin là $\mathcal{A}$.
:::

::: lean def:afg-affine-independent
:::

Nếu $\sum_i \lambda_i = 0$, thì $\sum_i \lambda_i P_i = \sum_{i \ge 1} \lambda_i (P_i - P_0)$. Vậy các điểm độc lập afin khi và chỉ khi $\sum_i \lambda_i P_i = 0$ với $\sum_i \lambda_i = 0$ buộc mọi $\lambda_i = 0$, và việc chọn $P_0$ không quan trọng. Một cơ sở afin của một không gian có số chiều $n$ có $n + 1$ điểm, như trong @thm:afg-barycentric-unique.

## Phép nối hai không gian con

Phép nối $S \vee T$ của hai không gian con afin là $\operatorname{aff}(S \cup T)$. Ta dùng tổng $W + U$ của hai không gian con, với $\dim(W + U) = \dim W + \dim U - \dim(W \cap U)$ từ A1.

::: theorem thm:afg-join-dimension (Số chiều của phép nối)
Cho $S = P + W$ và $T = Q + U$ là các không gian con afin. Khi đó
$$ \dim (S \vee T) = \begin{cases} \dim(W + U) & \text{nếu } S \cap T \ne \emptyset , \\ \dim(W + U) + 1 & \text{nếu } S \cap T = \emptyset . \end{cases} $$
:::

::: proof
Trước hết, $S$ và $T$ gặp nhau khi và chỉ khi $Q - P \in W + U$. Nếu $X$ nằm trong cả hai, thì $Q - P = (X - P) - (X - Q)$ nằm trong $W + U$. Nếu $Q - P = w - u$ với $w \in W$ và $u \in U$, thì $P + w = Q + u$ nằm trong cả hai.

Cho $D = W + U + F (Q - P)$. Ta chứng minh $S \vee T = P + D$. Tập $P + D$ là một không gian con afin. Nó chứa $S = P + W$, và nó chứa $T$, vì $Q + u = P + (Q - P) + u$. Ngược lại, một không gian con afin chứa $S$ và $T$ có dạng $P + D'$. Phương $D'$ của nó chứa $W$, vectơ $Q - P$, và $(Q + u) - P$ với mỗi $u \in U$, nên nó chứa $U$ và $D'$ chứa $D$.

Vậy $\dim(S \vee T) = \dim D$, bằng $\dim (W + U)$ khi $Q - P \in W + U$ và bằng $\dim(W + U) + 1$ trong trường hợp còn lại.
:::

::: lean thm:afg-join-dimension
:::

::: corollary cor:afg-lines-planes (Đường thẳng và mặt phẳng) {lean="none: thư viện này chưa phát biểu kết quả này"}
1. Hai đường thẳng trong một mặt phẳng afin hoặc trùng nhau, hoặc song song, hoặc gặp nhau tại một điểm.
2. Hai mặt phẳng trong một không gian afin có số chiều $3$ hoặc trùng nhau, hoặc song song, hoặc gặp nhau theo một đường thẳng.
3. Trong một không gian afin có số chiều $3$, hai đường thẳng không gặp nhau và không song song sinh ra toàn bộ không gian.
:::

::: proof
(1) Cho các đường thẳng $\ell$ và $m$ có các phương $W$ và $U$ và rời nhau. Khi đó $\dim(W + U) + 1 \le 2$, nên $W + U$ có số chiều $1$, và $W = U$. (2) Cùng phép đếm đó cho hai mặt phẳng rời nhau cho $W = U$. Nếu chúng gặp nhau và khác nhau, thì $\dim(W \cap U) = 2 + 2 - 3 = 1$. (3) Ở đây $\dim(W + U) = 2$, nên phép nối có số chiều $3$.
:::

Các đường thẳng của phần (3) là [các đường thẳng chéo nhau]{.idx}, như $\ell$ và $n$ trong @fig:afg-parallel.

::: check chk:afg-subspaces
1. Tìm phương và số chiều của tập nghiệm của $x + y + z = 1$ trong $\mathbb{R}^3$.
2. Các điểm $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 1)$ và $(1, 1, -1)$ của $\mathbb{R}^3$ có độc lập afin không?
3. Trong $\mathbb{R}^3$ cho đường thẳng $\ell$ qua $(0, 0, 0)$ với phương $(1, 0, 0)$ và đường thẳng $m$ qua $(0, 1, 1)$ với phương $(0, 1, 0)$. Chúng có gặp nhau không? Số chiều của $\ell \vee m$ là bao nhiêu?
:::
