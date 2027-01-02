---
title: "Lời giải"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/solutions.md
source_hash: "c269be30"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ndpl-opening
1. Phần tử $1 + 2i$ không phải là một bình phương, và $(2 + i)^3 = 2 + 2i$. Vậy $(1 + 2i) \circ (2 + i) = (1 + 2i)(2 + 2i) = 2 + 6i + 4i^2 = 1$. Ngoài ra $(2 + i) \circ (1 + 2i) = (2 + i)(1 + i) = 2 + 3i + i^2 = 1$. Cả hai kết quả đều khớp với bảng.
2. Phần tử $2$ là một bình phương, nên $2 \circ x = 2x$. Ngoài ra $x \circ 2 = x \, \varphi_x(2) = 2x$, vì mỗi $\varphi_x$ cố định $\mathbb{F}_3$. Với $a = 1 + i$ ta có $a \circ i = 1 + 2i$ nhưng $i \circ a = 2 + i$.
3. Đường thẳng đó là $[m, 0]$ với $m \circ (1 + i) = 1$. Cột của $1 + i$ trong bảng có phần tử $1$ ở hàng của $2 + 2i$. Vậy đó là đường thẳng $[2 + 2i, 0]$, tức là $y = (2 + 2i) \circ x$.
:::

::: answer chk:ndpl-ternary
1. Đường thẳng $l_\infty$ nối $(m)$ và $(\infty)$. Điểm chung của $[m, b]$ và $[0]$ là $(0, T(m, 0, b)) = (0, b)$, theo quy tắc 1.
2. Các đường thẳng qua $Y$ khác $l_\infty$ là các đường thẳng $[c]$, và các điểm của $[c]$ ngoài $l_\infty$ đều có tọa độ thứ nhất là $c$. Vì $x \ne x'$, không đường thẳng $[c]$ nào chứa cả hai điểm, và $l_\infty$ không chứa điểm nào trong hai điểm đó.
3. Điểm thứ hai thấp hơn, nên hệ số góc âm. Với $m < 0$, các phương trình là $-2m + b = 0$ và $m + b = -3$. Vậy $m = -1$ và $b = -2$, và đường thẳng đó là $[-1, -2]$: $y = -x - 2$ với $x \ge 0$ và $y = -2x - 2$ với $x < 0$. Với $m \ge 0$, các phương trình $-m + b = 0$ và $m + b = -3$ cho $m < 0$, một mâu thuẫn.
:::

::: answer chk:ndpl-quasifield
1. Đó là $\tau_{u, v}$ với $u = i - 1 = 2 + i$ và $v = 0 - 2 = 1$. Nó biến $(0, 0)$ thành $(2 + i, 1)$, nên tâm của nó là điểm $(m)$ của đường thẳng $[m, 0]$ qua hai điểm này. Khi đó $m \circ (2 + i) = 1$, và bảng cho $m = 1 + 2i$. Tâm là $(1 + 2i)$.
2. Các tính chất 1 đến 4 đúng. Tính chất 5 không đúng: $x \cdot 2 = 1$ không có nghiệm. Tính chất 6 không đúng: $2x = 0 \cdot x + 1$ không có nghiệm.
3. Các đường thẳng $[0, y]$ là các đường thẳng qua $(0)$ khác $l_\infty$. Ánh xạ $h$ cố định $(0)$, vì $(0)$ nằm trên trục $[0, 0]$, và nó cố định $l_\infty$, vì $l_\infty$ đi qua tâm $(\infty)$. Vậy nó biến một đường thẳng qua $(0)$ khác $l_\infty$ lên một đường thẳng như vậy.
:::

