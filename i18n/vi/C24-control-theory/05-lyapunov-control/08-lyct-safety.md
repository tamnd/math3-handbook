---
title: Tập an toàn và hàm chắn
source: content/C24-control-theory/05-lyapunov-control/08-lyct-safety.md
source_hash: "baa4db11"
translator: agent
reviewed_by: ""
---

Các mục trước đưa trạng thái về một điểm. Thường thì nhiệm vụ đầu tiên yếu hơn: trạng thái phải ở lại trong một tập an toàn. Lấy $x' = u$ trên $\mathbb{R}$ với tập an toàn $x \le 1$, và giả sử ta muốn điều khiển $w = 1$. Đổi điều khiển thành $k(x) = \min \{ 1, \, 1 - x \}$. Từ $x(0) = 0$ nghiệm là $x(t) = 1 - e^{-t}$. Nó chuyển động sang phải như mong muốn, và nó không bao giờ tới biên $x = 1$. Mục này hỏi khi nào một tập bất biến, và làm thế nào để thay đổi một luật điều khiển mong muốn một lượng nhỏ nhất sao cho một tập an toàn trở thành bất biến.

Như trong @def:exu-invariant, một tập $C$ bất biến dương đối với $x' = F(x)$ nếu mỗi nghiệm với $x(0) \in C$ ở lại trong $C$ với mọi $t \ge 0$ thuộc khoảng tồn tại của nó.

## Định lý Nagumo

Các tập an toàn ở đây có dạng $C = \{ x : h(x) \ge 0 \}$. Trên biên $h = 0$ gradient $\nabla h$ hướng vào trong $C$. Vì vậy tại đó trường không được hướng ra ngoài $C$.

