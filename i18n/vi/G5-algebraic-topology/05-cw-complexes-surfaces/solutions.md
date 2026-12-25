---
title: "Lời giải"
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/solutions.md
source_hash: "51ce4dca"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cw-examples
1. Lấy ba căn bậc ba của $1$ làm các ô $0$ chiều. Ba cung mở giữa chúng là các ô $1$ chiều, nên cần ba ô $1$ chiều. Số đếm đan dấu là $3 - 3 = 0$.
2. Với $x = \frac12$, công thức cho $h(\frac12) = (\sin(\pi / 2), \cos(\pi / 2)) = (1, 0)$. Cực bắc $(0, 1)$ là $h(0)$, và hai đầu mút $\pm 1$ của $D^1$ đi tới cực nam $(0, -1)$.
3. Khi hai đầu mút ở hai điểm, kết quả là một cung, đồng phôi với $I$. Khi cả hai đầu mút ở cùng một điểm $p$, kết quả là một đường tròn đi qua $p$, cùng với điểm kia là một điểm cô lập.
:::

::: answer chk:cw-complexes
1. Gọi các đỉnh là $v_0$, $v_1$, $v_2$ và các cạnh đóng là $E_{01}$, $E_{12}$, $E_{20}$. Một phức con chứa một cạnh mở thì chứa hai đầu mút của nó. Các phức con liên thông là ba đỉnh, ba cạnh đóng, ba hợp của hai cạnh đóng, và toàn bộ đường tròn. Đó là $10$ phức con.
2. Bao đóng của $e$ trong $\mathbb{R}P^2$ là $\mathbb{R}P^1$, tập này còn chứa ô $0$ chiều $\mathbb{R}P^0$. Vậy $e$ không đóng. Phức con nhỏ nhất chứa $e$ là $\mathbb{R}P^1 = e^0 \cup e$.
3. $g(\frac12, 0) = [\frac12, 0, \frac{\sqrt{3}}{2}]$, đường thẳng đi qua gốc tọa độ và điểm $(1, 0, \sqrt{3})$.
:::

::: answer chk:cw-properties
1. Các đỉnh $0$, $1$, $2$ và các cạnh mở $(-1, 0)$, $(0, 1)$, $(1, 2)$, $(2, 3)$. Đó là $7$ ô, một số hữu hạn, như @thm:cw-compact-finite khẳng định.
2. $A$ đồng phôi với $I$, nên nó co rút được. Thương $X/A$ có một đỉnh, là ảnh của $A$, và một cạnh, nên nó là một đường tròn. Mệnh đề nói rằng ánh xạ thương $X \to X/A$ là một tương đương đồng luân.
3. $s(e_1) = e_2$, nên $F(e_1, \frac12) = (\frac12 e_1 + \frac12 e_2) / |\frac12 e_1 + \frac12 e_2| = (e_1 + e_2)/\sqrt{2}$.
:::

::: answer chk:cw-fundamental-group
1. Cây là một đỉnh duy nhất, nên @prop:cw-presentation cho $\langle a, b, c \mid a b c, a c b \rangle$. Quan hệ thứ nhất cho $c = b^{-1} a^{-1}$. Khi đó quan hệ thứ hai trở thành $a b^{-1} a^{-1} b = 1$, nên $a$ và $b$ giao hoán. Nhóm là $\langle a, b \mid a b a^{-1} b^{-1} \rangle \cong \mathbb{Z}^2$, một nhóm abel.
2. Cấu trúc có một ô $0$ chiều và một ô $n$ chiều. Với $n \ge 3$, khung $2$ chiều là một điểm, đơn liên, và @thm:cw-two-skeleton cho $\pi_1(S^n) = 1$. Với $n = 2$ không có ô $1$ chiều nào, nên @prop:cw-presentation cho một phép trình bày không có phần tử sinh, và nhóm là tầm thường.
3. Các cạnh nằm ngoài cây mới là $h_{10}$, $h_{11}$, $u_{01}$, $u_{10}$ và $u_{11}$. Năm cạnh này là các phần tử sinh.
:::

