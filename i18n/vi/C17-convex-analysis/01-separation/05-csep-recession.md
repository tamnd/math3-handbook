---
title: "Nón lùi xa và tổng đóng"
source: content/C17-convex-analysis/01-separation/05-csep-recession.md
source_hash: "bcb4abee"
translator: agent
reviewed_by: ""
---

Trong ví dụ mở đầu, kết luận không còn đúng vì tập lồi $(X - c) - Y$ không đóng. Mục này kiểm tra xem $A - B$ và ảnh của một nón có đóng hay không, nhờ các hướng mà theo đó một tập lồi đi ra vô cực.

## Nón lùi xa

Trong $\mathbb{R}^2$, miền $C_1 = \{ (s, t) : t \ge s^2 \}$ phía trên một parabol chứa mỗi tia đi lên $c + \lambda (0, 1)$, $\lambda \ge 0$, từ một điểm $c \in C_1$. Không hướng nào khác có tính chất này, vì $t \ge s^2$ không còn đúng khi đi đủ xa trên bất kỳ tia nào khác.

::: proposition prop:csep-recession (Nón lùi xa) {lean="none: Mathlib không có nón lùi xa"}
Cho $C$ là một tập con lồi đóng khác rỗng của một không gian lồi địa phương $X$, và với $c \in C$ cho
$$ C_\infty = \bigcap_{t > 0} t (C - c) . $$
Khi đó $C_\infty$ là tập các $d \in X$ với $c + s d \in C$ với mỗi $s \ge 0$. Nó không phụ thuộc vào $c$, và nó là một nón lồi đóng.
:::

::: proof
Điểm $d$ thuộc $t (C - c)$ khi và chỉ khi $c + d / t \in C$, điều này cho khẳng định thứ nhất. Mỗi tập $t (C - c)$ đóng và lồi, nên giao của chúng đóng và lồi. Nếu $d \in C_\infty$ và $\mu > 0$, thì $c + s \mu d \in C$ với mỗi $s \ge 0$, nên $\mu d \in C_\infty$.

