---
title: "Lời giải"
source: content/G26-convex-geometry/03-polytopes/solutions.md
source_hash: "2503cb2b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pltp-opening

1. Một đỉnh $x \in \{\pm 1\}^3$ đi tới $(2, 0)$ nếu $x_1 - x_3 = 2$ và $x_2 = x_3$. Điều kiện thứ nhất cho $x_1 = 1$ và $x_3 = -1$, nên chỉ có đỉnh $(1, -1, -1)$ đi tới đó.
2. Ta có $(\frac12, \frac14, 0) = \frac12 e_1 + \frac14 e_2 + \frac18 e_3 + \frac18 (-e_3)$. Các trọng số đều $\ge 0$ và tổng của chúng bằng $1$.
3. Đa diện chữ thập trong $\mathbb{R}^4$ là tập các $x$ sao cho $|x_1| + |x_2| + |x_3| + |x_4| \le 1$. Mô tả này cần $2^4 = 16$ bất đẳng thức $\langle \varepsilon, x \rangle \le 1$, trong đó $\varepsilon \in \{\pm 1\}^4$. Đa diện này có $8$ đỉnh $\pm e_i$.
:::

::: answer chk:pltp-elimination

1. Các hàng là $-t \le 0$, $x + t \le 1$ và $-x + t \le 1$. Hệ số của $t$ âm trong hàng thứ nhất và dương trong hai hàng kia. Các tổng cho $x \le 1$ và $-x \le 1$, nên hình chiếu là $[-1, 1]$.
2. Một bước cho $pq + r$ hàng, trong đó $p + q + r = 10$. Số này lớn nhất khi $r = 0$ và $p = q = 5$, và khi đó có $25$ hàng.
3. Đúng cho cả hai câu. Tập rỗng là $\operatorname{conv} \varnothing$, và $\varnothing$ là một tập hữu hạn. Nó cũng là tập nghiệm bị chặn của một hàng $\langle 0, x \rangle \le -1$.
:::

::: answer chk:pltp-main

1. Nón này là tập các $x$ sao cho $x_2 \ge |x_1|$. Nó bằng $\operatorname{pos}\{(1, 1), (-1, 1)\}$.
2. Lấy $y = (0, 1)$. Khi đó $\langle (1, 0), y \rangle = 0 \le 0$, $\langle (2, -1), y \rangle = -1 \le 0$ và $\langle (1, 1), y \rangle = 1 > 0$. Vậy trường hợp 2 của @cor:pltp-farkas xảy ra, và trường hợp 1 không xảy ra.
3. Nửa dải là $\operatorname{conv}\{(0, 0), (1, 0)\} + \operatorname{pos}\{(0, 1)\}$.
:::

::: answer chk:pltp-faces

1. Đánh số các hàng là $1$, $2$, $3$. Các đỉnh $0$, $e_1$ và $e_2$ có các tập tích cực $\{1, 2\}$, $\{2, 3\}$ và $\{1, 3\}$. Các cạnh $[0, e_1]$, $[0, e_2]$ và $[e_1, e_2]$ là $P_{\{2\}}$, $P_{\{1\}}$ và $P_{\{3\}}$. Tam giác là $P_\varnothing$, và mặt rỗng là $P_{\{1, 2, 3\}}$.
2. Không. Tại $(1, 0, 0)$ chỉ hàng $x_1 \le 1$ là tích cực. Pháp tuyến $e_1$ của hàng này sinh ra một không gian có số chiều $1 < 3$, nên điểm đó không phải là đỉnh. Nó là tâm của một mặt tối đa.
3. Các hàng tích cực tại $(1, 1, 1)$ là $x_i \le 1$, $i = 1, 2, 3$. Theo @lem:pltp-normal-cone, nón pháp tuyến là $\operatorname{pos}\{e_1, e_2, e_3\}$, tức là tập các $u$ sao cho $u \ge 0$.
:::

::: answer chk:pltp-polar

1. Theo @thm:pltp-polar, phần 1, tập cực có các hàng $-y_1 - y_2 \le 1$, $2y_1 - y_2 \le 1$ và $-y_1 + 2y_2 \le 1$. Các cặp hàng cắt nhau tại $(0, -1)$, $(-1, 0)$ và $(1, 1)$. Vậy tập cực là $\operatorname{conv}\{(1, 1), (0, -1), (-1, 0)\}$.
2. Theo @prop:pltp-polar-faces, các mặt có số chiều $k$ của $P$ tương ứng với các mặt có số chiều $3 - k$ của $P^\circ$. Vậy f-vectơ của $P^\circ$ là danh sách đảo ngược, tức là lại bằng $(5, 10, 10, 5)$.
3. Nó vừa là đa diện đơn vừa là đa diện đơn hình. Mỗi đỉnh của một đa giác nằm trong đúng hai cạnh, và mỗi cạnh là một đoạn thẳng, tức là một đơn hình có số chiều $1$.
:::

::: answer chk:pltp-fans

1. Với hình vuông, bốn góc phần tư đóng ứng với các đỉnh, bốn tia $\operatorname{pos}\{\pm e_1\}$ và $\operatorname{pos}\{\pm e_2\}$ ứng với các cạnh, và $\{0\}$ ứng với chính hình vuông. Với đoạn thẳng, các nửa mặt phẳng $u_1 \le 0$ và $u_1 \ge 0$ ứng với $0$ và $e_1$, và đường thẳng $u_1 = 0$ ứng với chính đoạn thẳng.
2. Tổng là $\frac12 (e_1 + e_2) + [-e_1, e_1] + [-e_2, e_2] + [-\frac12 (e_1 + e_2), \frac12 (e_1 + e_2)]$. Theo @prop:pltp-zonotope, $F(Z, u)$ là một cạnh khi và chỉ khi $u$ trực giao với đúng một trong các vectơ $e_1$, $e_2$ và $e_1 + e_2$. Điều này cho sáu tia, nên có $6$ cạnh.
3. Câu thứ nhất: có. Với mỗi $u$, hai mặt $F([0, 1]^2, u)$ và $F([0, 2] \times [0, 1], u)$ cùng là một đỉnh, cùng là một cạnh, hoặc cùng là cả hình chữ nhật. Câu thứ hai: không. Với $u = (1, 0)$, hình vuông có một cạnh, còn $[0, 1] \times \{0\}$ có đỉnh $(1, 0)$.
:::

::: answer chk:pltp-moving

1. Đỉnh chóp của nó nằm trong bốn mặt tối đa, và $4 > 3$. Nếu mỗi mặt tối đa có một hàng, thì đỉnh chóp có bốn hàng tích cực. Các pháp tuyến của chúng có hạng $3$, nên đỉnh chóp là một đỉnh có nhiều hơn $3$ hàng tích cực.
2. Xếp các hàng theo thứ tự $x_1 \le 1$, $-x_1 \le 1$, $x_2 \le 1$, $-x_2 \le 1$. Khi đó $P(t) = [-1 - t_2, 1 + t_1] \times [-1 - t_4, 1 + t_3]$. Tập này là một hình chữ nhật có điểm trong khi và chỉ khi $t_1 + t_2 > -2$ và $t_3 + t_4 > -2$. Khi đó nó có quạt của hình vuông.
3. Điểm $x_J(t)$ chỉ phụ thuộc vào các $t_j$ sao cho $j \in J$, nên $\langle u_i, x_J(t(s)) \rangle - h_i$ là một tổ hợp của $1$ và các $s^j$, $j \in J$. Vì $i \notin J$, số hạng $-s^i$ không thể bị triệt tiêu.
:::