::: answer chk:cw-surfaces
1. Từ $a b c a^{-1} b^{-1} c^{-1}$ có $V = 2$ và $\chi = 2 - 3 + 1 = 0$, và nó định hướng được. Từ $a b c a b c$ có $V = 3$ và $\chi = 3 - 3 + 1 = 1$, và nó không định hướng được.
2. Ở đây $A = b$ và $B = b$, nên bổ đề cho $y y b b^{-1}$. Theo @prop:cw-sum-words, đây là $X_{y y} \# X_{b b^{-1}} \cong \mathbb{R}P^2 \# S^2$. Mặt cầu bỏ đi một đĩa mở là một đĩa đóng, nên tổng liên thông với $S^2$ lại cho $\mathbb{R}P^2$.
3. Theo @prop:cw-sum-words, từ đó là $a b a^{-1} b^{-1} c d c^{-1} d^{-1} e e$. Mọi đỉnh của nó nằm trong một lớp, nên $\chi = 1 - 5 + 1 = -3$.
:::

::: answer chk:cw-classification
1. @chk:cw-surfaces đã tìm được $V = 2$ và $\chi = 0$, và từ đó định hướng được, nên nó là mặt xuyến $M_1$. Bằng các bước biến đổi, áp dụng bước quai của @lem:cw-moves cho $a$ và $b$, với $P$ và $R$ rỗng, $Q = c$ và $S = c^{-1}$. Với các chữ cái mới $e$ và $f$, kết quả là $e f e^{-1} f^{-1} c c^{-1}$. Triệt tiêu $c c^{-1}$ để được $e f e^{-1} f^{-1}$, tức mặt xuyến.
2. $M_2 \# \mathbb{R}P^2$ không định hướng được và có $\chi = -2 + 1 - 2 = -3$, nên nó là $N_5$. $N_3 \# T^2$ có $\chi = -1 + 0 - 2 = -3$ và không định hướng được, nên nó cũng là $N_5$.
3. Phần xoắn $\mathbb{Z}/2$ cho thấy mặt không định hướng được, theo @prop:cw-surface-groups. Khi đó $1 - \chi = 3$, nên $\chi = -2$ và mặt là $N_4$.
:::

## Bài tập

::: solution exr:cw-product-cells
Các ô tích là các tích của một ô của đường tròn thứ nhất và một ô của đường tròn thứ hai. Có $m n$ tích của hai đỉnh, $m n + m n = 2 m n$ tích của một đỉnh và một cạnh, và $m n$ tích của hai cạnh. Số đếm đan dấu là $m n - 2 m n + m n = 0$. Cấu trúc của @fig:cw-skeleta, với $4$, $8$ và $4$ ô, có $m = n = 2$.
:::

::: solution exr:cw-genus-two-word
Theo @prop:cw-sum-words, $M_2 \cong X_w$ với $w = a b a^{-1} b^{-1} c d c^{-1} d^{-1}$. Đánh số các đỉnh $v_0, \ldots, v_7$. Chữ cái $a$ dán $v_0$ với $v_3$ và $v_1$ với $v_2$. Chữ cái $b$ dán $v_1$ với $v_4$ và $v_2$ với $v_3$. Chữ cái $c$ dán $v_4$ với $v_7$ và $v_5$ với $v_6$, còn $d$ dán $v_5$ với $v_0$ và $v_6$ với $v_7$. Vậy cả tám đỉnh nằm trong một lớp, và $\chi = 1 - 4 + 1 = -2$. Cây tối đại là một đỉnh duy nhất, nên
$$ \pi_1(M_2) \cong \langle a, b, c, d \mid a b a^{-1} b^{-1} c d c^{-1} d^{-1} \rangle . $$
:::

::: solution exr:cw-rp2-cells
Ô $0$ chiều là đường thẳng $[1, 0, 0]$. Ô $1$ chiều là tập các đường thẳng $[x_1, x_2, 0]$ với $x_2 \neq 0$, tức các đường thẳng trong mặt phẳng $x_3 = 0$ khác đường thẳng thứ nhất. Ô $2$ chiều là tập các đường thẳng $[x_1, x_2, x_3]$ với $x_3 \neq 0$. Ánh xạ dán là ánh xạ thương $(\cos \theta, \sin \theta) \mapsto [\cos \theta, \sin \theta]$, ánh xạ này trở thành $e^{i \theta} \mapsto e^{2 i \theta}$, tức là $z \mapsto z^2$. Khung $1$ chiều là một đường tròn với một đỉnh và một cạnh $a$, và vòng dán chạy quanh nó hai lần. Vậy $\pi_1(\mathbb{R}P^2) \cong \langle a \mid a^2 \rangle \cong \mathbb{Z}/2$.
:::

