---
title: "Lời giải"
source: content/G5-algebraic-topology/04-covering-spaces/solutions.md
source_hash: "1c3afcc4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:covr-examples
1. Các điểm $z$ với $z^3 = -1$ là $e^{\pi i / 3}$, $-1$ và $e^{5 \pi i / 3}$. Phép nâng của $\omega_2$ từ $1$ là $s \mapsto e^{4 \pi i s / 3}$. Nó kết thúc tại $e^{4 \pi i / 3} \ne 1$, nên nó không phải là một vòng.
2. Phép nâng là $s \mapsto (3 s, -s)$, kết thúc tại $(3, -1)$.
3. Đường đi của $a b b^{-1} a b$ chạy dọc theo $b$ rồi quay lại, nên nó kết thúc tại nơi đường đi của $a a b$ kết thúc. Từ rút gọn là $a^2 b$.
:::

::: answer chk:covr-lifting
1. Có. Cho $U \subseteq X$ được phủ đều với các lá $V_\alpha$. Khi đó $U \cap A$ mở trong $A$, và nghịch ảnh của nó trong $p^{-1}(A)$ là hợp của các tập rời nhau $V_\alpha \cap p^{-1}(A)$, vốn mở trong $p^{-1}(A)$. Ánh xạ $p$ biến mỗi tập đó một cách đồng phôi lên $U \cap A$.
2. Thớ trên $1$ là $\{ 1, \zeta, \zeta^2 \}$ với $\zeta = e^{2 \pi i / 3}$. Phép nâng của $\omega_n$ từ $1$ là $s \mapsto e^{2 \pi i n s / 3}$, nên $1 \cdot [\omega_1] = \zeta$, $1 \cdot [\omega_2] = \zeta^2$ và $1 \cdot [\omega_3] = 1$.
3. Nhóm $\pi_1(X, x_0)$ tầm thường, nên $H$ là toàn bộ nhóm, có chỉ số $1$. Vậy mỗi thớ có một điểm. Khi đó $p$ là một song ánh, và nó mở và liên tục, nên nó là một phép đồng phôi.
:::

::: answer chk:covr-criterion
1. Cho $f$ có bậc $d$. Một phép nâng qua $z \mapsto z^4$ tồn tại từ mỗi điểm của thớ khi và chỉ khi $d \mathbb{Z} \subseteq 4 \mathbb{Z}$, vì $\pi_1(S^1)$ abel và nhóm con là $4 \mathbb{Z}$ tại mỗi điểm của thớ, theo @lem:covr-conjugate. Vậy các ánh xạ đó là những ánh xạ có bậc chia hết cho $4$. Nếu $g$ là phép nâng với $g(1) = 1$ thì $i g$ là phép nâng có giá trị $i$ tại $1$.
2. Ảnh của $f_*$ là nhóm con sinh bởi $(2, 3)$, không tầm thường, nên $f$ không nâng lên được $\mathbb{R}^2$, vốn có nhóm con là $0$. Một ánh xạ hằng nâng lên thành một ánh xạ hằng.
3. Không gian $S^1 \times \{ 0, 1 \}$ không liên thông, còn đường tròn thì liên thông. Một phép đồng phôi giữ nguyên tính liên thông, nên hai không gian phủ không đẳng cấu với nhau.
:::

::: answer chk:covr-deck
1. Lớp $(2, -1)$ là lớp của một vòng có phép nâng từ $(0, 0)$ kết thúc tại $(2, -1)$. Vậy $\varphi_g$ là phép tịnh tiến $(x, y) \mapsto (x + 2, y - 1)$.
2. Không: điểm $0$ được mỗi phần tử giữ cố định, nên tác động trên $\mathbb{R}$ không tự do. Trên $(0, \infty)$ nó là một tác động phủ: với $x > 0$, khoảng $V = (x / \sqrt{2}, x \sqrt{2})$ và các ảnh $2^n V$ của nó rời nhau. Không gian quỹ đạo là một đường tròn.
3. Phép nâng từ $(1, 0)$ của vòng là đường $t \mapsto (e^{2 \pi i t / m}, 0)$ trong $S^3$, kết thúc tại $(\zeta, 0) = 1 \cdot (1, 0)$. Vậy vòng cho phần tử $1 \in \mathbb{Z}/m$.
:::

