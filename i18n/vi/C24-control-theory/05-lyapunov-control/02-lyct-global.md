---
title: Ổn định từ mọi điểm xuất phát
source: content/C24-control-theory/05-lyapunov-control/02-lyct-global.md
source_hash: "77fc1a98"
translator: agent
reviewed_by: ""
---

Phương trình $x' = -x + x^2$ có điểm cân bằng $0$, với phần tuyến tính $-1$. Vậy $0$ ổn định tiệm cận, và $V = x^2$ có $\dot V = -2x^2 + 2x^3 < 0$ với $0 < |x| < 1$. Nhưng nghiệm từ $x(0) = 2$ là $x(t) = 2 / (2 - e^t)$, và nó bùng nổ tại $t = \ln 2$. Một hàm Lyapunov gần $0$ không nói gì về các điểm xuất phát ở xa. Quá trình đưa con lắc lên của Mục 5.1 phải có tác dụng từ mọi điểm xuất phát, nên ta cần một dạng toàn cục của các định lý Lyapunov và LaSalle.

## Các định nghĩa

Trong mục này $f \colon \mathbb{R}^n \to \mathbb{R}^n$ là Lipschitz địa phương với $f(0) = 0$, và $\varphi_t(x)$ là [[ode-flow|dòng]] của $x' = f(x)$, như trong @def:exu-flow. Với một hàm $V$ thuộc lớp $C^1$ ta viết $\dot V = \nabla V \cdot f$, như trong N4.

::: definition def:lyct-global (Tính ổn định tiệm cận toàn cục) {lean="none: một định nghĩa bằng lời; chưa có kế hoạch gắn với Lean"}
1. Gốc tọa độ **ổn định tiệm cận toàn cục** đối với $x' = f(x)$ nếu nó ổn định theo nghĩa của @def:lyap-stable, và nếu với mỗi $x \in \mathbb{R}^n$ nghiệm $\varphi_t(x)$ tồn tại với mọi $t \ge 0$ và dần tới $0$ khi $t \to \infty$.
2. Một hàm $V \colon \mathbb{R}^n \to \mathbb{R}$ **không bị chặn theo bán kính** nếu $V(x) \to \infty$ khi $|x| \to \infty$: với mỗi $c$ có một $R$ sao cho $V(x) > c$ với $|x| > R$.
:::

Với một hàm $V$ liên tục và không bị chặn theo bán kính, mỗi tập mức dưới
$$ \Omega_c = \{ x \in \mathbb{R}^n : V(x) \le c \} $$ {#eq:lyct-sublevel}
là đóng và bị chặn, nên nó compact. Đó là toàn bộ công dụng của điều kiện này.

N4 phát biểu các định lý của nó cho một trường thuộc lớp $C^1$. Các chứng minh của chúng (@thm:lyap-stability, @lem:lyap-limit-set, @thm:lyap-lasalle) chỉ dùng năm điều. Nghiệm tồn tại và duy nhất, và tính chất dòng đúng. Dòng liên tục trên một tập mở, một nghiệm nằm trong một tập compact thì tồn tại với mọi thời gian, và quy tắc dây chuyền @eq:lyap-chain đúng. Cả năm điều đều đúng với một trường Lipschitz địa phương, theo @thm:exu-maximal, @thm:exu-flow, @prop:dep-flow-continuous, @thm:exu-blowup và quy tắc dây chuyền cho một hàm thuộc lớp $C^1$ dọc theo một đường cong thuộc lớp $C^1$. Vậy ta dùng ba kết quả này của N4, và @def:lyap-function, cho các trường Lipschitz địa phương. Điều này quan trọng, vì các luật điều khiển của các Mục 5.5 tới 5.8 thường chỉ Lipschitz địa phương.

## Định lý toàn cục

Mục 11.7 dùng các luật điều khiển phụ thuộc vào thời gian, với một chu kỳ $P > 0$. Khi đó vòng kín là $x' = f(t, x)$ với $f(t + P, x) = f(t, x)$. Phát biểu vẫn như cũ, nhưng bây giờ thời điểm xuất phát $t_0$ có vai trò, và số $\delta$ của tính ổn định không được phụ thuộc vào nó. Mẹo ở đây là biến thời gian thành một điểm của một đường tròn.

::: theorem thm:lyct-global (Định lý Lyapunov toàn cục) {lean="none: Mathlib có omegaLimit nhưng không có lý thuyết Lyapunov; chưa có kế hoạch gắn với Lean"}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}^n$ là Lipschitz địa phương với $f(0) = 0$. Cho $V \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^1$ và không bị chặn theo bán kính, với $V(0) = 0$ và $V(x) > 0$ với $x \ne 0$.

