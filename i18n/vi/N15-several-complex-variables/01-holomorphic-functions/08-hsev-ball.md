---
title: "Hình cầu không phải là song đĩa"
source: content/N15-several-complex-variables/01-holomorphic-functions/08-hsev-ball.md
source_hash: "c99f7e58"
translator: agent
reviewed_by: ""
---

Ánh xạ $z \mapsto \frac{\lvert z \rvert}{\lvert z \rvert_\infty} z$, với $0 \mapsto 0$, là một phép đồng phôi từ $B_n$ lên $\Delta^n$. Vậy tôpô không phân biệt được hai miền này. Với $n = 1$, định lý ánh xạ Riemann nói rằng mọi miền đơn liên trừ $\mathbb{C}$ đều song chỉnh hình với nhau. Với $n \ge 2$, điều này đã sai ngay cho hai miền đơn giản nhất.

## Định lý duy nhất Cartan

Ánh xạ lặp thứ $m$ của $F(x) = x + x^2$ là $x + m x^2 + \cdots$. @fig:hsev-iterates cho thấy với $x > 0$, các giá trị lặp rời khỏi mỗi khoảng bị chặn như thế nào.

::: figure fig:hsev-iterates {fig=n15-hsev-iterates width=0.72}
Các ánh xạ lặp $F^m$ của $F(x) = x + x^2$ với $m = 1, 2, 4, 8$. Mọi đồ thị tiếp xúc với đường chéo tại điểm bất động 0. Đạo hàm bậc hai tại 0 là $2m$. Mỗi $x > 0$ vượt qua mức 1 sau đủ nhiều bước, vì mỗi bước cộng thêm ít nhất $x^2$.
:::

::: theorem thm:hsev-cartan (Định lý duy nhất Cartan) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subset \mathbb{C}^n$ là một miền bị chặn và $a \in \Omega$. Cho $F \colon \Omega \to \Omega$ chỉnh hình với $F(a) = a$ và $F'(a) = I$. Khi đó $F(z) = z$ với mọi $z \in \Omega$.
:::

Đây là **định lý duy nhất Cartan**. Định lý này cần một miền bị chặn: ánh xạ $(z, w) \mapsto (z, w + z^2)$ của $\mathbb{C}^2$ giữ cố định 0, có đạo hàm $I$ tại đó, và không là ánh xạ đồng nhất.

::: proof
Ý tưởng: trong ánh xạ lặp thứ $m$, số hạng đầu tiên của $F$ đứng sau $z$ được nhân với $m$, và ước lượng Cauchy không cho phép điều này với mọi $m$.

