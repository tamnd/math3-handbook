---
title: Tính ổn định từ đầu vào tới trạng thái
source: content/C24-control-theory/05-lyapunov-control/04-lyct-iss.md
source_hash: "079ce622"
translator: agent
reviewed_by: ""
---

Thanh của Mục 5.1 gặp gió, và động cơ mắc sai số. Những thứ này đi vào mô hình như một đầu vào mà không ai chọn. Hãy so sánh hai hệ vô hướng. Với $x' = -x + u$ và một đầu vào liên tục $u$, công thức biến thiên hằng số cho $|x(t)| \le e^{-t} |x(0)| + \max_{0 \le s \le t} |u(s)|$, nên một đầu vào nhỏ cho một trạng thái nhỏ. Với $x' = -x + xu$ đầu vào $u = 2$ cho $x' = x$, và trạng thái tăng không bị chặn. Cả hai hệ đều ổn định tiệm cận toàn cục với $u = 0$. Mục này đặt tên cho tính chất mà hệ thứ nhất có và hệ thứ hai không có, và đưa ra một tiêu chuẩn Lyapunov cho tính chất đó.

## Định nghĩa

Trong mục này $x' = f(x, u)$ là một [[control-system|hệ điều khiển]] theo nghĩa của @def:fbck-control-system, với $X = \mathbb{R}^n$, $U = \mathbb{R}^m$ và $f(0, 0) = 0$. Vậy $f$ liên tục trên $\mathbb{R}^n \times \mathbb{R}^m$, và đạo hàm $D_x f$ của nó theo $x$ cũng vậy. Các điều khiển là các [[admissible-control|điều khiển chấp nhận được]] trên $[0, \infty)$ như trong @def:fbck-admissible, và các nghiệm là các [[caratheodory-solution|nghiệm Carathéodory]] như trong @def:fbck-solution. Với một $u$ chấp nhận được và $t > 0$ ta viết
$$ \lVert u \rVert_t = \operatorname{ess\,sup}_{[0, t]} |u| , \qquad \lVert u \rVert_0 = 0 . $$
Việc thay đổi $u$ trên một tập có độ đo không sẽ không làm thay đổi các nghiệm, cũng không làm thay đổi $\lVert u \rVert_t$.