::: answer chk:covr-classification
1. Mỗi thành phần liên thông đường của không gian này hoặc là đoạn thẳng hoặc là đường cong, và cả hai đều co rút được. Một vòng nằm trong một thành phần liên thông đường, nên mỗi vòng đều đồng luân không, và không gian là nửa địa phương đơn liên. Nó không liên thông đường địa phương tại các điểm của đoạn thẳng.
2. Nhóm $\mathbb{Z}/6$ abel và có đúng một nhóm con cho mỗi cấp $1$, $2$, $3$ và $6$. Vậy có bốn không gian phủ, với $6$, $3$, $2$ và $1$ lá: $S^3$, $L(2, 1) = \mathbb{R}P^3$, $L(3, 1)$ và chính $L(6, 1)$.
3. Trong hình, $6 \mathbb{Z}$ nằm giữa $0$ và $2 \mathbb{Z}$. Không gian phủ của nó là đường tròn với $z \mapsto z^6$, và ánh xạ của nó tới không gian phủ của $2 \mathbb{Z}$ là $z \mapsto z^3$, vì $(z^3)^2 = z^6$.
:::

::: answer chk:covr-graphs
1. Các đỉnh là $1$, $2$ và $3$. Các mũi tên mang nhãn $a$ chạy $1 \to 2 \to 3 \to 1$, và các mũi tên mang nhãn $b$ chạy $1 \to 2$, $2 \to 1$, và từ $3$ tới chính nó. Đường đi của $a b a$ từ $1$ là $1 \to 2 \to 1 \to 2$. Nó kết thúc tại $2$, nên $a b a$ không thuộc nhóm con.
2. Đồ thị cánh hoa có đỉnh gốc $0$, một cánh hoa $0 \to 1 \to 0$ với các nhãn $a$ và $b$, và một cánh hoa $0 \to 2 \to 0$ với các nhãn $b$ và $a$. Tại $0$ có một mũi tên mang nhãn $a$ bắt đầu và một mũi tên kết thúc, điều tương tự đúng với $b$, và hai đỉnh còn lại mỗi đỉnh có một mũi tên đi vào và một mũi tên đi ra. Vậy đồ thị đã gấp sẵn. Từ $a^2$ chạy từ $0$ tới $1$, và sau đó không có mũi tên mang nhãn $a$ nào bắt đầu tại $1$. Vậy $a^2 \notin H$, và chỉ số là vô hạn theo @prop:covr-folding.
3. $t_4 = 3! \cdot s_4 = 6 \cdot 71 = 426$.
:::

::: answer chk:covr-link-g4
1. Không. Lớp của một vòng là số lần cắt ngang theo mod $2$, và năm là số lẻ, nên vòng cho phần tử cấp $2$.
2. Với $\theta = \pi$, các điểm là $\pm (\cos \frac{\pi}{2} + \sin \frac{\pi}{2} \, \mathbf{n}) = \pm \mathbf{n}$.
:::

## Bài tập

::: solution exr:covr-square-map
Nghịch ảnh của $U = S^1 \setminus \{ -w \}$ là $S^1$ bỏ đi hai căn bậc hai $\pm i v$ của $-w$, trong đó $v^2 = w$. Nó là hợp của hai nửa đường tròn mở $V_1$ quanh $v$ và $V_2$ quanh $-v$. Viết $w = e^{i \alpha}$ với $v = e^{i \alpha / 2}$. Mỗi điểm của $U$ là $e^{i (\alpha + \theta)}$ với đúng một $\theta \in (-\pi, \pi)$. Nghịch đảo của $p_2$ trên $V_1$ là $e^{i (\alpha + \theta)} \mapsto e^{i (\alpha + \theta) / 2}$, và trên $V_2$ nó là số đối của ánh xạ này. Cả hai đều liên tục, nên $U$ được phủ đều. Phép nâng của $\omega_1$ từ $1$ là $s \mapsto e^{\pi i s}$, kết thúc tại $-1$, nên nó không phải là một vòng. Phép nâng của $\omega_2$ là $s \mapsto e^{2 \pi i s}$, một vòng.
:::