::: answer chk:pltp-examples

1. Ta có $h_Z(u) = |u_1| + |u_2| + |u_1 + u_2|$. Khi $u$ không nằm trên ba đường thẳng, các bộ dấu của $(u_1, u_2, u_1 + u_2)$ cho các đỉnh $\pm(2, 2)$, $\pm(2, 0)$ và $\pm(0, 2)$. Chẳng hạn, $u_1 > 0 > u_2$ và $u_1 + u_2 > 0$ cho $e_1 - e_2 + (e_1 + e_2) = (2, 0)$.
2. Cả hai điểm đều biến $\{1, 2\}$ lên $\{1, 2\}$, tọa độ $3$ thành $3$ và tọa độ $4$ thành $4$. Mặt nhỏ nhất chứa cả hai điểm ứng với $(\{1, 2\}, \{3\}, \{4\})$. Mặt này có số chiều $4 - 3 = 1$, nên nó là cạnh nối hai điểm đó.
3. Tập $B_2$ gồm các ma trận có các hàng $(t, 1 - t)$ và $(1 - t, t)$, trong đó $t \in [0, 1]$. Vậy $F_{11} = F_{22} = \{ P_{(2,1)} \}$ và $F_{12} = F_{21} = \{ P_{(1,2)} \}$.
:::

## Bài tập

::: solution exr:pltp-five-points
Điểm $(1, 1)$ bằng $\frac13 ((0, 0) + (2, 0) + (1, 3))$, nên bao lồi là $P = \operatorname{conv}\{(0, 0), (2, 0), (3, 2), (1, 3)\}$. Gọi $Q$ là tập nghiệm của

$$ -y \le 0 , \qquad y - 3x \le 0 , \qquad 2x - y \le 4 , \qquad x + 2y \le 7 . $$

Bốn điểm thỏa mãn bốn hàng, nên $P \subseteq Q$. Trên $Q$ ta có $y \ge 0$, $x \ge y/3 \ge 0$ và $x \le 7$, nên $Q$ bị chặn. Theo @prop:pltp-faces, phần 4, một đỉnh của $Q$ có hai hàng tích cực độc lập. Sáu cặp hàng cắt nhau tại $(0, 0)$, $(2, 0)$, $(7, 0)$, $(-4, -12)$, $(1, 3)$ và $(3, 2)$. Các điểm $(7, 0)$ và $(-4, -12)$ vi phạm một hàng. Vậy các đỉnh của $Q$ nằm trong số bốn điểm kia, và $Q = \operatorname{conv} \operatorname{vert} Q \subseteq P$.

Vậy $P = Q$. Các đỉnh của nó là $(0, 0)$, $(2, 0)$, $(3, 2)$ và $(1, 3)$, vì mỗi điểm này nằm trong $Q$ và có hai hàng tích cực độc lập. Mỗi hàng thỏa mãn với dấu bằng tại hai đỉnh, nên nó cho một cạnh, tức là một mặt tối đa. Theo @thm:pltp-facets, phần 2, bốn hàng này là các bất đẳng thức của các mặt tối đa. Chương trình của chúng tôi tìm được cùng bốn hàng đó.
:::

::: solution exr:pltp-four-rows
Tập này bị chặn, vì trên nó ta có $0 \le x_1 \le 2$ và $0 \le x_2 \le 2$. Theo @prop:pltp-faces, phần 4, các đỉnh là các điểm của tập này có hai hàng tích cực độc lập. Sáu cặp hàng cho:

- $x_1 = 0$, $x_2 = 0$: điểm $(0, 0)$;
- $x_1 = 0$, $x_1 + 2x_2 = 4$: điểm $(0, 2)$;
- $x_1 = 0$, $3x_1 + x_2 = 6$: điểm $(0, 6)$, điểm này không thỏa mãn $x_1 + 2x_2 \le 4$;
- $x_2 = 0$, $x_1 + 2x_2 = 4$: điểm $(4, 0)$, điểm này không thỏa mãn $3x_1 + x_2 \le 6$;
- $x_2 = 0$, $3x_1 + x_2 = 6$: điểm $(2, 0)$;
- $x_1 + 2x_2 = 4$, $3x_1 + x_2 = 6$: khi đó $x_2 = 6 - 3x_1$ và $x_1 + 12 - 6x_1 = 4$, nên điểm đó là $(\frac85, \frac65)$.

Vậy các đỉnh là $(0, 0)$, $(0, 2)$, $(2, 0)$ và $(\frac85, \frac65)$. Chương trình của chúng tôi tìm được cùng danh sách đó.
:::

::: solution exr:pltp-hexagon-polar
Đặt $v_k = (\cos(k\pi/3), \sin(k\pi/3))$. Hình lục giác $H$ chứa hình tròn bán kính $\cos(\pi/6) = \frac{\sqrt3}{2}$, nên $0 \in \operatorname{int} H$. Theo @thm:pltp-polar, phần 1, $H^\circ = \{ y : \langle v_k, y \rangle \le 1, \ k = 0, \dots, 5 \}$.

Đặt $w_k = \frac{2}{\sqrt3} (\cos(\pi/6 + k\pi/3), \sin(\pi/6 + k\pi/3))$. Góc giữa $w_k$ và $v_j$ là $\pm\pi/6$, $\pm\pi/2$ hoặc $\pm 5\pi/6$. Vậy $\langle v_j, w_k \rangle$ bằng $1$ khi $j = k, k + 1$, và bằng $0$ hoặc $-1$ khi $j$ khác. Do đó $w_k \in H^\circ$ và có hai hàng tích cực độc lập, nên $w_k$ là một đỉnh theo @prop:pltp-faces, phần 4. Hai hàng $k$ và $k + 2$ cắt nhau tại một điểm có độ dài $2$ theo hướng của $v_{k+1}$, và điểm này không thỏa mãn hàng $k + 1$. Hai hàng $k$ và $k + 3$ song song.

Vậy $H^\circ = \operatorname{conv}\{w_0, \dots, w_5\}$. Đó là hình lục giác đều $H$ quay một góc $\pi/6$ rồi co giãn với hệ số $\frac{2}{\sqrt3}$. Chẳng hạn, $w_0 = (1, \frac{1}{\sqrt3})$ và $w_1 = (0, \frac{2}{\sqrt3})$.
:::

::: solution exr:pltp-cross-facets
Đặt $C = \operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$ và $Q = \{ x : |x_1| + \dots + |x_n| \le 1 \}$. Tập $Q$ lồi và chứa các điểm $\pm e_i$, nên $C \subseteq Q$. Ngược lại, cho $x \in Q$ và đặt $s = \sum_i |x_i|$. Khi đó

$$ x = \sum_i |x_i| \operatorname{sgn}(x_i) e_i + (1 - s) \Big( \tfrac12 e_1 + \tfrac12 (-e_1) \Big) $$

là một tổ hợp lồi của các điểm $\pm e_i$, nên $x \in C$. Vậy $C$ là tập nghiệm của $2^n$ hàng $\langle \varepsilon, x \rangle \le 1$, trong đó $\varepsilon \in \{\pm 1\}^n$.

