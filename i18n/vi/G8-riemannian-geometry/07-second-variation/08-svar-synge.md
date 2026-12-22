---
title: "Độ cong thiết diện dương"
source: content/../../../../../private/tmp/m3w-g3a-e7f2/g8c5/i18n/vi/G8-riemannian-geometry/07-second-variation/08-svar-synge.md
source_hash: "13ec1abf"
translator: agent
reviewed_by: ""
---

Trong @thm:svar-bonnet-myers, phép đẩy phải bằng $0$ tại hai đầu mút, và điều này có một cái giá. Trên một đường trắc địa đóng, một trường song song không tốn gì.

## Định lý Synge

::: lemma lem:svar-synge (Đường trắc địa đóng)
Cho $M$ có độ cong thiết diện dương, và cho $\gamma \colon [0, L] \to M$ là một đường trắc địa đóng có tốc độ đơn vị, $\gamma'(L) = \gamma'(0)$. Cho $E$ là một trường đơn vị song song dọc theo $\gamma$ với $E \perp \gamma'$ và $E(L) = E(0)$. Khi đó với $s \ne 0$ nhỏ, các vòng kín $c_s(t) = \exp(sE(t))$ ngắn hơn $\gamma$. Chúng đồng luân tự do với $\gamma$.
:::

::: proof
Ánh xạ $f(s, t) = \exp(sE(t))$ là một phép đồng luân của các vòng kín. Các đường cong $s \mapsto f(s, t)$ là đường trắc địa, nên $Z = 0$. Vì $E' = 0$, đạo hàm cấp một của độ dài $L(c_s)$ tại $s = 0$ bằng $0$. Theo @eq:svar-length
$$ \frac{d^2}{ds^2} L(c_s) \Big|_{s=0} = I(E, E) = -\int_0^L K(E, \gamma') \, dt < 0 . $$ {#eq:svar-synge}
Vậy $L(c_s) < L$ với $s \ne 0$ nhỏ.
:::

@fig:svar-synge cho thấy các vòng kín như vậy trên một ellipsoid tròn xoay.

::: figure fig:svar-synge {fig=g8-svar-synge width=1.0}
(a) Xích đạo của ellipsoid tròn xoay có các bán trục $1$, $1$, $0.6$ và các vòng kín $\exp(sE)$ với $s = \pm 0.2$ và $\pm 0.4$, trong đó $E$ hướng về phía bắc. (b) Độ dài của các vòng kín. Độ dài là $6.283$ với $s = 0$, $5.957$ với $s = 0.2$ và $5.153$ với $s = 0.4$. Đường parabol nét đứt có đạo hàm cấp hai $-2\pi K = -17.45$, với $K = \frac{1}{0.36}$ trên xích đạo.
:::

::: theorem thm:svar-synge (Synge)
Cho $M$ là một đa tạp Riemann compact và liên thông có số chiều $n$ với độ cong thiết diện dương.

1. Nếu $n$ chẵn và $M$ định hướng được, thì $M$ đơn liên.
2. Nếu $n$ lẻ, thì $M$ định hướng được.
:::

Đây là **định lý Synge**.

::: proof
*Ý tưởng: nếu khẳng định sai, thì có một lớp vòng kín với một vòng kín ngắn nhất. Tính chẵn lẻ của $n$ cho một trường song song khép kín, nên vòng kín đó không ngắn nhất.*

*Phép vận chuyển và định hướng.* Dọc theo một vòng kín $c$, phép vận chuyển song song là một ánh xạ trực giao của $T_{c(0)}M$. Ta nói rằng $c$ đảo ngược định hướng nếu định thức của nó là $-1$. Một định hướng được vận chuyển dọc theo $c$ là một nâng của $c$ lên phủ kép định hướng (@prop:stk-double-cover), và $c$ đảo ngược định hướng đúng khi nâng này không khép kín. Theo phép nâng các đồng luân, điều này chỉ phụ thuộc lớp đồng luân tự do của $c$. Nếu không vòng kín nào đảo ngược định hướng, thì phép vận chuyển từ một điểm cho một định hướng của $M$.

*Lớp vòng kín.* Giả sử định lý sai. Trong trường hợp 1, có một vòng kín không đồng luân tự do với một vòng kín hằng. Trong trường hợp 2, có một vòng kín đảo ngược định hướng, nên nó cũng không đồng luân tự do với một vòng kín hằng. Gọi $\mathcal{C}$ là lớp của nó. Theo @thm:hori-closed-geodesic, $\mathcal{C}$ chứa một vòng kín ngắn nhất $\gamma$, và đó là một đường trắc địa đóng. Ta cho nó tốc độ đơn vị.

*Vectơ cố định.* Gọi $P$ là phép vận chuyển song song quanh $\gamma$. Nó cố định $\gamma'(0)$. Gọi $Q$ là thu hẹp của nó lên $\gamma'(0)^\perp$, không gian có số chiều $n - 1$. Trong trường hợp 1, $\det P = 1$, và trong trường hợp 2, $\det P = -1$. Vậy trong cả hai trường hợp
$$ \det Q = \det P = (-1)^n . $$ {#eq:svar-parity}
Giả sử $1$ không phải là một giá trị riêng của ánh xạ trực giao $Q$. Các giá trị riêng khác của nó là $-1$ và các cặp $e^{\pm i\theta}$ có tích $1$. Vậy số các giá trị riêng $-1$ có cùng tính chẵn lẻ với $n - 1$, và $\det Q = (-1)^{n-1}$, trái với @eq:svar-parity. Do đó có một vectơ đơn vị $e \perp \gamma'(0)$ với $Qe = e$. Trường song song $E$ với $E(0) = e$ khép kín. Theo @lem:svar-synge, có một vòng kín ngắn hơn trong $\mathcal{C}$. Đây là một mâu thuẫn.
:::

::: corollary cor:svar-even (Số chiều chẵn)
Cho $M$ compact và liên thông với độ cong thiết diện dương, và cho $n$ chẵn. Khi đó $\pi_1(M)$ tầm thường hoặc có hai phần tử.
:::

::: proof
Nếu $M$ định hướng được, nó đơn liên theo @thm:svar-synge. Nếu không, phủ định hướng $\tilde{M} \to M$ của nó liên thông, compact và định hướng được, và nó có $K > 0$ với mêtric của @prop:rmet-covering-metric. Theo @thm:svar-synge, $\tilde{M}$ đơn liên. Phủ này có hai lá, nên $\pi_1(M)$ có hai phần tử (@thm:covr-deck-group).
:::

::: example ex:svar-projective-product (Các không gian xạ ảnh và tích của chúng)
Với $n$ chẵn, không gian $\mathbb{R}P^n$ có nhóm cơ bản gồm hai phần tử và không định hướng được. Với $n$ lẻ, nó định hướng được (@prop:stk-projective), đúng như phần 2 đòi hỏi. Phần 1 cần số chiều chẵn: $\mathbb{R}P^3$ có $K = 1$, định hướng được và không đơn liên.

Đa tạp $\mathbb{R}P^2 \times \mathbb{R}P^2$ có nhóm cơ bản gồm bốn phần tử (@cor:covr-rpn, @prop:fgrp-product). Vậy theo @cor:svar-even, nó không có mêtric nào với độ cong thiết diện dương, mặc dù mêtric tích có $\operatorname{Ric} > 0$. Về $S^2 \times S^2$, định lý Synge không nói gì. Hopf hỏi liệu đa tạp này có một mêtric với độ cong thiết diện dương hay không. Câu hỏi này còn mở [@ziller2014].
:::

## Định lý Frankel

Hai đường tròn lớn trên $S^2$ luôn gặp nhau. Điều này có một dạng tổng quát.

::: theorem thm:svar-frankel (Frankel)
Cho $M$ là một đa tạp Riemann đầy đủ và liên thông có số chiều $n$ với độ cong thiết diện dương. Cho $A, B \subseteq M$ là các [[totally-geodesic-submanifold|đa tạp con hoàn toàn trắc địa]] nhúng, compact, khác rỗng, với $\dim A + \dim B \ge n$. Khi đó $A \cap B \ne \emptyset$.
:::

Đây là **định lý Frankel**.

::: proof
Giả sử $A \cap B = \emptyset$. Các tập compact $A$ và $B$ có khoảng cách $\ell > 0$, và có $p \in A$ và $q \in B$ với $d(p, q) = \ell$. Theo @thm:hori-hopf-rinow, có một đường trắc địa ngắn nhất $\gamma \colon [0, \ell] \to M$ có tốc độ đơn vị từ $p$ đến $q$. Không đường cong nào từ $A$ đến $B$ ngắn hơn, nên $\gamma$ vuông góc với $A$ và $B$ (@cor:rgeo-perpendicular).

Gọi $P \colon T_pM \to T_qM$ là phép vận chuyển song song dọc theo $\gamma$. Cả $P(T_pA)$ và $T_qB$ đều nằm trong $\gamma'(\ell)^\perp$, không gian có số chiều $n - 1$. Tổng các số chiều của chúng ít nhất là $n$. Vậy chúng có một vectơ đơn vị chung. Điều này có nghĩa là có một trường đơn vị song song $E \perp \gamma'$ dọc theo $\gamma$ với $E(0) \in T_pA$ và $E(\ell) \in T_qB$.

Đặt $c_s(t) = \exp(sE(t))$. Vì $A$ và $B$ hoàn toàn trắc địa, $c_s(0) \in A$ và $c_s(\ell) \in B$ với $s$ nhỏ. Các đường cong $s \mapsto c_s(t)$ là đường trắc địa, nên $Z = 0$. Biến phân bậc nhất bằng $0$, vì $E \perp \gamma'$. Theo @eq:svar-length, biến phân bậc hai là $-\int_0^\ell K(E, \gamma') \, dt < 0$. Vậy $c_s$ ngắn hơn $\ell$ với $s \ne 0$ nhỏ, mâu thuẫn.
:::

::: example ex:svar-frankel (Các không gian con xạ ảnh)
Trong $\mathbb{C}P^n$, các không gian con $\mathbb{C}P^a$ và $\mathbb{C}P^b$ là các tập điểm cố định của các phép đẳng cự, nên chúng hoàn toàn trắc địa (@prop:rgeo-fixed-set). Chúng gặp nhau nếu $a + b \ge n$, như đại số tuyến tính cũng cho thấy. Trong $S^2 \times S^2$ với mêtric tích, $S^2 \times \{x\}$ và $S^2 \times \{y\}$ rời nhau với $x \ne y$, và tổng các số chiều là $4$. Ở đó $K$ có không điểm. Vậy với một mêtric có $K > 0$ trên $S^2 \times S^2$, hai mặt cầu này không thể cùng hoàn toàn trắc địa.
:::

::: check chk:svar-synge
1. Chứng minh của @lem:svar-synge không còn đúng ở đâu với một đường trắc địa đóng của một xuyến phẳng?
2. Ánh xạ $Q$ là gì với một đường tròn lớn của $S^n$, và với đường trắc địa đóng ngắn nhất của $\mathbb{R}P^n$?
3. Một $M$ compact có số chiều $4$ với $K > 0$ có thể chứa hai mặt hoàn toàn trắc địa rời nhau không?
:::