::: solution exr:covr-deck-line
Vì $p \circ \varphi = p$ nên ta có $p(\varphi(x)) = p(x)$, do đó $\varphi(x) - x \in \mathbb{Z}$. Ánh xạ $x \mapsto \varphi(x) - x$ liên tục từ không gian liên thông $\mathbb{R}$ tới không gian rời rạc $\mathbb{Z}$, nên nó là một hằng số $n$, và $\varphi(x) = x + n$. Ngược lại, mỗi phép tịnh tiến một số nguyên là một phép biến đổi phủ, và phép hợp thành cộng các số nguyên lại. Vậy $\operatorname{Deck}(\mathbb{R}) \cong \mathbb{Z}$. Một vòng $f$ có bậc $n$ tại $(1, 0)$ có phép nâng từ $0$ kết thúc tại $n$, nên $0 \cdot [f] = n$, và $\varphi_f$ là phép biến đổi phủ biến $0$ thành $n$, tức là phép tịnh tiến một đoạn $n$.
:::

::: solution exr:covr-torus-six
Nếu $(x, y)$ và $(x', y')$ sai khác nhau $(m, n) \in \mathbb{Z}^2$ thì $(2 x, 3 y)$ và $(2 x', 3 y')$ sai khác nhau $(2 m, 3 n)$, nên $f$ được định nghĩa tốt. Thớ trên lớp của $(0, 0)$ là tập các lớp của $(i / 2, j / 3)$ với $i \in \{ 0, 1 \}$ và $j \in \{ 0, 1, 2 \}$, gồm sáu điểm. Cho $q \colon \mathbb{R}^2 \to T^2$ là ánh xạ thương và $g(x, y) = (2 x, 3 y)$. Cho $Q = (a, a + \frac12) \times (b, b + \frac13)$. Khi đó $g(Q)$ là một hình vuông đơn vị mở, trên đó $q$ là đơn ánh, nên $U = q(g(Q))$ mở và $f$ biến $q(Q)$ một cách đồng phôi lên $U$. Nghịch ảnh của $U$ là hợp của sáu tập $q(Q + (i / 2, j / 3))$, vốn rời nhau, và $f$ biến mỗi tập đó một cách đồng phôi lên $U$. Các tập $U$ như vậy phủ $T^2$. Vậy $f$ là một ánh xạ phủ có $6$ lá. Vòng $s \mapsto q(s, 0)$ đi tới $s \mapsto q(2 s, 0)$, nên $f_*(1, 0) = (2, 0)$, và tương tự $f_*(0, 1) = (0, 3)$. Ảnh $2 \mathbb{Z} \times 3 \mathbb{Z}$ có chỉ số $6$ trong $\mathbb{Z}^2$, đúng như @prop:covr-sheets đòi hỏi.
:::

::: solution exr:covr-lean-line
Mathlib chứng minh rằng ánh xạ thương $\mathbb{R} \to \mathbb{R} / c \mathbb{Z}$ là một ánh xạ phủ với mỗi chu kỳ $c$ mà nhóm con $c \mathbb{Z}$ rời rạc. Chứng minh đi theo @thm:covr-orbit, và với $c = 1$, Lean tự tìm ra instance nói rằng $\mathbb{Z}$ rời rạc.

```lean
import Mathlib.Topology.Covering.AddCircle
import Mathlib.Topology.Instances.AddCircle.Real

example : IsCoveringMap ((↑) : ℝ → AddCircle (1 : ℝ)) :=
  AddCircle.isCoveringMap_coe 1
```
:::

