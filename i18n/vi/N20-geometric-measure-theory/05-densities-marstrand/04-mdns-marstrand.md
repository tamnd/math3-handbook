---
title: "Định lý Marstrand"
source: content/N20-geometric-measure-theory/05-densities-marstrand/04-mdns-marstrand.md
source_hash: "84753cda"
translator: agent
reviewed_by: ""
---

Ta có thể tìm được một độ đo $s$-đều trên đường thẳng với $s = \log 2/\log 3$ không? Nếu giá $S$ của nó không phải là cả đường thẳng thì $S$ chứa một đầu mút $y$ của một khoảng trống. Một phép phóng to tại $y$ cho một độ đo $s$-đều trên một nửa đường thẳng bắt đầu tại $0$. Bây giờ $0$ là một điểm mà mọi điểm lân cận trong giá đều nằm về một phía. Ta sẽ thấy rằng điều này là không thể. Trong $\mathbb{R}^n$, một siêu phẳng giữ vai trò của điểm $0$, và mỗi bước bớt đi một chiều.

## Phép phóng to của các độ đo đều

::: lemma lem:mdns-uniform-blow-up (Ảnh phóng to vẫn đều)
Cho $\nu$ là $s$-đều trên $\mathbb{R}^n$ với hằng số $c$ và $s > 0$, cho $y \in \operatorname{supp} \nu$ và $\varrho_j \to 0$. Khi đó một dãy con của $\nu_j = \varrho_j^{-s} \nu_{y,\varrho_j}$ hội tụ yếu-sao tới một độ đo $\tau$ là $s$-đều với cùng hằng số $c$, và $0 \in \operatorname{supp} \tau$. Với mỗi $w \in \operatorname{supp} \tau$, có các điểm $w_j \in \operatorname{supp} \nu$ với $\frac{w_j - y}{\varrho_j} \to w$ dọc theo dãy con này.
:::

::: proof
Theo @eq:mdns-blow-up-rules, mỗi $\nu_j$ là $s$-đều với hằng số $c$, và giá của nó chứa $0$. Vậy $\nu_j(\overline{B}(0, R)) = c R^s$ với mọi $R$, và một dãy con hội tụ tới một $\tau$ nào đó. Theo @prop:hcov-weak-limits, $\tau(\overline{B}(0, R)) \ge c R^s$, nên $\tau \ne 0$ và $0 \in \operatorname{supp} \tau$.

Cho $w \in \operatorname{supp} \tau$ và $\delta > 0$. Khi đó $\liminf_j \nu_j(B(w, \delta)) \ge \tau(B(w, \delta)) > 0$. Vậy giá của $\nu_j$ cắt $B(w, \delta)$ với $j$ lớn, và có các $z_j \in \operatorname{supp} \nu_j$ với $z_j \to w$. Các điểm $w_j = y + \varrho_j z_j$ thuộc $\operatorname{supp} \nu$. Với $\delta_j = |z_j - w|$ và $\varrho > 0$, ta được
$$ \tau(B(w, \varrho)) \le \liminf_j c \, (\varrho + \delta_j)^s = c \varrho^s , \qquad \tau(\overline{B}(w, \varrho)) \ge \limsup_j c \, (\varrho - \delta_j)^s = c \varrho^s . $$
Cận thứ nhất cho các bán kính $\varrho' > \varrho$ cho ta $\tau(\overline{B}(w, \varrho)) \le c \varrho^s$.
:::

## Khối tâm

