---
title: "Phổ diện và bóng của chúng"
source: content/C17-convex-analysis/08-conic-programs/05-cprg-spectrahedra.md
source_hash: "c2f92e81"
translator: agent
reviewed_by: ""
---

Hình tròn đơn vị là tập các $x \in \mathbb{R}^2$ với
$$ \begin{pmatrix} 1 + x_1 & x_2 \\ x_2 & 1 - x_1 \end{pmatrix} \succeq 0 . $$
Một ma trận đối xứng cỡ $2 \times 2$ là $\succeq 0$ khi và chỉ khi vết và định thức của nó đều $\ge 0$. Ở đây vết bằng $2$ và định thức bằng $1 - x_1^2 - x_2^2$. Các tập loại này là các tập chấp nhận được của quy hoạch nửa xác định đối ngẫu.

::: definition def:cprg-spectrahedron (Phổ diện, bóng của phổ diện) {lean="none: Mathlib không có các phổ diện"}
Cho $A_0, A_1, \dots, A_n \in \mathbb{S}^d$ và $A(x) = A_0 + x_1 A_1 + \dots + x_n A_n$. Tập $\{ x \in \mathbb{R}^n : A(x) \succeq 0 \}$ là một **phổ diện**. Ảnh của một phổ diện qua một ánh xạ tuyến tính là một **bóng của phổ diện**.
:::

Một phổ diện là tập đóng và lồi, vì nó là nghịch ảnh của $\mathbb{S}^d_+$ qua một ánh xạ afin. Một ma trận chéo khối là $\succeq 0$ khi mỗi khối là $\succeq 0$, nên giao hữu hạn của các phổ diện là phổ diện, và một tập đa diện là một phổ diện với các ma trận đường chéo. Các bóng của phổ diện chính là các tập biểu diễn được đối với họ nửa xác định. Theo @prop:cprg-eigenvalue-sums, mọi tập biểu diễn được bằng nón bậc hai đều là một bóng như vậy.

## Các mặt

Một *mặt* của một tập lồi $C$ là một tập con lồi $F \subseteq C$ sao cho, mỗi khi một điểm của một đoạn mở giữa $y, z \in C$ nằm trong $F$, thì cả $y$ và $z$ đều nằm trong $F$. Một mặt $F$ là *mặt lộ* khi $F = C \cap \{ x : \langle a, x \rangle = \beta \}$ với một $a$ và một $\beta$ nào đó mà $\langle a, x \rangle \le \beta$ trên $C$. Với $a = 0$, định nghĩa này bao gồm $F = C$ ($\beta = 0$) và $F = \emptyset$ ($\beta = 1$). Mỗi mặt lộ là một mặt.

::: proposition prop:cprg-faces-exposed (Các mặt của phổ diện đều là mặt lộ) {lean="none: Mathlib không có các phổ diện"}
Mọi mặt của một phổ diện đều là mặt lộ. Không cần có điểm trong.
:::

::: proof
Cho $S = \{ x : A(x) \succeq 0 \}$ và cho $F$ là một mặt của $S$. Trường hợp $F = \emptyset$ đã xong. Trong trường hợp còn lại, chọn $\bar x \in F$ sao cho $A(\bar x)$ có hạng lớn nhất trên $F$. Cho các cột của $V$ lập thành một cơ sở của $\ker A(\bar x)$. Với $x \in S$, số $g(x) = \operatorname{tr}(V^{\mathsf T} A(x) V)$ là $\ge 0$, và nó afin theo $x$. Nếu $g(x) = 0$, thì $V^{\mathsf T} A(x) V = 0$, nên $A(x)^{1/2} V = 0$ và $A(x) V = 0$. Vậy
$$ G = \{ x \in S : g(x) = 0 \} = \{ x \in S : \ker A(\bar x) \subseteq \ker A(x) \} $$
là một mặt lộ của $S$, với $\langle a, x \rangle - \beta = -g(x)$. Ta chứng minh $F = G$.

Với các ma trận nửa xác định dương $P$ và $Q$, ta có $\ker(P + Q) = \ker P \cap \ker Q$, vì $v^{\mathsf T} (P + Q) v = 0$ buộc $v^{\mathsf T} P v = v^{\mathsf T} Q v = 0$. Cho $y \in F$. Khi đó $z = \frac12 (\bar x + y) \in F$ và $\ker A(z) = \ker A(\bar x) \cap \ker A(y)$. Theo cách chọn $\bar x$, hạng của $A(z)$ không lớn hơn, nên $\ker A(z) = \ker A(\bar x)$ và $\ker A(\bar x) \subseteq \ker A(y)$. Vậy $F \subseteq G$.