::: answer chk:ndpl-spreads
1. Đường thẳng qua $2$ là $\{2, 5, 11, 12\}$, và đường thẳng qua $3$ và $12$ là $\{3, 6, 9, 12\}$.
2. Giả sử $s \in S$ và $s' \in S'$ đều khác $0$. Khi đó $s + s'$ nằm trong $S$ hoặc trong $S'$. Nếu nó nằm trong $S$, thì $s' = (s + s') - s \in S \cap S' = 0$, một mâu thuẫn. Trường hợp kia cũng như vậy. Với hai thành phần, tập $\{ S, S' \}$ sẽ là $\{ 0, V \}$, và các lớp kề của nó không phải là các đường thẳng của một mặt phẳng. Với ba thành phần, không thành phần nào là $0$: nếu $S = 0$, thì $V = S \oplus S'$ và $V = S \oplus S''$ cho $S' = S'' = V$.
3. Lấy $x = 1$ và $y = i$. Khi đó $(1 + i) \circ i = (1 + i)(-i) = 1 + 2i$, nhưng $1 \circ i + i \circ i = i + 2 = 2 + i$.
:::

::: answer chk:ndpl-hall
1. Điểm $(i, 1)$ thỏa $y = i x^3$, vì $i \cdot i^3 = i \cdot (-i) = 1$, và $N(i) = i^4 = 1$. Vậy thành phần đó là $S'_i = \{ (x, i x^3) : x \in \mathbb{F}_9 \}$.
2. Với $q = 2$, tập $B$ chứa ít nhất $q^2 - q - 1 = 1$ phần tử, và số này không lớn hơn một nửa của $q^2 = 4$. Vậy bước cho $B = E$ không thực hiện được. Theo phần 2 của @thm:ndpl-hall, mặt phẳng đó là $\mathbf{P}^2(\mathbb{F}_4)$. Hạt nhân của nó là $\mathbb{F}_4$ theo @thm:dsrg-coordinates, các nhóm $T_C$ có $4$ phần tử, và do đó chúng có số chiều $1$ trên hạt nhân, đúng như @prop:ndpl-kernel nói.
3. Các điểm của $S_1$ là các điểm $(x, x)$. Vậy một điểm chung có $x = i x^3$, và với $x \ne 0$ điều này nghĩa là $x^2 = i^{-1} = 2i$. Vậy $x = \pm(1 + i)$, và điểm chung là điểm $\langle (1 + i, 1 + i) \rangle$ của $\mathbf{P}^3(\mathbb{F}_3)$.
:::

::: answer chk:ndpl-hughes
1. Điểm $(i, 2i, i) = i (1, 2, 1)$ là $F$-điểm $[(1, 2, 1)]$. Điểm $(1, i, 0) = (1, 0, 0) + i (0, 1, 0)$ có $\ell(X)$ là $F$-đường qua $[(1, 0, 0)]$ và $[(0, 1, 0)]$, tức là đường thẳng $z = 0$. Điểm $(1, 1 + i, 1 + i) = (1, 1, 1) + i (0, 1, 1)$ có $\ell(X)$ là đường thẳng $y = z$.
2. Với một bình phương $x$, định nghĩa cho $x \circ i = x i$. Nhưng $(1 + i) \circ i = (1 + i)(-i) = 1 + 2i$ và $(1 + i) i = 2 + i$. Điều kiện $x + y \circ t + z = 0$ không được phụ thuộc vào đại diện $k \circ v$ của $[v]$. Theo luật phân phối trái và tính kết hợp, $k \circ x + (k \circ y) \circ t + k \circ z = k \circ (x + y \circ t + z)$. Với $t \circ y$ thay cho $y \circ t$, ta sẽ cần $t \circ (k \circ y) = k \circ (t \circ y)$, và điều này nói chung không đúng.
3. Chứng minh chia cho $\sigma_1$ để được $b = -\rho_1 / \sigma_1$, và nó cần $b \ne 0$, tức là $\rho_1 \ne 0$. Đó là các điều kiện $\sigma \notin F$ và $\rho \notin F$.
:::

::: answer chk:ndpl-doubling
1. $(1 + e_1)(e_2 + e_4) = e_2 + e_4 + e_1 e_2 + e_1 e_4 = e_2 + e_3 + e_4 + e_5$. Chuẩn của nó là $4$, và $N(1 + e_1) = N(e_2 + e_4) = 2$.
2. Các quaternion $\mathbb{H}$, với $\ell$ đóng vai trò của $j$.
3. Trong các tích của ba nhân tử thuộc $Q$: $\bar a (a c) = N(a) c$, $\bar a (\bar d b) = (\bar a \bar d) b$, $(c \bar b) b = c N(b)$, $(d a) \bar a = d N(a)$, $b (\bar c \bar a) = (b \bar c) \bar a$ và $b (\bar b d) = N(b) d$.
:::

