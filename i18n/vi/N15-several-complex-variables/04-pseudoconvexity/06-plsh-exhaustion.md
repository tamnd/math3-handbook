---
title: "Các hàm vét cạn trơn"
source: content/N15-several-complex-variables/04-pseudoconvexity/06-plsh-exhaustion.md
source_hash: "88fe66ba"
translator: agent
reviewed_by: ""
---

Hàm $\lvert z \rvert^2 - \log d_\Omega(z)$ liên tục nhưng không trơn. Hàm này có một góc ở những nơi cách đều hai điểm biên gần nhất. Trong Chương 5 và Chương 6 ta cần một hàm có đạo hàm mọi cấp và có dạng Levi xác định dương. Ta cũng muốn định trước hàm này ở gần một tập compact cho trước.

::: theorem thm:plsh-exhaustion (Hàm vét cạn trơn, đa điều hòa dưới ngặt) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một miền giả lồi, $K \subseteq \Omega$ là tập compact và $U \subseteq \Omega$ là tập mở với $\hat K_\Omega^{\mathrm{psh}} \subseteq U$. Khi đó có một hàm thực $p \in C^\infty(\Omega)$ có các tính chất sau.

1. Ta có $L_p(z; w) > 0$ với mọi $z \in \Omega$ và $w \in \mathbb{C}^n \setminus \{0\}$.
2. Tập $\{ z \in \Omega : p(z) \le c \}$ compact với mỗi $c \in \mathbb{R}$.
3. Ta có $p < 0$ trên $K$, và $p > 0$ trên $\Omega \setminus U$.
:::

Các tập $K$ và $U$ có thể rỗng, và $U$ có thể đến sát biên của $\Omega$. Trong @fig:plsh-exhaustion ta thấy các tập mức dưới của một miền phẳng.

::: figure fig:plsh-exhaustion {fig=n15-plsh-exhaustion width=0.7}
Miền $\Omega$ gồm mọi $z \in \mathbb{C}$ có $\lvert z \rvert < 2$ và $\lvert z - 1 \rvert > \frac12$, và các đường mức của $p(z) = \lvert z \rvert^2 - \log d_\Omega(z)$ ứng với bốn giá trị. Giá trị càng lớn thì đường mức càng đến gần cả hai đường tròn biên.
:::

Bước 1 của chứng minh tìm một hàm liên tục có các tính chất 2 và 3. Bước 2 làm cho hàm này trơn trên các tập ngày càng lớn, bằng một tổng các hàm lồi.

::: proof
**Bước 1: một hàm liên tục.** Cho $p_0$ là một hàm vét cạn đa điều hòa dưới liên tục của $\Omega$. Ta trừ đi một hằng số, sao cho $p_0 < 0$ trên $K$. Các tập $L = \{ p_0 \le 2 \}$ và $L' = \{ z \in \Omega \setminus U : p_0(z) \le 0 \}$ compact. Ta tìm một hàm liên tục $u_1$, đa điều hòa dưới trên một lân cận của $L$, với $u_1 < 0$ trên $K$ và $u_1 > 0$ trên $L'$.

Cho $x \in L'$. Khi đó $x \notin \hat K_\Omega^{\mathrm{psh}}$. Vậy có $v \in \operatorname{PSH}(\Omega)$ với $v(x) > 0$ và $v < 0$ trên $K$, sau khi ta trừ đi một hằng số. (Với $K = \emptyset$, lấy $v = 1$.) Thay $v$ bằng $\max(v, -1)$, hàm này bị chặn địa phương. Với $\varepsilon$ đủ nhỏ, hàm đã làm trơn $v_\varepsilon$ ở @eq:plsh-psh-mollified liên tục và đa điều hòa dưới trên một lân cận của $L$, và $v_\varepsilon(x) \ge v(x) > 0$. Các tập compact $\{ z \in K : v_\varepsilon(z) \ge 0 \}$ giảm dần khi $\varepsilon \to 0$, và không có điểm nào thuộc mọi tập này. Vậy một trong các tập này rỗng. Ta cố định một $\varepsilon$ như vậy. Hàm $v_\varepsilon$ âm trên $K$ và dương trên một lân cận của $x$.

