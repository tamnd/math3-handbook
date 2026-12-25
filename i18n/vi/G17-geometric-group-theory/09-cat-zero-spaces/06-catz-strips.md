---
title: "Dải phẳng"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/06-catz-strips.md
source_hash: "b090222c"
translator: agent
reviewed_by: ""
---

Nếu hai đường trắc địa hai phía luôn ở gần nhau, thì giữa chúng có một dải phẳng (@fig:catz-strip). Trong mục này, đường thẳng nghĩa là đường trắc địa hai phía. Hai đường thẳng $c, c'$ là song song nếu $d(c(t), c'(t))$, với $t \in \mathbb{R}$, bị chặn.

::: theorem thm:catz-flat-strip (Định lý dải phẳng)
Cho $c$ và $c'$ là hai đường thẳng song song trong một không gian CAT(0) $X$. Sau một phép dịch tham số của $c'$, có một số $D \geq 0$ với
$$ d(c(s), c'(t))^2 = D^2 + (s - t)^2 \qquad \text{với mọi } s, t \in \mathbb{R} . $$ {#eq:catz-strip}
Có một phép đẳng cự từ dải $\mathbb{R} \times [0, D] \subset E^2$ đến tập lồi nhỏ nhất chứa cả hai đường thẳng. Nó biến $(t, 0)$ thành $c(t)$ và $(t, D)$ thành $c'(t)$.
:::

::: figure fig:catz-strip {fig=g17-catz-strip width=1.0}
(a) Hai đường thẳng song song và dải giữa chúng. Dấu bằng trong bất đẳng thức tam giác trên đoạn tô màu cho thấy ánh xạ từ dải trong mặt phẳng bảo toàn khoảng cách. (b) Ba đường thẳng đôi một song song, với một đường đi qua cả ba. Một độ dịch $b$ trên đoạn từ $c_1$ đến $c_2$ sẽ làm cho $c$ quá ngắn.
:::

::: proof
*Khoảng cách giữa hai đường thẳng.* Với mỗi $a \in \mathbb{R}$, hàm $t \mapsto d(c(t + a), c'(t))$ là lồi và bị chặn trên $\mathbb{R}$, nên nó là hàm hằng. Vậy $d(c(s), c'(t))^2 = h(s - t)$ với một hàm liên tục $h$. Ta có $\sqrt{h(u)} \geq |u| - \sqrt{h(0)}$, nên $h$ có một giá trị nhỏ nhất $D^2$. Dịch tham số của $c'$ sao cho $h(0) = D^2$. Khi đó $c(0)$ là điểm của $c$ gần $c'(0)$ nhất, và @prop:catz-projection cho $h(u) \geq D^2 + u^2$ với mọi $u$. Tứ giác $c(0), c(u), c'(u), c'(0)$ có các cạnh $|u|, D, |u|, D$ và các đường chéo với bình phương là $h(-u)$ và $h(u)$. Theo @eq:catz-four-points, ta có
$$ h(u) + h(-u) \leq 2D^2 + 2u^2 . $$
Vậy $h(u) = D^2 + u^2$, và đây là @eq:catz-strip. Nếu $D = 0$, thì $c = c'$. Bây giờ giả sử $D > 0$.

*Dải.* Với $\lambda \in [0, 1]$, cho $c_\lambda(t)$ là điểm ở tỉ lệ $\lambda$ của $[c(t), c'(t)]$. Đặt $\Phi(t, \lambda D) = c_\lambda(t)$. Trước hết ta chứng tỏ rằng $\Phi$ không làm tăng khoảng cách nào. Cho $p = (s, \lambda D)$ và $q = (t, \mu D)$. Theo @eq:catz-strip, tam giác $c(s), c(t), c'(t)$ có tam giác so sánh $(s, 0), (t, 0), (t, D)$. Vậy $d(c(s), \Phi(q)) \leq |(s, 0) - q|$, và tương tự $d(c'(s), \Phi(q)) \leq |(s, D) - q|$. Điểm $\Phi(p)$ nằm ở tỉ lệ $\lambda$ của $[c(s), c'(s)]$. Với @eq:catz-fraction và @eq:catz-stewart, ta được $d(\Phi(p), \Phi(q)) \leq |p - q|$.

Bây giờ cho $\lambda < \mu$. Trong mặt phẳng, đường thẳng thông thường qua $p$ và $q$ cắt hai đường biên tại các điểm $P = (s_0, 0)$ và $Q = (t_0, D)$, theo thứ tự $P, p, q, Q$. Do đó ta có
$$ \begin{aligned} |P - Q| = d(\Phi(P), \Phi(Q)) &\leq d(\Phi(P), \Phi(p)) + d(\Phi(p), \Phi(q)) + d(\Phi(q), \Phi(Q)) \\ &\leq |P - p| + |p - q| + |q - Q| = |P - Q| . \end{aligned} $$
Mọi bất đẳng thức đều là đẳng thức, nên $d(\Phi(p), \Phi(q)) = |p - q|$. Với $\lambda = \mu$, điều này suy ra từ tính liên tục.

*Tập lồi nhỏ nhất.* Phép đẳng cự $\Phi$ biến các đoạn thẳng thành các đường trắc địa, và các đường này là duy nhất trong $X$. Vậy ảnh của dải là lồi. Một tập lồi chứa $c$ và $c'$ thì chứa mọi đoạn trắc địa $[c(t), c'(t)]$, và do đó chứa toàn bộ ảnh này.
:::

Đây là **định lý dải phẳng**. Trong $\mathbb{H}^2$, bất đẳng thức trong phần 3 của @prop:catz-examples là ngặt nếu các đỉnh không nằm trên một đường thẳng. Vậy $\mathbb{H}^2$ không chứa dải phẳng nào với $D > 0$, và hai đường thẳng song song có cùng một ảnh.

## Mọi đường thẳng song song

Ta nói rằng hai đường thẳng $c, c'$ khớp nhau nếu @eq:catz-strip đúng với chúng mà không cần dịch tham số. Theo định lý, với mỗi đường thẳng song song với $c$, có đúng một phép dịch tham số làm cho nó khớp với $c$. Hai đường thẳng khớp với $c$ có khớp với nhau không? Các độ dịch có thể cộng dồn lại khi ta đi hết một vòng. Chứng minh tiếp theo loại trừ điều này bằng một đường đi.

::: proposition prop:catz-product (Các đường thẳng song song tạo thành một tích)
Cho $c$ là một đường thẳng trong một không gian CAT(0) $X$, và cho $X_c$ là hợp của mọi đường thẳng song song với $c$. Khi đó $X_c$ là lồi. Hơn nữa, có một không gian CAT(0) $Y$ và một phép đẳng cự $Y \times \mathbb{R} \to X_c$ biến các tập $\{y\} \times \mathbb{R}$ thành các đường thẳng song song với $c$. Nếu $X$ đầy đủ, thì $X_c$ và $Y$ cũng vậy.
:::

::: proof
*Không có độ dịch.* Cho $c_1$ và $c_2$ khớp với $c$, với các khoảng cách $D_1$ và $D_2$. Chúng song song với nhau, nên theo @thm:catz-flat-strip có $D_3 \geq 0$ và một độ dịch $b$ với $d(c_1(s), c_2(t))^2 = D_3^2 + (t - s + b)^2$. Đặt $a = D_1 + D_2 + D_3$. Với $s \in \mathbb{R}$, xét các điểm
$$ c(0) , \qquad c_1(D_1 s) , \qquad c_2((D_1 + D_3)s - b) , \qquad c(as - b) $$
(@fig:catz-strip). Theo @eq:catz-strip, các khoảng cách liên tiếp giữa chúng là $D_1\sqrt{1 + s^2}$, $D_3\sqrt{1 + s^2}$ và $D_2\sqrt{1 + s^2}$. Điểm đầu và điểm cuối cách nhau một khoảng $|as - b|$. Vậy $a^2(1 + s^2) \geq (as - b)^2$, tức là
$$ a^2 \geq b^2 - 2abs \qquad \text{với mọi } s \in \mathbb{R} . $$
Điều này buộc $ab = 0$. Nếu $a = 0$, thì $c_1 = c = c_2$ và $b = 0$. Vậy $b = 0$ trong mỗi trường hợp, và $c_1$ và $c_2$ khớp nhau.

*Tích.* Cho $Y$ là tập mọi đường thẳng khớp với $c$, với khoảng cách $d(c_1, c_2) = d(c_1(0), c_2(0))$. Vì hai đường thẳng bất kỳ trong số đó khớp nhau, ánh xạ $(c_1, t) \mapsto c_1(t)$ là một phép đẳng cự từ $Y \times \mathbb{R}$ đến $X_c$. Cho $c_1, c_2 \in Y$. Dải giữa chúng gồm các đường thẳng khớp với $c_1$. Theo bước đầu tiên, áp dụng cho các đường thẳng khớp với $c_1$, chúng cũng khớp với $c$. Vậy $X_c$ chứa dải này và là lồi. Tập $\{c'(0) : c' \in Y\}$ cũng là lồi, nên $Y$ là một không gian CAT(0).

*Tính đầy đủ.* Nếu $X$ đầy đủ và $c_n \in Y$ là một dãy Cauchy, thì các giới hạn $c_\infty(t) = \lim c_n(t)$ tồn tại, và $c_\infty$ là một đường thẳng khớp với $c$. Vậy $Y$ và $X_c$ là đầy đủ.
:::

Với $X = E^n$, không gian $Y$ là $E^{n-1}$. Với $X = T \times \mathbb{R}$, trong đó $T$ là một cây, và đường thẳng $c = \{y\} \times \mathbb{R}$, không gian này là $T$.

::: corollary cor:catz-min (Tập có độ dời nhỏ nhất là một tích)
Cho $g$ là một phép đẳng cự hyperbolic của một không gian CAT(0) $X$. Khi đó $\operatorname{Min}(g)$ đẳng cự với $Y \times \mathbb{R}$, trong đó $Y$ là một không gian CAT(0), và $g(y, t) = (y, t + \ell(g))$. Nếu một phép đẳng cự $h$ của $X$ giao hoán với $g$, thì $h$ biến $\operatorname{Min}(g)$ thành chính nó. Khi đó có một phép đẳng cự $h'$ của $Y$ và một số $\tau(h)$ với $h(y, t) = (h'(y), t + \tau(h))$. Nếu $X$ đầy đủ, thì $Y$ cũng vậy.
:::