::: solution exr:cw-lean-closed-cell
Bổ đề `isCompact_closedCell` của Mathlib chính là phát biểu này.

```lean
example {X : Type*} [TopologicalSpace X] (C : Set X) [CWComplex C] (n : ℕ) (i : cell C n) :
    IsCompact (closedCell n i) := by
  exact isCompact_closedCell
```

Một chứng minh bằng tay dùng việc ô đóng là ảnh của một quả cầu đóng qua ánh xạ đặc trưng, ánh xạ này liên tục trên quả cầu đó: `(isCompact_closedBall _ _).image_of_continuousOn (continuousOn n i)`.
:::

::: solution exr:cw-sphere-word
Với $|x| < 1$ ta có $\rho > 0$, và $f$ liên tục ở đó. Gần $(\pm 1, 0)$, khoảng cách từ $f(x, y)$ tới $(\pm 1, 0, 0)$ nhiều nhất là $|x \mp 1| + \rho$, đại lượng này dần tới $0$. Vậy $f$ liên tục. Vì $x^2 + \rho^2 = 1$, $f$ ánh xạ vào $S^2$. Với một điểm $(x, u, v)$ của $S^2$ có $|x| < 1$, viết $(u, v) = \rho (\cos \varphi, \sin \varphi)$ với $-\pi \le \varphi \le \pi$. Khi đó $y = \rho \varphi / \pi$ thỏa $|y| \le \rho$, nên $(x, y) \in D^2$ và $f(x, y) = (x, u, v)$. Vậy $f$ là toàn ánh. Tọa độ thứ nhất của $f$ là $x$, và với $x$ cố định, ánh xạ $y \mapsto \varphi = \pi y / \rho$ là đơn ánh trên $[-\rho, \rho]$. Hai đầu mút $\varphi = \pm \pi$ của nó cho cùng một điểm. Hai đầu mút này là các điểm $(x, \pm \rho) = z, \bar{z}$ của $S^1$. Vậy $f$ dán đúng $z$ với $\bar{z}$, và @lem:cw-recognize cho $X_{a a^{-1}} \cong S^2$.
:::

::: solution exr:cw-cpn-cells
Thay $(z_0, z_1)$ bởi $(\lambda z_0, \lambda z_1)$ sẽ nhân tử số và mẫu số với $|\lambda|^2$, nên ánh xạ được định nghĩa tốt. Nó liên tục, vì nó đến từ một ánh xạ liên tục trên $\mathbb{C}^2 \setminus \{ 0 \}$. Nó ánh xạ vào $S^2$, vì
$$ |2 z_0 \bar{z}_1|^2 + (|z_0|^2 - |z_1|^2)^2 = (|z_0|^2 + |z_1|^2)^2 . $$
Lấy các đại diện với $|z_0|^2 + |z_1|^2 = 1$. Một điểm $(w, t)$ của $S^2$ buộc $|z_0|^2 = (1 + t)/2$, $|z_1|^2 = (1 - t)/2$ và $z_0 \bar{z}_1 = w / 2$. Với $t = -1$, điểm duy nhất là $[0, 1]$. Với $t > -1$, nhân với một số phức đơn vị để $z_0 > 0$. Khi đó $z_0 = \sqrt{(1 + t)/2}$ và $z_1 = \bar{w} / (2 z_0)$, và các giá trị này thỏa ba phương trình vì $|w|^2 = 1 - t^2$. Vậy ánh xạ là song ánh. Một song ánh liên tục từ không gian compact $\mathbb{C}P^1$ lên không gian Hausdorff $S^2$ là một phép đồng phôi. Ánh xạ dán của ô $4$ chiều là ánh xạ thương $S^3 \to \mathbb{C}P^1$ tiếp theo là phép đồng phôi này:
$$ (z_0, z_1) \mapsto \bigl( 2 z_0 \bar{z}_1, \ |z_0|^2 - |z_1|^2 \bigr) . $$
Nó là toàn ánh, vì ánh xạ thương và phép đồng phôi đều là toàn ánh.
:::