1. Nếu $\dot V(x) < 0$ với mọi $x \ne 0$, thì gốc tọa độ ổn định tiệm cận toàn cục.
2. Nếu $\dot V(x) \le 0$ với mọi $x$, và $x \equiv 0$ là nghiệm duy nhất $x \colon \mathbb{R} \to \mathbb{R}^n$ có $\dot V(x(t)) = 0$ với mọi $t \in \mathbb{R}$, thì gốc tọa độ ổn định tiệm cận toàn cục.
3. (Một trường tuần hoàn.) Thay cho $f$ và $V$ ở trên, cho $P > 0$, và cho $f \colon \mathbb{R} \times \mathbb{R}^n \to \mathbb{R}^n$ là Lipschitz địa phương theo $(t, x)$ với $f(t + P, x) = f(t, x)$ và $f(t, 0) = 0$. Cho $V \colon \mathbb{R} \times \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^1$ với $V(t + P, x) = V(t, x)$ và $V(t, 0) = 0$. Cho $w \colon \mathbb{R}^n \to \mathbb{R}$ liên tục và không bị chặn theo bán kính, với $w(0) = 0$, $w > 0$ ngoài $0$ và $V(t, x) \ge w(x)$. Đặt $\dot V(t, x) = \partial_t V(t, x) + \nabla_x V(t, x) \cdot f(t, x)$, và giả sử $\dot V \le 0$ và $x \equiv 0$ là nghiệm duy nhất trên $\mathbb{R}$ có $\dot V(t, x(t)) = 0$ với mọi $t$. Khi đó với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho với mọi $t_0 \in \mathbb{R}$ và $|x^0| < \delta$ nghiệm với $x(t_0) = x^0$ tồn tại trên $[t_0, \infty)$ và có $|x(t)| < \varepsilon$ ở đó. Mỗi nghiệm tồn tại trên $[t_0, \infty)$ và dần tới $0$.
:::

::: proof
Phần 1 là một trường hợp của phần 2. Nếu $\dot V < 0$ ngoài $0$ và $\dot V(x(t)) = 0$ với mọi $t$, thì $x(t) = 0$ với mọi $t$. Vậy ta chứng minh các phần 2 và 3.

*Mọi nghiệm tồn tại với mọi $t \ge 0$.* Cho $x^0 \in \mathbb{R}^n$ và $c = V(x^0)$, và cho $x(t) = \varphi_t(x^0)$ trên $[0, \omega_+)$. Theo @eq:lyap-chain hàm $v(t) = V(x(t))$ có $v' = \dot V(x(t)) \le 0$, nên $v(t) \le c$ và $x(t) \in \Omega_c$. Tập $\Omega_c$ compact, nên $\omega_+ = \infty$ theo @thm:exu-blowup. Điều này cũng chỉ ra rằng $\Omega_c$ bất biến dương.

*Tính ổn định.* Hàm $V$ là một [[lyapunov-function|hàm Lyapunov]] tại $0$ trên $U = \mathbb{R}^n$ theo nghĩa của @def:lyap-function. Vậy $0$ ổn định theo @thm:lyap-stability.

*Sự hội tụ.* Áp dụng @thm:lyap-lasalle với $U = \mathbb{R}^n$ và tập compact, bất biến dương $\Omega = \Omega_c$. Đặt $E = \{ x \in \Omega_c : \dot V(x) = 0 \}$, và gọi $M$ là tập con bất biến lớn nhất của $E$. Cho $q \in M$. Quỹ đạo của $q$ nằm trong $M \subseteq \Omega_c$ với mọi thời điểm của khoảng cực đại của nó, nên khoảng này là $\mathbb{R}$ theo @thm:exu-blowup, áp dụng ở cả hai đầu. Dọc theo quỹ đạo $\dot V = 0$, vì quỹ đạo nằm trong $E$. Theo giả thiết, $\varphi_t(q) = 0$ với mọi $t$, nên $q = 0$. Do đó $M \subseteq \{ 0 \}$. Định lý LaSalle nói rằng khoảng cách từ $x(t)$ tới $M$ dần tới $0$, nên $x(t) \to 0$.