Cố định $\varepsilon$. Tại các điểm $\pm e_i$, giá trị của $\langle \varepsilon, \cdot \rangle$ là $\pm \varepsilon_i$, nên $h_C(\varepsilon) = 1$, và giá trị lớn nhất đạt được tại đúng $n$ điểm $\varepsilon_i e_i$. Theo @prop:pltp-faces, phần 4, $F(C, \varepsilon) = \operatorname{conv}\{\varepsilon_1 e_1, \dots, \varepsilon_n e_n\}$. Đây là $n$ điểm độc lập afin, nên mặt này là một đơn hình có số chiều $n - 1$, tức là một mặt tối đa. Theo @thm:pltp-facets, phần 2, mỗi mặt tối đa là một trong $2^n$ mặt này, và các mặt này đôi một khác nhau. Vậy các mặt tối đa là $2^n$ đơn hình $\operatorname{conv}\{\varepsilon_i e_i\}$, với các bất đẳng thức $\langle \varepsilon, x \rangle \le 1$.
:::

::: solution exr:pltp-segments
Một đoạn thẳng $[p, q]$ bằng $\frac12(p + q) + [-a, a]$, trong đó $a = \frac12 (q - p)$. Vậy một tổng các đoạn thẳng là một zonotope $c + \sum_i [-a_i, a_i]$, và theo @prop:pltp-zonotope, các mặt của nó là $F(Z, u) = c + \sum_i \operatorname{sgn}\langle a_i, u \rangle a_i + \sum_{\langle a_i, u \rangle = 0} [-a_i, a_i]$.

Hai đoạn thẳng. Nếu $a_1$ và $a_2$ độc lập, thì tổng là hình bình hành có các đỉnh $c \pm a_1 \pm a_2$. Nếu chúng phụ thuộc, thì tổng là một đoạn thẳng song song với chúng, hoặc là một điểm nếu $a_1 = a_2 = 0$.

Ba đoạn thẳng có các phương đôi một độc lập. Ba đường thẳng $a_i^\perp$ đôi một khác nhau, nên chúng chia mặt phẳng thành sáu hình quạt mở. Khi $u$ nằm trong một hình quạt, $F(Z, u)$ là điểm $v_s = c + \sum_i s_i a_i$, trong đó $s_i = \operatorname{sgn}\langle a_i, u \rangle$. Các hình quạt khác nhau cho các bộ dấu $s$ khác nhau. Nếu $s' \ne s$, thì $\langle v_{s'}, u \rangle < \langle c, u \rangle + \sum_i |\langle a_i, u \rangle| = h_Z(u)$ khi $u$ nằm trong hình quạt của $s$, nên $v_{s'} \ne v_s$. Vậy $Z$ có sáu đỉnh. Trên mỗi tia trong sáu tia của các đường thẳng, $F(Z, u)$ là một cạnh, tức là một ảnh tịnh tiến của $[-a_i, a_i]$. Vậy tổng là một hình lục giác thỏa mãn $Z = 2c - Z$, và các cạnh đối diện của nó song song và có cùng độ dài.
:::

::: solution exr:pltp-compute-elimination
Viết các hàng dưới dạng $-z \le 0$, $x + z \le 2$, $y + z \le 2$, $x + y - z \le 1$, $-x \le 0$ và $-y \le 0$. Hệ số của $z$ dương trong các hàng 2 và 3, âm trong các hàng 1 và 4, và bằng $0$ trong các hàng 5 và 6. Theo @thm:pltp-fourier-motzkin, hình chiếu có $2 \cdot 2 + 2 = 6$ hàng

$$ x \le 2 , \quad y \le 2 , \quad 2x + y \le 3 , \quad x + 2y \le 3 , \quad x \ge 0 , \quad y \ge 0 . $$

Bốn hàng đầu đến từ tổng của hàng 2 và hàng 1, hàng 3 và hàng 1, hàng 2 và hàng 4, hàng 3 và hàng 4.

Hai hàng $2x + y \le 3$ và $y \ge 0$ cho $x \le \frac32$, nên có thể bỏ hàng $x \le 2$. Theo cùng cách, có thể bỏ hàng $y \le 2$. Bốn hàng còn lại thỏa mãn với dấu bằng trên các cạnh từ $(0, 0)$ đến $(0, \frac32)$, từ $(0, 0)$ đến $(\frac32, 0)$, từ $(\frac32, 0)$ đến $(1, 1)$ và từ $(0, \frac32)$ đến $(1, 1)$. Theo @thm:pltp-facets, phần 2, mỗi hàng trong số đó đều cần thiết. Các đỉnh của hình chiếu là $(0, 0)$, $(0, \frac32)$, $(\frac32, 0)$ và $(1, 1)$. Chẳng hạn, $(1, 1)$ đến từ điểm $(1, 1, 1)$.

Chương trình trong `examples/G26/polytopes` kiểm tra điều này trong kiểm thử `TestExercises` của nó. Chương trình khử $z$ bằng số học hữu tỉ chính xác, tìm được sáu hàng ở trên và bốn đỉnh, và tìm được cùng các đỉnh đó sau khi bỏ $x \le 2$ hoặc $y \le 2$.
:::

::: solution exr:pltp-farkas-rows
Cho $\lambda \ge 0$ sao cho $\sum_i \lambda_i a_i = 0$ và $\sum_i \lambda_i b_i < 0$. Nếu $x$ là một nghiệm của hệ, thì $0 = \langle \sum_i \lambda_i a_i, x \rangle = \sum_i \lambda_i \langle a_i, x \rangle \le \sum_i \lambda_i b_i < 0$. Điều này sai, nên hệ vô nghiệm.

Ngược lại, giả sử không có $\lambda$ nào như vậy. Áp dụng @cor:pltp-farkas trong $\mathbb{R}^{n+1}$ cho các vectơ $(a_i, b_i)$ và $(0, -1)$. Trường hợp 1 sẽ cho một $\lambda \ge 0$ sao cho $\sum_i \lambda_i a_i = 0$ và $\sum_i \lambda_i b_i = -1$, và ta đã loại trừ điều này. Vậy trường hợp 2 xảy ra: có một $(y, s)$ sao cho $\langle a_i, y \rangle + s b_i \le 0$ với mọi $i$ và $-s > 0$. Đặt $x = y / (-s)$. Khi đó $\langle a_i, x \rangle - b_i \le 0$ với mọi $i$, nên $x$ là một nghiệm.
:::

::: solution exr:pltp-products
Cho $K$ là một đa diện lồi thỏa mãn $0 \in \operatorname{int} K$. Khi đó $K^\circ = \{ y : h_K(y) \le 1 \}$, $h_K(0) = 0$, và $h_K(y) > 0$ khi $y \ne 0$, vì $\varepsilon y / |y| \in K$ khi $\varepsilon > 0$ đủ nhỏ.

Theo @prop:cvxh-combinations, một điểm của $P \oplus Q$ là một tổ hợp lồi $\sum_k \alpha_k (x_k, 0) + \sum_l \beta_l (0, w_l)$. Đặt $t = \sum_k \alpha_k$. Khi đó điểm này có dạng $(t x, (1 - t) w)$, trong đó $x \in P$, $w \in Q$ và $t \in [0, 1]$. Vậy $P \oplus Q = \{ (t x, (1 - t) w) : x \in P, \ w \in Q, \ t \in [0, 1] \}$, và điều tương tự đúng cho $P^\circ \oplus Q^\circ$.

Đẳng thức thứ nhất. Một điểm $(y, z)$ nằm trong $(P \times Q)^\circ$ khi và chỉ khi $\langle x, y \rangle + \langle w, z \rangle \le 1$ với mọi $x \in P$ và $w \in Q$, tức là $h_P(y) + h_Q(z) \le 1$. Nếu $(y, z) = (t y', (1 - t) z')$, trong đó $y' \in P^\circ$ và $z' \in Q^\circ$, thì $h_P(y) + h_Q(z) = t h_P(y') + (1 - t) h_Q(z') \le 1$. Ngược lại, đặt $\alpha = h_P(y)$ và $\beta = h_Q(z)$, trong đó $\alpha + \beta \le 1$, và đặt $t = \alpha$. Nếu $t > 0$, đặt $y' = y / t$. Khi đó $h_P(y') = 1$. Nếu $t = 0$, thì $y = 0$, và ta đặt $y' = 0$. Trong cả hai trường hợp, $y' \in P^\circ$ và $y = t y'$. Vì $\beta \le 1 - t$, các bước tương tự cho một $z' \in Q^\circ$ sao cho $z = (1 - t) z'$. Vậy $(P \times Q)^\circ = P^\circ \oplus Q^\circ$.