Cho $y \in G$, và cho $W = \ker A(\bar x)^\perp$. Cả $A(\bar x)$ và $A(y)$ đều triệt tiêu trên $W^\perp$ và biến $W$ vào $W$, và $A(\bar x)$ xác định dương trên $W$, với trị riêng nhỏ nhất $\mu > 0$ ở đó. Chọn $\delta > 0$ với $\delta \lVert A(y) - A(\bar x) \rVert \le \mu$. Điểm $w = \bar x - \delta (y - \bar x)$ có $A(w) = A(\bar x) - \delta (A(y) - A(\bar x)) \succeq 0$, nên $w \in S$. Khi đó $\bar x = (w + \delta y)/(1 + \delta)$ nằm trên đoạn mở giữa $w$ và $y$, và $\bar x \in F$. Vì $F$ là một mặt, $y \in F$. Vậy $G \subseteq F$.
:::

Các bóng có thể có những mặt không phải là mặt lộ. Hình sân vận động, tập các điểm cách đoạn $[-1, 1] \times \{ 0 \}$ một khoảng không quá $1$, là tổng của một tập đa diện và hình tròn đơn vị, nên theo @prop:cprg-calculus nó là một bóng. @exr:cprg-not-exposed chứng minh rằng nó có một mặt không phải là mặt lộ, nên nó không phải là phổ diện.

## Một bóng không phải là phổ diện