Phần 3. *Số $\delta$.* Cho $\varepsilon > 0$ và gọi $m > 0$ là giá trị nhỏ nhất của $w$ trên mặt cầu $|x| = \varepsilon$. Hàm $V$ liên tục đều trên tập compact $[0, P] \times \overline{B}_\varepsilon$ và bằng $0$ tại $x = 0$. Vậy có một $\delta \in (0, \varepsilon)$ sao cho $V(t, x) < m$ với $t \in [0, P]$ và $|x| < \delta$, và nhờ chu kỳ, điều đó đúng với mọi $t$. Cho $|x^0| < \delta$. Dọc theo nghiệm, $V(t, x(t))$ không tăng, vì đạo hàm của nó là $\dot V \le 0$. Nếu $|x(t_1)| = \varepsilon$ tại một thời điểm đầu tiên $t_1 > t_0$, thì $m \le w(x(t_1)) \le V(t_1, x(t_1)) \le V(t_0, x^0) < m$. Điều này không thể xảy ra. Vậy $|x(t)| < \varepsilon$ trên khoảng cực đại sau $t_0$, và khoảng đó là $[t_0, \infty)$ theo @thm:exu-blowup.

*Trường trên một mặt trụ.* Đặt $\omega = 2\pi / P$. Với $(c, s) \ne (0, 0)$ chọn một số thực $\tau$ sao cho $(c, s) = |(c, s)| (\cos \omega \tau, \sin \omega \tau)$. Số này duy nhất sai khác một bội của $P$, nên $f(\tau, x)$ và $V(\tau, x)$ không phụ thuộc vào cách chọn. Gần mỗi điểm, $\tau$ có thể được chọn là một hàm thuộc lớp $C^\infty$ của $(c, s)$, một nhánh của góc chia cho $\omega$. Đặt $p(r) = 3r^2 - 2r^3$, và đặt $\rho(r) = 0$ với $r \le \frac13$, $\rho(r) = p(3r - 1)$ với $\frac13 \le r \le \frac23$ và $\rho(r) = 1$ với $r \ge \frac23$. Vì $p(0) = 0$, $p(1) = 1$ và $p'(0) = p'(1) = 0$, hàm $\rho$ thuộc lớp $C^1$. Trên $\mathbb{R}^{n+2}$ định nghĩa
$$ F(c, s, x) = \big( -\omega s , \ \omega c , \ \rho(|(c, s)|) \, f(\tau, x) \big) , $$
với phần cuối bằng $0$ ở nơi $|(c, s)| \le \frac13$. Trường này Lipschitz địa phương trên $\mathbb{R}^{n+2}$, và nó thuộc lớp $C^1$ khi $f$ thuộc lớp $C^1$. Hai phương trình đầu quay $(c, s)$ và giữ $c^2 + s^2$ không đổi. Vậy mặt trụ $S = \{ c^2 + s^2 = 1 \}$ bất biến, và $\rho = 1$ trên nó. Nếu $x$ là nghiệm của $x' = f(t, x)$, thì $z(t) = (\cos \omega t, \sin \omega t, x(t))$ là nghiệm của $z' = F(z)$, vì khi đó $\tau = t$ sai khác một bội của $P$. Theo tính duy nhất, mỗi nghiệm trong $S$ có dạng này, sau một phép dời thời gian.