::: solution exr:covr-simply-connected-trivial
Không gian $\tilde{X}$ liên thông đường địa phương, nên các thành phần liên thông đường của nó là mở (@thm:tcon-open-path-connected), và cũng đóng. Cho $C$ là một thành phần liên thông đường. Với một tập mở $U$ liên thông đường được phủ đều, mỗi lá trên $U$ liên thông đường, nên nó nằm trong $C$ hoặc không giao $C$. Vậy hạn chế $p|_C \colon C \to X$ là một ánh xạ phủ, với các lá nằm trong $C$ làm các lá. Theo @prop:covr-sheets nó có $[\pi_1(X) : p_* \pi_1(C)] = 1$ lá, vì $\pi_1(X)$ tầm thường. Vậy $p|_C$ là một song ánh, và nó liên tục và mở, nên nó là một phép đồng phôi. Cho $D$ là tập các thành phần liên thông đường với tôpô rời rạc. Ánh xạ $X \times D \to \tilde{X}$, $(x, C) \mapsto (p|_C)^{-1}(x)$, là một phép đồng phôi giao hoán với các ánh xạ tới $X$.
:::

::: solution exr:covr-rpn-torus
Không gian $\mathbb{R}P^n$ liên thông đường và liên thông đường địa phương, và $\pi_1(\mathbb{R}P^n)$ có cấp $2$ (@cor:covr-rpn). Một đồng cấu vào $\mathbb{Z}^2$ gửi một phần tử cấp $2$ tới một phần tử $v$ với $2 v = 0$, nên $v = 0$. Theo @thm:covr-lifting-criterion, một ánh xạ $f \colon \mathbb{R}P^n \to T^2$ nâng lên thành $\tilde{f} \colon \mathbb{R}P^n \to \mathbb{R}^2$, và $(y, t) \mapsto q((1 - t) \tilde{f}(y))$ là một đồng luân tới một ánh xạ hằng, với $q \colon \mathbb{R}^2 \to T^2$. Với phần thứ hai, cho $\ell \colon S^1 \to \mathbb{R}P^2$ là ảnh của nửa đường tròn: $\ell(e^{2 \pi i s}) = p(\cos \pi s, \sin \pi s, 0)$, với $p \colon S^2 \to \mathbb{R}P^2$. Nó được định nghĩa tốt, vì $s = 0$ và $s = 1$ cho hai điểm xuyên tâm đối. Cho $g = \ell \circ \mathrm{pr}_1 \colon S^1 \times S^1 \to \mathbb{R}P^2$. Vòng $s \mapsto (e^{2 \pi i s}, 1)$ đi tới vòng của @cor:covr-rpn, vốn sinh ra $\mathbb{Z}/2$. Vậy $g_*$ không tầm thường. Nếu $g$ đồng luân với một ánh xạ hằng $c$ thì phần 1 của @thm:fgrp-homotopy-invariance sẽ cho $c_* = \beta_h \circ g_*$. Ở đây $c_*$ tầm thường và $\beta_h$ là một đẳng cấu, nên $g_*$ sẽ tầm thường. Vậy $g$ không đồng luân không.
:::

::: solution exr:covr-seven-covers
Một nhóm con bắc cầu của $S_3$ là $A_3$ hoặc $S_3$. Cho $c = (1\ 2\ 3)$. Các cặp sinh ra $A_3$ là tám cặp phần tử của $\{ 1, c, c^2 \}$ khác $(1, 1)$. Phép liên hợp bởi một chuyển vị hoán đổi $c$ và $c^2$, nên các cặp đó tạo thành bốn lớp: $(c, 1)$, $(1, c)$, $(c, c)$ và $(c, c^2)$. Các nhóm con trong lớp của một không gian phủ là các nhóm con tại $3$ đỉnh của nó, và số lượng của chúng là $3$ chia cho cấp của nhóm biến đổi phủ. Một hoán vị của các đỉnh giao hoán với các mũi tên khi và chỉ khi nó giao hoán với $\sigma$ và $\tau$. Với bốn không gian phủ này, nhóm $A_3$ cấp $3$ giao hoán với cặp, nên chúng chuẩn tắc, và mỗi lớp chứa một nhóm con. Số cặp sinh ra $S_3$ là $26 - 8 = 18$, vì $t_3 = 2! \cdot 13 = 26$. Nhóm $S_3$ tác động tự do lên chúng bằng phép liên hợp, vì tâm của nó tầm thường, nên chúng tạo thành $3$ lớp, mỗi lớp $6$ cặp. Các đại diện là hai chuyển vị phân biệt, như $((1\ 2), (2\ 3))$; một chuyển vị và một chu trình độ dài $3$, như $((1\ 2), c)$; và một chu trình độ dài $3$ và một chuyển vị, như $(c, (1\ 2))$. Ba không gian phủ này không chuẩn tắc, vì chỉ có phần tử đơn vị giao hoán với một cặp sinh ra $S_3$. Vậy nhóm biến đổi phủ tầm thường, và mỗi lớp như vậy chứa $3$ nhóm con. Tổng cộng là $4 \cdot 1 + 3 \cdot 3 = 13$.
:::