::: example ex:cprg-tv-screen (Tập $x_1^4 + x_2^4 \le 1$) {lean="none: Mathlib không có các phổ diện"}
Cho $C = \{ x \in \mathbb{R}^2 : x_1^4 + x_2^4 \le 1 \}$ (@fig:cprg-tv-screen). Khi đó $x \in C$ khi và chỉ khi có $u \in \mathbb{R}^2$ với
$$ \begin{pmatrix} u_1 & x_1 \\ x_1 & 1 \end{pmatrix} \succeq 0 , \quad \begin{pmatrix} u_2 & x_2 \\ x_2 & 1 \end{pmatrix} \succeq 0 , \quad \begin{pmatrix} 1 + u_1 & u_2 \\ u_2 & 1 - u_1 \end{pmatrix} \succeq 0 . $$ {#eq:cprg-tv-lift}
Vậy $C$ là một bóng của phổ diện. Nhưng $C$ không phải là phổ diện.
:::

::: proof
Theo phép thử bằng vết và định thức, hai điều kiện đầu nói rằng $u_i \ge x_i^2$, và điều kiện thứ ba nói rằng $u_1^2 + u_2^2 \le 1$. Nếu $u$ tồn tại, thì $x_i^4 \le u_i^2$, nên $x_1^4 + x_2^4 \le 1$. Ngược lại, $u_i = x_i^2$ thỏa mãn.

Giả sử $C = \{ x : A(x) \succeq 0 \}$ với $A(x) = A_0 + x_1 A_1 + x_2 A_2$ trong $\mathbb{S}^d$. Trước hết ta đưa về $A_0 = I$. Cho $v \in \ker A_0$. Vì $0$ là một điểm trong của $C$, ta có $A(x) \succeq 0$ với mọi $x$ nhỏ, và $v^{\mathsf T} A(x) v = x_1 v^{\mathsf T} A_1 v + x_2 v^{\mathsf T} A_2 v \ge 0$ với cả $\pm x$, nên $v^{\mathsf T} A(x) v = 0$. Khi đó $A(x) v = 0$, tức là $x_1 A_1 v + x_2 A_2 v = 0$ với mọi $x$ nhỏ, nên $A_1 v = A_2 v = 0$. Vậy mọi $A_i$ biến $W = (\ker A_0)^\perp$ vào chính nó và triệt tiêu trên $\ker A_0$. Trên $W$ ma trận $A_0$ xác định dương, và $W \ne \{ 0 \}$, vì $C \ne \mathbb{R}^2$. Thu hẹp về $W$ và nhân hai phía với $A_0^{-1/2}$ (@thm:spec-square-root): ta được $C = \{ x : I + x_1 B_1 + x_2 B_2 \succeq 0 \}$ với các ma trận đối xứng $B_1, B_2$.

Cho $p(x) = \det(I + x_1 B_1 + x_2 B_2)$. Với một vectơ đơn vị $e$, ma trận $B(e) = e_1 B_1 + e_2 B_2$ có các trị riêng thực $\mu_1, \dots, \mu_m$, nên
$$ p(t e) = \prod_{i=1}^m (1 + t \mu_i) $$
chỉ có các nghiệm thực theo $t$, và $p(0) = 1$. Cho $x$ là một điểm biên của $C$, $x = r e$ với $r > 0$. Các số $1 + r \mu_i$ đều $\ge 0$, và với $s > r$ có một số $1 + s \mu_i$ âm, vì $s e \notin C$. Cho $s$ giảm dần về $r$: có một chỉ số $i$ xuất hiện với một dãy các $s$ như vậy, và khi đó $1 + r \mu_i = 0$. Vậy $p(x) = 0$. Như thế $p$ triệt tiêu trên đường cong $x_1^4 + x_2^4 = 1$.

Cho $f = x_2^4 + x_1^4 - 1$. Nó là đa thức monic bậc $4$ theo $x_2$, nên phép chia trong $\mathbb{R}[x_1][x_2]$ cho $p = q f + h$ với $h = h_0 + h_1 x_2 + h_2 x_2^2 + h_3 x_2^3$, $h_i \in \mathbb{R}[x_1]$. Với $\lvert x_1 \rvert < 1$, đặt $s = (1 - x_1^4)^{1/4} > 0$. Khi đó $h(x_1, \pm s) = 0$. Tổng và hiệu của hai phương trình này cho $h_0 + h_2 s^2 = 0$ và $h_1 + h_3 s^2 = 0$. Nếu $h_2 \ne 0$, thì $h_0^2 = (1 - x_1^4) h_2^2$ trên $(-1, 1)$, do đó cũng đúng như đẳng thức đa thức. Thừa số $1 - x_1$ chia hết $1 - x_1^4 = (1 - x_1)(1 + x_1)(1 + x_1^2)$ đúng một lần, nên nó xuất hiện ở vế phải một số lẻ lần và ở vế trái một số chẵn lần. Điều này không thể xảy ra. Vậy $h_2 = 0$, khi đó $h_0 = 0$, và tương tự $h_1 = h_3 = 0$. Vậy $f$ chia hết $p$.

Lấy $e = (1, 0)$. Khi đó $f(t e) = t^4 - 1$ chia hết $p(t e)$, nên $p(t e)$ triệt tiêu tại $t = i$. Điều này mâu thuẫn với việc mọi nghiệm đều thực.
:::

Trên mỗi đường thẳng qua $0$, một phổ diện với $A_0 = I$ có định thức chỉ có nghiệm thực. Ở đây $t \mapsto t^4 - 1$ có hai nghiệm thực và hai nghiệm khác. Phép nâng @eq:cprg-tv-lift có bốn biến, và bóng là ảnh của nó qua $(x, u) \mapsto x$.

::: figure fig:cprg-tv-screen (Một bóng không phải là phổ diện) {fig=c17-cprg-tv-screen}
(a) Tập $x_1^4 + x_2^4 \le 1$, với đường tròn đơn vị vẽ nét đứt. Đường thẳng qua $0$ theo hướng $e$, ở góc $30^\circ$, cắt biên tại $\pm r e$. (b) Dọc theo đường thẳng này, hàm $t \mapsto f(t e)$ với $f = x_1^4 + x_2^4 - 1$ có bậc $4$ nhưng chỉ có hai nghiệm thực.
:::

Những tập lồi nào là bóng của phổ diện? Helton và Nie đặt giả thuyết rằng mọi tập nửa đại số lồi đều là một bóng như vậy, và Scheiderer đã chứng minh rằng giả thuyết này sai. Khẳng định sau chỉ được phát biểu, không chứng minh ở đây [@scheiderer2018, Corollary 4.25]. Cho $P_{n, 2d}$ là nón các dạng không âm bậc $2d$ theo $n$ biến, và $\Sigma_{n, 2d}$ là nón các tổng bình phương của các dạng. Khi đó $P_{n, 2d}$ là một bóng của phổ diện chỉ khi $P_{n, 2d} = \Sigma_{n, 2d}$, tức là chỉ khi $2d = 2$, hoặc $n \le 2$, hoặc $(n, 2d) = (3, 4)$.

::: check chk:cprg-spectrahedra
(a) Điểm $x = (1/2, 1/2)$ có nằm trong tập của @eq:cprg-tv-lift không? Hãy đưa ra $u$. (b) Tìm mặt lộ của hình tròn đơn vị ứng với $a = (0, 1)$ và $\beta = 1$. (c) Viết hình vuông $\lvert x_1 \rvert \le 1$, $\lvert x_2 \rvert \le 1$ thành một phổ diện với một ma trận đường chéo $A(x)$.
:::