*LaSalle trên mặt trụ.* Trên tập mở $Y = \{ \frac12 < c^2 + s^2 < 2 \}$ đặt $\tilde V(c, s, x) = V(\tau, x)$, một hàm thuộc lớp $C^1$. Dọc theo $z(t)$ ở trên, $\tilde V(z(t)) = V(t, x(t))$, nên $\nabla \tilde V \cdot F = \dot V(\tau, x) \le 0$ trên $S$. Cho trước $x^0$ và $t_0$, đặt $z^0 = (\cos \omega t_0, \sin \omega t_0, x^0)$ và $C = \tilde V(z^0)$. Tập $\Omega = \{ z \in S : \tilde V(z) \le C \}$ đóng, và nó bị chặn vì $w(x) \le \tilde V(z) \le C$ và $w$ không bị chặn theo bán kính. Như trong bước đầu tiên của chứng minh phần 2, nó bất biến dương. Theo @thm:lyap-lasalle nghiệm từ $z^0$ dần tới tập con bất biến lớn nhất $M$ của $\{ z \in \Omega : \nabla \tilde V \cdot F = 0 \}$. Một điểm của $M$ nằm trên một nghiệm trong $M$ trên toàn bộ $\mathbb{R}$. Nghiệm đó có dạng $(\cos \omega t, \sin \omega t, x(t))$, trong đó $x$ là nghiệm của $x' = f(t, x)$ trên $\mathbb{R}$ với $\dot V(t, x(t)) = 0$. Theo giả thiết $x \equiv 0$. Vậy $M$ nằm trong đường tròn nơi $x = 0$, và nghiệm $x(t)$ từ $x(t_0) = x^0$ dần tới $0$.
:::

::: example ex:lyct-duffing
Lấy $x_1' = x_2$, $x_2' = -x_1^3 - x_2$, một lò xo càng bị kéo giãn càng cứng, có ma sát. Đặt $V = \frac14 x_1^4 + \frac12 x_2^2$. Hàm này thuộc lớp $C^1$, dương ngoài $0$ và không bị chặn theo bán kính, và
$$ \dot V = x_1^3 x_2 + x_2 (-x_1^3 - x_2) = -x_2^2 \le 0 . $$
Phần 1 không áp dụng được, vì $\dot V = 0$ trên toàn bộ trục $x_1$. Cho $x$ là một nghiệm trên $\mathbb{R}$ có $\dot V(x(t)) = 0$ với mọi $t$. Khi đó $x_2 \equiv 0$, nên $x_2' \equiv 0$, và $x_1^3 = -x_2' - x_2 = 0$. Vậy $x \equiv 0$, và phần 2 cho tính ổn định tiệm cận toàn cục. Phần tuyến tính tại $0$ có ma trận với các hàng $(0, 1)$ và $(0, -1)$, có trị riêng $0$, nên @cor:lyap-linearization không áp dụng được.
:::

Chẳng hạn, $x_1' = x_2$, $x_2' = -x_1 - (2 + \sin t) x_2$ với $V = \frac12 (x_1^2 + x_2^2)$ và $w = V$ có $\dot V = -(2 + \sin t) x_2^2 \le 0$. Nếu $\dot V \equiv 0$ dọc theo một nghiệm trên $\mathbb{R}$, thì $x_2 \equiv 0$, nên $x_1 = -x_2' - (2 + \sin t) x_2 \equiv 0$. Phần 3 của @thm:lyct-global áp dụng được với $P = 2\pi$, nên gốc tọa độ ổn định với một $\delta$ không phụ thuộc vào $t_0$, và mỗi nghiệm dần tới $0$.

## Khi không có tính không bị chặn theo bán kính

Không thể bỏ điều kiện $V \to \infty$, kể cả khi $\dot V < 0$ ngoài $0$ và $V$ có đạo hàm mọi cấp.