::: solution exr:covr-lens-higher
Nếu $k \cdot z = z$ và $z_j \ne 0$ thì $\zeta^{k r_j} = 1$, nên $m$ chia hết $k r_j$ và do đó chia hết $k$. Vậy tác động là tự do, và theo @lem:covr-finite-free nó là một tác động phủ. Với $n \ge 2$, mặt cầu $S^{2 n - 1}$ đơn liên (@prop:fgrp-sphere), nên @thm:covr-orbit cho nhóm $\mathbb{Z}/m$. Một nhóm cyclic cấp $m$ có đúng một nhóm con cho mỗi ước $d$ của $m$, và nhóm này abel. Theo @thm:covr-classification, có đúng một không gian phủ liên thông đường cho mỗi ước dương của $m$, sai khác đẳng cấu.
:::

::: solution exr:covr-torus-klein
Theo công thức của @ex:covr-klein, $a^m b^{2 k} (x, y) = (x + m, y + 2 k)$. Các ánh xạ này tạo thành nhóm con $G_0 = \{ a^m b^n : n \text{ even} \}$, là hạt nhân của đồng cấu $G \to \mathbb{Z}/2$, $a^m b^n \mapsto n \bmod 2$. Vậy $G_0$ chuẩn tắc và có chỉ số $2$. Không gian quỹ đạo $\mathbb{R}^2 / G_0$ là thương của $\mathbb{R}^2$ theo dàn sinh bởi $(1, 0)$ và $(0, 2)$, một mặt xuyến. Nhóm $G / G_0 \cong \mathbb{Z}/2$ tác động lên mặt xuyến này bằng ánh xạ cảm sinh bởi $b$, $(x, y) \mapsto (-x, y + 1)$, và ánh xạ này không có điểm bất động, vì nó thay đổi $y$ một lượng $1 \bmod 2$. Theo @lem:covr-finite-free và @thm:covr-orbit, phép chiếu thương $T^2 \to T^2 / (\mathbb{Z}/2) = \mathbb{R}^2 / G$ là một ánh xạ phủ $2$ lá. Nhóm con của nó là $G_0 = \langle a, b^2 \rangle$ trong $\pi_1(K) \cong G$.
:::

::: solution exr:covr-sheets-divide
Cho $x \in X$. Vì $p = p' \circ r$ nên thớ $p^{-1}(x)$ là hợp rời của các thớ $r^{-1}(x')$ với $x' \in p'^{-1}(x)$. Mỗi thớ đó đều khác rỗng, vì $r$ là toàn ánh, nên $p'^{-1}(x)$ có nhiều nhất $n$ điểm, và $m$ hữu hạn. Không gian $\tilde{X}'$ liên thông, nên mỗi thớ của $r$ có cùng một số điểm $k$ (@lem:covr-sheets-constant). Do đó $n = m k$, và $r$ có $n / m$ lá. Với $p(z) = z^6$ và $p'(z) = z^2$, một ánh xạ $r$ thỏa mãn $r(z)^2 = z^6$, nên $r(z) / z^3$ là một ánh xạ liên tục từ $S^1$ vào $\{ 1, -1 \}$. Đường tròn liên thông, nên ánh xạ này là hằng, và $r(z) = z^3$ hoặc $r(z) = -z^3$. Cả hai đều có $3 = 6 / 2$ lá.
:::