::: definition def:lyct-iss (Tính ổn định từ đầu vào tới trạng thái) {lean="none: một định nghĩa bằng lời; chưa có kế hoạch gắn với Lean"}
Hệ $x' = f(x, u)$ **ổn định từ đầu vào tới trạng thái** nếu có một hàm $\beta$ thuộc lớp $\mathcal{KL}$ và một hàm $\gamma$ thuộc lớp $\mathcal{K}$ có tính chất sau. Với mỗi $x^0 \in \mathbb{R}^n$ và mỗi điều khiển chấp nhận được $u$ trên $[0, \infty)$, nghiệm cực đại với $x(0) = x^0$ xác định trên toàn bộ $[0, \infty)$, và
$$ |x(t)| \le \beta(|x^0|, t) + \gamma(\lVert u \rVert_t) \qquad (t \ge 0) . $$ {#eq:lyct-iss}
:::

Tên gọi này thường được viết tắt là ISS. Với $u = 0$ cận này là @eq:lyct-kl cho trường $f(\cdot, 0)$, trường này thuộc lớp $C^1$. Vậy theo @thm:lyct-kl một hệ ổn định từ đầu vào tới trạng thái có gốc tọa độ ổn định tiệm cận toàn cục khi $u = 0$. Nếu $u$ bị chặn, thì @eq:lyct-iss cho $|x(t)| \le \beta(|x^0|, t) + \gamma(\lVert u \rVert_\infty)$ với mọi $t$, với $\lVert u \rVert_\infty = \operatorname{ess\,sup}_{[0, \infty)} |u|$. Vậy mỗi nghiệm bị chặn, và về lâu dài khoảng cách từ nó tới $0$ không quá $\gamma(\lVert u \rVert_\infty)$.

## Hai bổ đề về các hàm so sánh

Tiêu chuẩn dưới đây làm việc với các giá trị $v(t) = V(x(t))$ của một hàm Lyapunov. Hai bổ đề biến các cận cho $v$ thành các cận cho $|x|$.

::: lemma lem:lyct-sandwich (Các cận bằng các hàm của chuẩn) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $V \colon \mathbb{R}^n \to \mathbb{R}$ liên tục và không bị chặn theo bán kính, với $V(0) = 0$ và $V(x) > 0$ với $x \ne 0$. Khi đó có các hàm $\alpha_1$ và $\alpha_2$ thuộc lớp $\mathcal{K}_\infty$ sao cho
$$ \alpha_1(|x|) \le V(x) \le \alpha_2(|x|) \qquad (x \in \mathbb{R}^n) . $$ {#eq:lyct-sandwich}
:::

::: proof
*Cận trên.* Với $r \ge 0$ gọi $\psi_2(r)$ là giá trị lớn nhất của $V$ trên hình cầu đóng $\overline{B}_r$. Hàm này không giảm, và $\psi_2(0) = 0$. Nó liên tục. Thật vậy, cho $0 \le r < r' \le R$. Với $|x| \le r'$ điểm $y = (r/r') x$ có $|y| \le r$ và $|x - y| \le r' - r$. Hàm $V$ liên tục đều trên $\overline{B}_R$, nên $0 \le \psi_2(r') - \psi_2(r)$ nhỏ khi $r' - r$ nhỏ. Đặt $\alpha_2(r) = \psi_2(r) + r$. Hàm này liên tục và tăng ngặt, với $\alpha_2(0) = 0$ và $\alpha_2(r) \ge r$. Vậy $\alpha_2$ thuộc lớp $\mathcal{K}_\infty$, và $V(x) \le \psi_2(|x|) \le \alpha_2(|x|)$.

*Cận dưới.* Với $r \ge 0$ gọi $\psi(r)$ là cận dưới đúng của $V$ trên tập $|x| \ge r$. Hàm này không giảm, và $\psi(r) \le V(x)$ với $|x| \ge r$, nên $\psi(|x|) \le V(x)$. Ngoài ra $\psi(r) \le V(r e_1) \to 0$ khi $r \to 0$, và $\psi(r) \to \infty$ khi $r \to \infty$, vì $V$ không bị chặn theo bán kính. Cho $r > 0$. Chọn $R > r$ sao cho $V(x) > 1$ với $|x| > R$. Trên tập compact $r \le |x| \le R$ hàm $V$ có một giá trị nhỏ nhất dương $p$, nên $\psi(r) \ge \min(1, p) > 0$. Bây giờ đặt $\alpha_1(0) = 0$ và
$$ \alpha_1(r) = \frac{r}{1 + r} \cdot \frac1r \int_0^r \psi(s) \, ds \qquad (r > 0) . $$
Một hàm đơn điệu khả tích trên các khoảng bị chặn, nên tích phân tồn tại và liên tục theo $r$. Giá trị trung bình $m(r) = \frac1r \int_0^r \psi$ của một hàm không giảm thì không giảm, nó dương với $r > 0$, và $m(r) \le \psi(r)$. Ngoài ra $m(r) \ge \frac1r \int_{r/2}^r \psi \ge \frac12 \psi(r/2)$, nên $m(r) \to \infty$, và $m(r) \to 0$ khi $r \to 0$. Thừa số $r/(1 + r)$ dương, tăng ngặt và dần tới $1$. Vậy $\alpha_1$ liên tục và tăng ngặt, với $\alpha_1(r) \to \infty$. Nó thuộc lớp $\mathcal{K}_\infty$, và $\alpha_1(|x|) \le m(|x|) \le \psi(|x|) \le V(x)$.
:::

::: lemma lem:lyct-comparison-ode (Một phép so sánh vô hướng) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $\alpha_3$ thuộc lớp $\mathcal{K}$. Có một $\sigma$ thuộc lớp $\mathcal{KL}$ có tính chất sau. Cho $0 < T \le \infty$, và cho $y \colon [0, T) \to [0, \infty)$ liên tục tuyệt đối trên mỗi khoảng compact, với $y'(t) \le -\alpha_3(y(t))$ với hầu hết mọi $t$. Khi đó $y(t) \le \sigma(y(0), t)$ với mọi $t \in [0, T)$.
:::

::: proof
Với $y > 0$ đặt $H(y) = \int_y^1 ds / \alpha_3(s)$. Hàm dưới dấu tích phân liên tục và dương trên $(0, \infty)$, nên $H$ thuộc lớp $C^1$ ở đó và giảm ngặt, với $H' = -1/\alpha_3$. Gọi $\Lambda \in (0, \infty]$ là giới hạn của $H(y)$ khi $y \to 0$. Ảnh của $H$ là một khoảng mở $(-\Lambda', \Lambda)$, và hàm ngược $H^{-1}$ trên khoảng đó liên tục và giảm ngặt, với $H^{-1}(s) \to 0$ khi $s \to \Lambda$. Đặt $\sigma_0(r, t) = H^{-1}(H(r) + t)$ nếu $r > 0$ và $H(r) + t < \Lambda$, và $\sigma_0(r, t) = 0$ trong các trường hợp còn lại. Sau đó đặt $\sigma(r, t) = \sigma_0(r, t) + r e^{-t}$.

Ta kiểm tra rằng $\sigma$ thuộc lớp $\mathcal{KL}$. Hàm $\sigma_0$ liên tục ở nơi $H(r) + t < \Lambda$, và nó dần tới $0$ ở biên của tập này, nên nó liên tục trên $[0, \infty)^2$. Ở đây $r \to 0$ là một phần của biên, vì $H(r) \to \Lambda$. Với $t$ cố định, $H(r) + t$ giảm theo $r$, nên $\sigma_0$ không giảm theo $r$, và số hạng $r e^{-t}$ làm cho $\sigma(\cdot, t)$ tăng ngặt. Với $r > 0$ cố định, $\sigma_0(r, t)$ không tăng theo $t$, và nó dần tới $0$: hoặc $H(r) + t$ tới $\Lambda < \infty$, hoặc $H(r) + t \to \infty = \Lambda$ và $H^{-1}$ dần tới $0$.

Bây giờ cho $y$ như trong bổ đề. Vì $y' \le 0$ hầu khắp nơi và $y$ liên tục tuyệt đối, $y$ không tăng. Nếu $y(0) = 0$, thì $y \equiv 0$. Cho $y(0) > 0$, và gọi $\tau$ là không điểm đầu tiên của $y$, hoặc $\tau = T$ nếu không có không điểm nào. Với $t \ge \tau$ ta có $y(t) = 0 \le \sigma(y(0), t)$. Cho $0 \le t < \tau$. Trên $[0, t]$ các giá trị của $y$ nằm trong $[y(t), y(0)]$, nơi $H$ là Lipschitz. Vậy $z = H \circ y$ liên tục tuyệt đối trên $[0, t]$, và $z' = -y'/\alpha_3(y) \ge 1$ hầu khắp nơi. Do đó $H(y(t)) \ge H(y(0)) + t$. Vì $H(y(t)) < \Lambda$, định nghĩa của $\sigma_0$ áp dụng được, và $y(t) \le H^{-1}(H(y(0)) + t) \le \sigma(y(0), t)$, vì $H^{-1}$ giảm.
:::

## Một tiêu chuẩn Lyapunov

::: theorem thm:lyct-iss (Một tiêu chuẩn Lyapunov cho tính ổn định từ đầu vào tới trạng thái) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $x' = f(x, u)$ như trên. Cho $V \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^1$ và không bị chặn theo bán kính, với $V(0) = 0$ và $V(x) > 0$ với $x \ne 0$. Cho $\chi$ và $\alpha$ thuộc lớp $\mathcal{K}$, và giả sử với mọi $x \in \mathbb{R}^n$ và $u \in \mathbb{R}^m$
$$ |x| \ge \chi(|u|) \quad \Longrightarrow \quad \nabla V(x) \cdot f(x, u) \le -\alpha(|x|) . $$ {#eq:lyct-iss-lyapunov}
Khi đó hệ ổn định từ đầu vào tới trạng thái.
:::

Một hàm $V$ như vậy là một *hàm Lyapunov ISS*. Bên ngoài hình cầu bán kính $\chi(|u|)$ hàm $V$ giảm, bất kể đầu vào làm gì.

Chứng minh có bốn bước. Dọc theo một nghiệm, $v = V(x)$ liên tục tuyệt đối, và nó giảm với tốc độ ít nhất là $\alpha_3(v)$ chừng nào $v$ còn ở trên mức $\alpha_2(\chi(\lVert u \rVert_t))$. Vậy một khi $v$ không quá một số $a$ không thấp hơn mức này, $v$ sẽ mãi không quá $a$. Điều này giữ nghiệm trong một tập compact, nên nghiệm tồn tại với mọi thời gian. Trước khi $v$ tới mức đó, @lem:lyct-comparison-ode chặn $v$. Sau đó, $v$ không vượt qua mức đó nữa, và $\alpha_1^{-1}$ biến hai cận thành $\beta$ và $\gamma$.

::: proof
Cho $\alpha_1$ và $\alpha_2$ như trong @lem:lyct-sandwich, và gọi $\sigma$ là hàm của @lem:lyct-comparison-ode ứng với $\alpha_3 = \alpha \circ \alpha_2^{-1}$, hàm này thuộc lớp $\mathcal{K}$. Cố định $x^0$ và một $u$ chấp nhận được, và gọi $x$ là nghiệm cực đại với $x(0) = x^0$, trên $[0, T)$. Đặt $v(t) = V(x(t))$.

*Đạo hàm của $v$.* Trên một khoảng compact $[0, s] \subseteq [0, T)$ các giá trị của $x$ nằm trong một hình cầu đóng, nơi $V$ là Lipschitz, vì nó thuộc lớp $C^1$. Vậy $v$ liên tục tuyệt đối trên $[0, s]$. Tại mỗi $t$ mà $x$ khả vi với $x'(t) = f(x(t), u(t))$, quy tắc dây chuyền cho $v'(t) = \nabla V(x(t)) \cdot f(x(t), u(t))$. Điều này đúng với hầu hết mọi $t$.

*Một cận một phía.* Cho $0 < t_1 < T$, đặt $c = \lVert u \rVert_{t_1}$ và $b = \alpha_2(\chi(c))$. Khi đó $|u(t)| \le c$ với hầu hết mọi $t \in [0, t_1]$. Cho $t$ là một thời điểm như vậy, tại đó $v'(t)$ cũng như trên, và cho $v(t) > b$. Khi đó $\alpha_2(|x(t)|) \ge v(t) > \alpha_2(\chi(c))$, nên $|x(t)| > \chi(c) \ge \chi(|u(t)|)$. Theo @eq:lyct-iss-lyapunov và $|x(t)| \ge \alpha_2^{-1}(v(t))$,
$$ v'(t) \le -\alpha(|x(t)|) \le -\alpha_3(v(t)) \le 0 . $$ {#eq:lyct-iss-decrease}

*Tập bẫy.* Cho $a \ge b$, và cho $v(s_1) \le a$ với một $s_1 \in [0, t_1]$ nào đó. Ta khẳng định rằng $v \le a$ trên $[s_1, t_1]$. Giả sử $v(s) > a$ với một $s \in (s_1, t_1]$ nào đó, và gọi $s_0$ là thời điểm cuối cùng trong $[s_1, s]$ có $v(s_0) \le a$. Khi đó $v(s_0) = a$ theo tính liên tục, và $v > a \ge b$ trên $(s_0, s]$. Theo @eq:lyct-iss-decrease, $v' \le 0$ hầu khắp nơi trên $(s_0, s]$, nên $v(s) - v(s_0) = \int_{s_0}^s v' \le 0$. Điều này mâu thuẫn với $v(s) > a$.

*Sự tồn tại với mọi thời gian.* Giả sử $T < \infty$. Với hầu hết mọi $t$ trong $[0, T]$ ta có $|u(t)| \le c^* = \lVert u \rVert_T$. Tập bẫy với $s_1 = 0$ và $a = \max(v(0), \alpha_2(\chi(c^*)))$ cho $v(t) \le a$ với mỗi $t_1 < T$ và mỗi $t \le t_1$. Vậy $x(t)$ nằm trong tập compact $\Omega_a$ của @eq:lyct-sublevel với mọi $t < T$. Điều này mâu thuẫn với phần 3 của @thm:fbck-caratheodory. Do đó $T = \infty$.

*Cận.* Cố định $t_1 > 0$, với $c$ và $b$ như trên. Gọi $\tau$ là thời điểm đầu tiên trong $[0, t_1]$ có $v(\tau) \le b$, hoặc $\tau = t_1$ nếu không có thời điểm nào như vậy. Trên $[0, \tau)$ ta có $v > b$, nên @eq:lyct-iss-decrease và @lem:lyct-comparison-ode trên $[0, \tau)$ cho $v(t) \le \sigma(v(0), t)$ ở đó. Nếu $v(\tau) \le b$, thì tập bẫy với $s_1 = \tau$ và $a = b$ cho $v(t_1) \le b$. Nếu không thì $\tau = t_1$, và theo tính liên tục $v(t_1) \le \sigma(v(0), t_1)$. Trong cả hai trường hợp
$$ v(t_1) \le \sigma(\alpha_2(|x^0|), t_1) + \alpha_2(\chi(c)) , $$
vì $\sigma$ tăng theo biến thứ nhất và $v(0) \le \alpha_2(|x^0|)$. Với một hàm $\rho$ thuộc lớp $\mathcal{K}$ và $p, q \ge 0$ ta có $\rho(p + q) \le \rho(2 \max(p, q)) \le \rho(2p) + \rho(2q)$. Với $\rho = \alpha_1^{-1}$ và $|x(t_1)| \le \alpha_1^{-1}(v(t_1))$ điều này cho @eq:lyct-iss tại $t = t_1$ với
$$ \beta(r, t) = \alpha_1^{-1}\big( 2 \sigma(\alpha_2(r), t) \big) , \qquad \gamma(s) = \alpha_1^{-1}\big( 2 \alpha_2(\chi(s)) \big) . $$
Ở đây $\beta$ thuộc lớp $\mathcal{KL}$ và $\gamma$ thuộc lớp $\mathcal{K}$, vì $\alpha_1^{-1}$ và $\alpha_2$ thuộc lớp $\mathcal{K}_\infty$. Tại $t = 0$ cận @eq:lyct-iss cũng đúng, vì $\beta(r, 0) \ge r$. Thật vậy, @lem:lyct-comparison-ode tại $t = 0$ cho $\sigma(p, 0) \ge p$, và $\alpha_1(r) \le \alpha_2(r)$, nên $\beta(r, 0) \ge \alpha_1^{-1}(\alpha_2(r)) \ge r$.
:::

::: example ex:lyct-iss-cubic (Một sự suy giảm bậc ba có đầu vào)
Lấy $x' = -x^3 + u$ trên $\mathbb{R}$ và $V = \frac12 x^2$. Khi đó $\nabla V \cdot f = -x^4 + xu \le -x^4 + |x| |u|$. Nếu $|x| \ge (2|u|)^{1/3}$, thì $|u| \le \frac12 |x|^3$, nên $|x| |u| \le \frac12 x^4$ và $\nabla V \cdot f \le -\frac12 x^4$. Vậy @eq:lyct-iss-lyapunov đúng với $\chi(s) = (2s)^{1/3}$ và $\alpha(r) = \frac12 r^4$, và hệ ổn định từ đầu vào tới trạng thái.

Chứng minh cho các hàm tường minh. Ở đây ta có thể lấy $\alpha_1 = \alpha_2 = \frac12 r^2$, nên $\alpha_3(y) = \alpha(\sqrt{2y}) = 2y^2$. Khi đó $H(y) = \frac1{2y} - \frac12$ và $\Lambda = \infty$, nên $\sigma_0(r, t) = r / (1 + 2rt)$, và ta có thể dùng $\sigma_0$ thay cho $\sigma$ trong cận. Điều này cho
$$ \beta(r, t) = \frac{\sqrt 2 \, r}{\sqrt{1 + r^2 t}} , \qquad \gamma(s) = \sqrt 2 \, (2s)^{1/3} = 2^{5/6} s^{1/3} \approx 1.782 \, s^{1/3} . $$
Với $u = 0$ nghiệm thật là $x^0 / \sqrt{1 + 2 (x^0)^2 t}$, nghiệm này nhỏ hơn $\beta(|x^0|, t)$. Hằng số $1.782$ không phải tốt nhất có thể: một đầu vào hằng $u = s$ có điểm cân bằng $s^{1/3}$, nên về lâu dài không có $\gamma$ nào nhỏ hơn $s^{1/3}$.
:::

@fig:lyct-iss cho thấy một nghiệm của hệ này với một đầu vào được bật rồi tắt.

::: figure fig:lyct-iss {fig=c24-lyct-iss width=0.9}
Hệ $x' = -x^3 + u$ từ $x(0) = 2$, với $u = 0.5$ khi $3 \le t \le 6$ và $u = 0$ trong các trường hợp còn lại. Trạng thái (nét liền) luôn nằm dưới cận $\beta(2, t) + \gamma(\lVert u \rVert_t)$ của @ex:lyct-iss-cubic (nét đứt). Đầu vào được vẽ bằng nét chấm. Sau khi đầu vào dừng, trạng thái trở về $0$, nhưng cận dùng đầu vào lớn nhất cho tới lúc đó và vẫn ở trên cao.
:::

## Định lý đảo, và các hệ tuyến tính

Sontag và Wang đã chứng minh định lý đảo của @thm:lyct-iss. Mỗi hệ ổn định từ đầu vào tới trạng thái có một hàm Lyapunov ISS trơn, dưới dạng $\nabla V(x) \cdot f(x, u) \le -\alpha(|x|) + \gamma(|u|)$ với mọi $x$ và $u$, với $\alpha$ và $\gamma$ thuộc lớp $\mathcal{K}_\infty$ [@sontag2008, Theorem 3.4, p. 179]. Bài tổng quan làm việc với $f$ Lipschitz địa phương và với các đầu vào đo được, bị chặn trên mỗi khoảng bị chặn, bên ngoài một tập có độ đo không [@sontag2008, Section 2.3, p. 166]. Ta không chứng minh định lý đảo. Một cận dạng này cho @eq:lyct-iss-lyapunov: nếu $|x| \ge \alpha^{-1}(2 \gamma(|u|))$, thì $\gamma(|u|) \le \frac12 \alpha(|x|)$, và $\nabla V \cdot f \le -\frac12 \alpha(|x|)$.

Với các hệ tuyến tính không có gì phải kiểm tra ngoài ma trận.

::: proposition prop:lyct-iss-linear (Các hệ tuyến tính) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $A \in \mathbb{R}^{n \times n}$ và $B \in \mathbb{R}^{n \times m}$. Hệ $x' = Ax + Bu$ ổn định từ đầu vào tới trạng thái khi và chỉ khi $A$ là một [[hurwitz-matrix|ma trận Hurwitz]].
:::

::: proof
*Nếu $A$ là một ma trận Hurwitz.* Như trong chứng minh của @thm:lyap-equation, chọn $a > 0$ nhỏ hơn khoảng cách từ các trị riêng tới trục ảo. Ma trận $A + aI$ có các trị riêng nằm trong nửa mặt phẳng trái mở, nên $e^{t(A + aI)} \to 0$ theo @cor:jor-stability, và nó bị chặn trên $[0, \infty)$, bởi $M \ge 1$. Theo @lem:lsys-exp-commute, $\lVert e^{tA} \rVert \le M e^{-at}$ với $t \ge 0$. Hàm $e^{(t - s)A}$ là nghiệm của $\partial_t \Phi = A \Phi$ với giá trị $I$ tại $t = s$, nên nó là ma trận nghiệm chính của @prop:fbck-linear ứng với ma trận hằng $A$. Mệnh đề đó, với $b(t) = Bu(t)$, cho một nghiệm trên toàn bộ $[0, \infty)$, và @eq:fbck-variation cho
$$ x(t) = e^{tA} x^0 + \int_0^t e^{(t - s)A} B u(s) \, ds . $$
Với hầu hết mọi $s \in [0, t]$ ta có $|Bu(s)| \le \lVert B \rVert \lVert u \rVert_t$. Vậy
$$ |x(t)| \le M e^{-at} |x^0| + \int_0^t M e^{-a(t - s)} \lVert B \rVert \lVert u \rVert_t \, ds \le M e^{-at} |x^0| + \frac{M \lVert B \rVert}{a} \lVert u \rVert_t . $$
Đây là @eq:lyct-iss với $\beta(r, t) = M e^{-at} r$ và $\gamma(s) = (1 + M \lVert B \rVert / a) s$. Số hạng $1$ làm cho $\gamma$ tăng ngặt cả khi $B = 0$.

*Nếu hệ ổn định từ đầu vào tới trạng thái.* Lấy $u = 0$. Khi đó $|e^{tA} x^0| \le \beta(|x^0|, t) \to 0$ với mỗi $x^0$ thực. Cho $\lambda$ là một trị riêng của $A$ với một vectơ riêng $w = p + iq$, trong đó $p$ và $q$ thực. Khi đó $e^{tA} w = e^{\lambda t} w$, và
$$ e^{\operatorname{Re} \lambda \, t} |w| = |e^{tA} w| \le |e^{tA} p| + |e^{tA} q| \to 0 . $$
Vậy $\operatorname{Re} \lambda < 0$, và $A$ là một ma trận Hurwitz.
:::

Hệ $x' = -x + xu$ ở phần mở đầu không tuyến tính, và mệnh đề không áp dụng được. Hệ này không ổn định từ đầu vào tới trạng thái. Với $u = 0$ gốc tọa độ ổn định tiệm cận toàn cục, với $V = \frac12 x^2$ và $\dot V = -x^2$. Nhưng đầu vào hằng $u = 2$ cho $x(t) = x^0 e^t$. Một ước lượng @eq:lyct-iss sẽ cho $|x(t)| \le \beta(|x^0|, 0) + \gamma(2)$ với mọi $t$, điều này sai với mỗi $x^0 \ne 0$. Vậy theo @thm:lyct-iss không có hàm $V$ nào thỏa @eq:lyct-iss-lyapunov cho hệ này.

## Các hệ nối tầng

Tính ổn định từ đầu vào tới trạng thái được tạo ra cho các phép nối. Nếu đầu vào của một hệ là trạng thái của một hệ khác, thì cả hai hệ cùng nhau ổn định.

::: theorem thm:lyct-cascade (Các hệ nối tầng) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $f \colon \mathbb{R}^n \times \mathbb{R}^p \to \mathbb{R}^n$ thuộc lớp $C^1$ với $f(0, 0) = 0$, và cho $x' = f(x, z)$ ổn định từ đầu vào tới trạng thái, với đầu vào $z$. Cho $g \colon \mathbb{R}^p \to \mathbb{R}^p$ là Lipschitz địa phương với $g(0) = 0$, và cho gốc tọa độ ổn định tiệm cận toàn cục đối với $z' = g(z)$. Khi đó $(0, 0)$ ổn định tiệm cận toàn cục đối với
$$ x' = f(x, z) , \qquad z' = g(z) . $$ {#eq:lyct-cascade}
:::

::: proof
Trường $(f, g)$ của @eq:lyct-cascade là Lipschitz địa phương. Gọi $\beta_x$ và $\gamma$ là các hàm của @def:lyct-iss cho hệ thứ nhất, và gọi $\beta_z$ là hàm của @thm:lyct-kl cho $z' = g(z)$. Cố định một điểm xuất phát $(x^0, z^0)$. Nghiệm $z(t)$ với $z(0) = z^0$ tồn tại với mọi $t \ge 0$, với $|z(t)| \le \beta_z(|z^0|, t)$. Nó liên tục, nên nó là một điều khiển chấp nhận được trên $[0, \infty)$. Theo @def:lyct-iss nghiệm $x$ của $x' = f(x, z(t))$ với $x(0) = x^0$ tồn tại trên $[0, \infty)$. Hàm dưới dấu tích phân $f(x(t), z(t))$ của nó liên tục, nên $x$ thuộc lớp $C^1$ theo @eq:fbck-integral-form. Vậy $(x, z)$ là nghiệm của @eq:lyct-cascade từ $(x^0, z^0)$, theo tính duy nhất. Vì $\lVert z \rVert_t \le \beta_z(|z^0|, 0)$,
$$ |x(t)| \le \beta_x(|x^0|, t) + \gamma\big( \beta_z(|z^0|, 0) \big) \le R \qquad (t \ge 0) , $$ {#eq:lyct-cascade-bound}
trong đó $R = \beta_x(|x^0|, 0) + \gamma(\beta_z(|z^0|, 0))$.

*Tính ổn định.* Cho $\varepsilon > 0$. Các hàm $\beta_x(\cdot, 0)$, $\beta_z(\cdot, 0)$ và $\gamma$ liên tục và bằng $0$ tại $0$. Vậy có một $\delta > 0$ sao cho $\beta_x(\delta, 0) + \gamma(\beta_z(\delta, 0)) < \varepsilon / 2$ và $\beta_z(\delta, 0) < \varepsilon / 2$. Nếu $|(x^0, z^0)| < \delta$, thì $|x^0|, |z^0| < \delta$, và @eq:lyct-cascade-bound cho $|x(t)| + |z(t)| < \varepsilon$ với mọi $t \ge 0$.

*Tính hút.* Cho $t > 0$ và $s = t/2$. Các hàm $\tilde x(\tau) = x(s + \tau)$ và $\tilde z(\tau) = z(s + \tau)$ thỏa mãn @eq:fbck-integral-form từ $\tau = 0$. Vậy $\tilde x$ là nghiệm từ $x(s)$ ứng với đầu vào $\tilde z$, một lần khởi động lại tại thời điểm $s$. Cận @eq:lyct-iss cho nghiệm đó tại $\tau = s$, với $|x(s)| \le R$ và $|\tilde z(\tau)| \le \beta_z(|z^0|, s)$ với $\tau \ge 0$, cho
$$ |x(t)| \le \beta_x(R, t/2) + \gamma\big( \beta_z(|z^0|, t/2) \big) . $$
Cả hai số hạng đều dần tới $0$ khi $t \to \infty$, và $|z(t)|$ cũng vậy.
:::

Khi không có tính ổn định từ đầu vào tới trạng thái, hệ nối tầng có thể thất bại, kể cả khi mỗi phần tự nó ổn định. Hệ
$$ x' = -x + x^2 z , \qquad z' = -z $$
là @eq:lyap-basin-system của @ex:lyap-basin. Với $z = 0$ phương trình thứ nhất là $x' = -x$, và phương trình thứ hai ổn định. Phương trình thứ nhất không ổn định từ đầu vào tới trạng thái: đầu vào hằng $z = 1$ cho $x' = -x + x^2$, nghiệm của nó từ $x = 2$ bùng nổ tại $t = \ln 2$, như trong Mục 5.2. Hệ nối tầng cũng thất bại. Tích $w = xz$ thỏa mãn
$$ w' = (-x + x^2 z) z - xz = -2w + w^2 . $$
Với $w(0) = w_0 > 2$ nghiệm của nó là $w(t) = 2 w_0 / (w_0 - (w_0 - 2) e^{2t})$, nghiệm này bùng nổ tại $t = \frac12 \ln (w_0 / (w_0 - 2))$. Vì $z(t) = z(0) e^{-t}$ vẫn bị chặn, $x = w/z$ bùng nổ tại cùng thời điểm đó. @ex:lyap-basin tìm được toàn bộ miền hút, $x z < 2$.

::: check chk:lyct-iss
1. Chỉ ra từ công thức biến thiên hằng số rằng $x' = -x + u$ thỏa mãn @eq:lyct-iss với $\beta(r, t) = r e^{-t}$ và $\gamma(s) = s$.
2. Tìm $\chi$ và $\alpha$ cho $x' = -x - x^3 + xu$ với $V = \frac12 x^2$, và kết luận rằng hệ này ổn định từ đầu vào tới trạng thái.
:::