Đẳng thức thứ hai. Theo @thm:pltp-polar, phần 1, $P^\circ$ và $Q^\circ$ là các đa diện lồi nhận $0$ làm điểm trong. Đẳng thức thứ nhất áp dụng cho chúng, cùng với phần 2, cho $(P^\circ \times Q^\circ)^\circ = P^{\circ\circ} \oplus Q^{\circ\circ} = P \oplus Q$. Theo @cor:pltp-operations, tích $P^\circ \times Q^\circ$ là một đa diện lồi, và nó nhận $0$ làm điểm trong. Vậy theo phần 2, $(P \oplus Q)^\circ = (P^\circ \times Q^\circ)^{\circ\circ} = P^\circ \times Q^\circ$.
:::

::: solution exr:pltp-lean-interval
Tập $[\min s, \max s]$ lồi và chứa $s$, nên nó chứa bao lồi. Ngược lại, bao lồi chứa hai điểm $\min s$ và $\max s$ của $s$, nên nó chứa đoạn thẳng nối hai điểm đó, tức là chứa khoảng đóng này. Trong Mathlib, `Finset.min'` và `Finset.max'` là phần tử nhỏ nhất và phần tử lớn nhất của một tập hữu hạn khác rỗng. Đoạn mã dưới đây chạy được trên máy thử của chúng tôi với Mathlib.

```lean
import Mathlib.Analysis.Convex.Birkhoff

open Set

theorem convexHull_finset_eq_Icc (s : Finset ℝ) (hs : s.Nonempty) :
    convexHull ℝ (s : Set ℝ) = Icc (s.min' hs) (s.max' hs) := by
  apply Subset.antisymm
  · apply convexHull_min _ (convex_Icc _ _)
    intro x hx
    exact ⟨s.min'_le x hx, s.le_max' x hx⟩
  · rw [← segment_eq_Icc (s.min'_le _ (s.max'_mem hs))]
    exact segment_subset_convexHull (s.min'_mem hs) (s.max'_mem hs)
```
:::

::: solution exr:pltp-simple-and-simplicial
Ta dùng ba sự kiện về một đa diện lồi $P$ và một mặt $G$ của $P$.

(a) Một mặt $K$ của $P$ thỏa mãn $K \subseteq G$ là một mặt của $G$. Thật vậy, nếu $K = F(P, u)$ khác rỗng, thì các điểm của $K$ đạt giá trị $h_P(u) \ge h_G(u)$, nên $F(G, u) = G \cap K = K$.

(b) Cho $G = \operatorname{conv}\{p_0, \dots, p_k\}$, trong đó các điểm này độc lập afin. Với mỗi $i$, có một hàm afin $g$ trên $\mathbb{R}^n$ sao cho $g(p_i) = 1$ và $g(p_l) = 0$ khi $l \ne i$. Hàm này $\ge 0$ trên $G$. Vậy $\operatorname{conv}\{p_l : l \ne i\}$ là mặt của $G$ nơi $g$ nhỏ nhất, và $\{p_i\}$ là mặt nơi $g$ lớn nhất. Do đó các đỉnh của $G$ là $p_0, \dots, p_k$. Theo @prop:pltp-faces, phần 4, một mặt tối đa của $G$ là bao lồi của các đỉnh nằm trong nó. Mặt tối đa đó thiếu ít nhất một đỉnh và cần $k$ đỉnh, nên nó là một tập $\operatorname{conv}\{p_l : l \ne i\}$ nào đó.

(c) Nếu $F$ và $G$ là các mặt của $P$ và $F \subsetneq G$, thì $\dim F < \dim G$, theo (a) và @prop:pltp-faces, phần 3.

Bây giờ cho $P$ vừa là đa diện đơn vừa là đa diện đơn hình, $\dim P = d \ge 3$, và đặt $A = \operatorname{aff} P$. Cho $F$ là một mặt tối đa, có các đỉnh $w_1, \dots, w_d$. Theo (b) và @prop:pltp-faces, phần 5, $R_i = \operatorname{conv}\{w_l : l \ne i\}$ là một gờ của $P$. Theo @prop:pltp-ridge, gờ này nằm trong đúng một mặt tối đa $G_i \ne F$. Theo (a) và (b), các $w_l$, $l \ne i$, là các đỉnh của đơn hình $G_i$, nên $G_i = \operatorname{conv}(R_i \cup \{y_i\})$ với một đỉnh nữa $y_i$. Nếu $y_i \in F$, thì $G_i \subseteq F$, và (c) cho $G_i = F$. Vậy $y_i \notin F$.

Theo (c), mặt $G_i \cap F$ chứa $R_i$ và khác $F$. Theo (c) và (b), mặt đó bằng $R_i$. Vậy các mặt tối đa $G_1, \dots, G_d$ đôi một khác nhau. Đỉnh $w_j$ nằm trong $F$ và trong $d - 1$ mặt tối đa $G_i$, $i \ne j$. Vì $P$ là đa diện đơn, đây là tất cả các mặt tối đa chứa $w_j$.

Cố định $i \ne k$. Theo (b), $Q = \operatorname{conv}(\{w_l : l \ne i, k\} \cup \{y_i\})$ là một mặt tối đa của $G_i$, nên nó là một gờ của $P$. Gọi $H$ là mặt tối đa thứ hai chứa $Q$. Vì $d \ge 3$, có một $j \notin \{i, k\}$, và $w_j \in Q \subseteq H$. Vậy $H$ là $F$ hoặc là một $G_l$ nào đó, trong đó $l \ne j$. Ta có $H \ne F$, vì $y_i \in H$, và $H \ne G_i$. Vậy $H = G_l$, trong đó $l \ne i$. Mặt $G_l \cap F = R_l$ chứa mọi $w_m$, $m \ne i, k$, nên $l = k$. Khi đó $y_i$ là một đỉnh của $P$ nằm trong $G_k$, nên nó là một đỉnh của $G_k$, và từ $y_i \notin F$ ta được $y_i = y_k$.