::: solution exr:cw-s-infinity
1. Ảnh của một vòng $\gamma \colon I \to S^\infty$ là compact. Theo @thm:cw-compact-finite, nó chỉ gặp hữu hạn ô mở, nên nó nằm trong một khung hữu hạn, tức một $S^n$ nào đó. Khi đó $\gamma$ cũng nằm trong $S^{n+1}$, và nó đồng luân không ở đó theo @prop:fgrp-sphere. Phép đồng luân này cũng là một phép đồng luân trong $S^\infty$. Hai điểm bất kỳ nằm trong một $S^n$ chung với $n \ge 1$, nên $S^\infty$ cũng liên thông đường.
2. Cho $x_k$ là tọa độ khác không đầu tiên của $x$. Tọa độ thứ $k$ của $O(x)$ bằng $0$ với $k$ lẻ, và bằng $x_{k/2} = 0$ với $k$ chẵn, vì $k/2 < k$. Vậy tọa độ thứ $k$ của $(1 - t) x + t O(x)$ là $(1 - t) x_k$, khác không với $t < 1$. Với $t = 1$, vectơ đó là $O(x)$, một vectơ đơn vị. Tọa độ thứ nhất của $O(x)$ bằng $0$, nên $O(x)$ trực giao với $e_1$. Do đó $|\cos(\pi t / 2) O(x) + \sin(\pi t / 2) e_1|^2 = \cos^2(\pi t / 2) + \sin^2(\pi t / 2) = 1$.
3. Cho $F'(x, t)$ là vectơ thứ nhất của phần 2 chia cho độ dài của nó, và đặt $G'(x, t) = \cos(\pi t / 2) O(x) + \sin(\pi t / 2) e_1$. Khi đó $F'$ là một phép đồng luân từ ánh xạ đồng nhất đến $O$, và $G'$ là một phép đồng luân từ $O$ đến ánh xạ hằng tại $e_1$. Trên $S^n \times I$ cả hai công thức là các ánh xạ liên tục vào $S^{2n+1}$, tiếp theo là phép bao hàm $S^{2n+1}$ vào $S^\infty$. Mặt cầu ở đây là $S^{2n+1}$ vì $O$ chuyển tọa độ thứ $n + 1$ đến vị trí $2n + 2$. Theo điều kiện 3 của @def:cw-complex và @lem:htpy-quotient-product, chúng liên tục trên $S^\infty \times I$, như trong chứng minh của @prop:cw-s-infinity. Nối lại, chúng co rút $S^\infty$.
:::

::: solution exr:cw-name-words
Từ $a b c d a^{-1} b^{-1} c^{-1} d^{-1}$ có một lớp đỉnh, nên $\chi = 1 - 4 + 1 = -2$. Nó định hướng được, nên nó là $M_2$. Từ $a b c a^{-1} c b$ có $V = 2$, nên $\chi = 2 - 3 + 1 = 0$. Các cặp $b$ và $c$ bị xoắn, nên nó là $N_2$, tức chai Klein. Từ $a b a c b c$ có một lớp đỉnh, nên $\chi = 1 - 3 + 1 = -1$. Cả ba cặp đều bị xoắn, nên nó là $N_3$. `Classify` trả về `M_2`, `N_2` và `N_3`.
:::

::: solution exr:cw-rpn-subcomplexes
Bao đóng của ô $k$ chiều của $\mathbb{R}P^n$ là $\mathbb{R}P^k$, tập này chứa mọi ô có số chiều nhiều nhất là $k$. Vậy một phức con có ô cao chiều nhất với số chiều $k$ là $\mathbb{R}P^k$. Các phức con là $\emptyset, \mathbb{R}P^0, \ldots, \mathbb{R}P^n$, tức $n + 2$ tập. Trên $S^n$, bao đóng của hai ô $k$ chiều là hai bán cầu đóng $D^k_+$ và $D^k_-$ của $S^k$, và mỗi bán cầu chứa $S^{k-1}$. Vậy một phức con có ô cao chiều nhất với số chiều $k$ là $D^k_+$, $D^k_-$ hoặc $S^k$. Tính cả tập rỗng, $S^n$ có $1 + 3 (n + 1) = 3 n + 4$ phức con.
:::