::: answer chk:ndpl-moufang
1. $N(e_1) = 1$ và $\bar e_1 = -e_1$, nên $e_1^{-1} = -e_1$. Khi đó $e_1^{-1} (e_1 e_2) = -e_1 e_3 = e_2$, theo @eq:ndpl-octonion-rules.
2. Đường thẳng $[3, 2]$, vì $\tau$ biến $[m, b]$ thành $[b, m]$. Phép cộng tuyến $\tau_{0, 1} \eta_1 \sigma$ biến $[0]$ thành $[0, 0]$, rồi thành $[1, 0]$, rồi thành $[1, 1]$.
3. Luật trái cho ảnh của $[m, b]$ qua $\sigma$. Luật phải cho ảnh qua $\tau$, và nó cho $\tau^2 = 1$.
:::

::: answer chk:ndpl-classes
1. Mặt phẳng Hall cấp $9$ là mặt phẳng gần trường, nên nó là một mặt phẳng tịnh tiến, và mọi cặp $(C, l_\infty)$ với $C$ trên $l_\infty$ đều thuộc $\mathcal{T}(\Pi)$. Cặp $((\infty), [0, 0])$ cũng thuộc tập đó, theo @prop:ndpl-associative, vì phép nhân của gần trường có tính kết hợp.
2. Theo định lý Artin-Zorn, một mặt phẳng Moufang hữu hạn là một mặt phẳng Desargues, nên nó có kiểu VII.2.
3. Mặt phẳng Hall, mặt phẳng đối ngẫu của nó hoặc mặt phẳng Hughes. Mặt phẳng $\mathbf{P}^2(\mathbb{F}_9)$ không có mặt phẳng con như vậy: mỗi tứ đỉnh của một mặt phẳng con cấp $2$ có các điểm chéo nằm trên một đường thẳng, và theo @prop:dsrg-fano điều này cần $2 = 0$.
:::

## Bài tập

::: solution exr:ndpl-near-field-solve
Phần tử $1 + i$ không phải là một bình phương, nên phương trình thứ nhất nói rằng $(1 + i) x^3 = i$. Ta có $(1 + i)(1 + 2i) = 2$, nên $(1 + i)^{-1} = 2 (1 + 2i) = 2 + i$, và $x^3 = i (2 + i) = 2 + 2i$. Vậy $x = (2 + 2i)^3 = 2 + i$.

Với phương trình thứ hai, một bình phương $x$ sẽ cho $x (1 + i) = i$, và $x = i (1 + i)^{-1}$ không phải là một bình phương, một mâu thuẫn. Vậy $x$ không phải là một bình phương, và $x (1 + i)^3 = x (1 + 2i) = i$. Khi đó $x = i (1 + 2i)^{-1} = i (2 + 2i) = 1 + 2i$, và phần tử này không phải là một bình phương. Cả hai nghiệm đều khớp với bảng.
:::

::: solution exr:ndpl-ternary-field
Điểm $[a : b : 1]$ và $Y$ sinh ra đường thẳng $x_0 = a x_2$, đường thẳng này cắt $OJ$, tức là đường thẳng $x_0 = x_1$, tại $[a : a : 1]$. Tương tự, đường thẳng qua $[a : b : 1]$ và $X$ cắt $OJ$ tại $[b : b : 1]$. Vậy với $R = F$ và $[c : c : 1] \leftrightarrow c$, điểm $[a : b : 1]$ là $(a, b)$. Đường thẳng qua $O$ và $(1, m) = [1 : m : 1]$ cắt $x_2 = 0$ tại $[1 : m : 0]$, nên đây là $(m)$. Đường thẳng $[m, b]$ qua $[1 : m : 0]$ và $(0, b) = [0 : b : 1]$ gồm các điểm $[x : m x + b : 1]$ và $[1 : m : 0]$. Vậy nó cắt $[x]$ tại $(x, m x + b)$, và $T(m, x, b) = m x + b$.
:::