Vậy mọi $y_i$ là cùng một điểm $y$. Đặt $T = \operatorname{conv}\{w_1, \dots, w_d, y\} \subseteq P$. Điểm $y$ không nằm trong $\operatorname{aff} F$, vì $P \cap \operatorname{aff} F = F$. Vậy $T$ là một đơn hình có số chiều $d$, và $\operatorname{aff} T = A$. Theo (b), các mặt tối đa của $T$ là $F$ và các $G_i$. Với mỗi mặt tối đa $G$ như vậy của $P$, chọn $u_G$ sao cho $G = F(P, u_G)$. Vì $G \subseteq T \subseteq P$, ta được $h_T(u_G) = h_P(u_G)$ và $F(T, u_G) = T \cap G = G$. Theo @thm:pltp-facets, phần 1, áp dụng cho $T$,

$$ T = A \cap \{ x : \langle x, u_G \rangle \le h_P(u_G) \text{ với } G = F, G_1, \dots, G_d \} . $$

Mỗi hàng này đúng trên $P$, nên $P \subseteq T$. Vậy $P = T$ là một đơn hình. Khi $d = 2$, khẳng định này sai, vì mỗi đa giác vừa là đa diện đơn vừa là đa diện đơn hình.
:::

::: solution exr:pltp-birkhoff-edges
Viết $B_n$ với các hàng $-x_{ij} \le 0$, và viết mỗi phương trình trong $2n$ phương trình về các tổng thành hai hàng. Cho $\sigma \ne \tau$, đặt $M = \frac12 (P_\sigma + P_\tau)$, và gọi $S$ là tập các $(i, j)$ sao cho $j = \sigma(i)$ hoặc $j = \tau(i)$. Các hàng tích cực tại $M$ là các phương trình và các hàng $-x_{ij} \le 0$, trong đó $(i, j) \notin S$. Theo @prop:pltp-faces, phần 2, mặt $G = \{ X \in B_n : x_{ij} = 0 \text{ với } (i, j) \notin S \}$ chứa $M$ trong phần trong tương đối của nó. Mỗi mặt $F$ chứa $M$ thỏa mãn $I(F) \subseteq I(M)$, nên $F = P_{I(F)} \supseteq G$.

Theo @thm:pltp-birkhoff, phần 1, và @prop:pltp-faces, phần 4, các đỉnh của $G$ là các $P_\rho$ sao cho $\rho(i) \in \{\sigma(i), \tau(i)\}$ với mọi $i$. Đặt $\pi = \sigma^{-1}\tau$. Nếu $\sigma(i) = \tau(i)$, thì hàng $i$ và cột $\sigma(i)$ chỉ có một phần tử thuộc $S$, nên $\rho(i) = \sigma(i)$. Các hàng và cột còn lại tạo thành một đồ thị mà các cạnh nằm trong $S$, và mỗi nút của đồ thị có hai cạnh. Xuất phát từ hàng $i$, cạnh $(i, \tau(i))$ rồi cạnh của $\sigma$ trong cột $\tau(i)$ dẫn tới hàng $\sigma^{-1}\tau(i) = \pi(i)$. Vậy các chu trình của đồ thị tương ứng với các chu trình có độ dài ít nhất $2$ của $\pi$. Trong mỗi chu trình như vậy, $\rho$ lấy tất cả các cạnh của $\sigma$ hoặc tất cả các cạnh của $\tau$. Vậy $G$ có $2^r$ đỉnh, trong đó $r$ là số các chu trình như vậy của $\pi$.

Nếu $r = 1$, thì $G$ chỉ có hai đỉnh $P_\sigma$ và $P_\tau$, nên $G = [P_\sigma, P_\tau]$ là một cạnh. Nếu $r \ge 2$, giả sử $[P_\sigma, P_\tau]$ là một mặt. Mặt này chứa $M$, nên nó chứa $G$ và $2^r \ge 4$ đỉnh của $G$. Nhưng mỗi điểm của đoạn thẳng khác $P_\sigma$ và $P_\tau$ không phải là điểm cực biên của $B_n$. Điều này mâu thuẫn, nên $[P_\sigma, P_\tau]$ không phải là một cạnh.

Trong $S_3$, mỗi $\pi \ne \mathrm{id}$ là một phép chuyển vị hoặc một chu trình độ dài $3$, nên nó là một chu trình. Vậy hai đỉnh bất kỳ trong sáu đỉnh của $B_3$ sinh ra một cạnh, và $f_1(B_3) = \binom{6}{2} = 15$. Kết quả này khớp với f-vectơ $(6, 15, 18, 9)$ mà chương trình của chúng tôi tìm được.
:::

::: solution exr:pltp-permutahedron-rows
Gọi $Q$ là tập ở vế phải, và gọi $H$ là siêu phẳng $\sum_i x_i = n(n + 1)/2$. Với mỗi đỉnh $p = (\sigma(1), \dots, \sigma(n))$, tổng của mọi tọa độ là $1 + \dots + n$. Cho $S$ sao cho $|S| = k$. Các số $p_i$, $i \in S$, là $k$ số nguyên dương đôi một khác nhau, nên tổng của chúng ít nhất là $1 + \dots + k = k(k + 1)/2$. Tập $Q$ lồi, nên $\Pi_n \subseteq Q$.