::: solution exr:cw-compute-words
1. Chương trình in ra các bước sau. Với $a b c d a^{-1} b^{-1} c^{-1} d^{-1}$: một bước quai thành `efEFcdCD`, và dạng chuẩn tắc $M_2$. Với $a b c a^{-1} c b$: hai bước biến đổi đỉnh và một phép triệt tiêu, kết thúc tại `ddee`, được đổi tên thành `aabb`, tức là $N_2$. Với $a b a c b c$: hai bước xoắn, kết thúc tại `aabbcc`, tức là $N_3$. Với $a b a^{-1} c b^{-1} c^{-1}$: một bước biến đổi đỉnh thành `aDBdbA`, một phép triệt tiêu thành `DBdb`, và mặt xuyến `abAB`.
2. Với $n = 1$: $S^2$ một lần và $N_1$ một lần. Với $n = 2$: $S^2$ hai lần, $M_1$ một lần, $N_1$ năm lần và $N_2$ bốn lần. Với $n = 3$: $S^2$ năm lần, $M_1$ mười lần, $N_1$ $22$ lần, $N_2$ $42$ lần và $N_3$ $41$ lần. Với $n = 4$: $S^2$ $14$ lần, $M_1$ $70$ lần, $M_2$ $21$ lần, $N_1$ $93$ lần, $N_2$ $304$ lần, $N_3$ $690$ lần và $N_4$ $488$ lần. Tổng với $n = 4$ là $1680$.
3. Trong một từ định hướng được mà không có hai cặp nào cắt nhau, một cặp trong cùng đứng kề nhau dưới dạng $x x^{-1}$. Triệt tiêu nó và dùng quy nạp: từ trở thành $a a^{-1}$, tức là $S^2$. Ngược lại, một từ có một cặp bị xoắn thì không định hướng được. Nếu hai cặp không bị xoắn cắt nhau, bước quai cho $c d c^{-1} d^{-1} u$. Nếu $u$ rỗng, đây là mặt xuyến. Nếu không, nó là $T^2 \# X_u$ theo @prop:cw-sum-words. Mỗi từ có $\chi \le 2$, vì khung $1$ chiều của nó là một đồ thị liên thông với $V \le E + 1$. Vậy $\chi \le 2 - 2 = 0$, và mặt không phải là $S^2$. Các từ không có cặp nào cắt nhau ứng với các cách ghép $2n$ điểm trên một đường tròn bằng các dây cung không cắt nhau. Điểm thứ nhất được ghép với một điểm chia phần còn lại thành hai cách ghép như vậy, nên số $C_n$ của chúng thỏa $C_n = \sum_{i=0}^{n-1} C_i C_{n-1-i}$. Điều này cho $1, 2, 5, 14$, các số Catalan.
:::

::: solution exr:cw-earring
Hai đường tròn khác nhau $C_m$ và $C_n$ chỉ gặp nhau tại $0$. Mỗi tập $C_n \setminus \{ 0 \}$ liên thông và đóng trong $H \setminus \{ 0 \}$. Phần bù $\bigcup_{m \neq n} C_m \setminus \{ 0 \}$ của nó cũng đóng trong $H \setminus \{ 0 \}$, vì giới hạn của các điểm thuộc vô hạn đường tròn khác nhau là $0$. Vậy các tập $C_n \setminus \{ 0 \}$ vừa mở vừa đóng, và chúng là vô hạn thành phần liên thông.

Cho $X$ là một phức CW hữu hạn và $x \in X$. Khi đó $X \setminus \{ x \}$ là hợp của các ô mở không chứa $x$ và của $e \setminus \{ x \}$ với $e$ là ô chứa $x$. Mỗi ô mở liên thông, và $e \setminus \{ x \}$ có nhiều nhất hai thành phần liên thông. Vậy $X \setminus \{ x \}$ là một hợp hữu hạn các tập liên thông. Mỗi thành phần liên thông là hợp của một số tập trong đó, nên có hữu hạn thành phần liên thông.

Tập $H$ đóng và bị chặn trong $\mathbb{R}^2$, nên nó compact. Nếu $H$ đồng phôi với một phức CW $X$, thì $X$ sẽ compact và hữu hạn theo @thm:cw-compact-finite. Khi đó $H \setminus \{ 0 \}$ sẽ có hữu hạn thành phần liên thông, điều này sai.
:::

::: solution exr:cw-hep-deformation
Đặt $Y = D^n \times \{ 0 \} \cup S^{n-1} \times I$. Phép đồng luân $H_s(y, t) = (1 - s)(y, t) + s \, r(y, t)$ nằm trong tập lồi $D^n \times I$. Nó bắt đầu tại ánh xạ đồng nhất, kết thúc tại $r$, và giữ cố định $Y$, vì $r$ giữ cố định $Y$. Vậy $Y$ là một co rút biến dạng của $D^n \times I$.