::: solution exr:covr-warsaw
1. Cung nối đầu mút $(1, \sin 1)$ của đường cong với đoạn thẳng, nên mỗi điểm nằm trên một đường tới $(0, -1)$, và $Y$ liên thông đường. Cho $(0, y)$ là một điểm của đoạn thẳng. Một đĩa nhỏ quanh nó giao $Y$ theo những mảnh của đường cong không được nối với đoạn thẳng bên trong đĩa. Vậy $Y$ không liên thông đường địa phương tại đó.
2. Cho $h$ là một vòng trong $Y$. Không có đường nào trong đường cong sin đóng chạy từ đường cong tới đoạn thẳng, nên $h$ đi vào và rời khỏi đường cong chỉ tại $(1, \sin 1)$. Mỗi lần $h$ ghé vào đường cong mà chạm tới $x < \frac12$ thì đi qua một quãng đường ít nhất $\frac12$, nên theo tính liên tục đều chỉ có hữu hạn lần ghé như vậy. Mỗi lần ghé có ảnh compact trong đường cong. Vậy với một $\varepsilon > 0$ nào đó, $h$ nằm trong hợp $A$ của đoạn thẳng, cung và phần của đường cong có $x \ge \varepsilon$. Tập này đồng phôi với một đoạn đóng, nên $h$ đồng luân không trong $A$ và do đó trong $Y$.
3. Co đoạn thẳng lại thành một điểm $z_0$. Thương là một đường cong đóng đơn, nên ánh xạ thương là một ánh xạ $f \colon Y \to S^1$. Vì $\pi_1(Y)$ tầm thường nên @eq:covr-criterion đúng. Giả sử $f$ có một phép nâng $\tilde{f}$. Nó biến đoạn thẳng liên thông vào thớ rời rạc trên $z_0$, nên nó có một giá trị hằng $c$ ở đó. Cho $\gamma \colon [0, 1) \to Y$ chạy từ $(0, -1)$ dọc theo cung rồi dọc theo đường cong với $x \to 0$. Khi đó $f \circ \gamma$ chạy một vòng quanh đường tròn và tiến tới $z_0$, nên $\tilde{f} \circ \gamma$ tiến tới $c + 1$ hoặc $c - 1$. Nhưng $\gamma$ đến gần mỗi điểm của đoạn thẳng, nơi $\tilde{f}$ gần $c$, mâu thuẫn. Bước chứng minh tính liên tục thất bại, vì một điểm của đoạn thẳng không có lân cận nhỏ nào liên thông đường.
:::

::: solution exr:covr-orbit-plane
Cho $(x, y) \ne 0$, và giả sử $x \ne 0$. Tập $V$ gồm các điểm $(u, v)$ với $|u|$ nằm giữa $|x| / \sqrt{2}$ và $|x| \sqrt{2}$ là mở, và $n \cdot V$ là tập mà ở đó $|u|$ nằm giữa $2^n |x| / \sqrt{2}$ và $2^n |x| \sqrt{2}$. Các tập này rời nhau. Trường hợp $y \ne 0$ cũng vậy, với $v$. Vậy tác động là một tác động phủ. Mỗi lân cận của quỹ đạo của $(1, 0)$ chứa ảnh của các điểm $(1, \delta)$ với $\delta$ nhỏ. Lấy $\delta = 2^{-k}$. Điểm $-k \cdot (1, \delta) = (2^{-k}, 1)$ nằm gần $(0, 1)$ khi $k$ lớn. Vậy mỗi lân cận của ảnh của $(1, 0)$ giao mỗi lân cận của ảnh của $(0, 1)$, và $Y / \mathbb{Z}$ không Hausdorff. Mặt phẳng bỏ đi $0$ liên thông đường và liên thông đường địa phương, nên theo @thm:covr-orbit, $\pi_1(Y / \mathbb{Z}) / q_* \pi_1(Y) \cong \mathbb{Z}$.
:::