Cho $d$ có $c + s d \in C$ với mỗi $s \ge 0$, cho $c' \in C$ và $s > 0$. Với $0 < \lambda < 1$, điểm
$$ (1 - \lambda) c' + \lambda \Bigl( c + \frac{s}{\lambda} d \Bigr) = c' + s d + \lambda (c - c') $$
thuộc $C$, theo tính lồi. Khi $\lambda \to 0$, nó dần tới $c' + s d$, và $C$ đóng, nên $c' + s d \in C$. Vậy tập này không đổi khi $c'$ thay cho $c$.
:::

Nón $C_\infty$ là **nón lùi xa** của $C$. Nó là tập các $d$ với $C + d \subseteq C$. Nếu $d \in C_\infty$, thì $c' + d \in C$ với mỗi $c' \in C$, vì $C_\infty$ không phụ thuộc vào $c$. Nếu $C + d \subseteq C$, thì $c + n d \in C$ với mỗi $n$, và tính lồi cho $c + s d \in C$ với $0 \le s \le n$. @fig:csep-recession cho thấy hai ví dụ trong mặt phẳng.

::: figure fig:csep-recession {fig=c17-csep-recession width=0.95}
Trái: miền $C_1$ phía trên parabol $t = s^2$, với tia đi lên từ một điểm $c$. Phải: miền $C_2$ phía trên nhánh $s t = 1$ của một hypebol trong góc phần tư dương, và góc phần tư các hướng lùi xa của nó tại một điểm $c$.
:::

1. Với $C_1$, cho $d = (d_1, d_2)$ và $c = 0$. Điều kiện $s d_2 \ge s^2 d_1^2$ với mỗi $s \ge 0$ đúng khi và chỉ khi $d_1 = 0$ và $d_2 \ge 0$. Vậy $(C_1)_\infty$ là nửa đường thẳng đi lên.
2. Cho $C_2 = \{ (s, t) : s > 0 , \ t > 0 , \ s t \ge 1 \}$, một tập đóng, và $c = (1, 1)$. Nếu $d_1 < 0$, tọa độ thứ nhất của $c + s d$ trở thành âm, và cũng vậy với $d_2$. Nếu $d_1, d_2 \ge 0$, thì $(1 + s d_1)(1 + s d_2) \ge 1$. Vậy $(C_2)_\infty$ là góc phần tư dương đóng.
3. Với một không gian con afin đóng $M + x_0$, nón lùi xa là không gian con $M$.

::: proposition prop:csep-recession-rn (Tập bị chặn trong hữu hạn chiều) {lean="none: Mathlib không có nón lùi xa"}
Cho $C$ là một tập con lồi đóng khác rỗng của $\mathbb{R}^n$. Khi đó $C$ bị chặn khi và chỉ khi $C_\infty = \{ 0 \}$.
:::

::: proof
Nếu $C$ bị chặn và $d \ne 0$, các điểm $c + s d$ rời khỏi mỗi hình cầu, nên $d \notin C_\infty$. Ngược lại, giả sử $C$ không bị chặn, và cố định $c \in C$. Chọn $x_k \in C$ với $\lVert x_k - c \rVert = t_k \to \infty$, và cho $d_k = (x_k - c) / t_k$. Các vectơ đơn vị này có một dãy con hội tụ, theo @thm:heine-borel, với một giới hạn $d$ có chuẩn $1$. Với $s > 0$ và $t_k \ge s$, điểm $c + s d_k$ nằm trên đoạn thẳng từ $c$ tới $x_k$, nên nằm trong $C$. Giới hạn $c + s d$ của nó thuộc $C$, và $d \in C_\infty$.
:::

Mệnh đề này không còn đúng trong $\ell^2$. Tập $C = \{ x \in \ell^2 : \lvert x_n \rvert \le n \text{ với mỗi } n \}$ đóng, lồi và không bị chặn, vì $n e_n \in C$. Nhưng $C_\infty = \{ 0 \}$: nếu $s \lvert d_n \rvert \le n$ với mỗi $s \ge 0$, thì $d_n = 0$. Trong chứng minh, các vectơ đơn vị $d_k = e_k$ không có dãy con hội tụ.

## Hiệu đóng

Trong một không gian định chuẩn, một tập $A$ là compact địa phương (@def:tcpt-locally-compact) khi mỗi $a \in A$ có một $r > 0$ sao cho $A \cap \overline{B}(a, r)$ compact. Một tập con lồi đóng của $\mathbb{R}^n$ là compact địa phương, còn một không gian con đóng vô hạn chiều thì không, theo @cor:nsp-compact-ball.

::: theorem thm:csep-dieudonne (Định lý Dieudonné) {lean="none: Mathlib không có nón lùi xa"}
Cho $A$ và $B$ là hai tập con lồi đóng khác rỗng của một không gian định chuẩn $X$. Giả sử $A$ compact địa phương và $A_\infty \cap B_\infty = \{ 0 \}$. Khi đó $A - B$ đóng.
:::

::: proof
Bước 1: mỗi tập con đóng bị chặn của $A$ là compact. Cố định $a \in A$ và $r > 0$ với $A \cap \overline{B}(a, r)$ compact, và cho $R > r$. Ánh xạ $\psi(x) = a + \frac{r}{R} (x - a)$ biến $A \cap \overline{B}(a, R)$ vào $A \cap \overline{B}(a, r)$, theo tính lồi. Ánh xạ ngược $\varphi(z) = a + \frac{R}{r} (z - a)$ của nó liên tục, và $A \cap \overline{B}(a, R) = \varphi(S)$ với $S = \{ z \in A \cap \overline{B}(a, r) : \varphi(z) \in A \}$. Tập $S$ đóng trong một tập compact, nên $\varphi(S)$ compact. Mỗi tập con đóng bị chặn của $A$ là một tập con đóng của một $A \cap \overline{B}(a, R)$ nào đó.

Bước 2. Cho $a_n \in A$ và $b_n \in B$ với $z_n = a_n - b_n \to z$. Nếu $(a_n)$ có một dãy con bị chặn, bước 1 cho tiếp một dãy con với $a_n \to a \in A$. Khi đó $b_n = a_n - z_n \to a - z$, và $a - z \in B$, vì $B$ đóng. Vậy $z = a - (a - z) \in A - B$.

Bước 3. Bây giờ giả sử $\lVert a_n \rVert \to \infty$. Cố định $a_0 \in A$ và $b_0 \in B$, cho $t_n = \lVert a_n - a_0 \rVert$, và bỏ các $n$ có $t_n < 1$. Các vectơ đơn vị $u_n = (a_n - a_0) / t_n$ có $a_0 + u_n \in A \cap \overline{B}(a_0, 1)$, theo tính lồi, và tập này compact. Vậy một dãy con có $u_n \to u$ với $\lVert u \rVert = 1$. Với $s > 0$ và $t_n \ge s$, điểm $a_0 + s u_n$ thuộc $A$, và giới hạn $a_0 + s u$ của nó cũng vậy. Vậy $u \in A_\infty$. Tiếp theo
$$ \frac{b_n - b_0}{t_n} = u_n + \frac{a_0 - b_0 - z_n}{t_n} \to u , $$
vì $(z_n)$ bị chặn. Các điểm $b_0 + s (b_n - b_0)/t_n$ thuộc $B$ với $t_n \ge s$, nên $b_0 + s u \in B$, và $u \in B_\infty$. Điều này mâu thuẫn với $A_\infty \cap B_\infty = \{ 0 \}$, nên bước 2 bao gồm mọi trường hợp.
:::

Trong ví dụ mở đầu, $A = X - c$ và $B = Y$ có $A_\infty = X$ và $B_\infty = Y$, và $X \cap Y = \{ 0 \}$. Chỉ có tính compact địa phương của $A$ là không đúng, và hiệu $A - B$ không đóng.

Khi $A - B$ đóng và $A \cap B = \emptyset$, điểm $0$ nằm ngoài tập lồi đóng $A - B$. Khi đó @thm:hahn-separation-strict cho một $f \in X^*$ với $\sup_{A - B} f < 0$, tức là $\sup_A f < \inf_B f$.

## Ảnh đóng của nón

::: corollary cor:csep-closed-image (Ảnh đóng của nón) {lean="none: Mathlib không có nón lùi xa"}
Cho $X$ và $Z$ là các không gian định chuẩn, cho $K \subseteq X$ là một nón lồi đóng compact địa phương, và cho $T : X \to Z$ là một ánh xạ tuyến tính bị chặn với $\ker T \cap K = \{ 0 \}$. Khi đó $T(K)$ đóng trong $Z$.
:::

::: proof
Cho $X \times Z$ mang chuẩn $\lVert x \rVert + \lVert z \rVert$. Cho $P = K \times \{ 0 \}$, một tập lồi đóng compact địa phương, và cho $G = \{ (x, T x) : x \in X \}$, một không gian con đóng vì $T$ liên tục. Khi đó $P_\infty = P$ và $G_\infty = G$, nên $P_\infty \cap G_\infty = \{ (k, 0) : k \in K , \ T k = 0 \} = \{ 0 \}$. Theo @thm:csep-dieudonne, tập $P - G = \{ (k - x, -T x) \}$ đóng. Bây giờ $(0, z) \in P - G$ khi và chỉ khi $z = -T k$ với một $k \in K$ nào đó. Vậy $-T(K)$ là nghịch ảnh của $P - G$ qua ánh xạ liên tục $z \mapsto (0, z)$, và nó đóng. Do đó $T(K)$ đóng.
:::

Với một nón lồi đóng $K$ trong $\mathbb{R}^n$, tính compact địa phương là tự động. Vậy $T(K)$ đóng khi không điểm khác không nào của $K$ biến thành $0$. Trong @sec:csep-farkas, một ánh xạ có hạt nhân chứa một tia của nón Lorentz của $\mathbb{R}^3$ cho một ảnh không đóng.

::: check chk:csep-recession
1. Tìm nón lùi xa của hình tròn $\{ x \in \mathbb{R}^2 : \lVert x \rVert \le 1 \}$ và của dải $\{ (s, t) : 0 \le t \le 1 \}$.
2. Cho $A = C_1$ là miền phía trên parabol, và $B = \{ (s, t) : t \le -1 \}$. $A - B$ có đóng không?
3. Trong $\ell^2$, tìm nón lùi xa của $\{ x : x_n \ge -1 \text{ với mỗi } n \}$.
:::
