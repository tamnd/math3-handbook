---
title: "Các iđêan khởi đầu"
source: content/G14-cohomology-of-schemes/09-hilbert-polynomials/05-hpol-initial.md
source_hash: "0f959406"
translator: agent
reviewed_by: ""
---

## Một trọng số thay cho một thứ tự

Hàm Hilbert của một iđêan thuần nhất $I$ là hàm Hilbert của [[initial-ideal|iđêan khởi đầu]] của nó (@prop:grob-macaulay). Trong A7, đây là một đẳng thức giữa hai số đếm. Đẳng thức này có một lý do hình học: lược đồ con của $\operatorname{in}(I)$ là một giới hạn phẳng của lược đồ con của $I$. Tham số của họ đến từ một trọng số phù hợp với thứ tự đơn thức ở những chỗ ta cần.

Cho $S = k[x_0, \dots, x_n]$ trên một trường $k$, cùng với một thứ tự đơn thức. Với $\omega, \alpha \in \mathbb{Z}^{n+1}$, đặt $\omega \cdot \alpha = \sum_i \omega_i\alpha_i$.

::: lemma lem:hpol-weight (Một trọng số cho hữu hạn phép so sánh) {lean="none: chứng minh dùng các tập lồi gồm các vectơ hữu tỉ, và thư viện này chưa phát biểu bổ đề này"}
Cho $x^{\alpha_1} > x^{\beta_1}, \dots, x^{\alpha_N} > x^{\beta_N}$ là hữu hạn phép so sánh đúng giữa các đơn thức của $S$. Khi đó có một vectơ $\omega \in \mathbb{Z}^{n+1}$ thỏa mãn $\omega \cdot \alpha_j > \omega \cdot \beta_j$ với mọi $j$.
:::

::: proof
Với $N = 0$, lấy $\omega = 0$. Giả sử $N \geq 1$. Đặt $v_j = \alpha_j - \beta_j$, và gọi $C \subset \mathbb{R}^{n+1}$ là bao lồi của $v_1, \dots, v_N$. Giả sử $0 \in C$. Khi đó $\sum_{j \in J} c_jv_j = 0$ với một tập khác rỗng $J$ và các số thực $c_j > 0$. Hệ tuyến tính này có các hệ số hữu tỉ, nên các nghiệm hữu tỉ của nó trù mật trong các nghiệm thực. Do đó có một nghiệm gồm các số hữu tỉ dương, và sau khi nhân lên thì có một nghiệm gồm các số nguyên dương $c_j$. Nhưng khi đó
$$ \prod_{j \in J} (x^{\alpha_j})^{c_j} = \prod_{j \in J} (x^{\beta_j})^{c_j} , $$
trong khi thứ tự cho ta dấu $>$. Vậy $0 \notin C$.

Gọi $\omega$ là điểm gần $0$ nhất của tập lồi compact $C$. Với $v \in C$ và $s > 0$ nhỏ, điểm $\omega + s(v - \omega)$ của $C$ không gần $0$ hơn $\omega$. Điều này cho ta $\omega \cdot (v - \omega) \geq 0$, nên $\omega \cdot v \geq \lvert\omega\rvert^2 > 0$. Hữu hạn điều kiện $\omega \cdot v_j > 0$ vẫn đúng với một vectơ hữu tỉ gần $\omega$, và ta nhân vectơ này với một mẫu số chung.
:::

## Họ

::: theorem thm:hpol-initial (Iđêan khởi đầu là một giới hạn phẳng) {lean="none: thư viện này chưa phát biểu các họ phẳng của các lược đồ con đóng"}
Cho $X \subseteq \mathbb{P}^n_k$ là lược đồ con đóng của iđêan thuần nhất $I \subseteq S$. Cố định một thứ tự đơn thức, và gọi $X_0$ là lược đồ con đóng của $\operatorname{in}(I)$. Khi đó có một lược đồ con đóng $\mathcal{X} \subseteq \mathbb{P}^n_k \times \mathbb{A}^1_k$ và các số nguyên $\omega_0, \dots, \omega_n$ với các tính chất sau:

1. Lược đồ $\mathcal{X}$ phẳng trên $\mathbb{A}^1_k$.
2. Thớ trên $0$ là $X_0$.
3. Với $c \in k^\times$, phép đổi tọa độ $x_i \mapsto c^{\omega_i}x_i$ biến iđêan của thớ trên $c$ thành $I$. Vậy thớ này đẳng cấu với $X$.

Nói riêng, $P_X = P_{X_0}$. Với $m$ đủ lớn, số $P_X(m)$ là số đơn thức chuẩn bậc $m$ của $I$.
:::