Ngược lại, $\Pi_n \subseteq H$ và theo @prop:pltp-permutahedron, phần 2, $\dim \Pi_n = n - 1$, nên $\operatorname{aff} \Pi_n = H$. Trong chứng minh của phần 2, mặt $F(\Pi_n, u)$ chỉ phụ thuộc vào phân hoạch có thứ tự thành các tập mức của $u$, và các mặt tối đa ứng với các phân hoạch $(S, S')$ gồm hai khối. Vectơ $u = -\mathbb{1}_S$, có tọa độ $-1$ trên $S$ và $0$ ở mọi chỗ khác, có đúng các tập mức này. Vậy mỗi mặt tối đa có dạng $F(\Pi_n, -\mathbb{1}_S)$ với một $S$ nào đó. Giá trị $h_{\Pi_n}(-\mathbb{1}_S)$ của nó là giá trị lớn nhất của $-\sum_{i \in S} p_i$ tại các đỉnh, tức là $-|S|(|S| + 1)/2$. Vậy hàng của mặt tối đa đó là $\sum_{i \in S} x_i \ge |S|(|S| + 1)/2$. Theo @thm:pltp-facets, phần 1, $\Pi_n$ là tập các điểm của $H$ thỏa mãn các hàng này. Mỗi hàng đó là một hàng của $Q$, nên $Q \subseteq \Pi_n$.
:::

::: solution exr:pltp-line-free
Cho $P = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$ khác rỗng và không chứa đường thẳng nào. Chọn $x \in P$ sao cho hạng $k$ của $\{ a_i : i \in I(x) \}$ lớn nhất. Giả sử $k < n$. Theo @thm:rank-nullity, có một $w \ne 0$ sao cho $\langle a_i, w \rangle = 0$ với mọi $i \in I(x)$. Nếu $\langle a_j, w \rangle = 0$ với mọi $j$, thì đường thẳng $x + \mathbb{R} w$ nằm trong $P$, và điều này sai. Vậy, sau khi đổi $w$ thành $-w$ nếu cần, có một $j$ sao cho $\langle a_j, w \rangle > 0$.

Gọi $t^*$ là số nhỏ nhất trong các số $(b_j - \langle a_j, x \rangle) / \langle a_j, w \rangle$, lấy trên các $j$ sao cho $\langle a_j, w \rangle > 0$. Các $j$ này không thuộc $I(x)$, nên $t^* > 0$. Điểm $y = x + t^* w$ thỏa mãn mọi hàng. Các hàng của $I(x)$ vẫn tích cực, và có thêm một hàng $j$, với $\langle a_j, w \rangle \ne 0$, trở thành tích cực. Mỗi tổ hợp của các $a_i$, $i \in I(x)$, đều trực giao với $w$, nên $a_j$ không phải là một tổ hợp như vậy. Khi đó các hàng tích cực tại $y$ có hạng ít nhất $k + 1$, và điều này mâu thuẫn với cách chọn $x$. Vậy $k = n$.

Đặt $u = \sum_{i \in I(x)} a_i$. Khi đó $\langle z, u \rangle \le \sum_{i \in I(x)} b_i$ với $z \in P$, và dấu bằng chỉ xảy ra tại $z = x$, vì các pháp tuyến tích cực sinh ra $\mathbb{R}^n$. Vậy $F(P, u) = \{x\}$, và $P$ có một đỉnh.
:::

::: solution exr:pltp-simplex-section
Cho $P \subseteq \mathbb{R}^n$ là một đa diện lồi có điểm trong. Theo @thm:pltp-main, $P = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$. Một hàng có $a_i = 0$ là $0 \le b_i$, và hàng này đúng. Vậy ta bỏ nó đi, và có thể coi mọi $a_i \ne 0$.

Bước 1: $\operatorname{pos}\{a_1, \dots, a_m\} = \mathbb{R}^n$. Nếu một $q$ nào đó không nằm trong nón này, thì @cor:pltp-farkas cho một $y$ sao cho $\langle a_i, y \rangle \le 0$ với mọi $i$ và $\langle q, y \rangle > 0$. Khi đó $y \ne 0$ và $x + t y \in P$ với mọi $x \in P$ và mọi $t \ge 0$. Điều này sai, vì $P$ bị chặn.

Bước 2: có một $\lambda$ sao cho mọi $\lambda_i > 0$ và $\sum_i \lambda_i a_i = 0$. Theo bước 1, với mỗi $j$ ta có $-a_j = \sum_i \mu^{(j)}_i a_i$, trong đó $\mu^{(j)} \ge 0$. Lấy tổng theo $j$, ta được $\sum_i (1 + \sum_j \mu^{(j)}_i) a_i = 0$.

Bước 3. Đặt $s(x) = (b_1 - \langle a_1, x \rangle, \dots, b_m - \langle a_m, x \rangle)$. Đây là một ánh xạ afin từ $\mathbb{R}^n$ vào $\mathbb{R}^m$. Theo bước 1, các $a_i$ sinh ra $\mathbb{R}^n$, nên $s$ là đơn ánh. Ảnh $L$ của nó là một không gian con afin, và $s(P) = L \cap \{ z : z \ge 0 \}$. Theo bước 2, $\sum_i \lambda_i s_i(x) = \sum_i \lambda_i b_i =: c$ với mọi $x$. Với $x \in \operatorname{int} P$, mọi hàng đều ngặt, vì $x + \varepsilon a_i \in P$ khi $\varepsilon > 0$ đủ nhỏ. Vậy $c > 0$. Đặt

$$ \Delta = \{ z \in \mathbb{R}^m : z \ge 0, \ \textstyle\sum_i \lambda_i z_i = c \} = \operatorname{conv}\{ (c / \lambda_1) e_1, \dots, (c / \lambda_m) e_m \} , $$

đây là một đơn hình có số chiều $m - 1$. Khi đó $s(P) = L \cap \Delta$, và $P$ là ảnh của thiết diện $L \cap \Delta$ qua ánh xạ afin đơn ánh $s^{-1} : L \to \mathbb{R}^n$.
:::

::: solution exr:pltp-simplex-projection
Cho $P$ là một đa diện lồi khác rỗng. Theo @thm:pltp-main, $P = \operatorname{conv}\{v_1, \dots, v_k\}$. Đặt $\Delta = \operatorname{conv}\{e_1, \dots, e_k\} \subseteq \mathbb{R}^k$, đây là một đơn hình, và gọi $M$ là ánh xạ tuyến tính sao cho $M e_i = v_i$. Một ánh xạ tuyến tính giữ nguyên các tổ hợp lồi, nên theo @prop:cvxh-combinations, $M \Delta = \operatorname{conv}\{v_1, \dots, v_k\} = P$.

Bây giờ cho $P = -P$. Khi đó ta cũng có $P = \operatorname{conv}\{-v_1, \dots, -v_k\}$, nên $P = \operatorname{conv}\{\pm v_1, \dots, \pm v_k\}$. Cùng ánh xạ $M$ đó biến đa diện chữ thập $\operatorname{conv}\{\pm e_1, \dots, \pm e_k\}$ lên $\operatorname{conv}\{\pm v_1, \dots, \pm v_k\} = P$.
:::

::: solution exr:pltp-zonotope-three
Ta chứng minh một kết quả mạnh hơn: nếu $P \subseteq \mathbb{R}^n$ là một đa diện lồi khác rỗng và mỗi mặt có số chiều $2$ của $P$ đều đối xứng tâm, thì $P$ là một zonotope. Trong $\mathbb{R}^3$, khi $\dim P = 3$, các mặt có số chiều $2$ chính là các mặt tối đa. Một điểm và một đoạn thẳng cũng đối xứng tâm. Ta dùng (a) trong lời giải của @exr:pltp-simple-and-simplicial và ba sự kiện sau.

(b) Với mỗi $u_0$, có một $\varepsilon > 0$ sao cho $F(P, u) \subseteq F(P, u_0)$ khi $|u - u_0| < \varepsilon$. Nếu $F(P, u_0) = P$, thì không có gì phải chứng minh. Trong trường hợp ngược lại, gọi $R > 0$ là một cận trên của $|v|$ khi $v$ chạy qua các đỉnh, và gọi $\delta > 0$ là hiệu nhỏ nhất $h_P(u_0) - \langle v, u_0 \rangle$, lấy trên các đỉnh $v \notin F(P, u_0)$. Khi $|u - u_0| < \delta / (2R)$, một đỉnh $v$ như vậy thỏa mãn $\langle v, u \rangle < h_P(u_0) - \delta/2 < \langle w, u \rangle$ với mỗi đỉnh $w \in F(P, u_0)$. Vậy $F(P, u)$ không có đỉnh nào nằm ngoài $F(P, u_0)$, và @prop:pltp-faces, phần 4, cho khẳng định.

(c) Nếu mọi cạnh của một đa diện lồi $F$ đều song song với một không gian con tuyến tính $V$, thì $x - y \in V$ với mọi $x, y \in F$. Ta quy nạp theo $k = \dim F$. Khi $k \le 1$, $F$ là một điểm hoặc chính nó là một cạnh. Cho $k \ge 2$, đặt $A = \operatorname{aff} F$ và $D = A - A$. Nếu $F$ không có mặt tối đa nào, thì theo @thm:pltp-facets, phần 1, $F = A$, và điều này sai. Mỗi mặt tối đa $G$ là một đa diện lồi mà các cạnh đều là cạnh của $F$, nên theo giả thiết quy nạp, không gian $D_G = \operatorname{aff} G - \operatorname{aff} G$ của nó nằm trong $V$. Nếu các không gian $D_G$ sinh ra $D$, thì $D \subseteq V$. Nếu không, chúng nằm trong một siêu phẳng $W$ của $D$, nên mọi $D_G = W$, vì $\dim D_G = k - 1$. Lấy $w \in W$, $w \ne 0$. Vectơ $u_G$ của @thm:pltp-facets trực giao với $D_G$, nên phần 1 cho $F + t w \subseteq F$ với mọi $t$. Điều này sai, vì $F$ bị chặn.

(d) Cho $H_1, \dots, H_k$ là các siêu phẳng đôi một khác nhau đi qua $0$ trong một không gian $E$ có số chiều $m$, và gọi $O$ là tập các điểm không nằm trên $H_j$ nào. Cho $\varphi$ là một hàm hằng địa phương trên $O$. Giả sử mỗi điểm $w$ nằm trên đúng một $H_j$ có một hình cầu $B$ tâm $w$ sao cho $\varphi$ là hằng trên $B \setminus H_j$. Khi đó $\varphi$ là hằng. Chứng minh: cho $u, u' \in O$. Mỗi không gian $H_j \cap H_l$, $j \ne l$, có số chiều $m - 2$, nên nó cùng với $u$ sinh ra một không gian $S_{jl}$ có số chiều nhiều nhất là $m - 1$. Lấy một hình cầu nhỏ tâm $u'$ nằm hoàn toàn trong $O$, và chọn $y$ trong hình cầu đó sao cho $y$ không nằm trên $S_{jl}$ nào. Đoạn thẳng $[u, y]$ cắt mỗi $H_j$ nhiều nhất một lần và không gặp $H_j \cap H_l$ nào. Trên một đoạn thẳng nằm trong $O$, tập các điểm nơi $\varphi$ nhận một giá trị cho trước vừa mở vừa đóng, nên $\varphi$ là hằng trên đoạn đó. Vậy $\varphi(u') = \varphi(y)$. Dọc theo $[u, y]$, điều kiện về hình cầu nối các giá trị ở hai phía của mỗi chỗ cắt. Vậy $\varphi(u) = \varphi(y)$.

Bây giờ gọi $\ell_1, \dots, \ell_k$ là các đường thẳng đôi một khác nhau đi qua $0$ và song song với các cạnh của $P$. Nếu $k = 0$, thì theo (c), $P$ là một điểm. Đặt $H_i = \ell_i^\perp$, và gọi $U$ là tập các $u$ không nằm trên $H_i$ nào.

Bước 1. Với $u \in U$, $F(P, u)$ là một đỉnh. Thật vậy, mỗi cạnh của $F(P, u)$ là một cạnh của $P$ mà trên đó $\langle \cdot, u \rangle$ là hằng, và khi đó $u$ sẽ nằm trên một $H_i$ nào đó. Theo (c) với $V = \{0\}$, $F(P, u)$ là một điểm.

Bước 2. Cố định $i$, và gọi $W_i$ là tập các điểm của $H_i$ không nằm trên $H_j$ nào, $j \ne i$. Với $u \in W_i$, các cạnh của $F(P, u)$ song song với $\ell_i$, nên theo (c), $F(P, u)$ là một đỉnh hoặc một cạnh song song với $\ell_i$. Gọi $\lambda(u)$ là độ dài của nó. Nếu $u \in H_i$ gần $u_0 \in W_i$ và $F(P, u_0)$ là một cạnh $E$, thì theo (b), $F(P, u) \subseteq E$. Hàm $\langle \cdot, u \rangle$ là hằng trên $E$, nên $F(P, u) = E$. Vậy $\lambda$ là hằng địa phương trên $W_i$. Trong $H_i$, các tập $H_i \cap H_j$ là các siêu phẳng, và ta gọi chúng là các tường. Cho $w$ nằm trên đúng một tường $H_i \cap H_j$. Khi đó $w \in H_l$ chỉ khi $\ell_l \subseteq D = \ell_i + \ell_j$. Đặt $G = F(P, w)$. Các cạnh của $G$ nằm trong $D$, nên theo (c), $\dim G \le 2$ và $x - y \in D$ với $x, y \in G$. Chọn $z \in H_i \setminus H_j$ và $b \in \ell_j$, $b \ne 0$. Với $u = w + s$, trong đó $s \in H_i$ nhỏ, (b) và (a) cho $F(P, u) = F(G, u)$. Các dạng tuyến tính trên $D$ triệt tiêu trên $\ell_i$ tạo thành một đường thẳng, và $\langle x - y, w \rangle = 0$ với $x, y \in G$. Vậy $\langle x - y, u \rangle = \mu \langle x - y, z \rangle$ với $x, y \in G$, trong đó $\mu = \langle b, s \rangle / \langle b, z \rangle$. Do đó $F(P, u)$ bằng $F(G, z)$ ở một phía của tường và bằng $F(G, -z)$ ở phía kia. Vì $G$ đối xứng tâm, $G = 2c - G$, nên $F(G, -z) = 2c - F(G, z)$, và hai mặt này có cùng độ dài. Theo (d) áp dụng trong $H_i$, $\lambda$ là hằng trên $W_i$. Có một cạnh $E = F(P, u_E)$ song song với $\ell_i$, nên $u_E \in H_i$. Theo (b), có một $u \in W_i$ gần $u_E$ sao cho $F(P, u) \subseteq E$. Như ở trên, ta có $F(P, u) = E$, nên $\lambda > 0$. Chọn $a_i \in \ell_i$ sao cho $|a_i| = \lambda$. Khi đó với mỗi $u \in W_i$, có một $x$ sao cho $F(P, u)$ là cạnh $[x, x + a_i]$.

Bước 3. Với $u \in U$, gọi $v(u)$ là đỉnh $F(P, u)$, và đặt $g(u) = v(u) - \frac12 \sum_i \operatorname{sgn}\langle a_i, u \rangle a_i$. Theo (b), $g$ là hằng địa phương trên $U$. Cho $w$ nằm trên đúng một $H_i$. Khi đó $w \in W_i$ và $F(P, w) = [x, x + a_i]$. Với $u \in U$ gần $w$, (b) và (a) cho $v(u) = x + a_i$ nếu $\langle a_i, u \rangle > 0$, và $v(u) = x$ nếu $\langle a_i, u \rangle < 0$. Vậy ở cả hai phía, $v(u) - \frac12 \operatorname{sgn}\langle a_i, u \rangle a_i = x + \frac12 a_i$, và các dấu khác không đổi ở gần $w$. Theo (d) áp dụng trong $\mathbb{R}^n$, $g$ nhận một giá trị hằng $c$ trên $U$.

Bước 4. Đặt $Z = c + \sum_i [-\frac12 a_i, \frac12 a_i]$. Với $u \in U$, @prop:pltp-zonotope cho $F(Z, u) = c + \frac12 \sum_i \operatorname{sgn}\langle a_i, u \rangle a_i = F(P, u)$. Mỗi đỉnh $v$ của một đa diện lồi $K$ có dạng $F(K, u_0)$ với một $u_0$ nào đó. Khi $u$ gần $u_0$, các đỉnh khác thỏa mãn $\langle \cdot, u \rangle < \langle v, u \rangle$, nên theo @prop:pltp-faces, phần 4, $F(K, u) = \{v\}$ với các $u$ này. Tập mở này gặp $U$. Vậy mỗi đỉnh của $P$ là một đỉnh của $Z$, và mỗi đỉnh của $Z$ là một đỉnh của $P$. Theo @prop:pltp-faces, phần 4, $P = \operatorname{conv} \operatorname{vert} P = \operatorname{conv} \operatorname{vert} Z = Z$.
:::

::: solution exr:pltp-rational
Trước hết, cho $P = \{ x : \langle a_i, x \rangle \le b_i \}$, trong đó các $a_i$ và $b_i$ hữu tỉ. Cho $v$ là một đỉnh. Theo @prop:pltp-faces, phần 4, các $a_i$, $i \in I(v)$, sinh ra $\mathbb{R}^n$, nên có $n$ vectơ trong số đó độc lập. Khi đó $v$ là nghiệm duy nhất của $n$ phương trình tương ứng $\langle a_i, x \rangle = b_i$. Theo @cor:cramer, các tọa độ của $v$ là thương của các định thức của các ma trận hữu tỉ, nên chúng hữu tỉ.

Ngược lại, cho các đỉnh của $P$ đều hữu tỉ. Nếu $P = \varnothing$, thì hai hàng hữu tỉ $x_1 \le 0$ và $-x_1 \le -1$ xác định $P$. Bây giờ cho $P \ne \varnothing$ và đặt $d = \dim P$. Phép khử Gauss chỉ dùng các phép toán trong $\mathbb{Q}$, nên tập nghiệm của một hệ tuyến tính hữu tỉ có một cơ sở hữu tỉ. Nếu $d = 0$, thì $P = \{v\}$ là tập nghiệm của các hàng hữu tỉ $x_i \le v_i$ và $-x_i \le -v_i$. Cho $d \ge 1$ và đặt $A = \operatorname{aff} P$. Không gian $A - A$ được sinh bởi các vectơ hữu tỉ $v - v_0$, trong đó $v$ chạy qua các đỉnh. Vậy $A$ là tập nghiệm của các phương trình hữu tỉ $\langle c_k, x \rangle = \langle c_k, v_0 \rangle$. Viết mỗi phương trình đó thành hai hàng.

Cho $F$ là một mặt tối đa, $u_F$ là vectơ của @thm:pltp-facets ứng với $F$, và gọi $K$ là không gian các $u$ sao cho $\langle u, w - w' \rangle = 0$ với mọi đỉnh $w, w'$ của $F$. Không gian này hữu tỉ và chứa $(A - A)^\perp$. Nó cũng chứa $u_F$, và $u_F \notin (A - A)^\perp$, vì $\langle \cdot, u_F \rangle$ không là hằng trên $P$. Vậy có một vectơ $u$ của một cơ sở hữu tỉ của $K$ không nằm trong $(A - A)^\perp$. Các dạng tuyến tính trên $A - A$ triệt tiêu trên siêu phẳng $\operatorname{aff} F - \operatorname{aff} F$ tạo thành một đường thẳng. Vậy $u = \mu u_F + r$, trong đó $\mu \ne 0$ và $r \in (A - A)^\perp$. Khi đó $\langle x, u \rangle = \mu \langle x, u_F \rangle + \text{hằng số}$ trên $A$, nên $F = F(P, \pm u)$, với dấu là dấu của $\mu$. Giá trị $h_P(\pm u) = \langle w, \pm u \rangle$ của nó tại một đỉnh $w$ của $F$ là số hữu tỉ. Theo @thm:pltp-facets, phần 1, các hàng hữu tỉ này của các mặt tối đa và các hàng của $A$ xác định $P$.
:::

::: solution exr:pltp-mcmullen
Nếu $Z = c + \sum_i [-a_i, a_i]$ là một zonotope, thì theo @prop:pltp-zonotope, mỗi mặt khác rỗng là một zonotope $c' + \sum_j [-a'_j, a'_j]$, và mặt đó bằng $2c'$ trừ chính nó. Vậy mỗi mặt có số chiều $2$ đều đối xứng tâm. Chiều ngược lại chính là khẳng định mà ta đã chứng minh trong lời giải của @exr:pltp-zonotope-three, cho một đa diện lồi trong $\mathbb{R}^n$ có số chiều bất kỳ. Chương sổ tay nêu kết quả này của McMullen [@henkrichtergebertziegler2017, p. 393].

Khối 24 ô. Tại các điểm $\pm e_i \pm e_j$, giá trị của $\langle \cdot, e_1 \rangle$ nhiều nhất là $1$, và dấu bằng xảy ra tại đúng các điểm $e_1 \pm e_2$, $e_1 \pm e_3$ và $e_1 \pm e_4$. Theo @prop:pltp-faces, phần 4,

$$ F(C, e_1) = e_1 + \operatorname{conv}\{\pm e_2, \pm e_3, \pm e_4\} , $$

đây là một ảnh tịnh tiến của khối bát diện trong không gian sinh bởi $e_2, e_3, e_4$. Giá trị của $\langle \cdot, \mathbb{1} \rangle$ nhiều nhất là $2$, và dấu bằng xảy ra tại đúng sáu điểm $e_i + e_j$. Đặt $w_1 = \frac12 (1, 1, -1, -1)$, $w_2 = \frac12 (1, -1, 1, -1)$ và $w_3 = \frac12 (1, -1, -1, 1)$. Các vectơ này đôi một trực giao và có độ dài $1$, và sáu điểm kia là $\frac12 \mathbb{1} \pm w_k$. Chẳng hạn, $e_1 + e_2 = \frac12 \mathbb{1} + w_1$ và $e_3 + e_4 = \frac12 \mathbb{1} - w_1$. Vậy $F(C, \mathbb{1}) = \frac12 \mathbb{1} + \operatorname{conv}\{\pm w_1, \pm w_2, \pm w_3\}$ là một khối bát diện đều.

Bây giờ đặt $u = (1, 1, 1, 0)$. Trên các điểm đó, giá trị lớn nhất của $\langle \cdot, u \rangle$ là $2$, và giá trị này chỉ đạt được tại $e_1 + e_2$, $e_1 + e_3$ và $e_2 + e_3$. Vậy $F(C, u)$ là một tam giác, tức là một mặt có số chiều $2$. Một đa giác đối xứng tâm $G = 2c - G$ có một số chẵn đỉnh, vì $v \mapsto 2c - v$ biến tập các đỉnh lên chính nó. Điểm bất động duy nhất của ánh xạ này là $c$, và $c$ là trung điểm của $[x, 2c - x]$ với mỗi $x \in G$, nên $c$ không phải là đỉnh. Vậy tam giác không đối xứng tâm, và theo phần đầu, $C$ không phải là zonotope. Kiểm thử `Test24Cell` trong `examples/G26/polytopes` tìm được f-vectơ $(24, 96, 96, 24)$, sáu đỉnh trên mỗi mặt tối đa và ba đỉnh trên mỗi mặt có số chiều $2$.
:::
