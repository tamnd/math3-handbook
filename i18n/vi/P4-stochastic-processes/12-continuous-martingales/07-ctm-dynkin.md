---
title: "Công thức Dynkin và tính hồi quy"
source: content/P4-stochastic-processes/12-continuous-martingales/07-ctm-dynkin.md
source_hash: "a9cca030"
translator: agent
reviewed_by: ""
---

Xét một xích thời gian liên tục với ma trận Q ký hiệu là $Q$, và một hàm $f$ bằng $1$ tại một trạng thái và bằng $0$ ở mọi trạng thái khác. Khi đó trung bình của $f(X_t)$ có đạo hàm $\mathbb{E}[(Qf)(X_t)]$. Đây là phương trình tiến của Chương 6. Với chuyển động Brown, toán tử $\frac12 \Delta$ đóng vai trò của $Q$, trong đó $\Delta f = \sum_i \partial_i^2 f$. P6 trình bày lý thuyết tổng quát. Ở đây ta chỉ cần một công thức.

::: theorem thm:ctm-dynkin (Công thức Dynkin) {lean="none: chứng minh cần nửa nhóm nhiệt và martingale trong thời gian liên tục, mà Lean chưa có"}
Cho $f \in C^2(\mathbb{R}^d)$ có giá compact, và cho $B$ xuất phát từ $x$. Khi đó
$$ N_t = f(B_t) - \int_0^t \tfrac12 \Delta f(B_s) \, ds $$ {#eq:ctm-dynkin-martingale}
là một martingale đối với $(\mathcal{F}_t)$. Nếu $\tau$ là một thời điểm dừng đối với $(\mathcal{F}_{t+})$ với $\mathbb{E}_x[\tau] < \infty$, thì **công thức Dynkin** đúng:
$$ \mathbb{E}_x[f(B_\tau)] = f(x) + \mathbb{E}_x \int_0^\tau \tfrac12 \Delta f(B_s) \, ds . $$ {#eq:ctm-dynkin}
:::

::: proof
*Các thời điểm cố định.* Với điểm xuất phát $x$, mật độ của $B_t$ là $p_t(y - x)$ với $p_t(z) = (2 \pi t)^{-d/2} e^{-\lvert z \rvert^2/(2t)}$. Với $t > 0$, nó thỏa mãn phương trình truyền nhiệt:
$$ \partial_t p_t(z) = \Big(\frac{\lvert z \rvert^2}{2 t^2} - \frac{d}{2t}\Big) p_t(z) = \tfrac12 \Delta p_t(z) . $$
Trên $[\varepsilon, T]$ với $\varepsilon > 0$, đạo hàm này bị chặn, và $f$ có giá compact. Vậy ta có thể lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative). Sau đó ta lấy tích phân từng phần hai lần theo mỗi tọa độ, không có số hạng biên nào:
$$ \frac{d}{dt} \mathbb{E}_x[f(B_t)] = \int \tfrac12 \Delta p_t(y - x) \, f(y) \, dy = \int p_t(y - x) \, \tfrac12 \Delta f(y) \, dy = \mathbb{E}_x\big[\tfrac12 \Delta f(B_t)\big] . $$
Lấy tích phân từ $\varepsilon$ đến $t$, rồi cho $\varepsilon \downarrow 0$. Vì $f$ và $\Delta f$ bị chặn và liên tục, và $B_\varepsilon \to x$, định lý hội tụ bị trội cho
$$ \mathbb{E}_x[f(B_t)] = f(x) + \int_0^t \mathbb{E}_x\big[\tfrac12 \Delta f(B_s)\big] \, ds . $$ {#eq:ctm-dynkin-fixed}

*Martingale.* Mỗi biến $N_t$ bị chặn, và quá trình này thích nghi. Cho $s < t$ và $A \in \mathcal{F}_s$. Sau $s$, quỹ đạo là $B_s + W$, trong đó $W$ độc lập với $\mathcal{F}_s$. Theo định lý Fubini và @eq:ctm-dynkin-fixed với điểm xuất phát $B_s$, trung bình của $N_t - N_s = f(B_t) - f(B_s) - \int_s^t \frac12 \Delta f(B_u) \, du$ trên $A$ bằng $0$.

*Dừng.* Theo @cor:ctm-unbounded, $\mathbb{E}_x[N_{\tau \wedge t}] = f(x)$ với mọi $t$. Khi $t \to \infty$, $f(B_{\tau \wedge t}) \to f(B_\tau)$ hầu chắc chắn, và các biến này bị chặn đều. Tích phân không vượt quá $\frac{\tau}{2} \sup \lvert \Delta f \rvert$, một biến có trung bình hữu hạn. Vậy định lý hội tụ bị trội cho @eq:ctm-dynkin.
:::

Nếu $\Delta f = 0$ cho đến thời điểm $\tau$, thì $f(B_\tau)$ có trung bình $f(x)$. Ta dùng điều này giữa hai mặt cầu. Một hàm của $\rho = \lvert y \rvert$ có $\Delta h = h'' + \frac{d-1}{\rho} h'$ với $y \ne 0$, nên các hàm sau có $\Delta h = 0$ ở ngoài $0$:
$$ h(y) = \lvert y \rvert \;\; (d = 1) , \qquad h(y) = \ln \lvert y \rvert \;\; (d = 2) , \qquad h(y) = \lvert y \rvert^{2 - d} \;\; (d \ge 3) . $$ {#eq:ctm-radial}

::: proposition prop:ctm-recurrence (Tính hồi quy và tính tạm thời) {lean="none: chứng minh dựa vào công thức Dynkin, mà Lean chưa có"}
Đặt $S_\rho = \inf\{t \ge 0 : \lvert B_t \rvert = \rho\}$, và cho $0 < r < \lvert x \rvert < R$.

1. Với $h$ từ @eq:ctm-radial, viết như một hàm của $\lvert y \rvert$, ta có $\displaystyle \mathbb{P}_x(S_r < S_R) = \frac{h(R) - h(\lvert x \rvert)}{h(R) - h(r)}$.
2. Cho $d \le 2$. Với mỗi điểm xuất phát, hầu chắc chắn $B$ thăm mỗi tập mở khác rỗng tại những thời điểm lớn tùy ý.
3. Cho $d \ge 2$ và $y \in \mathbb{R}^d$. Với mỗi điểm xuất phát, hầu chắc chắn $B_t \ne y$ với mọi $t > 0$.
4. Cho $d \ge 3$. Với mỗi điểm xuất phát, $\lvert B_t \rvert \to \infty$ hầu chắc chắn.
:::

::: proof
1. Đặt $\tau = S_r \wedge S_R$. Thời điểm này không vượt quá thời điểm mà tọa độ thứ nhất thoát khỏi $(-R, R)$, và thời điểm thoát đó có trung bình hữu hạn theo @prop:brown-exit. Hàm $h$ không xác định tại $0$. Vì thế ta nhân nó với một hàm $C^2$ bằng $1$ khi $r \le \lvert y \rvert \le R$ và bằng $0$ khi $\lvert y \rvert \le \frac r2$ và khi $\lvert y \rvert \ge 2R$. Tích $f$ thuộc $C^2$ và có giá compact, và $\Delta f(B_s) = 0$ với $s \le \tau$. Theo @thm:ctm-dynkin, $h(\lvert x \rvert) = q \, h(r) + (1 - q) \, h(R)$ với $q = \mathbb{P}_x(S_r < S_R)$.
2. Cho $R \to \infty$. Khi đó $h(R) \to \infty$, và $S_R \to \infty$ vì quỹ đạo bị chặn trên các khoảng bị chặn. Vậy $\mathbb{P}_x(S_r < \infty) = 1$ với $\lvert x \rvert > r$. Với $n \in \mathbb{N}$, quỹ đạo sau $n$ là một chuyển động Brown xuất phát từ $B_n$. Vậy hầu chắc chắn nó ở trong hình cầu $\{\lvert y \rvert \le r\}$ tại một thời điểm $t \ge n$ nào đó, và điều này đúng đồng thời với mọi $n$. Điều tương tự đúng với hình cầu có tâm khác. Mỗi tập mở khác rỗng chứa một trong đếm được hình cầu có tâm hữu tỉ và bán kính hữu tỉ.
3. Ta có thể lấy $y = 0$. Trước hết, cho điểm xuất phát là $x \ne 0$ và $d = 2$. Một quỹ đạo thăm $0$ trước $S_R$ phải cắt mỗi mặt cầu bán kính $r < \lvert x \rvert$ trước đó, nên $\mathbb{P}_x(S_0 < S_R) \le \frac{\ln R - \ln \lvert x \rvert}{\ln R - \ln r} \to 0$ khi $r \to 0$. Cho $R \to \infty$, ta được $\mathbb{P}_x(S_0 < \infty) = 0$. Với điểm xuất phát bất kỳ, $B_{1/n} \ne 0$ hầu chắc chắn, nên quỹ đạo sau $\frac1n$ hầu chắc chắn không thăm $0$. Lấy hợp theo $n$. Với $d \ge 3$, xét hai tọa độ đầu tiên.
4. Trong phần 1, cho $R \to \infty$. Ta được $\mathbb{P}_x(S_r < \infty) = (r/\lvert x \rvert)^{d-2}$ với $\lvert x \rvert > r$. Với $R > \max(r, \lvert x \rvert)$, thời điểm $S_R$ hữu hạn, và theo tính Markov mạnh, quỹ đạo sau $S_R$ thăm $\{\lvert y \rvert \le r\}$ với xác suất $(r/R)^{d-2}$. Vậy xác suất để $B$ ở trong hình cầu này tại những thời điểm lớn tùy ý không vượt quá $(r/R)^{d-2}$ với mọi $R$ như thế, do đó nó bằng $0$. Lấy $r = 1, 2, \ldots$.
:::

Trong mặt phẳng, việc quay lại mất nhiều thời gian (@fig:ctm-annulus). Từ khoảng cách $1$, một quỹ đạo đạt tới khoảng cách $\frac{1}{100}$ trước khoảng cách $100$ với xác suất $\frac12$, và trước khoảng cách $10^6$ với xác suất $\frac{6}{8} = \frac34$. Với số chiều $3$, xác suất đầu là $\frac{0.99}{99.99} = 0.0099$. P1 có cùng sự thay đổi giữa số chiều $2$ và số chiều $3$ cho bước ngẫu nhiên đơn giản (@thm:polya-recurrence). Trong mặt phẳng, bước ngẫu nhiên quay lại điểm xuất phát của nó, còn chuyển động Brown chỉ quay lại mỗi lân cận của điểm đó.

::: figure fig:ctm-annulus {fig=p4-ctm-annulus width=1.0 panels=2}
(a) Ba quỹ đạo phẳng mô phỏng từ một điểm ở khoảng cách $1$ tới $0$, cho đến khi thoát khỏi hình vành khăn $\frac12 < \lvert y \rvert < 2$, từ hạt giống numpy $12$. Quỹ đạo đạt tới đường tròn trong trước với xác suất $\frac12$. (b) Xác suất đạt tới khoảng cách $\frac12$ trước khoảng cách $R$, khi xuất phát từ khoảng cách $1$. Với $d = 1$ và $2$, xác suất này tiến tới $1$, và với $d = 2$ thì tiến chậm. Với $d = 3$, nó tiến tới $\frac12$.
:::

::: example ex:ctm-ball (Thời gian thoát trung bình khỏi một hình cầu)
Cho $\lvert x \rvert < R$. Lấy $f(y) = \lvert y \rvert^2$ khi $\lvert y \rvert \le R$, và làm hàm này triệt tiêu dần ở bên ngoài. Trong hình cầu, $\frac12 \Delta f = d$. Vậy $R^2 = \lvert x \rvert^2 + d \, \mathbb{E}_x[S_R]$, và $\mathbb{E}_x[S_R] = \frac{R^2 - \lvert x \rvert^2}{d}$. Với $d = 1$ và $a = b = R$, đây lại là $ab$ nếu điểm xuất phát là $0$.
:::

Trong không gian $3$ chiều, sẽ có lúc quỹ đạo đến một hình cầu lần cuối cùng, nên nó chỉ ở đó trong một khoảng thời gian hữu hạn. Trung bình của khoảng thời gian này có một dạng ngắn gọn.

::: example ex:ctm-occupation (Thời gian ở trong hình cầu đơn vị)
Cho $d = 3$. Với $z \ne 0$, phép đổi biến $u = \lvert z \rvert / \sqrt t$ cho
$$ \int_0^\infty p_t(z) \, dt = \frac{2}{(2 \pi)^{3/2} \lvert z \rvert} \int_0^\infty e^{-u^2/2} \, du = \frac{1}{2 \pi \lvert z \rvert} . $$
Theo định lý Fubini, với điểm xuất phát $0$, trung bình của tổng thời gian ở trong hình cầu đơn vị là
$$ \int_{\lvert y \rvert \le 1} \frac{dy}{2 \pi \lvert y \rvert} = \int_0^1 \frac{4 \pi \rho^2}{2 \pi \rho} \, d\rho = 1 . $$
Lần thoát đầu tiên khỏi hình cầu đến sau thời gian trung bình $\frac13$. Vậy hai phần ba thời gian thuộc về các lần thăm sau đó. Với $d \le 2$, tích phân theo $t$ phân kỳ, vì $p_t(z)$ có cấp $t^{-d/2}$.
:::

::: check chk:ctm-dynkin
1. Vì sao chứng minh của phần 1 trong @prop:ctm-recurrence cần bán kính dưới $r > 0$?
2. Với $d = 3$ và $\lvert x \rvert = 2$, xác suất để quỹ đạo có lúc đến hình cầu đơn vị là bao nhiêu?
3. Đẳng thức @eq:ctm-dynkin có đúng với $d = 1$, điểm xuất phát $0$, $\tau = T_1$ và $f(y) = y$ không? Những điều kiện nào của định lý không được thỏa mãn?
:::