Đặt $Y_n = R \cup X^n \times I$, với $Y_{-1} = R$. Với mỗi ô $n$ chiều $\alpha$ không thuộc $A$, đặt $D^{(n)}_s(\Phi_\alpha(y), t) = (\Phi_\alpha \times \mathrm{id})(H_s(y, t))$, và cho $D^{(n)}_s$ là ánh xạ đồng nhất trên phần còn lại của $Y_n$. Định nghĩa này tốt, vì $H_s$ giữ cố định $Y$, và nó liên tục theo @lem:cw-topology và @lem:htpy-quotient-product. Nó là một phép co rút biến dạng của $Y_n$ lên $Y_{n-1}$. Cho $\lambda_n(s)$ bằng $0$ với $s \le 2^{-n-1}$, bằng $1$ với $s \ge 2^{-n}$, và tuyến tính ở giữa. Cho $D^{(n)}_0$ là ánh xạ đồng nhất của $X \times I$. Định nghĩa
$$ \Theta_s = D^{(0)}_{\lambda_0(s)} \circ D^{(1)}_{\lambda_1(s)} \circ D^{(2)}_{\lambda_2(s)} \circ \cdots . $$
Trên $Y_n$, mọi nhân tử sau $D^{(n)}$ đều là ánh xạ đồng nhất, nên hợp thành ở đó là hữu hạn. Khi $\lambda_{n-1}(s) > 0$ ta có $\lambda_n(s) = 1$, nên điểm đã nằm trong $Y_{n-1}$, nơi $D^{(n-1)}$ được định nghĩa. Vậy $\Theta$ được định nghĩa tốt, và nó liên tục trên mỗi $X^n \times I \times I$. Các tập này cho $X \times I \times I$ tôpô của nó, theo @lem:htpy-quotient-product như trong @sec:cw-complexes. Ngoài ra $\Theta_0$ là ánh xạ đồng nhất, mỗi $\Theta_s$ giữ cố định $R$, và $\Theta_1$ ánh xạ $X \times I$ vào $Y_{-1} = R$.
:::

::: solution exr:cw-reduce-by-hand
Đánh số các đỉnh $v_0, \ldots, v_5$. Chữ cái $a$ dán $v_0$ với $v_3$ và $v_1$ với $v_2$. Chữ cái $b$ dán $v_1$ với $v_5$ và $v_2$ với $v_4$. Chữ cái $c$ dán $v_3$ với $v_0$ và $v_4$ với $v_5$. Vậy các lớp là $C = \{ v_0, v_3 \}$ và $C' = \{ v_1, v_2, v_4, v_5 \}$, với $V = 2$ và $\chi = 0$. Không có hai chữ cái kề nhau nào triệt tiêu, nên bước 1 không làm gì.

Bước 2 dùng lớp $C$, với hai góc. Đỉnh $v_0$ nằm giữa $c^{-1}$ và $a$, và theo sau nó là $v_1 \in C'$. Dịch vòng từ thành $c^{-1} a b a^{-1} c b^{-1}$, và đặt $x = c^{-1}$. Từ có dạng $x a U$ với $U = b a^{-1} x^{-1} b^{-1}$, nên $U_1 = b a^{-1}$ và $U_2 = b^{-1}$. Phần 3 của @lem:cw-moves, trong trường hợp thứ nhất của nó, cho $a d^{-1} b^{-1} d b a^{-1}$. Bây giờ $C$ có một góc, giữa $a^{-1}$ và $a$. Bước 1 triệt tiêu cặp này theo phần 1 của @lem:cw-moves, còn lại $d^{-1} b^{-1} d b$. Sau khi đổi tên, đây là $a b a^{-1} b^{-1}$, tức mặt xuyến. Các bước 3 đến 5 không làm gì.
:::