::: solution exr:covr-earring-bouquet
Bó đường tròn là một đồ thị, và mỗi điểm của một đồ thị có một lân cận mở co rút được, nên $B$ là nửa địa phương đơn liên. Cho $m_n$ là điểm đối diện với đỉnh trên đường tròn thứ $n$. Tập $\{ m_n \}$ giao mỗi cạnh đóng tại nhiều nhất một điểm, nên mỗi tập con của nó đều đóng, và nó là một tập con rời rạc đóng vô hạn. Một không gian compact không có tập con như vậy, nên $B$ không compact. Ánh xạ $B \to W$ liên tục trên mỗi đường tròn, nên nó liên tục trên $B$, và nó là một song ánh. Bông tai compact, vì là một tập con đóng và bị chặn của mặt phẳng. Một phép đồng phôi sẽ làm $B$ compact, nên ánh xạ này không phải là một phép đồng phôi. Ngoài ra, $W$ không nửa địa phương đơn liên, theo @prop:covr-hawaiian.
:::

::: solution exr:covr-rank-covers
Với mỗi cạnh $e$ của $X$ cùng ánh xạ $\chi_e \colon I \to X$, và mỗi điểm trong $n$ điểm $\tilde{v}$ nằm trên điểm đầu của $e$, đường $\chi_e$ có đúng một phép nâng từ $\tilde{v}$ (@cor:covr-path-lifting). $n E$ phép nâng này đơn ánh trên khoảng mở, rời nhau ở đó, và phần trong của chúng phủ $p^{-1}$ của các cạnh mở, theo tính duy nhất của phép nâng. Các đỉnh của $\tilde{X}$ là $n V$ điểm nằm trên các đỉnh của $X$. Một tập là mở trong $\tilde{X}$ khi nghịch ảnh của nó trong mỗi cạnh được nâng là mở, vì $p$ là một phép đồng phôi địa phương và $X$ có tính chất này. Vậy $\tilde{X}$ là một đồ thị với $n V$ đỉnh và $n E$ cạnh, và theo @cor:svk-graph-rank nhóm của nó có hạng $n E - n V + 1 = n (E - V) + 1$. Một nhóm tự do hạng $r$ là $\pi_1$ của một đồ thị với $E - V = r - 1$, nên một nhóm con chỉ số $n$ có hạng $n (r - 1) + 1$ theo @thm:covr-classification. Với $F_3$, hạng là $2 n + 1$ với $n \ge 1$, nên các hạng có thể có là các số lẻ $s \ge 3$.
:::

::: solution exr:covr-hall-general
1. Đếm $(n!)^k$ bộ gồm $k$ hoán vị của $\{ 1, \dots, n \}$ theo quỹ đạo của $1$, gồm $j$ điểm, như trong @prop:covr-hall-count: $(n!)^k = \sum_{j = 1}^{n} \binom{n - 1}{j - 1} t_j ((n - j)!)^k$, trong đó $t_j = (j - 1)! \, s_j(F_k)$ đếm các bộ bắc cầu. Chia cho $(n - 1)!$. Với $k = 1$, hệ thức truy hồi trở thành $n = \sum_{j = 1}^{n} s_j(F_1)$, nên $s_n(F_1) = 1$ theo quy nạp, đó là nhóm con $n \mathbb{Z}$.
2. Theo phần 1, $s_j(F_k) \le j (j!)^{k - 1}$. Vậy tổng trong phần 1 không vượt quá $\sum_{j = 1}^{n - 1} j \, ((n - j)! \, j!)^{k - 1}$. Chia cho $n (n!)^{k - 1}$. Số hạng ứng với $j$ trở thành $(j / n) \binom{n}{j}^{-(k - 1)} \le \binom{n}{j}^{-1}$ với $k \ge 2$. Các số hạng ứng với $j = 1$ và $j = n - 1$ cho $2 / n$, và $n - 3$ số hạng còn lại mỗi số hạng không vượt quá $\binom{n}{2}^{-1} = 2 / (n (n - 1))$. Vậy thương của tổng cho $n (n!)^{k - 1}$ tiến tới $0$, và khẳng định được suy ra.
:::