::: theorem thm:lyct-nagumo (Tính bất biến của một tập có biên trơn) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $X \subseteq \mathbb{R}^n$ mở, cho $F \colon X \to \mathbb{R}^n$ Lipschitz địa phương, và cho $h \colon X \to \mathbb{R}$ thuộc lớp $C^2$. Đặt $C = \{ x \in X : h(x) \ge 0 \}$, và giả sử $\nabla h(x) \ne 0$ tại mỗi $x \in X$ với $h(x) = 0$. Khi đó $C$ bất biến dương đối với $x' = F(x)$ khi và chỉ khi
$$ \nabla h(x) \cdot F(x) \ge 0 \qquad \text{với mọi } x \in X \text{ có } h(x) = 0 . $$ {#eq:lyct-nagumo}
:::

Đây là **định lý Nagumo**, ở dạng cho một tập có biên trơn. Điều kiện chỉ xét biên, và nó cho phép một trường tiếp xúc với biên. Ames và các đồng tác giả truy nguồn gốc của việc nghiên cứu tính an toàn về Nagumo, người đã đưa ra các điều kiện cần và đủ cho tính bất biến của tập hợp trong những năm 1940 [@ames2019, Section I.A].

::: proof
*Điều kiện cần.* Cho $h(x_0) = 0$ và $\nabla h(x_0) \cdot F(x_0) < 0$. Cho $x$ là nghiệm với $x(0) = x_0$. Đạo hàm của $h(x(t))$ tại $t = 0$ là $\nabla h(x_0) \cdot F(x_0) < 0$, và $h(x(0)) = 0$. Vậy $h(x(t)) < 0$ với mọi $t > 0$ nhỏ, và $C$ không bất biến dương.

*Điều kiện đủ, bước 1: một điều kiện ngặt.* Cho $F_1 \colon X \to \mathbb{R}^n$ Lipschitz địa phương với $\nabla h \cdot F_1 > 0$ tại mỗi điểm có $h = 0$. Ta chỉ ra rằng $C$ bất biến dương đối với $x' = F_1(x)$. Cho $y$ là một nghiệm với $y(0) \in C$, và giả sử $h(y(t_1)) < 0$ với một $t_1 > 0$ nào đó. Cho $\tau$ là cận trên đúng của các $t \in [0, t_1]$ có $h(y(t)) \ge 0$. Theo tính liên tục $h(y(\tau)) \ge 0$, nên $\tau < t_1$, và $h(y(t)) < 0$ với $t \in (\tau, t_1]$. Do đó $h(y(\tau)) = 0$. Đạo hàm của $h(y(t))$ tại $t = \tau$ là $\nabla h(y(\tau)) \cdot F_1(y(\tau)) > 0$. Vậy $h(y(t)) > 0$ với $t > \tau$ gần $\tau$, điều này sai.

*Bước 2: một lực đẩy vào trong $C$.* Với $\varepsilon > 0$ đặt $F_\varepsilon = F + \varepsilon \nabla h$. Vì $h$ thuộc lớp $C^2$, trường $\nabla h$ thuộc lớp $C^1$ và do đó Lipschitz địa phương. Do đó $F_\varepsilon$ Lipschitz địa phương. Tại một điểm có $h = 0$ ta có $\nabla h \cdot F_\varepsilon = \nabla h \cdot F + \varepsilon \lvert \nabla h \rvert^2 > 0$, vì $\nabla h \ne 0$ tại đó. Theo bước 1, $C$ bất biến dương đối với $x' = F_\varepsilon(x)$.

*Bước 3: một ống compact.* Cho $x$ là một nghiệm của $x' = F(x)$ với $x(0) = \xi \in C$, và cho $T > 0$ thuộc khoảng tồn tại của nó. Tập $\Gamma = x([0, T])$ compact. Mỗi $p \in \Gamma$ có một bán kính $r_p > 0$ sao cho hình cầu đóng $\bar B(p, 2 r_p)$ nằm trong $X$ và $F$ Lipschitz trên nó với một hằng số $L_p$. Hữu hạn hình cầu $B(p_i, r_{p_i})$ phủ $\Gamma$. Cho $r$ là bán kính nhỏ nhất trong các bán kính của chúng và $L$ là hằng số lớn nhất trong các hằng số $L_{p_i}$ của chúng. Cho $\Gamma_r$ là tập các điểm có khoảng cách tới $\Gamma$ không quá $r$. Tập này đóng và bị chặn. Nếu $\zeta \in \Gamma_r$, thì $|\zeta - \gamma| \le r$ với một $\gamma \in \Gamma$ nào đó, và $\gamma \in B(p_i, r_{p_i})$ với một $i$ nào đó. Vậy cả $\zeta$ và $\gamma$ đều nằm trong $B(p_i, 2 r_{p_i})$. Do đó $\Gamma_r$ là một tập con compact của $X$, và $|F(\zeta) - F(\gamma)| \le L |\zeta - \gamma|$. Đặt $M = \max_{\Gamma_r} |\nabla h|$.

*Bước 4: nghiệm bị đẩy ở gần $x$.* Cố định $\varepsilon > 0$ với $\rho = \varepsilon M T e^{L T} < r$. Cho $y$ là nghiệm cực đại của $y' = F_\varepsilon(y)$ với $y(0) = \xi$, trên $[0, \omega)$, và đặt $z(t) = |y(t) - x(t)|$. Cho $J$ là tập các $t \in [0, T] \cap [0, \omega)$ có $z \le r$ trên $[0, t]$. Với $t \in J$ các điểm $y(s)$ với $s \le t$ nằm trong $\Gamma_r$, và
$$ \begin{aligned} z(t) &\le \int_0^t \lvert F(y(s)) - F(x(s)) \rvert \, ds + \varepsilon \int_0^t \lvert \nabla h(y(s)) \rvert \, ds \\ &\le \varepsilon M T + \int_0^t L z(s) \, ds . \end{aligned} $$
@lem:fbck-gronwall cho $z(t) \le \rho < r$. Vậy $J$ là một khoảng chứa $0$, và nó đóng trong $[0, T] \cap [0, \omega)$. Vì $z$ liên tục và $z < r$ trên $J$, nó cũng mở ở đó. Do đó $J = [0, T] \cap [0, \omega)$. Nếu $\omega \le T$, nghiệm $y$ nằm trong tập compact $\Gamma_r$ trên $[0, \omega)$, trái với @thm:exu-blowup. Vậy $\omega > T$, và $z \le \rho$ trên $[0, T]$.

*Bước 5: giới hạn.* Theo bước 2, $h(y(t)) \ge 0$ với $t \in [0, T]$. Khi $\varepsilon \to 0$ ta có $\rho \to 0$, nên $y(t) \to x(t)$. Vì $h$ liên tục, $h(x(t)) \ge 0$. Điều này đúng với mỗi $T$, nên $x$ ở lại trong $C$.
:::

Phần điều kiện cần không cần $\nabla h \ne 0$ và cũng không cần lớp $C^2$. Phần điều kiện đủ cần $\nabla h \ne 0$ ở bước 2, và ví dụ tiếp theo chỉ ra rằng không thể bỏ giả thiết này.

::: example ex:lyct-nagumo-fails (Một biên suy biến)
Trên $X = \mathbb{R}$ cho $h(x) = -x^2$, nên $C = \{ 0 \}$, và cho $F(x) = 1$. Điểm biên duy nhất là $0$, và $\nabla h(0) \cdot F(0) = 0 \cdot 1 = 0 \ge 0$. Vậy @eq:lyct-nagumo đúng. Nhưng nghiệm $x(t) = t$ rời khỏi $C$ ngay lập tức. Ở đây $\nabla h(0) = 0$, và ở bước 2 của chứng minh lực đẩy $\varepsilon \nabla h$ bằng $0$ tại biên.
:::

::: example ex:lyct-nagumo-disk (Một hình tròn cho một bộ dao động tắt dần)
Cho $x_1' = x_2$, $x_2' = -x_1 - x_2$ và $h = 1 - x_1^2 - x_2^2$. Khi đó $\nabla h = (-2 x_1, -2 x_2)$, vectơ này khác $0$ trên đường tròn đơn vị, và
$$ \nabla h \cdot F = -2 x_1 x_2 - 2 x_2 (-x_1 - x_2) = 2 x_2^2 \ge 0 . $$
Vậy hình tròn đơn vị đóng bất biến dương. Tại các điểm $(\pm 1, 0)$ trường $(0, \mp 1)$ tiếp xúc với đường tròn, và $\nabla h \cdot F = 0$. Vậy bước 1 tự nó không áp dụng được, và cần đến lực đẩy của bước 2.
:::

## Hàm chắn

Trong một bài toán điều khiển ta cần một điều kiện đúng trên một tập mở, không chỉ trên biên. Một hàm $\alpha \colon \mathbb{R} \to \mathbb{R}$ liên tục và không giảm với $\alpha(0) = 0$ có $\alpha(\sigma) \le 0$ khi $\sigma < 0$. Kết quả đó là tất cả những gì chứng minh tiếp theo dùng đến.

::: proposition prop:lyct-barrier (Một điều kiện chắn) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $X \subseteq \mathbb{R}^n$ mở, cho $F \colon X \to \mathbb{R}^n$ Lipschitz địa phương, cho $h \colon X \to \mathbb{R}$ thuộc lớp $C^1$, và đặt $C = \{ x \in X : h(x) \ge 0 \}$. Cho $D \subseteq X$ mở với $C \subseteq D$, và cho $\alpha \colon \mathbb{R} \to \mathbb{R}$ liên tục và không giảm với $\alpha(0) = 0$. Nếu
$$ \nabla h(x) \cdot F(x) \ge -\alpha(h(x)) \qquad \text{với mọi } x \in D , $$ {#eq:lyct-barrier}
thì $C$ bất biến dương đối với $x' = F(x)$.
:::

::: proof
Cho $x$ là một nghiệm với $x(0) \in C$, và giả sử $h(x(t_1)) < 0$ với một $t_1 > 0$ nào đó. Đặt $\eta(t) = h(x(t))$, một hàm thuộc lớp $C^1$. Cho $\tau$ là cận trên đúng của các $t \in [0, t_1]$ có $\eta(t) \ge 0$. Khi đó $\eta(\tau) = 0$, $\tau < t_1$, và $\eta < 0$ trên $(\tau, t_1]$. Vì $x(\tau) \in C \subseteq D$ và $D$ mở, có một $t_2 \in (\tau, t_1]$ với $x(t) \in D$ khi $t \in [\tau, t_2]$. Với các $t$ này, @eq:lyct-barrier cho $\eta'(t) \ge -\alpha(\eta(t)) \ge 0$, vì $\eta(t) \le 0$. Theo định lý giá trị trung bình $\eta(t_2) \ge \eta(\tau) = 0$. Điều này mâu thuẫn với $\eta(t_2) < 0$.
:::

Mệnh đề không đòi hỏi gì ở $\nabla h$ trên biên. Bên trong $C$ điều kiện cho phép $h$ giảm, nhưng với tốc độ không quá $\alpha(h)$. Với $\alpha(\sigma) = \lambda \sigma$ và $\lambda > 0$ nó nói rằng $\eta' \ge -\lambda \eta$, nên $(e^{\lambda t} \eta)' \ge 0$ và $h(x(t)) \ge e^{-\lambda t} h(x(0))$ chừng nào $x$ còn ở trong $D$. Chứng minh không bao giờ giải phương trình $\eta' = -\alpha(\eta)$, nên $\alpha$ không cần Lipschitz, và phương trình đó có thể có nhiều nghiệm. Không thể thay tập mở $D$ bằng $C$. Trong @ex:lyct-nagumo-fails, @eq:lyct-barrier đúng trên $C = \{ 0 \}$, vì $0 \ge -\alpha(0) = 0$, nhưng $C$ không bất biến. Trên mỗi tập mở $D \ni 0$, điều kiện không đúng với bất kỳ $\alpha$ nào: với $x > 0$ nhỏ ta sẽ cần $-2x \ge -\alpha(-x^2) \ge 0$.

## Một bộ lọc an toàn

Bây giờ cho $X \subseteq \mathbb{R}^n$ mở, và xét hệ afin theo điều khiển $x' = f(x) + G(x) u$ của @eq:lyct-affine trên $X$, với $f$ và $G$ Lipschitz địa phương trên $X$. Với một hàm $h$ thuộc lớp $C^2$ ta dùng @eq:lyct-ab với $h$ thay cho $V$:
$$ a(x) = \nabla h(x) \cdot f(x) , \qquad b(x) = \nabla h(x)^{\mathsf T} G(x) \in \mathbb{R}^{1 \times m} . $$
Dọc theo một nghiệm với điều khiển $u$ ta có $\frac{d}{dt} h(x) = a(x) + b(x) u$.

::: definition def:lyct-cbf (Hàm chắn điều khiển) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $h \colon X \to \mathbb{R}$ thuộc lớp $C^2$, cho $C = \{ x \in X : h(x) \ge 0 \}$, và cho $D \subseteq X$ mở với $C \subseteq D$. Cho $\alpha \colon \mathbb{R} \to \mathbb{R}$ Lipschitz địa phương và không giảm với $\alpha(0) = 0$. Hàm $h$ là một **hàm chắn điều khiển** trên $D$, với $\alpha$, nếu
$$ a(x) + \alpha(h(x)) > 0 \qquad \text{với mỗi } x \in D \text{ có } b(x) = 0 . $$
:::

Ở nơi $b(x) \ne 0$, một điều khiển $u$ nào đó cho $a(x) + b(x) u + \alpha(h(x)) \ge 0$. Vậy định nghĩa đòi hỏi một điều khiển như vậy tồn tại tại mỗi điểm của $D$, với một bất đẳng thức ngặt ở nơi điều khiển không có tác dụng lên $h$. Ames, Xu, Grizzle và Tabuada chỉ đòi hỏi cận trên đúng theo $u$ của $a + bu + \alpha(h)$ không âm trên $D$ [@ames2017, Definition 5]. Dạng ngặt ở đây làm cho luật điều khiển dưới đây Lipschitz địa phương.

::: theorem thm:lyct-safety-filter (Bộ lọc an toàn) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $h$ là một hàm chắn điều khiển trên $D$ với $\alpha$, và cho $w \colon X \to \mathbb{R}^m$ Lipschitz địa phương. Với $x \in D$ đặt $\psi(x) = a(x) + b(x) w(x) + \alpha(h(x))$ và
$$ k(x) = \begin{cases} w(x) + \max \{ 0, -\psi(x) \} \, b(x)^{\mathsf T} / \lvert b(x) \rvert^2 & b(x) \ne 0 , \\ w(x) & b(x) = 0 . \end{cases} $$ {#eq:lyct-filter}

1. Với mỗi $x \in D$ tập $K(x) = \{ u \in \mathbb{R}^m : a(x) + b(x) u + \alpha(h(x)) \ge 0 \}$ khác rỗng, đóng và lồi, và $k(x)$ là điểm của nó gần $w(x)$ nhất.
2. Luật điều khiển $k$ Lipschitz địa phương trên $D$.
3. Tập $C$ bất biến dương đối với $x' = f(x) + G(x) k(x)$ trên $D$.
:::

::: proof
*Phần 1.* Cố định $x \in D$ và bỏ nó khỏi ký hiệu. Nếu $b \ne 0$, thì $K$ là một nửa không gian đóng. Nếu $b = 0$, thì $a + \alpha(h) > 0$ và $K = \mathbb{R}^m$. Trong cả hai trường hợp $K$ khác rỗng, đóng và lồi, nên nó có đúng một điểm gần $w$ nhất theo phần 1 của @thm:cvxs-projection. Nếu $\psi \ge 0$, thì $w \in K$ và $k = w$, đây là điểm gần nhất. Nếu $\psi < 0$, thì $b \ne 0$ và $k = w - \psi b^{\mathsf T} / \lvert b \rvert^2$. Khi đó $a + b k + \alpha(h) = \psi - \psi = 0$, nên $k \in K$. Với $u \in K$ ta có $b u \ge -a - \alpha(h) = b k$, và
$$ \langle w - k , u - k \rangle = \frac{\psi}{\lvert b \rvert^2} \, (b u - b k) \le 0 . $$
Theo phần 2 của @thm:cvxs-projection, $k$ là điểm gần nhất.

*Phần 2.* Các hàm $\nabla h$, $f$, $G$, $w$ và $\alpha \circ h$ Lipschitz địa phương. Tổng và tích của các hàm Lipschitz địa phương là Lipschitz địa phương, nên $a$, $b$ và $\psi$ Lipschitz địa phương. Cho $x_0 \in D$. Nếu $b(x_0) \ne 0$, có một hình cầu quanh $x_0$ trên đó $\lvert b \rvert \ge \lvert b(x_0) \rvert / 2$. Trên hình cầu đó $1 / \lvert b \rvert^2$ Lipschitz, và $\max \{ 0, -\psi \}$ Lipschitz vì $s \mapsto \max \{ 0, s \}$ có hằng số $1$. Vậy dòng thứ nhất của @eq:lyct-filter Lipschitz trên hình cầu đó. Nếu $b(x_0) = 0$, thì $\psi(x_0) = a(x_0) + \alpha(h(x_0)) > 0$. Theo tính liên tục $\psi > 0$ trên một hình cầu quanh $x_0$. Ở đó cả hai dòng của @eq:lyct-filter cho $k = w$, hàm này Lipschitz gần $x_0$.

*Phần 3.* Trường $F = f + G k$ Lipschitz địa phương trên $D$ theo phần 2. Theo phần 1, $\nabla h \cdot F + \alpha(h) = a + b k + \alpha(h) \ge 0$ trên $D$. Bây giờ @prop:lyct-barrier, áp dụng trên tập mở $D$, cho khẳng định.
:::

Luật điều khiển $k$ được gọi là một **bộ lọc an toàn**. Nó giữ luật điều khiển mong muốn $w$ ở nơi $w$ đủ an toàn, và ở nơi khác nó thay đổi $w$ một lượng nhỏ nhất. Phần 1 nói rằng $k$ là nghiệm của bài toán quy hoạch toàn phương: cực tiểu hóa $\lvert u - w(x) \rvert^2$ với ràng buộc $a(x) + b(x) u + \alpha(h(x)) \ge 0$. Việc dùng các bài toán quy hoạch như vậy cho tính an toàn, với các hàm chắn trong các ràng buộc, được Ames, Xu, Grizzle và Tabuada trình bày năm 2017. Họ chỉ ra rằng mỗi luật điều khiển Lipschitz địa phương có giá trị trong $K(x)$ giữ $C$ bất biến [@ames2017, Corollary 2], và họ đưa ra các điều kiện để nghiệm của bài toán quy hoạch của họ Lipschitz địa phương [@ames2017, Theorem 3].

::: example ex:lyct-car (Một chiếc xe giữ khoảng cách)
Một chiếc xe đi theo một chiếc xe khác trên một con đường. Cho $d$ là khoảng cách tính bằng mét và $v$ là tốc độ của chính nó tính bằng mét trên giây, và cho xe phía trước chạy với tốc độ không đổi $v_0 = 20$. Điều khiển là gia tốc $u$:
$$ d' = v_0 - v , \qquad v' = u . $$
Quy tắc khoảng cách thời gian $1.8$ giây đòi hỏi $h = d - 1.8 v \ge 0$. Ở đây $\nabla h = (1, -1.8)$, $a = v_0 - v$ và $b = -1.8 \ne 0$. Vậy $h$ là một hàm chắn điều khiển trên $D = X = \mathbb{R}^2$ với mỗi $\alpha$ như trong @def:lyct-cbf. Lấy $\alpha(\sigma) = \lambda \sigma$ với $\lambda > 0$. Tập $K(x)$ là $u \le (v_0 - v + \lambda h) / 1.8$, và @eq:lyct-filter cho
$$ k(d, v) = \min \Big\{ w(d, v) , \ \frac{v_0 - v + \lambda h}{1.8} \Big\} . $$
Cho luật điều khiển mong muốn là luật điều khiển hành trình $w = \frac12 (30 - v)$, và lấy $\lambda = 1$. Xuất phát tại $d = 100$ và $v = 30$, nên $h = 46$.

*Cho tới $t = 3.6$.* Tại $v = 30$ ta có $w = 0$, và cận là $(-10 + 46 - 10 t) / 1.8 \ge 0$ chừng nào $t \le 3.6$. Vậy $k = 0$, tốc độ giữ nguyên $30$, và $d = 100 - 10 t$. Tại $t = 3.6$ khoảng cách là $64$ và $h = 10$.

*Sau $t = 3.6$.* Đặt $s = t - 3.6$. Chừng nào $k$ bằng cận, $h' = (v_0 - v) - 1.8 k = -h$, nên $h = 10 e^{-s}$. Với $\Delta = v - 20$ ta được $\Delta' = (-\Delta + 10 e^{-s}) / 1.8$ và $\Delta(0) = 10$, nên
$$ \Delta = 22.5 \, e^{-s/1.8} - 12.5 \, e^{-s} , \qquad k = \Delta' = 12.5 \big( e^{-s} - e^{-s/1.8} \big) . $$
Các công thức này cho một nghiệm của vòng kín nếu $k \le w$ với mọi $s \ge 0$. Với $P = e^{-s/1.8}$ và $Q = e^{-s}$ ta có $w - k = 5 + 1.25 P - 6.25 Q$. Vì $Q \le 1$ và $Q \le P$, ta được $6.25 Q \le 5 + 1.25 P$, nên $w - k \ge 0$. Vòng kín Lipschitz địa phương, nên đây là nghiệm.

Vậy $v \to 20$ và $d = h + 1.8 v \to 36$: chiếc xe dần về khoảng cách an toàn phía sau xe phía trước. Lực phanh mạnh nhất ở nơi $k' = 0$, tức là tại $s = 2.25 \ln 1.8 \approx 1.32$, và tại đó $k = -\frac{50}{9} \cdot 1.8^{-1.25} \approx -2.66$ mét trên giây bình phương. Không có bộ lọc, luật điều khiển hành trình giữ $v = 30$, và khoảng cách $100 - 10 t$ về $0$ tại $t = 10$.
:::

@fig:lyct-filter cho thấy nghiệm. Mô hình không có giới hạn nào cho lực phanh. Với một cận $\lvert u \rvert \le u_{\max}$ tập $K(x)$ có thể không chứa điều khiển chấp nhận được nào, và khi đó @thm:lyct-safety-filter không nói gì.

::: figure fig:lyct-filter {fig=c24-lyct-filter width=0.97}
Chiếc xe của @ex:lyct-car, từ $d = 100$ và $v = 30$. (a) Khoảng cách $d$ và khoảng cách an toàn $1.8 v$ theo thời gian. Khoảng cách không bao giờ xuống dưới khoảng cách an toàn, và cả hai dần tới $36$. (b) Luật điều khiển mong muốn $w$ (nét đứt) và luật điều khiển đã lọc $k$. Chúng trùng nhau cho tới $t = 3.6$. Sau đó bộ lọc phanh, nhiều nhất khoảng $2.66$ mét trên giây bình phương gần $t = 4.92$.
:::

Không thể bỏ điều kiện ngặt ở nơi $b = 0$. Lấy cùng chiếc xe đó và $h = d - 5$, một khoảng cách tối thiểu không có khoảng cách thời gian. Khi đó $\nabla h = (1, 0)$ và $b = 0$ ở mọi nơi: điều khiển không tác động ngay lên $h$. Tại $d = 5$ và $v = 25$ ta có $a + \alpha(h) = v_0 - v = -5 < 0$, nên $K(x)$ rỗng với mọi $\alpha$, và chiếc xe vi phạm khoảng cách tối thiểu dù bây giờ nó làm gì. Hàm $h$ này có bậc tương đối hai. Ames và các đồng tác giả xét trường hợp đó trong [@ames2017, Section III.C]. Số hạng $-1.8 v$ trong $h$ của ta loại bỏ vấn đề này.

::: check chk:lyct-safety
1. Với $x' = 1 - x$ trên $\mathbb{R}$ và $h = 1 - x^2$, kiểm tra @eq:lyct-nagumo và quyết định xem $[-1, 1]$ có bất biến dương hay không.
2. Với chiếc xe của @ex:lyct-car và $\lambda = 0.5$, những gia tốc $u$ nào thuộc $K(x)$ tại $d = 50$ và $v = 25$?
3. Trong @ex:lyct-nagumo-disk tính $\nabla h \cdot F_\varepsilon$ trên đường tròn đơn vị với $F_\varepsilon = F + \varepsilon \nabla h$.
:::