::: solution exr:ndpl-spread-lines
Có $80$ vectơ khác $0$, và mỗi thành phần chứa $8$ vectơ trong số đó. Vậy $\Sigma$ có $10$ thành phần. Mỗi thành phần có $81 / 9 = 9$ lớp kề, nên mặt phẳng afin có $90$ đường thẳng, và bổ sung xạ ảnh của nó có $91$ đường thẳng.
:::

::: solution exr:ndpl-octonion-product
Với $e_1 = (i, 0)$, $e_2 = (j, 0)$, $e_4 = (0, 1)$ và $e_7 = (0, ij)$, @eq:ndpl-doubling cho $e_1 e_4 = (0, i) = e_5$, $e_1 e_7 = (0, (ij) i) = (0, j) = e_6$, $e_2 e_4 = e_6$ và $e_2 e_7 = (0, (ij) j) = (0, -i) = -e_5$. Vậy $(e_1 + e_2)(e_4 + e_7) = 2 e_6$. Chuẩn của nó là $4 = 2 \cdot 2 = N(e_1 + e_2) N(e_4 + e_7)$.
:::

::: solution exr:ndpl-square-rule
1. Cho $b \ne 0$. Khi đó $b^q = b \cdot b^{q - 1}$, và $b^{q - 1} = (b^{(q - 1)/2})^2$ là một bình phương, vì $q$ lẻ. Vậy $b^q$ và $b$ nằm trong cùng một lớp bình phương.
2. Phần tử $1$ là một bình phương, nên $1 \star c = c^q$, và $c^q \ne c$ với $c \notin \mathbb{F}_q$. Vậy $1$ không phải là một phần tử đơn vị. Với $c$ như vậy, ta được $1 \star (1 \star c) = (c^q)^q = c$, nhưng $(1 \star 1) \star c = 1 \star c = c^q$. Vậy $\star$ không có tính kết hợp.
:::

::: solution exr:ndpl-moulton-laws
Đặt $\delta(m, x) = 1$ nếu $m < 0$ và $x < 0$, và $\delta(m, x) = 0$ trong các trường hợp khác. Khi đó $m \circ x = 2^{\delta(m, x)} m x$, và $m \circ x$ có cùng dấu với $m x$. Cho $a, b, c \ne 0$. Khi đó $(a \circ b) \circ c = 2^{\delta(a, b) + \delta(ab, c)} a b c$ và $a \circ (b \circ c) = 2^{\delta(b, c) + \delta(a, bc)} a b c$. Kiểm tra tám trường hợp về dấu cho thấy cả hai số mũ đều bằng $1$ nếu ít nhất hai trong ba số $a$, $b$, $c$ âm, và bằng $0$ trong các trường hợp khác. Nếu một nhân tử bằng $0$, thì cả hai vế bằng $0$. Vậy $\circ$ có tính kết hợp. Ngoài ra $1 \circ x = x$ và $x \circ 1 = x$, vì $1 > 0$.

Luật phân phối trái không đúng, theo @ex:ndpl-moulton. Luật phân phối phải không đúng: $(-1 + 2) \circ (-1) = -1$, nhưng $(-1) \circ (-1) + 2 \circ (-1) = 2 - 2 = 0$.

Các tính chất 1, 2 và 3 của @def:ndpl-quasifield đúng, và tính chất 4 không đúng. Tính chất 5 đúng: với $a > 0$, ánh xạ $x \mapsto x \circ a = xa$ là một song ánh của $\mathbb{R}$, và với $a < 0$, ánh xạ $x \mapsto x \circ a$ liên tục, giảm nghiêm ngặt và không bị chặn theo cả hai chiều. Tính chất 6 đúng, vì $T(m, x, b) = m \circ x + b$ và quy tắc 3 của @def:ndpl-ternary đúng trong mặt phẳng Moulton.
:::