::: example ex:lyct-not-proper
Lấy hệ
$$ x' = -\frac{6x}{(1 + x^2)^2} + 2y , \qquad y' = -\frac{2(x + y)}{(1 + x^2)^2} $$ {#eq:lyct-not-proper}
và $V = x^2 / (1 + x^2) + y^2$. Hàm $V$ thuộc lớp $C^\infty$, $V(0) = 0$ và $V > 0$ ngoài $0$. Vì $\partial V / \partial x = 2x / (1 + x^2)^2$ và $\partial V / \partial y = 2y$, hai số hạng chứa $xy$ triệt tiêu nhau, và
$$ \dot V = -\frac{12 x^2}{(1 + x^2)^4} - \frac{4 y^2}{(1 + x^2)^2} , $$
đại lượng này $< 0$ ngoài $0$. Vậy $0$ ổn định tiệm cận theo @thm:lyap-asymptotic. Nhưng $V < 1 + y^2$, nên $V$ không phải là hàm không bị chặn theo bán kính, và các tập $\Omega_c$ với $c \ge 1$ không bị chặn (@fig:lyct-not-proper).

Ta chỉ ra rằng nghiệm từ $(2, 4)$ không dần tới $0$. Đặt $\psi = (x - \sqrt 2) y$ và gọi $R$ là tập mở gồm các điểm có $x > \sqrt 2$ và $\psi > 2$. Tại điểm xuất phát $\psi = 4(2 - \sqrt 2) \approx 2.34$, nên $(2, 4) \in R$.

*Không nghiệm nào rời khỏi $R$ qua đường cong $\psi = 2$.* Dọc theo một nghiệm, $\psi' = x' y + (x - \sqrt 2) y'$. Tại một điểm có $x > \sqrt 2$ và $\psi = 2$ ta có $y = 2 / (x - \sqrt 2)$. Thế giá trị này vào và nhân với $(x - \sqrt 2)^2 (1 + x^2)^2 > 0$. Khi đó $\psi'$ cùng dấu với
$$ 8 (1 + x^2)^2 - 12 x d - 2 x d^3 - 4 d^2 , \qquad d = x - \sqrt 2 . $$
Vì $0 < d < x$, tổng ba số hạng bị trừ $12 x d + 2 x d^3 + 4 d^2$ không quá $12 x^2 + 2 x^4 + 4 x^2 = 2x^4 + 16 x^2$. Số này nhỏ hơn $8 x^4 + 16 x^2 + 8 = 8(1 + x^2)^2$. Vậy $\psi' > 0$ tại mỗi điểm như vậy.

*Nghiệm tồn tại với mọi $t \ge 0$.* Vì $V$ giảm, $y^2 \le V(2, 4) = 0.8 + 16 = 16.8$, nên $|y| < 4.1$. Ngoài ra $6|x| / (1 + x^2)^2 \le 3$, vì $2|x| \le 1 + x^2$. Vậy $|x'| \le 3 + 8.2$, và trên mỗi khoảng thời gian bị chặn nghiệm nằm trong một tập compact. Theo @thm:exu-blowup nó tồn tại với mọi $t \ge 0$.

*Nghiệm nằm trong $R$.* Nếu không, gọi $t_1 > 0$ là thời điểm đầu tiên có $(x(t_1), y(t_1)) \notin R$. Với $t < t_1$ ta có $x > \sqrt 2$ và $\psi > 2$, nên $y > 0$ và $x - \sqrt 2 = \psi / y > 2 / 4.1$. Theo tính liên tục $x(t_1) - \sqrt 2 \ge 2 / 4.1 > 0$, nên điểm tại $t_1$ chỉ có thể rời khỏi $R$ với $\psi(t_1) = 2$. Nhưng $\psi(t) > 2 = \psi(t_1)$ với $t < t_1$ cho $\psi'(t_1) \le 0$, trái với bước ở trên.

Vậy $x(t) > \sqrt 2$ với mọi $t \ge 0$, và $V(x(t), y(t)) > 2/3$: nghiệm không dần tới $0$. Nó cũng không bị chặn. Nếu không, theo @lem:lyap-limit-set, nó sẽ có một điểm giới hạn $q$, và như trong chứng minh của @thm:lyap-lasalle, $\dot V(q) = 0$, nên $q = 0$ và $V(q) = 0$. Nhưng $V(q) = \lim V(x(t), y(t)) \ge 2/3$. Vì $y$ bị chặn, $x(t)$ không bị chặn.
:::

::: figure fig:lyct-not-proper {fig=c24-lyct-not-proper width=0.8}
Hệ @eq:lyct-not-proper. Các tập mức của $V = x^2/(1 + x^2) + y^2$ ứng với các giá trị $0.2$, $0.5$, $0.8$ và $1.2$: ba tập đầu là các đường cong đóng, và tập cuối cùng không bị chặn. Đường cong nét đứt là $\psi = (x - \sqrt 2) y = 2$, không nghiệm nào cắt qua đường này theo chiều đi xuống. Nghiệm từ $(2, 4)$ luôn nằm bên phải đường thẳng $x = \sqrt 2$.
:::


## Các hàm so sánh

Một cận bằng một hàm duy nhất của điểm xuất phát và của thời gian nói cùng một điều như tính ổn định tiệm cận toàn cục. Ta cần ba lớp hàm.

::: definition def:lyct-comparison (Các hàm so sánh) {lean="none: một định nghĩa bằng lời; chưa có kế hoạch gắn với Lean"}
1. Một hàm $\alpha \colon [0, \infty) \to [0, \infty)$ thuộc *lớp $\mathcal{K}$* nếu nó liên tục và tăng ngặt với $\alpha(0) = 0$. Nó thuộc *lớp $\mathcal{K}_\infty$* nếu thêm vào đó $\alpha(r) \to \infty$ khi $r \to \infty$.
2. Một hàm $\beta \colon [0, \infty) \times [0, \infty) \to [0, \infty)$ thuộc *lớp $\mathcal{KL}$* nếu nó liên tục, $\beta(\cdot, t)$ thuộc lớp $\mathcal{K}$ với mỗi $t$, và với mỗi $r$ hàm $\beta(r, \cdot)$ không tăng và dần tới $0$ khi $t \to \infty$.
:::

Đó là **các hàm so sánh**. Chẳng hạn $r / (1 + r)$ thuộc lớp $\mathcal{K}$ nhưng không thuộc lớp $\mathcal{K}_\infty$, $r^2$ thuộc lớp $\mathcal{K}_\infty$, và $r e^{-t}$ và $r / (1 + rt)$ thuộc lớp $\mathcal{KL}$. Với hàm cuối cùng, $\partial_r (r / (1 + rt)) = 1/(1 + rt)^2 > 0$.

::: theorem thm:lyct-kl (Một cận thuộc lớp KL) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}^n$ là Lipschitz địa phương với $f(0) = 0$. Gốc tọa độ ổn định tiệm cận toàn cục đối với $x' = f(x)$ khi và chỉ khi có một $\beta$ thuộc lớp $\mathcal{KL}$ sao cho
$$ |\varphi_t(x)| \le \beta(|x|, t) $$ {#eq:lyct-kl}
với mọi $x \in \mathbb{R}^n$ và mọi $t \ge 0$ thuộc khoảng cực đại của $x$.
:::

Chứng minh có bốn bước. Thứ nhất, cận này cho tính ổn định và tính hút. Thứ hai, tính compact và tính liên tục của dòng cho, với mỗi hình cầu và mỗi $\varepsilon$, một thời điểm chung mà sau đó mọi nghiệm từ hình cầu đều nhỏ hơn $\varepsilon$. Thứ ba, cận trên đúng $m(r, t)$ của các giá trị về sau là một cận không nhất thiết liên tục. Thứ tư, các giá trị trung bình theo $t$ và theo $r$ làm cho nó liên tục, và số hạng $r e^{-t}$ làm cho nó tăng ngặt theo $r$.

::: proof
*Cận này cho tính ổn định.* Cho trước $\beta$. Mỗi nghiệm bị chặn bởi $\beta(|x|, 0)$ trên khoảng cực đại của nó, nên nó tồn tại với mọi $t \ge 0$ theo @thm:exu-blowup. Nó dần tới $0$, vì $\beta(|x|, t) \to 0$. Để có tính ổn định, cho $\varepsilon > 0$. Vì $\beta(\cdot, 0)$ liên tục với $\beta(0, 0) = 0$, có một $\delta > 0$ sao cho $\beta(\delta, 0) < \varepsilon$. Với $|x| < \delta$ ta được $|\varphi_t(x)| \le \beta(|x|, t) \le \beta(|x|, 0) < \beta(\delta, 0) < \varepsilon$.

*Tính hút đều.* Bây giờ cho gốc tọa độ ổn định tiệm cận toàn cục. Ta khẳng định: với mỗi $r > 0$ và $\varepsilon > 0$ có một thời điểm $T$ sao cho $|\varphi_t(x)| < \varepsilon$ với mọi $|x| \le r$ và $t \ge T$. Gọi $\delta > 0$ là số của tính ổn định ứng với $\varepsilon$. Với mỗi $x$ có $|x| \le r$ có một $t_x$ sao cho $|\varphi_{t_x}(x)| < \delta$. Dòng liên tục (@prop:dep-flow-continuous), nên có một hình cầu mở $N_x$ tâm $x$ sao cho $|\varphi_{t_x}(y)| < \delta$ với $y \in N_x$. Theo tính chất dòng và tính ổn định, $|\varphi_t(y)| < \varepsilon$ với $y \in N_x$ và $t \ge t_x$. Hữu hạn hình cầu $N_x$ phủ hình cầu compact $\overline{B}_r$, và $T$ là số lớn nhất trong các $t_x$ của chúng.

*Một cận không nhất thiết liên tục.* Với $r \ge 0$ và $t \ge 0$ đặt
$$ m(r, t) = \sup \{ |\varphi_s(x)| : |x| \le r , \ s \ge t \} . $$
Số này hữu hạn: với $s \ge T$, trong đó $T$ lấy từ khẳng định ứng với $\varepsilon = 1$, các giá trị đều $< 1$, và trên $[0, T] \times \overline{B}_r$ dòng liên tục trên một tập compact. Hàm $m$ không giảm theo $r$ và không tăng theo $t$. Theo khẳng định, $m(r, t) \to 0$ khi $t \to \infty$. Theo tính ổn định, $m(r, 0) \le \varepsilon$ khi $r < \delta(\varepsilon)$, nên $m(r, 0) \to 0$ khi $r \to 0$. Và $|\varphi_t(x)| \le m(|x|, t)$.

*Làm trơn theo $t$.* Đặt $m(r, s) = m(r, 0)$ với $s < 0$, và
$$ g(r, t) = \int_{t-1}^{t} m(r, s) \, ds . $$
Hàm dưới dấu tích phân đơn điệu theo $s$, nên tích phân tồn tại. Vì $m(r, s) \ge m(r, t)$ với $s \le t$, ta được $g(r, t) \ge m(r, t)$. Ngoài ra $g(r, t) \le m(r, t - 1)$, nên $g(r, t) \to 0$ khi $t \to \infty$. Hàm $g$ không tăng theo $t$, không giảm theo $r$, và $|g(r, t) - g(r, t')| \le 2 m(r, 0) |t - t'|$.

*Làm trơn theo $r$.* Với $r > 0$ đặt
$$ h(r, t) = \frac1r \int_r^{2r} g(\sigma, t) \, d\sigma = \int_1^2 g(r\lambda, t) \, d\lambda , $$
và $h(0, t) = 0$. Vì $g$ không giảm theo $\sigma$, ta được $g(r, t) \le h(r, t) \le g(2r, t)$. Vậy $h \ge m$, $h$ không giảm theo $r$, không tăng theo $t$, $h(r, t) \le m(2r, t - 1) \to 0$ khi $t \to \infty$, và $h(r, t) \le m(2r, 0) \to 0$ khi $r \to 0$, đều theo $t$. Đặt $G(\varrho, t) = \int_0^\varrho g(\sigma, t) \, d\sigma$. Với $\varrho, \varrho' \le R$,
$$ |G(\varrho, t) - G(\varrho', t')| \le m(R, 0) |\varrho - \varrho'| + 2 R \, m(R, 0) |t - t'| , $$
nên $G$ liên tục. Do đó $h(r, t) = (G(2r, t) - G(r, t)) / r$ liên tục với $r > 0$, và liên tục tại $r = 0$ nhờ cận đều.

*Hàm $\beta$.* Đặt $\beta(r, t) = h(r, t) + r e^{-t}$. Hàm này liên tục, và $\beta(0, t) = 0$. Nó tăng ngặt theo $r$, vì $h$ không giảm theo $r$ và $r e^{-t}$ tăng. Với mỗi $r$ nó không tăng theo $t$, và nó dần tới $0$. Vậy $\beta$ thuộc lớp $\mathcal{KL}$, và $|\varphi_t(x)| \le m(|x|, t) \le \beta(|x|, t)$.
:::

Bước “tính hút đều” là chỗ tính compact xuất hiện. Nếu không có nó, các điểm xuất phát gần biên của một hình cầu lớn có thể cần những khoảng thời gian ngày càng dài.

## Bổ đề Barbalat

Với một hệ phụ thuộc vào thời gian mà không có chu kỳ, ta không dùng được nguyên lý LaSalle. Một bổ đề của Barbalat thường thay thế nó. Ta gọi đó là **bổ đề Barbalat**.

::: lemma lem:lyct-barbalat (Bổ đề Barbalat) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $g \colon [0, \infty) \to \mathbb{R}$ liên tục đều, và cho $\int_0^t g(s) \, ds$ có một giới hạn hữu hạn khi $t \to \infty$. Khi đó $g(t) \to 0$ khi $t \to \infty$.
:::

::: proof
Giả sử không phải vậy. Khi đó có một $\varepsilon > 0$ và các thời điểm $t_k \to \infty$ sao cho $|g(t_k)| \ge \varepsilon$. Theo tính liên tục đều có một $\delta > 0$ sao cho $|g(s) - g(t)| < \varepsilon / 2$ với $|s - t| \le \delta$. Trên $[t_k, t_k + \delta]$ hàm $g$ cùng dấu với $g(t_k)$ và $|g| > \varepsilon / 2$, nên
$$ \Big| \int_{t_k}^{t_k + \delta} g(s) \, ds \Big| \ge \frac{\varepsilon \delta}{2} . $$
Nhưng tích phân ở vế trái là hiệu của các giá trị của $\int_0^t g$ tại $t_k + \delta$ và tại $t_k$. Cả hai giá trị đều dần tới cùng một giới hạn, nên hiệu dần tới $0$. Đây là một mâu thuẫn.
:::

::: example ex:lyct-adaptive
Một độ lợi hằng chưa biết $\theta$ nhân với một tín hiệu liên tục, bị chặn, đã biết $\zeta(t)$. Một luật điều khiển thích nghi đơn giản dẫn tới các phương trình sai số
$$ e' = -e + \tilde\theta \, \zeta(t) , \qquad \tilde\theta' = -e \, \zeta(t) , $$
trong đó $e$ là sai số của đầu ra và $\tilde\theta$ là sai số của ước lượng của $\theta$. Đặt $V = \frac12 (e^2 + \tilde\theta^2)$. Khi đó $V' = -e^2 + e \tilde\theta \zeta - \tilde\theta e \zeta = -e^2 \le 0$. Vậy $V$ không tăng, $e$ và $\tilde\theta$ vẫn bị chặn, và nghiệm của hệ tuyến tính này tồn tại với mọi $t \ge 0$. Ngoài ra $\int_0^t e^2 = V(0) - V(t) \le V(0)$, nên tích phân này có một giới hạn hữu hạn. Hàm $g = e^2$ có đạo hàm $2e(-e + \tilde\theta \zeta)$, đạo hàm này bị chặn, nên $g$ liên tục đều. Theo @lem:lyct-barbalat, $e(t) \to 0$. Sai số của ước lượng không nhất thiết dần tới $0$: với $\zeta = 0$ nó không đổi.
:::

Giả thiết liên tục đều là cần thiết. Đặt $g(t) = \sin(t^2)$. Phép đổi biến $u = t^2$ cho $\int_1^X \sin(t^2) \, dt = \int_1^{X^2} \sin u / (2 \sqrt u) \, du$, và một phép tích phân từng phần cho
$$ \int_1^{Y} \frac{\sin u}{2 \sqrt u} \, du = \frac{\cos 1}{2} - \frac{\cos Y}{2 \sqrt Y} - \int_1^Y \frac{\cos u}{4 u^{3/2}} \, du . $$
Tích phân cuối cùng hội tụ tuyệt đối, nên $\int_0^t g$ có một giới hạn hữu hạn. Nhưng $g(\sqrt{2\pi k + \pi/2}) = 1$ với mỗi $k$, nên $g(t) \not\to 0$. Ở đây $g$ không liên tục đều: các điểm $\sqrt{2\pi k + \pi/2}$ và $\sqrt{2\pi k + 3\pi/2}$ tới gần nhau hơn mọi $\delta$, trong khi $g$ nhận các giá trị $1$ và $-1$ tại đó.

::: check chk:lyct-global
1. Hàm $V = x_1^2 + x_2^2 / (1 + x_2^2)$ có không bị chặn theo bán kính không? Tìm tập $\Omega_1$.
2. Dùng phần 2 của @thm:lyct-global cho $x_1' = x_2$, $x_2' = -x_1 - x_2^3$ với $V = \frac12 (x_1^2 + x_2^2)$.
3. Với $x' = -x^3$ nghiệm là $\varphi_t(x) = x / \sqrt{1 + 2x^2 t}$. Chỉ ra rằng $\beta(r, t) = r / \sqrt{1 + 2 r^2 t}$ thuộc lớp $\mathcal{KL}$.
4. Hàm $g(t) = 1/(1 + t)$ liên tục đều và dần tới $0$, nhưng $\int_0^t g$ không có giới hạn hữu hạn. Điều này có mâu thuẫn với @lem:lyct-barbalat không?
:::