::: proof
Theo @prop:catz-axis, tập $\operatorname{Min}(g)$ là hợp của các đường thẳng $c$ với $gc(t) = c(t + \ell(g))$. Với hai đường thẳng $c, c'$ như vậy, hàm $d(c(t), c'(t))$ có chu kỳ $\ell(g)$. Vậy nó bị chặn, và $c, c'$ song song. Cố định một đường thẳng $c$ như vậy, và cho $X_c = Y_c \times \mathbb{R}$ như trong @prop:catz-product. Khi đó $\operatorname{Min}(g)$ là một hợp của các tập $\{y\} \times \mathbb{R}$. Vậy nó là $Y \times \mathbb{R}$ với $Y \subseteq Y_c$, và $Y$ là lồi, vì $\operatorname{Min}(g)$ là lồi. Nếu $X$ đầy đủ, thì tập đóng $\operatorname{Min}(g)$ là đầy đủ, và $Y$ cũng vậy.

Cho $hg = gh$. Khi đó $hc$ lại là một đường thẳng với $ghc(t) = hc(t + \ell(g))$. Vậy $h$ biến mỗi đường thẳng $\{y\} \times \mathbb{R}$ thành một đường thẳng $\{h'(y)\} \times \mathbb{R}$, và biến $(y, t)$ thành $(h'(y), t + \tau_y)$. Khoảng cách giữa hai đường thẳng $y, y'$ là khoảng cách giữa $(y, 0)$ và $(y', 0)$, và chỉ các điểm có tọa độ thứ hai bằng nhau mới đạt được khoảng cách này. Vì $h$ bảo toàn khoảng cách, $h'$ là một phép đẳng cự và $\tau_y = \tau_{y'}$. Ánh xạ $h^{-1}$ cũng giao hoán với $g$, nên $h'$ là toàn ánh.
:::

::: check chk:catz-strips
1. Những đường thẳng nào song song với một đường thẳng $c \subset T \times \{0\}$ trong tích của một cây $T$ và $\mathbb{R}$?
2. Cho $h$ là phép đối xứng trượt của @ex:catz-isometries. Tìm $Y$, $h'$ và $\tau(h)$ trong @cor:catz-min với $g = h$ và với $g = h^2$.
:::