::: solution exr:cw-step-four
1. Một khối là một dãy các cạnh kề nhau: hai cạnh với $x x$ và bốn cạnh với $c d c^{-1} d^{-1}$. Nó không chứa $a$, vì $a$ không bị xoắn và không thuộc một khối loại thứ hai. Một dãy các cạnh kề nhau không chứa $a$ và $a^{-1}$ thì nằm trong $P$ hoặc trong $Q$.
2. Đánh số các đỉnh $v_0, \ldots, v_{2E-1}$, với $v_0$ là điểm đầu của $a$, và cho $v_s$ là điểm đầu của $a^{-1}$. Cặp $a$ dán $v_1$ với $v_s$ và $v_0$ với $v_{s+1}$. Một cặp có cả hai cạnh trong $P$ dán các đỉnh nằm trong số $v_1, \ldots, v_s$, và một cặp có cả hai cạnh trong $Q$ dán các đỉnh nằm trong số các đỉnh còn lại. Vậy $v_1, \ldots, v_s$ tạo thành một hợp các lớp không chứa $v_0$, và $V \ge 2$. Do đó có một cặp $b$ có một cạnh trong $P$ và cạnh kia trong $Q$. Theo phần 1, nó không thuộc một khối nào, nên nó không bị xoắn.
3. Viết từ dưới dạng $a P' b Q' a^{-1} R b^{-1} S$, như trong phần 2 của @lem:cw-moves. Phép biến đổi giữ nguyên $\chi$ và số $E$ các cặp, nên $V = \chi + E - 1$ vẫn bằng $1$. Không khối nào chứa $a$ hoặc $b$, nên mỗi khối nằm trong $P'$, $Q'$, $R$ hoặc $S$, như trong phần 1. Các từ con này xuất hiện không đổi trong $c d c^{-1} d^{-1} R Q' P' S$. Vậy mỗi bước biến đổi giữ các khối cũ và thêm một khối mới gồm hai cặp. Do đó có nhiều nhất $E / 2$ phép biến đổi.
4. Dịch vòng từ thành $a b c d a^{-1} b^{-1} c^{-1} d^{-1} x x$. Với các cặp $a$ và $b$, ta có $P'$ và $R$ rỗng, $Q' = c d$ và $S = c^{-1} d^{-1} x x$. Phép biến đổi quai cho $e f e^{-1} f^{-1} c d c^{-1} d^{-1} x x$, nên mọi cặp đều nằm trong các khối. Bước 5 áp dụng cho $x x e f e^{-1} f^{-1} R$ với $R = c d c^{-1} d^{-1}$, và nó cho ba khối bị xoắn cùng $R$ hoặc $R^{-1}$. Áp dụng bước 5 thêm một lần nữa cho năm khối bị xoắn, tức là $N_5$. Kiểm tra: từ có $V = 1$ và $E = 5$, nên $\chi = 1 - 5 + 1 = -3 = 2 - 5$, và nó không định hướng được.
:::

::: solution exr:cw-klein-diagonal
Đánh số các đỉnh $v_0, \ldots, v_3$. Đường chéo $c$ chạy từ $v_0$ đến $v_2$. Cắt $a b \cdot a b^{-1}$ cho các tam giác $a b c^{-1}$ và $c a b^{-1}$. Tam giác thứ hai có cùng số mũ của $a$ như tam giác thứ nhất, nên thay nó bởi nghịch đảo $b a^{-1} c^{-1}$ của nó, và dịch vòng thành $a^{-1} c^{-1} b$. Dán $a \cdot b c^{-1}$ và $a^{-1} \cdot c^{-1} b$ cho $b c^{-1} c^{-1} b$. Dịch vòng nó thành $b b c^{-1} c^{-1}$, và nghịch đảo chữ cái $c$. Kết quả là $x x y y$ với $x = b$ và $y = c^{-1}$. Theo @prop:cw-sum-words, $K \cong X_{x x y y} \cong X_{x x} \# X_{y y} = \mathbb{R}P^2 \# \mathbb{R}P^2$.
:::

::: solution exr:cw-handle-crosscap
Theo @prop:cw-sum-words, một tổng liên thông của các mặt trong danh sách có từ là từ nối các từ của chúng. Một phép dịch vòng cho thấy thứ tự của các nhân tử không quan trọng.