Hữu hạn lân cận như vậy phủ $L'$. Đặt $u_1$ là giá trị lớn nhất của hữu hạn hàm tương ứng, hoặc $u_1 = -1$ nếu $L' = \emptyset$. Chọn $C \ge 1$ với $u_1 \le C$ trên $L$, và đặt
$$ u = \max(u_1, C p_0) \ \text{ trên } \{ p_0 < 2 \} , \qquad u = C p_0 \ \text{ trên } \{ p_0 > 1 \} . $$ {#eq:plsh-glued-exhaustion}
Với $1 < p_0 < 2$ ta có $u_1 \le C < C p_0$, nên hai định nghĩa trùng nhau. Do đó $u$ liên tục và đa điều hòa dưới trên $\Omega$. Tập $\{ u \le c \}$ là một tập con đóng của tập compact $\{ p_0 \le c / C \}$. Trên $K$ cả hai hàm đều âm, nên $u < 0$. Trên $\Omega \setminus U$, ta có $u \ge u_1 > 0$ nếu $p_0 \le 0$, và $u \ge C p_0 > 0$ nếu $p_0 > 0$.

**Bước 2: một hàm trơn.** Đặt $K_j = \{ u \le j \}$ với $j = 0, 1, 2, \ldots$, và chọn $\eta \in (0, 1]$ với $u < -\eta$ trên $K$. Với mỗi $j$ có một $v_j \in C^\infty(\Omega)$ sao cho ở gần $K_j$
$$ u < v_j < u + \eta , \qquad v_j \text{ đa điều hòa dưới ngặt} . $$ {#eq:plsh-local-smooth}
Để tìm hàm này, thay $u$ bằng 0 ở ngoài $K_{j+1}$, làm trơn kết quả với một $\varepsilon$ nhỏ, và cộng thêm $\varepsilon (1 + \lvert z \rvert^2)$. Ở gần $K_j$, hàm đã làm trơn không nhỏ hơn $u$ và đa điều hòa dưới theo @prop:plsh-calculus, và hàm này hội tụ đều tới $u$ ở đó, vì $u$ liên tục.

Cho $\chi \in C^\infty(\mathbb{R})$ là một hàm bằng 0 với $t \le 0$ và có $\chi' > 0$, $\chi'' > 0$ với $t > 0$. Chẳng hạn, lấy $\chi$ là hàm có $\chi(0) = \chi'(0) = 0$ và $\chi''(t) = e^{-1/t}$ với $t > 0$. Ta đặt
$$ p = v_0 + \sum_{j=1}^\infty a_j \, \chi(v_j + 1 - j) $$ {#eq:plsh-smooth-sum}
với các số $a_j > 0$ sẽ được chọn ở dưới. Gọi $q_m$ là tổng của $v_0$ và các số hạng có $j \le m$.

*Tổng hữu hạn địa phương.* Ở gần $K_{j-2}$ ta có $v_j + 1 - j < u + 2 - j$, và trên $K_{j-2}$ vế phải không vượt quá 0. Vậy số hạng có chỉ số $j$ bằng 0 ở gần $K_{j-2}$, và $p = q_{m+1}$ ở gần $K_m$.

*Cách chọn $a_m$.* Ta khẳng định rằng có thể chọn $a_1, a_2, \ldots$ sao cho với mỗi $m$
$$ q_m > u \ \text{ và } \ q_m \text{ đa điều hòa dưới ngặt, trên một lân cận của } K_m . $$ {#eq:plsh-induction}
Với $m = 0$, đây là @eq:plsh-local-smooth. Giả sử khẳng định đúng với $m - 1$ trên lân cận $N$ của $K_{m-1}$. Hàm $\chi(v_m + 1 - m)$ không âm và đa điều hòa dưới ở gần $K_m$. Vậy trên $N \cap K_m$, khẳng định cho $q_m$ đúng với mỗi $a_m > 0$. Trên tập compact $K_m \setminus N$ ta có $u > m - 1$, nên $v_m + 1 - m > 0$. Trên tập đó, $\chi(v_m + 1 - m)$ dương, và theo @eq:plsh-levi-chi, dạng Levi của hàm này không nhỏ hơn $\chi'(v_m + 1 - m) \, L_{v_m}$. Biểu thức này dương với $\lvert w \rvert = 1$, nên có giá trị nhỏ nhất dương. Do đó @eq:plsh-induction đúng trên $K_m \setminus N$ nếu $a_m$ đủ lớn. Cả hai tính chất đều là điều kiện mở, nên chúng đúng ở gần $K_m$.

*Các tính chất của $p$.* Theo hai điểm vừa rồi, $p > u$ và $p$ đa điều hòa dưới ngặt trên $\Omega$. Tập $\{ p \le c \}$ đóng trong $\Omega$ và là tập con của tập compact $\{ u \le c \}$, nên compact. Trên $\Omega \setminus U$, ta có $p > u > 0$. Trên $K$, ta có $v_1 < u + \eta < 0$ và $p = v_0 + a_1 \chi(v_1) = v_0 < u + \eta < 0$.
:::

::: corollary cor:plsh-hull (Bao là compact) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là miền giả lồi, $K \subseteq \Omega$ là tập compact và $x \in \Omega \setminus \hat K_\Omega^{\mathrm{psh}}$. Khi đó có một hàm vét cạn đa điều hòa dưới ngặt $p \in C^\infty(\Omega)$ với $p < 0$ trên $K$ và $p(x) > 0$. Bao $\hat K_\Omega^{\mathrm{psh}}$ compact.
:::

::: proof
Dùng định lý với $U = \Omega \setminus \{ x \}$. Lân cận mở $\{ p > 0 \}$ của $x$ không cắt bao. Vậy bao là một tập đóng trong $\Omega$. Theo @thm:plsh-pseudoconvex, bao là tập con của một tập con compact của $\Omega$.
:::

Vậy trong một miền giả lồi, bao không thay đổi nếu ta chỉ kiểm tra bao bằng các hàm trơn.

::: check chk:plsh-exhaustion
1. Bước 1 dùng $\hat K_\Omega^{\mathrm{psh}} \subseteq U$ ở chỗ nào?
2. Lấy $\Omega = \mathbb{C}^n$ và $K = \overline{B}(0, 1)$, và cho $U$ là hình cầu mở bán kính 2. Nêu một hàm $p$ như trong định lý.
3. Vì sao số hạng $a_j \, \chi(v_j + 1 - j)$ thuộc lớp $C^\infty$ trên toàn bộ $\Omega$, mặc dù ta chỉ biết $v_j$ ở gần $K_j$?
:::