Có thể giả sử $a = 0$. Cho $P(0, r) \subseteq \Omega$, và giả sử $\lvert z_i \rvert \le R$ với mọi $z \in \Omega$ và mọi $i$. Ở gần 0, trong các chuỗi lũy thừa của các thành phần của $F$, ta gom các số hạng theo bậc. Giả sử $F$ không là ánh xạ đồng nhất. Theo @thm:hsev-identity, có một số hạng bậc ít nhất 2. Gọi $k \ge 2$ là bậc nhỏ nhất như vậy. Khi đó $F(z) = z + F_k(z) + O(\lvert z \rvert^{k+1})$, trong đó $F_k \ne 0$ và các thành phần của $F_k$ là các đa thức thuần nhất bậc $k$. Ta khẳng định rằng ánh xạ lặp $F^m = F \circ \cdots \circ F$ thỏa mãn
$$ F^m(z) = z + m F_k(z) + O(\lvert z \rvert^{k+1}) \qquad \text{với mỗi } m \ge 1 . $$ {#eq:hsev-iterates}
Giả sử điều này đúng với $m$, và đặt $y = F^m(z)$. Khi đó $y = z + O(\lvert z \rvert^k)$. Vì $F_k$ là một đa thức thuần nhất bậc $k$, ta có $F_k(y) - F_k(z) = O(\lvert z \rvert^{k-1} \lvert y - z \rvert) = O(\lvert z \rvert^{2k-1})$, và $2k - 1 \ge k + 1$. Vậy
$$ F^{m+1}(z) = F(y) = y + F_k(y) + O(\lvert y \rvert^{k+1}) = z + (m + 1) F_k(z) + O(\lvert z \rvert^{k+1}) . $$

Cho $c_\nu z^\nu$ với $\lvert \nu \rvert = k$ là một số hạng của thành phần thứ $i$ của $F_k$. Theo @eq:hsev-iterates, thành phần thứ $i$ của $F^m$ có $m c_\nu$ là hệ số của $z^\nu$. Thật vậy, một hàm chỉnh hình là $O(\lvert z \rvert^{k+1})$ thì không có số hạng nào có bậc không vượt quá $k$, theo @eq:hsev-estimate trên các đa đĩa nhỏ. Nhưng $F^m$ biến $P(0, r)$ vào $\Omega$. Vậy @eq:hsev-estimate cho ta $m \lvert c_\nu \rvert \le R / r^\nu$ với mọi $m$. Do đó $c_\nu = 0$ với mỗi $\nu$ như vậy và $F_k = 0$, trái với cách chọn $k$.
:::

Một miền $\Omega \subseteq \mathbb{C}^n$ là một **miền tròn** (circular domain) nếu $e^{i\theta} z \in \Omega$ với mọi $z \in \Omega$ và mọi số thực $\theta$. Các hình cầu và các đa đĩa tâm 0 là các miền tròn.

::: corollary cor:hsev-circular (Ánh xạ giữa các miền tròn) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega, D \subset \mathbb{C}^n$ là các miền tròn bị chặn chứa 0, và cho $F \colon \Omega \to D$ song chỉnh hình với $F(0) = 0$. Khi đó $F(z) = F'(0) z$ với mọi $z \in \Omega$.
:::

::: proof
Cố định $\theta$ và đặt $G(z) = F^{-1}\bigl( e^{-i\theta} F(e^{i\theta} z) \bigr)$. Đây là một ánh xạ chỉnh hình từ $\Omega$ đến $\Omega$ với $G(0) = 0$ và $G'(0) = F'(0)^{-1} e^{-i\theta} F'(0) e^{i\theta} = I$. Theo @thm:hsev-cartan, $G(z) = z$, nên $F(e^{i\theta} z) = e^{i\theta} F(z)$ với mọi $\theta$. Các chuỗi của hai vế tại 0 có cùng các hệ số, theo @thm:hsev-taylor. Vậy với mỗi thành phần của $F$, ta được $e^{i \lvert \nu \rvert \theta} c_\nu = e^{i\theta} c_\nu$ với mọi $\theta$. Do đó $c_\nu = 0$ nếu $\lvert \nu \rvert \ne 1$, và $F$ tuyến tính ở gần 0. Theo @thm:hsev-identity, $F$ tuyến tính trên $\Omega$.
:::

## Các tự đẳng cấu

Với $a \in B_n$, $a \ne 0$, gọi $P_a z = \frac{\langle z, a \rangle}{\lvert a \rvert^2} a$ là phép chiếu trực giao lên đường thẳng phức đi qua gốc tọa độ và $a$, và đặt $Q_a z = z - P_a z$ và $s_a = \sqrt{1 - \lvert a \rvert^2}$. Đặt
$$ \varphi_a(z) = \frac{a - P_a z - s_a Q_a z}{1 - \langle z, a \rangle} , \qquad \varphi_0(z) = -z . $$ {#eq:hsev-phi}

::: proposition prop:hsev-automorphisms (Các tự đẳng cấu đưa một điểm về 0) {lean="none: thư viện không có mệnh đề này"}
1. Với mỗi $a \in B_n$, ánh xạ $\varphi_a$ là một tự đẳng cấu của $B_n$ với $\varphi_a(a) = 0$, $\varphi_a(0) = a$ và $\varphi_a \circ \varphi_a = \mathrm{id}$. Với $z \in B_n$, ta có
$$ 1 - \lvert \varphi_a(z) \rvert^2 = \frac{(1 - \lvert a \rvert^2)(1 - \lvert z \rvert^2)}{\lvert 1 - \langle z, a \rangle \rvert^2} . $$ {#eq:hsev-phi-norm}
2. Với mỗi $a \in \Delta^n$, ánh xạ $\psi_a(z) = \Bigl( \frac{a_1 - z_1}{1 - \bar a_1 z_1} , \ldots, \frac{a_n - z_n}{1 - \bar a_n z_n} \Bigr)$ là một tự đẳng cấu của $\Delta^n$ với $\psi_a(a) = 0$ và $\psi_a \circ \psi_a = \mathrm{id}$.
:::

::: proof
*Phần 1.* Trường hợp $a = 0$ suy ra từ công thức, nên ta giả sử $a \ne 0$. Với $z \in B_n$, ta có $\lvert \langle z, a \rangle \rvert \le \lvert z \rvert \lvert a \rvert < 1$ theo @thm:cip-cauchy-schwarz, nên $\varphi_a$ chỉnh hình trên $B_n$. Viết $t = \langle z, a \rangle$ và $c = 1 - t$. Vectơ $a - P_a z = (1 - t / \lvert a \rvert^2) a$ trực giao với $Q_a z$, và $\lvert Q_a z \rvert^2 = \lvert z \rvert^2 - \lvert t \rvert^2 / \lvert a \rvert^2$. Vậy tử số $N$ của @eq:hsev-phi thỏa mãn
$$ \lvert N \rvert^2 = \lvert a \rvert^2 - 2 \operatorname{Re} t + \frac{\lvert t \rvert^2}{\lvert a \rvert^2} + (1 - \lvert a \rvert^2) \Bigl( \lvert z \rvert^2 - \frac{\lvert t \rvert^2}{\lvert a \rvert^2} \Bigr) = \lvert a \rvert^2 - 2 \operatorname{Re} t + \lvert t \rvert^2 + (1 - \lvert a \rvert^2) \lvert z \rvert^2 . $$
Lấy $\lvert c \rvert^2 = 1 - 2 \operatorname{Re} t + \lvert t \rvert^2$ trừ đi biểu thức này. Kết quả là $(1 - \lvert a \rvert^2)(1 - \lvert z \rvert^2)$, và đó là @eq:hsev-phi-norm. Kết quả này dương, nên $\varphi_a$ biến $B_n$ vào $B_n$.

Bây giờ đặt $y = \varphi_a(z)$. Khi đó $P_a y = (a - P_a z) / c$ và $Q_a y = -s_a Q_a z / c$. Ta có $t a = \lvert a \rvert^2 P_a z$, và do đó
$$ 1 - \langle y, a \rangle = \frac{c - \lvert a \rvert^2 + t}{c} = \frac{s_a^2}{c} , \qquad a - P_a y = \frac{c a - a + P_a z}{c} = \frac{s_a^2}{c} P_a z , \qquad - s_a Q_a y = \frac{s_a^2}{c} Q_a z . $$
Vậy $\varphi_a(y) = P_a z + Q_a z = z$. Do đó $\varphi_a$ là ánh xạ ngược của chính nó. Các giá trị tại $a$ và tại 0 suy ra từ công thức.

*Phần 2.* Mỗi thành phần là tự đẳng cấu của $\Delta$ trong N5, @thm:conf-disc-automorphisms, và tự đẳng cấu này là ánh xạ ngược của chính nó.
:::

::: example ex:hsev-phi (Một tự đẳng cấu viết theo tọa độ)
Cho $n = 2$ và $a = (\frac12, 0)$. Khi đó $P_a(z, w) = (z, 0)$, $Q_a(z, w) = (0, w)$, $s_a = \frac{\sqrt3}{2}$, và
$$ \varphi_a(z, w) = \Bigl( \frac{1 - 2z}{2 - z} , \; \frac{-\sqrt3 \, w}{2 - z} \Bigr) . $$
Điểm $(0, \frac12)$ được biến thành $(\frac12, -\frac{\sqrt3}{4})$. Ở đây $1 - \lvert \varphi_a \rvert^2 = 1 - \frac14 - \frac{3}{16} = \frac{9}{16}$. Vế phải của @eq:hsev-phi-norm cũng là $\frac34 \cdot \frac34 = \frac{9}{16}$.
:::

## Định lý Poincaré

::: theorem thm:hsev-poincare (Poincaré) {lean="none: thư viện không có định lý này"}
Với $n \ge 2$, hình cầu đơn vị $B_n$ và đa đĩa đơn vị $\Delta^n$ không song chỉnh hình với nhau.
:::

::: proof
Ta đưa một ánh xạ song chỉnh hình về dạng tuyến tính. Sau đó ta so sánh các biên.

Giả sử $F \colon \Delta^n \to B_n$ song chỉnh hình, và đặt $b = F(0)$. Khi đó $\varphi_b \circ F$ là ánh xạ song chỉnh hình từ $\Delta^n$ lên $B_n$ và biến 0 thành 0. Theo @cor:hsev-circular, ánh xạ này là hạn chế của một ánh xạ tuyến tính khả nghịch $L$, và $L(\Delta^n) = B_n$. Là một ánh xạ từ $\mathbb{C}^n$ lên chính nó, $L$ là một phép đồng phôi. Vậy $L$ biến bao đóng của $\Delta^n$ lên bao đóng của $B_n$, và biến biên lên biên.

Với $\lvert \tau \rvert \le 1$, điểm $(1, \tau, 0, \ldots, 0)$ nằm trên biên của $\Delta^n$. Đặt $u = L e_1$ và $v = L e_2$. Khi đó $\lvert u + \tau v \rvert = 1$ với mọi $\tau$ như vậy. Lấy $\tau = 0$, $1$ và $-1$:
$$ 1 = \tfrac12 \bigl( \lvert u + v \rvert^2 + \lvert u - v \rvert^2 \bigr) = \lvert u \rvert^2 + \lvert v \rvert^2 = 1 + \lvert v \rvert^2 . $$
Vậy $L e_2 = 0$, và $L$ không khả nghịch. Đây là một mâu thuẫn.
:::

Chứng minh này chỉ ra điều phân biệt hai miền. Biên của song đĩa chứa các đĩa phẳng $\{ (e^{i\alpha}, \tau) : \lvert \tau \rvert < 1 \}$. Hình cầu lồi chặt, nên biên của nó không chứa đoạn thẳng nào và không chứa đĩa nào của một đường thẳng phức. Xem @fig:hsev-boundary.

::: figure fig:hsev-boundary {fig=n15-hsev-boundary width=0.95 panels=2}
Bên trái: biên của song đĩa trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Cạnh đậm ở bên phải biểu diễn các đĩa phẳng $z = e^{i\alpha}$, $\lvert w \rvert < 1$. Bên phải: biên của hình cầu không có đoạn thẳng nào.
:::

Vậy với $n \ge 2$, không có một miền mẫu chung. Chương 11 tìm ra một mêtric mà mọi ánh xạ song chỉnh hình giữa các miền bị chặn đều bảo toàn.

::: check chk:hsev-ball
1. Chứng minh của @thm:hsev-cartan dùng tính bị chặn của $\Omega$ ở chỗ nào?
2. Tập $\{ (z, w) : \lvert z + 1 \rvert < 2, \lvert w \rvert < 1 \}$ có phải là một miền tròn không? Tập $\{ 1 < \lvert z \rvert < 2 \}$ trong $\mathbb{C}$ có phải là một miền tròn không?
3. Tìm một tự đẳng cấu của $B_2$ đưa $(0, \frac12)$ đến $(\frac12, 0)$.
4. Bước nào trong chứng minh của @thm:hsev-poincare không còn đúng khi $n = 1$?
:::