1 và 2. Trước hết, $T^2 \# N_h \cong T^2 \# \mathbb{R}P^2 \# N_{h-1}$. Theo @prop:cw-three-crosscaps, đây là $N_3 \# N_{h-1} \cong N_{h+2}$, trong đó $N_0$ có nghĩa là nhân tử đó vắng mặt. Các bước biến đổi của chứng minh đó, thực hiện khi phần còn lại của từ vẫn có mặt, cho ba khối bị xoắn cùng phần còn lại hoặc nghịch đảo của nó, như trong bước 5 của chứng minh @thm:cw-classification. Bây giờ dùng quy nạp theo $g$. Trường hợp $g = 1$ là khẳng định ở trên. Với $g \ge 2$, $M_g \# N_h \cong M_{g-1} \# (T^2 \# N_h) \cong M_{g-1} \# N_{h+2}$, mặt này là $N_{2(g-1) + h + 2} = N_{2g + h}$ theo giả thiết quy nạp. Phần 1 là trường hợp $h = 1$.

3. Từ được nối chứa một cặp bị xoắn, nên nó không định hướng được. Đặc trưng Euler của nó là $\chi(M_g) + \chi(N_h) - 2 = (2 - 2g) + (2 - h) - 2 = 2 - (2g + h)$. Vậy @thm:cw-classification lại cho $N_{2g+h}$.
:::

::: solution exr:cw-dehn1907
1. Các từ $x x H_g$ và $x x y y H_g$ mỗi từ có một lớp đỉnh, vì $x x$, $x x y y$ và $H_g$ có một lớp. Vậy $\chi(x x H_g) = 1 - (1 + 2g) + 1 = 1 - 2g$ và $\chi(x x y y H_g) = 1 - (2 + 2g) + 1 = -2g$. Cả hai từ đều không định hướng được. Theo @thm:cw-classification chúng là $N_{2g+1}$ và $N_{2g+2}$. Vậy một $h$ lẻ cần dạng thứ nhất với $g = (h - 1)/2$, và một $h$ chẵn cần dạng thứ hai với $g = (h - 2)/2$. Không dạng nào khác cho $N_h$, vì các dạng khác nhau về $\chi$.
2. Mỗi từ có một đỉnh, nên mọi chữ cái đều là phần tử sinh. Các nhóm là $\langle x, c_i, d_i \mid x^2 \prod [c_i, d_i] \rangle$ và $\langle x, y, c_i, d_i \mid x^2 y^2 \prod [c_i, d_i] \rangle$. Trong abel hóa, các hoán tử biến mất, và các quan hệ trở thành $2x = 0$ và $2(x + y) = 0$. Với cơ sở $x + y$, $y$, $c_i$, $d_i$, các abel hóa là $\mathbb{Z}^{2g} \oplus \mathbb{Z}/2$ và $\mathbb{Z}^{2g+1} \oplus \mathbb{Z}/2$, như @prop:cw-surface-groups khẳng định.
3. Theo @prop:cw-sum-words, $X_{x x y y H_g} \cong X_{x x y y} \# X_{H_g}$. Theo @lem:cw-twisted, $X_{x x y y} \cong K$, như trong đoạn trước @fig:cw-normal-form. Vậy mặt đó là $K \# M_g$.
:::

::: solution exr:cw-brahana1921
1. Giả sử đã chọn các tam giác $T_1, \ldots, T_j$ với $j < F$. Nếu không tam giác nào khác có chung một chữ cái với chúng, thì $X_W$ là hợp rời của hai tập đóng khác rỗng, như trong chứng minh của @lem:cw-one-polygon. Vậy có một tam giác có chung một chữ cái với chúng, và đó là $T_{j+1}$.
2. Dán $T_{j+1}$ vào từ của $T_1, \ldots, T_j$ dọc theo một chữ cái chung, theo @lem:cw-cut-paste. Nếu chữ cái đó có cùng số mũ ở cả hai, trước hết thay $T_{j+1}$ bởi nghịch đảo của nó. Mỗi phép dán bỏ đi hai cạnh và thêm ba cạnh, nên độ dài tăng thêm $1$. Sau $F - 1$ phép dán, độ dài là $3 + F - 1 = F + 2$.
3. Phép dán không thay đổi không gian cũng như cách dán các đỉnh, nên $V$ giữ nguyên. Từ mới có $E - (F - 1)$ chữ cái và một đa giác. Vậy đặc trưng Euler của nó là $V - (E - F + 1) + 1 = V - E + F = \chi(W)$.
4. Ở đây $F = 14$, nên từ có độ dài $16$ và $8$ chữ cái. Với $V = 7$ ta được $\chi = 7 - 8 + 1 = 0$. Mặt đó là mặt xuyến.
:::