::: solution exr:covr-stallings-howson
1. Nếu hai mũi tên mang nhãn $x$ bắt đầu tại $(u, v)$ thì tọa độ thứ nhất của chúng là các mũi tên mang nhãn $x$ từ $u$ trong $\Gamma_H$, nên chúng bằng nhau, và tương tự tọa độ thứ hai của chúng bằng nhau. Điều tương tự đúng với các điểm cuối. Vậy $\Gamma$ đã gấp. Một đường đi trong $\Gamma$ từ cặp gốc là một cặp đường đi có cùng một từ, mỗi đường đi nằm trong một đồ thị. Theo @prop:covr-folding, một từ rút gọn đọc ra một đường đi khép kín trong $\Gamma$ khi và chỉ khi nó thuộc $H$ và thuộc $J$.
2. Cho $\Gamma_0$ là thành phần của $\Gamma$ chứa cặp gốc, một đồ thị liên thông hữu hạn. Tập các phần tử được đọc ra bởi các đường đi khép kín của nó là $H \cap J$, theo phần 1. Ánh xạ tới bó đường tròn cảm sinh một ánh xạ đơn ánh trên $\pi_1$, vì một đường đi khép kín rút gọn đọc ra một từ rút gọn khác $1$. Vậy $H \cap J \cong \pi_1(\Gamma_0)$, là nhóm tự do có hạng hữu hạn theo @cor:svk-graph-rank.
3. Trong đồ thị đã gấp hữu hạn $\Gamma_H$ với $V$ đỉnh, các mũi tên mang nhãn $x$ xác định một ánh xạ đơn ánh từ một tập con của các đỉnh vào tập các đỉnh. Nó mở rộng được thành một hoán vị của các đỉnh. Thêm các mũi tên còn thiếu cho mỗi nhãn. Đồ thị mới $\Gamma'$ là một đồ thị phủ theo chứng minh của @prop:covr-schreier, nên nhóm con $H'$ của nó có chỉ số $V$. Một cây tối đại của $\Gamma_H$ chứa cả $V$ đỉnh, nên nó cũng là một cây tối đại của $\Gamma'$. Theo @thm:svk-graph-free, $H'$ tự do trên các cạnh của $\Gamma_H$ nằm ngoài cây cùng các cạnh mới, còn $H$ tự do trên tập thứ nhất. Vậy $H$ là một nhân tử tự do của $H'$.
:::

::: solution exr:covr-hall-compute
Chương trình cho $s_n = 1$, $3$, $13$, $71$, $461$, $3447$, $29093$, $273343$, $2829325$, $31998903$ với $n = 1, \dots, 10$, và $t_n = 1, 3, 26, 426, 11064$ và $c_n = 1, 3, 7, 26, 97$ với $n \le 5$. Các tích $(n - 1)! \, s_n$ khớp với $t_n$. Mỗi lớp liên hợp chứa ít nhất một nhóm con, nên $c_n \le s_n$. Với $n = 2$, cả ba nhóm con đều chuẩn tắc và $c_2 = s_2 = 3$. Với $n = 3$, các lớp của @exr:covr-seven-covers chứa $1, 1, 1, 1, 3, 3, 3$ nhóm con. Với $n = 4$, $26$ lớp chứa $71$ nhóm con.
:::

::: solution exr:covr-fold-compute
Đồ thị đã gấp của $\langle a^2, b^2, a b \rangle$ có $2$ đỉnh, với $a$ và $b$ đều hoán đổi chúng, nên chỉ số là $2$. Nó là nhóm con gồm các từ có độ dài chẵn, và $a b a b$ thuộc nó. Nhóm con $\langle a b a^{-1}, b \rangle$ gấp thành một đồ thị có $2$ đỉnh trong đó không có mũi tên mang nhãn $a$ nào bắt đầu tại đỉnh thứ hai, nên chỉ số là vô hạn. Từ $a b a b$ không đọc ra một đường đi khép kín, nên nó không thuộc nhóm con này. Nhóm con $\langle a^3, b, a b a^{-1}, a^2 b a^{-2} \rangle$ gấp thành một đồ thị phủ có $3$ đỉnh, một tam giác gồm các mũi tên mang nhãn $a$ với một khuyên mang nhãn $b$ tại mỗi đỉnh. Chỉ số của nó là $3$, và nó là tập các từ trong đó tổng số mũ của $a$ chia hết cho $3$. Từ $a b a b$ có tổng số mũ $2$ theo $a$, nên nó không thuộc nhóm con đó.
:::