Cho $\nu$ là $s$-đều với hằng số $c$, và cho $0 \in \operatorname{supp} \nu$. *Khối tâm* của $\nu$ trong hình cầu bán kính $r$ là
$$ b(r) = \frac{1}{c r^s} \int_{\overline{B}(0, r)} z \, d\nu(z) . $$ {#eq:mdns-center}
Nếu $\nu$ nằm về một phía của một siêu phẳng đi qua $0$ thì $b(r)$ hướng về phía này, như trong @fig:mdns-center. Tính đều chặn $b(r) \cdot y$ với các điểm $y$ của giá.

::: figure fig:mdns-center {fig=n20-mdns-center width=0.9}
(a) Một độ đo nằm về một phía của một đường thẳng, với khối tâm $b(r)$ của nó. (b) Hai hình cầu trong chứng minh của @lem:mdns-half-space. Các lớp vỏ nằm ngoài các hình cầu nhỏ hơn có bán kính $r - |y|$.
:::

::: lemma lem:mdns-half-space (Độ đo đều một phía)
Cho $\nu$ là $s$-đều trên $\mathbb{R}^n$ với hằng số $c$, $s > 0$ và $0 \in \operatorname{supp} \nu$.

1. Với mọi $y \in \operatorname{supp} \nu$ và mọi $r \ge |y|$ ta có
$$ |2 \, b(r) \cdot y| \le 5 \max(1, s) \, |y|^2 . $$ {#eq:mdns-center-bound}
2. Cho $e$ là một vectơ đơn vị với $z \cdot e \ge 0$ với mọi $z \in \operatorname{supp} \nu$. Khi đó mọi $\tau \in \operatorname{Tan}(\nu, 0)$ có giá nằm trong siêu phẳng $e^\perp = \{ z : z \cdot e = 0 \}$.
:::

::: proof
*Phần 1.* Đặt $h = |y|$ và cho $0 < h \le r$. Với $x \in \operatorname{supp} \nu$, công thức bánh nhiều tầng (@prop:fub-layer-cake) cho thấy
$$ \int_{\overline{B}(x, r)} (r^2 - |z - x|^2) \, d\nu(z) = \int_0^r 2t \, \nu(\overline{B}(x, t)) \, dt $$
là cùng một số với mọi $x$. Đặt $B = \overline{B}(0, r)$, $B' = \overline{B}(y, r)$ và $g(z) = r^2 - |z - y|^2 = (r^2 - |z|^2) + 2 z \cdot y - h^2$. Lấy tích phân của $g$ trên $B$. Số hạng thứ nhất cho cùng một số như $g$ trên $B'$. Vậy
$$ 2 c r^s \, b(r) \cdot y = h^2 c r^s + \int_{B \setminus B'} g \, d\nu - \int_{B' \setminus B} g \, d\nu . $$
Trong $B \setminus B'$ ta có $g < 0$, và trong $B' \setminus B$ ta có $g \ge 0$. Vậy vế phải không quá $h^2 c r^s$.

Để có cận dưới, ta ước lượng hai tích phân. Trong $B \setminus B'$ ta có $r < |z - y| \le r + h$, nên $|g| \le h(2r + h) \le 3rh$. Trong $B' \setminus B$ ta có $|z - y| \ge |z| - h > r - h$, nên $0 \le g \le r^2 - (r - h)^2 \le 2rh$. Tập $B \cap B'$ chứa các hình cầu bán kính $r - h$ quanh $0$ và quanh $y$. Vậy mỗi lớp vỏ trong hai lớp vỏ có khối lượng không quá
$$ c \, \big( r^s - (r - h)^s \big) \le c \max(1, s) \, r^{s-1} h . $$
Với $s \ge 1$, đây là định lý giá trị trung bình, còn với $s < 1$, nó suy ra từ $(1 - u)^s \ge 1 - u$ với $u = h/r$. Tổng cộng, hai tích phân không quá $5 c \max(1, s) \, r^s h^2$ xét theo giá trị tuyệt đối. Sau khi chia cho $c r^s$, cận dưới là $h^2 - 5 \max(1, s) h^2$. Phần 1 được chứng minh. Với $y = 0$, cả hai vế là $0$.

*Phần 2.* Theo @prop:mdns-tangent-exists và @lem:mdns-uniform-blow-up, $\tau$ là một bội của một giới hạn của các độ đo $\nu_j = \varrho_j^{-s} \nu_{0,\varrho_j}$, và giới hạn này là $s$-đều với hằng số $c$. Một nhân tử không làm thay đổi giá, nên có thể cho $\tau$ là giới hạn này. Cho $w \in \operatorname{supp} \tau$, và lấy $w_j \in \operatorname{supp} \nu$ với $w_j/\varrho_j \to w$. Cố định $r > 0$. Với $j$ lớn, phần 1 cho $|2 \, b(r) \cdot w_j| \le 5 \max(1, s) |w_j|^2$. Chia cho $\varrho_j$ và cho $j \to \infty$. Vế phải tiến tới $0$, nên
$$ b(r) \cdot w = 0 \qquad \text{với mọi } w \in \operatorname{supp} \tau \text{ và mọi } r > 0 . $$ {#eq:mdns-center-orthogonal}

Gọi $b_\tau(r)$ là khối tâm của $\tau$. Phép đổi biến $z = \varrho_j w$ cho
$$ \frac{b(\varrho_j r)}{\varrho_j} = \frac{1}{c r^s} \int_{\overline{B}(0, r)} w \, d\nu_j(w) \to b_\tau(r) . $$
Về giới hạn này, lưu ý rằng $\tau(\overline{B}(0, t)) = c t^s$ liên tục theo $t$, nên các mặt cầu quanh $0$ là các tập có độ đo không đối với $\tau$. Áp dụng @prop:hcov-weak-limits cho các độ đo $f \, \nu_j$, trong đó $f$ là phần dương hoặc phần âm của một tọa độ của $w$. Theo @eq:mdns-center-orthogonal với $\varrho_j r$ thay cho $r$, ta cũng có $b_\tau(r) \cdot w = 0$ với mọi $w \in \operatorname{supp} \tau$. Lấy tích phân đẳng thức này trên $\overline{B}(0, r)$ theo $\tau$. Kết quả là $|b_\tau(r)|^2 = 0$, nên $\int_{\overline{B}(0, r)} w \cdot e \, d\tau(w) = 0$ với mọi $r > 0$. Giá của $\tau$ nằm trong nửa không gian đóng $\{ w \cdot e \ge 0 \}$, vì các điểm của nó là giới hạn của các điểm $w_j/\varrho_j$. Vậy $w \cdot e = 0$ với $\tau$-hầu hết mọi $w$, và do tính liên tục, điều này đúng trên giá.
:::

## Định lý

::: theorem thm:mdns-marstrand (Định lý Marstrand)
Cho $s > 0$, và cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$, $n \ge 1$. Giả sử mật độ $\Theta^s(\mu, x)$ tồn tại với $0 < \Theta^s(\mu, x) < \infty$ với mọi $x$ trong một tập có độ đo $\mu$ dương. Khi đó $s$ là một số nguyên và $1 \le s \le n$.
:::

Đây là **định lý mật độ Marstrand**.

::: proof
Theo @prop:mdns-uniform, có một điểm $a$ mà tại đó mọi độ đo tiếp xúc của $\mu$ là $s$-đều, và theo @prop:mdns-tangent-exists có ít nhất một độ đo tiếp xúc. Vậy $\mathbb{R}^n$ mang một độ đo $s$-đều. Ta chứng minh bằng quy nạp theo $n \ge 0$: *nếu $\mathbb{R}^n$ mang một độ đo $s$-đều với $s > 0$ thì $s \in \{1, \dots, n\}$.*

*Bắt đầu.* Không gian $\mathbb{R}^0$ là một điểm, và mọi hình cầu có cùng khối lượng. Khối lượng này không phải là $c r^s$ với $s > 0$. Vậy không có độ đo nào như thế, và phát biểu đúng với $n = 0$.

*Bước quy nạp, trường hợp thứ nhất.* Cho $n \ge 1$, và cho $\nu$ là $s$-đều trên $\mathbb{R}^n$ với $\operatorname{supp} \nu = \mathbb{R}^n$. Chia hình lập phương đơn vị $Q$ thành $N^n$ hình lập phương cạnh $\frac1N$. Một hình cầu bán kính $\frac{\sqrt{n}}{N}$ quanh tâm của một hình lập phương nhỏ phủ nó, và hình cầu bán kính $\frac{1}{4N}$ quanh tâm đó nằm trong phần trong của nó. Vậy
$$ N^n \, c \, \Big( \frac{1}{4N} \Big)^s \le \nu(Q) \le N^n \, c \, \Big( \frac{\sqrt{n}}{N} \Big)^s \qquad \text{với mọi } N \ge 1 . $$
Nếu $s < n$ thì vế trái tiến tới $\infty$, nhưng $\nu(Q)$ hữu hạn. Nếu $s > n$ thì vế phải tiến tới $0$, nhưng $\nu(Q) > 0$. Vậy $s = n$.

*Bước quy nạp, trường hợp thứ hai.* Cho $\nu$ là $s$-đều với $\operatorname{supp} \nu \ne \mathbb{R}^n$. Lấy một điểm $p$ nằm ngoài giá, và một điểm $y$ của tập đóng $\operatorname{supp} \nu$ có khoảng cách nhỏ nhất $R > 0$ đến $p$. Sau một phép tịnh tiến, ta có $y = 0$. Với $z \in \operatorname{supp} \nu$ ta có $|z - p|^2 \ge R^2 = |p|^2$, nên $2 z \cdot p \le |z|^2$. Cho $\tau$ là một ảnh phóng to của $\nu$ tại $0$ như trong @lem:mdns-uniform-blow-up. Với $w \in \operatorname{supp} \tau$, có các $w_j \in \operatorname{supp} \nu$ với $w_j/\varrho_j \to w$, và $2 \frac{w_j}{\varrho_j} \cdot p \le \varrho_j |\frac{w_j}{\varrho_j}|^2 \to 0$. Vậy $w \cdot p \le 0$. Giá của $\tau$ nằm trong nửa không gian $\{ w \cdot e \ge 0 \}$ với $e = -p/R$, và nó chứa $0$. @fig:mdns-touching cho thấy điều này.

Bây giờ $\tau$ là $s$-đều và một phía. Lấy một ảnh phóng to $\sigma$ của $\tau$ tại $0$. Nó là $s$-đều theo @lem:mdns-uniform-blow-up, và theo @lem:mdns-half-space giá của nó nằm trong $e^\perp$. Một hình cầu của $\mathbb{R}^n$ quanh một điểm của $e^\perp$ cắt $e^\perp$ theo một hình cầu của $e^\perp$ có cùng bán kính. Vậy $\sigma$ là một độ đo $s$-đều trên một không gian đẳng cự với $\mathbb{R}^{n-1}$. Theo giả thiết quy nạp, $s \in \{1, \dots, n - 1\}$.
:::

::: figure fig:mdns-touching {fig=n20-mdns-touching width=0.9}
(a) Một hình cầu quanh $p$ không chứa điểm nào của giá ở phần trong và chạm giá tại $y$. (b) Sau một phép phóng to tại $y$, hình cầu trở thành một nửa không gian không có điểm nào của giá.
:::

::: corollary cor:mdns-no-density (Không có mật độ khi số chiều không nguyên)
Cho $s > 0$ không phải là số nguyên, và cho $E \subset \mathbb{R}^n$ là một tập Borel có $0 < \mathcal{H}^s(E) < \infty$. Khi đó $\Theta_*^s(\mathcal{H}^s \llcorner E, x) < \Theta^{*s}(\mathcal{H}^s \llcorner E, x)$ với $\mathcal{H}^s$-hầu hết mọi $x \in E$.
:::

::: proof
Theo @cor:hcov-density-bounds, mật độ trên nằm giữa $2^{-s}$ và $1$ tại hầu hết mọi điểm của $E$. Nếu hai mật độ bằng nhau trên một tập có độ đo dương thì mật độ sẽ tồn tại ở đó với một giá trị trong $[2^{-s}, 1]$. Điều này mâu thuẫn với @thm:mdns-marstrand.
:::

Vậy tập mà ta tìm trong @sec:mdns-opening không tồn tại, dù ta sắp xếp các khoảng trống của nó thế nào.

::: pitfall pit:mdns-zero-density (Mật độ phải dương và hữu hạn)
Không có điều kiện này thì định lý sai. Độ đo Lebesgue trên $\mathbb{R}^n$ có $\Theta^s = 0$ tại mọi điểm với $s < n$, và $\Theta^s = \infty$ với $s > n$. Định lý cũng không nói gì về các tập có độ đo không: với mỗi $s > 0$, độ đo $|x|^{s-1} dx$ trên đường thẳng có mật độ $s$ chiều bằng $\frac{2}{s \, \omega_s}$ tại điểm $0$.
:::

::: check chk:mdns-marstrand
1. Chứng minh của @thm:mdns-marstrand dùng $s > 0$ ở đâu?
2. Chứng minh thực hiện hai phép phóng to trong một bước của quy nạp. Mỗi phép làm gì?
3. Số hạng nào trong hai số hạng của @eq:mdns-center-bound sẽ lớn hơn với $|y|$ nhỏ nếu $b(r) \cdot y$ là một bội cố định của $|y|$?
:::