::: solution exr:ndpl-dual-translation
Gọi $s_a$ là phép trượt đó. Nó biến điểm $(x, m \circ x + b)$ của $[m, b]$ thành $(x, m \circ x + a \circ x + b) = (x, (m + a) \circ x + b)$, và biến $(m)$ thành $(m + a)$. Vậy nó biến $[m, b]$ lên $[m + a, b]$. Nó biến $[c]$ lên chính $[c]$, và $l_\infty$ lên chính $l_\infty$. Ánh xạ ngược của nó là $s_{-a}$. Vậy $s_a$ là một phép cộng tuyến. Nó cố định mỗi điểm $(0, y)$ của $[0]$ và điểm $(\infty)$, và mỗi đường thẳng $[c]$ qua $(\infty)$. Vậy nó thuộc $\Gamma((\infty), [0])$.

Cho $P = (x, y)$ và $P' = (x, y')$ là hai điểm của một đường thẳng $[x]$ qua $(\infty)$, với $x \ne 0$. Theo tính chất 5, có $a$ với $a \circ x = y' - y$, và khi đó $s_a(P) = P'$. Trên $l_\infty$, lấy $(m)$ và $(m')$. Khi đó $s_{m' - m}$ biến $(m)$ thành $(m')$. Vậy $\Pi(Q)$ là $((\infty), [0])$-bắc cầu. Phép tịnh tiến $\tau_{c, 0}$ biến $[0]$ thành $[c]$ và cố định $(\infty)$. Theo bước chuyển trong chứng minh của @thm:ndpl-moufang, $\Pi(Q)$ là $((\infty), [c])$-bắc cầu. Theo @thm:ndpl-quasifield, nó là $((\infty), l_\infty)$-bắc cầu.

Trong mặt phẳng đối ngẫu, $(\infty)$ là một đường thẳng $l^*$, và các đường thẳng qua $(\infty)$ là các điểm của $l^*$. Một phép cộng tuyến có tâm $C$ và trục $l$, trong mặt phẳng đối ngẫu, là một phép cộng tuyến có tâm $l$ và trục $C$. Còn lại việc so sánh hai loại tính bắc cầu.

Cho $C = (\infty)$, cho $l$ là một đường thẳng qua $C$, và cho $X \ne C$ là một điểm của $l$. Cho $k$ và $k'$ là hai đường thẳng qua $X$ khác $l$. Ta cần một phần tử của $\Gamma(C, l)$ biến $k$ lên $k'$. Lấy một đường thẳng $m \ne l$ qua $C$. Nó cắt $k$ và $k'$ tại các điểm $P$ và $P'$. Các điểm này không nằm trên $l$, vì $X$ là điểm duy nhất của $k$ và của $k'$ nằm trên $l$, và $X$ không nằm trên $m$. Vậy có $\alpha \in \Gamma(C, l)$ biến $P$ thành $P'$. Nó cố định $X$, nên nó biến $k = XP$ lên $k' = XP'$. Vậy mặt phẳng đối ngẫu là $(P, l^*)$-bắc cầu với mỗi điểm $P$ của $l^*$, và nó là một mặt phẳng tịnh tiến đối với $l^*$.
:::

::: solution exr:ndpl-opposite-regulus
Viết điểm $[x_0 : x_1 : x_2 : x_3]$ thành ma trận $M = \begin{pmatrix} x_0 & x_1 \\ x_2 & x_3 \end{pmatrix}$ khác $0$, sai khác một vô hướng. Các điểm của $r_{s, t}$ và của $r'_{u, v}$ là các ma trận $(s, t)^{\top} (u, v)$. Với $[s : t]$ cố định, chúng tạo thành không gian con sinh bởi $(s, 0, t, 0)$ và $(0, s, 0, t)$, có số chiều $2$. Vậy $r_{s, t}$ là một đường thẳng, và tương tự $r'_{u, v}$ là một đường thẳng.

Một ma trận $(s, t)^{\top} (u, v)$ có hạng $1$, không gian cột của nó sinh bởi $(s, t)^{\top}$, và không gian hàng của nó sinh bởi $(u, v)$. Vậy nó xác định $[s : t]$ và $[u : v]$. Do đó hai đường thẳng $r_{s, t}$ khác nhau thì rời nhau, hai đường thẳng $r'_{u, v}$ khác nhau thì rời nhau, và $r_{s, t} \cap r'_{u, v}$ là một điểm duy nhất $(s, t)^{\top} (u, v)$. Điều kiện $x_0 x_3 = x_1 x_2$ nói rằng $\det M = 0$, nên $M$ có hạng $1$, và $M = (s, t)^{\top} (u, v)$ với các cột khác $0$ nào đó. Vậy cả hai họ đều phủ $H$, và $H$ có $(q + 1)^2$ điểm, mỗi điểm ứng với một cặp $([s : t], [u : v])$.
:::

::: solution exr:ndpl-regulus-spreads
Phép kiểm thử `TestReguli` của `examples/G25/ternary` liệt kê $130$ không gian con có số chiều $2$ của $\mathbb{F}_3^4$. Nó bổ sung bốn thành phần của $R$ theo mọi cách có thể thành một tập gồm $10$ thành phần, trong đó hai thành phần bất kỳ có tổng là $\mathbb{F}_3^4$. Có $6$ khung trải như vậy. Hạt nhân của chúng có $3$, $9$, $9$, $3$, $3$ và $9$ phần tử. Một trong ba khung trải có hạt nhân $\mathbb{F}_9$ là $\Sigma_0$. Ba khung trải có hạt nhân $\mathbb{F}_3$ có các thành phần có số chiều $2$ trên hạt nhân, nên theo @prop:ndpl-kernel các mặt phẳng của chúng không phải là mặt phẳng Desargues. Khung trải Hall của @thm:ndpl-hall không nằm trong số đó, vì nó chứa regulus đối chứ không chứa $R$. Cùng phép kiểm thử đó tìm được $6$ khung trải chứa regulus đối.
:::

::: solution exr:ndpl-quasifield-order
Cho $a \ne 0$ và $L_a(x) = a \circ x$. Ánh xạ $L_a$ cộng tính theo tính chất 4. Theo tính chất 6 với $m' = 0$, phương trình $a \circ x = c$ có đúng một nghiệm với mỗi $c$, nên $L_a$ là song ánh. Ngoài ra $L_a(1) = a$. Vậy $a$ và $1$ có cùng cấp $p$ đối với phép cộng, và $p$ hữu hạn vì $Q$ hữu hạn.

Giả sử $p = rs$ với $1 < r, s < p$. Khi đó $r \cdot 1 \ne 0$ và $s \cdot 1 \ne 0$. Theo tính chất 4, $(r \cdot 1) \circ (s \cdot 1) = s \cdot ((r \cdot 1) \circ 1) = rs \cdot 1 = 0$. Nhưng $0$ là nghiệm duy nhất của $(r \cdot 1) \circ x = 0$, nên $s \cdot 1 = 0$, một mâu thuẫn. Vậy $p$ là một số nguyên tố. Khi đó $(Q, +)$ là một nhóm abel trong đó $p x = 0$ với mỗi $x$. Vậy nó là một không gian vectơ trên $\mathbb{F}_p$, có số chiều hữu hạn $n$, và $|Q| = p^n$.
:::

::: solution exr:ndpl-octonion-norm
Viết $x = (a, b)$ với $a = x_0 + x_1 i + x_2 j + x_3 ij$ và $b = x_4 + x_5 i + x_6 j + x_7 ij$ trong $\mathbb{H}$. Đây là cùng một phần tử, vì $e_4, \dots, e_7$ là $(0, 1)$, $(0, i)$, $(0, j)$ và $(0, ij)$. Với $\gamma = -1$, chuẩn $N(a, b) = N(a) - \gamma N(b)$ của @def:ndpl-doubling cho $N(x) = N(a) + N(b) = x_0^2 + \dots + x_7^2$. Vậy $N(x) = 0$ chỉ khi $x = 0$. Nếu $xy = 0$, thì $N(x) N(y) = N(xy) = 0$ theo phần 2 của @thm:ndpl-doubling, nên $x = 0$ hoặc $y = 0$. Các tọa độ của $xy$ là các tổng của các tích $x_s y_t$ với hệ số nguyên, nên $N(x) N(y) = N(xy)$ viết tích của hai tổng tám bình phương thành một tổng tám bình phương.
:::

::: solution exr:ndpl-two-elements
Từ @eq:ndpl-doubling với $\gamma = -1$, và $u^2 = -u \bar u = -N(u)$: $e^2 = (u^2, 0) = -N(u)$, $f^2 = (-\bar b b, 0) = -N(b)$, $ef = (0, bu)$ và $fe = (0, b \bar u) = -ef$. Khi đó
$$ e(ef) = (0, b u^2) = -N(u) f , \quad (ef) f = (-\bar b b u, 0) = -N(b) e , \quad (ef) e = (0, b u \bar u) = N(u) f , $$
$$ f (ef) = (-\bar u \bar b b, 0) = N(b) e , \qquad (ef)^2 = (-\overline{bu} \, bu, 0) = -N(u) N(b) . $$
Đặt $\alpha = -N(u)$ và $\beta = -N(b)$. Các phần tử $1$, $e$, $f$, $ef$ độc lập tuyến tính: $e \notin \mathbb{R}$ vì $u \ne 0$ và $\bar u = -u$, và $f = (0, b)$, $ef = (0, bu)$ độc lập vì $u \notin \mathbb{R}$. Theo các tích ở trên, không gian sinh bởi chúng đóng với phép nhân, và các tích của các phần tử cơ sở là các tích của $1$, $i$, $j$, $k$ trong đại số quaternion $(\alpha, \beta)_{\mathbb{R}}$ của @def:csa-quaternion-algebra. Vậy không gian sinh đó là một đại số con đẳng cấu với đại số quaternion này, và nó có tính kết hợp.

Cho $a, b \in \mathbb{H}$. Viết $a = a_0 + u$ với $a_0 \in \mathbb{R}$ và $\bar u = -u$. Nếu $b = 0$, cả hai phần tử nằm trong $\mathbb{H} \oplus 0$. Nếu $u = 0$, chúng nằm trong không gian sinh bởi $1$ và $(0, b)$, không gian này đóng với phép nhân vì $(0, b)^2 = -N(b)$. Trong các trường hợp còn lại, chúng nằm trong không gian sinh bởi $1$, $e$, $f$, $ef$.
:::

::: solution exr:ndpl-quaternion-group
Phần tử $2 = -1$ là một bình phương, nên $2 \circ x = x \circ 2 = -x$ với mỗi $x$, theo @chk:ndpl-opening. Đặt $z = 2$. Ta có $I \circ I = i^2 = z$, và $J \circ J = (1 + i)(1 + i)^3 = (1 + i)^4 = 2 = z$. Ngoài ra $I \circ J = i (1 + i) = 2 + i$ và $J \circ I = (1 + i)(-i) = 1 + 2i = z \circ (I \circ J)$. Tám phần tử $z^e \circ I^a \circ J^b$ với $e, a, b \in \{0, 1\}$ là $1$, $i$, $1 + i$, $2 + i$, $2$, $2i$, $2 + 2i$, $1 + 2i$, tức là mọi phần tử khác $0$.

Trong nhóm quaternion $\{ \pm 1, \pm i, \pm j, \pm k \}$, cùng các quy tắc đó đúng với $i$, $j$ và $z = -1$: $i^2 = j^2 = z$, $ji = z ij$, $z^2 = 1$, và $z$ giao hoán với mọi phần tử. Tích của hai từ $z^e I^a J^b$ được tính chỉ từ các quy tắc này, bằng cách chuyển $z$ sang trái và thay $J I$ bằng $z I J$. Vậy ánh xạ $\pm 1 \mapsto z^e$, $i \mapsto I$, $j \mapsto J$, $k \mapsto I \circ J$, mở rộng cho tám từ, là một đẳng cấu nhóm.
:::

::: solution exr:ndpl-fano-count
Cho $a, b, c, d$ là một tứ đỉnh có ba điểm chéo nằm trên một đường thẳng. Bốn điểm đó, ba điểm chéo, sáu cạnh và đường thẳng chứa các điểm chéo tạo thành một mặt phẳng Fano: mỗi cạnh chứa hai trong bốn điểm và một điểm chéo. Ngược lại, mỗi tứ đỉnh của một mặt phẳng con cấp $2$ có các điểm chéo nằm trên một đường thẳng, và một mặt phẳng con cấp $2$ có $7 \cdot 6 \cdot 4 \cdot 1 = 168$ tứ đỉnh có thứ tự. Vậy số mặt phẳng con cấp $2$ bằng số tứ đỉnh có thứ tự có các điểm chéo thẳng hàng, chia cho $168$.

Hàm `FanoCount` của `examples/G25/ternary` đếm theo cách này, và phép kiểm thử `TestFano` chạy hàm đó. Các số đếm được là $0$ với $\mathbf{P}^2(\mathbb{F}_9)$, $51840$ với mặt phẳng Hall, và $33696$ với mặt phẳng Hughes. Đối ngẫu của một mặt phẳng Fano là một mặt phẳng Fano, nên mặt phẳng Hall đối ngẫu cũng có $51840$ mặt phẳng con cấp $2$.
:::

::: solution exr:ndpl-two-translation-lines
Nhóm $\Gamma(Q, l_1)$ cố định $P$, nên nó biến $l_2$ lên các đường thẳng qua $P$, và không biến $l_2$ lên $l_1$. Cho $m \ne l_1$ là một đường thẳng qua $P$. Đường thẳng $QR$ không phải là $l_1$, vì $R \notin l_1$. Nó không phải là $m$, vì nếu không thì $m$ chứa $P$ và $Q$, nên $m = l_1$. Vậy $QR$ cắt $m$ tại một điểm $R'$. Điểm này không nằm trên $l_1$: điểm duy nhất của $l_1$ trên $QR$ là $Q$, và $Q \notin m$. Vì $l_1$ là một đường thẳng tịnh tiến, có $\sigma \in \Gamma(Q, l_1)$ biến $R$ thành $R'$. Khi đó $\sigma(l_2)$ là đường thẳng qua $P$ và $R'$, tức là $m$.

Theo bước chuyển trong chứng minh của @thm:ndpl-moufang, $\sigma \Gamma(C, l_2) \sigma^{-1} = \Gamma(\sigma C, m)$ với mỗi điểm $C$ của $l_2$. Vậy $m$ là một đường thẳng tịnh tiến, và $l_1$ cũng vậy.
:::

::: solution exr:ndpl-hughes-dual
Phép kiểm thử `TestSelfDual` của `examples/G25/ternary` dựng mặt phẳng Hughes cấp $9$ và mặt phẳng đối ngẫu của nó. Nó cố định một tứ đỉnh sinh ra mặt phẳng và thử mỗi tứ đỉnh có thứ tự của mặt phẳng đối ngẫu làm ảnh của tứ đỉnh đó, và với mỗi lựa chọn, nó mở rộng ánh xạ bằng các phép nối và phép cắt. Một lựa chọn cho một song ánh từ các điểm tới các đường thẳng biến các điểm thẳng hàng thành các đường thẳng đồng quy, và phép kiểm thử in ra song ánh đó. Hughes phát biểu rằng mặt phẳng cấp $9$ là tự đối ngẫu [@hughes1957, Section 3].
:::

::: solution exr:ndpl-lean-nine
Trường hợp $x = 1$, $y = i$, $c = i$ là trường hợp của @chk:ndpl-spreads: $(1 + i) \circ i = 1 + 2i$, nhưng $1 \circ i + i \circ i = 2 + i$. Hạt nhân của Lean kiểm tra điều đó bằng `decide`.

```lean
theorem nmul_not_right_distrib : ∃ x y c : F9, nmul (x + y) c ≠ nmul x c + nmul y c :=
  ⟨(1, 0), (0, 1), (0, 1), by decide⟩
```

Chứng minh này đã được kiểm tra bằng Lean và Mathlib.
:::