::: proof
Các phần thuần nhất của một phần tử của $I$ thuộc $I$, và một trong các phần đó có cùng đơn thức cao nhất. Vậy có các phần tử thuần nhất $g_1, \dots, g_r \in I$ có hệ số cao nhất $1$ và có các đơn thức cao nhất sinh ra $\operatorname{in}(I)$. Các phần tử này sinh ra $I$ (@prop:grob-exists). Viết
$$ g_j = x^{\alpha_j} + \sum_\beta c_{j\beta}x^\beta , \qquad x^{\alpha_j} > x^\beta \text{ nếu } c_{j\beta} \neq 0 . $$
Theo @lem:hpol-weight, có một vectơ $\omega$ thỏa mãn $\omega \cdot \alpha_j > \omega \cdot \beta$ với mọi cặp có $c_{j\beta} \neq 0$. Gọi $u$ là tọa độ của $\mathbb{A}^1_k$. Đặt
$$ \tilde g_j = x^{\alpha_j} + \sum_\beta c_{j\beta} \, u^{\omega \cdot \alpha_j - \omega \cdot \beta} x^\beta \in S[u] , \qquad \tilde I = (\tilde g_1, \dots, \tilde g_r) , $$ {#eq:hpol-weight-family}
và gọi $\mathcal{X}$ là lược đồ con đóng của $\tilde I$.

*Các thớ.* Với $u = 0$, các dạng này là các $x^{\alpha_j}$, và chúng sinh ra $\operatorname{in}(I)$. Gọi $\theta$ là tự đẳng cấu $x_i \mapsto u^{\omega_i}x_i$ của $S[u, u^{-1}]$. Nó nhân $x^\beta$ với $u^{\omega \cdot \beta}$, nên
$$ \theta(\tilde g_j) = u^{\omega \cdot \alpha_j}g_j . $$ {#eq:hpol-theta}
Với $u = c$, đây là khẳng định 3.

*Vành $S[u]/\tilde I$ tự do trên $k[u]$, và các đơn thức chuẩn của $I$ lập thành một cơ sở.* Nếu một đơn thức không chuẩn thì có một $x^{\alpha_j}$ chia hết nó. Modulo $\tilde g_j$, đơn thức này là một tổ hợp của các đơn thức nhỏ hơn cùng bậc, với hệ số trong $k[u]$. Ở mỗi bậc chỉ có hữu hạn đơn thức, nên sau hữu hạn bước chỉ còn lại các đơn thức chuẩn. Do đó các đơn thức chuẩn lập thành một hệ sinh của môđun này. Chúng độc lập tuyến tính trên $k[u, u^{-1}]$: theo @eq:hpol-theta, ánh xạ $\theta$ biến $\tilde I$ thành $I$ và biến mỗi đơn thức thành tích của một phần tử khả nghịch với chính nó, còn các đơn thức chuẩn của $I$ độc lập tuyến tính modulo $I$ (@prop:grob-macaulay).

*Tính phẳng.* Gọi $R_m$ là phần bậc $m$ của $S[u]/\tilde I$. Các hàm trên tập mở $x_i \neq 0$ của $\mathcal{X}$ là giới hạn trực tiếp của các môđun tự do $R_m$ với các phép nhân với $x_i$ làm ánh xạ. Vậy chúng lập thành một môđun phẳng trên $k[u]$.

Bây giờ mọi thớ có cùng một đa thức Hilbert, và $H_I(m) = \dim_k(S/I)_m$ là số đơn thức chuẩn bậc $m$.
:::

Bước chuyển từ $X$ sang $X_0$ là một **suy biến Gröbner**. Nó thay $X$ bằng một lược đồ là hợp của các không gian con tọa độ, có thể kèm theo các hàm lũy linh. Số chiều, bậc và mọi số $\chi(\mathcal{O}_X(m))$ giữ nguyên, nên $p_a(X_0) = p_a(X)$. Các tính chất khác bị mất. Lược đồ $X_0$ có thể có nhiều thành phần, và các nhóm $H^i$ của giới hạn có thể lớn hơn.

::: example ex:hpol-twisted-initial (Đường bậc ba xoắn trở thành ba đường thẳng)
Cho $C$ là đường bậc ba xoắn gồm các điểm $(s^3 : s^2t : st^2 : t^3)$, có iđêan
$$ I = (xz - y^2, \ xw - yz, \ yw - z^2) . $$
Ta lấy thứ tự từ điển với $x > y > z > w$. Các đơn thức cao nhất là $xz$, $xw$ và $yw$. Ở bậc $m$, các đơn thức không chia hết cho đơn thức nào trong số đó là
$$ x^iy^{m-i} , \quad y^iz^{m-i} , \quad z^iw^{m-i} , $$ {#eq:hpol-staircase}
gồm $3(m + 1) - 2 = 3m + 1$ đơn thức khác nhau, vì $y^m$ và $z^m$ xuất hiện hai lần. Đây chính là $H_C(m)$. Vậy ba đơn thức cao nhất này sinh ra $\operatorname{in}(I)$, vì một iđêan khởi đầu lớn hơn sẽ có ít đơn thức chuẩn hơn. Bây giờ
$$ \operatorname{in}(I) = (xz, xw, yw) = (x, y) \cap (x, w) \cap (z, w) . $$
Giới hạn là một chuỗi gồm ba đường thẳng, và mỗi đường thẳng cắt đường tiếp theo tại một điểm tọa độ. Trọng số $\omega = (3, 1, 0, 0)$ thỏa mãn ba điều kiện, và họ là
$$ xz = uy^2 , \qquad xw = u^2yz , \qquad yw = uz^2 . $$ {#eq:hpol-chain-family}
Với $u \neq 0$, đây là một đường bậc ba xoắn; với $u = 0$, đây là chuỗi ba đường thẳng. Các đơn thức chuẩn @eq:hpol-staircase là các điểm nguyên trên ba cạnh của một tứ diện (@fig:hpol-staircase).
:::

::: figure fig:hpol-staircase {fig=g14-hpol-staircase width=0.95}
Giới hạn của đường bậc ba xoắn khi $u \to 0$. Trái: $35$ đơn thức bậc $4$ theo $x, y, z, w$, vẽ thành các điểm nguyên của một tứ diện. Tất cả $13 = 3 \cdot 4 + 1$ đơn thức chuẩn nằm trên các cạnh $xy$, $yz$ và $zw$. Phải: $3m + 1$ đơn thức chuẩn bậc $m$ trên đường gấp khúc gồm ba cạnh, với $m = 1, \dots, 4$.
:::

::: example ex:hpol-initial-points (Giới hạn của ba điểm)
Giả sử $\operatorname{char} k \neq 2$, và cho $X \subset \mathbb{P}^2$ gồm các điểm $(0 : 0 : 1)$, $(1 : 1 : 1)$ và $(1 : -1 : 1)$. Chúng không thẳng hàng. Iđêan của $X$ là
$$ I = (xz - y^2, \ xy - yz, \ x^2 - xz) , \qquad H_I(m) = 1, 3, 3, 3, \dots $$
Với thứ tự từ điển có $x > y > z$, iđêan này chứa
$$ y(xz - y^2) - z(xy - yz) = -(y^3 - yz^2) , $$
và $\operatorname{in}(I) = (xz, xy, x^2, y^3)$, vì iđêan ở vế phải cũng có $1, 3, 3, 3, \dots$ đơn thức chuẩn. Nhưng tích của $x$ với mỗi biến đều thuộc $\operatorname{in}(I)$. Vậy lược đồ con $X_0$ được xác định bởi $(x, y^3)$, một điểm có độ dài $3$ trên đường thẳng $x = 0$, với hàm Hilbert $1, 2, 3, 3, \dots$ Vậy iđêan khởi đầu của một iđêan bão hòa không nhất thiết là bão hòa. Số $h^0(\mathcal{I}_X(1))$ nhảy từ $0$ lên $1$ trong giới hạn, và $h^1(\mathcal{I}_X(1))$ cũng nhảy theo. Đa thức Hilbert $3$ vẫn giữ nguyên.
:::

Nếu iđêan khởi đầu được sinh bởi các đơn thức không chứa bình phương thì đếm các đơn thức chuẩn của nó có nghĩa là đếm các điểm nguyên. Các điểm này nằm trong một hợp các mặt của đơn hình $\alpha_0 + \dots + \alpha_n = m$. Mỗi mặt có số chiều $r$ có $\binom{m + r}{r}$ điểm nguyên, và tổng theo nguyên lý bao hàm và loại trừ là một đa thức theo $m$. Nói chung còn có các mặt bị tịnh tiến, chúng đến từ các lũy thừa. Đây là phép đếm của @thm:hsam-hilbert cho một iđêan đơn thức, và chương trình của mục sau thực hiện phép đếm này.

::: check chk:hpol-initial

1. Với mặt bậc hai $xw - yz$ trong $\mathbb{P}^3$, có hai khả năng cho iđêan khởi đầu. Tìm hai giới hạn, và tính đa thức Hilbert từ một trong hai giới hạn đó.
2. Vì sao các $g_j$ trong chứng minh phải thuần nhất?
3. Đặt $u = 1$ và $u = 0$ trong @eq:hpol-chain-family. Trong các số $\deg$, $p_a$ và số thành phần bất khả quy, những số nào của hai thớ phải trùng nhau, và số nào có thể khác nhau?
:::
