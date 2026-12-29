---
title: Thời điểm thoát và bài toán Dirichlet
source: content/P6-stochastic-calculus/12-feynman-kac/06-fkac-dirichlet.md
source_hash: "cc03936a"
translator: agent
reviewed_by: ""
---

Cho $X$ là một khuếch tán Itô và $D \subseteq \mathbb{R}^d$ là một tập mở bị chặn.

::: definition def:fkac-exit-time (Thời điểm thoát)
**Thời điểm thoát** (exit time) khỏi $D$ là $\tau_D = \inf\{t \ge 0 : X_t \notin D\}$, với $\inf \emptyset = \infty$.
:::

Vì $D^c$ đóng, $\tau_D$ là một thời điểm dừng, và $X_{\tau_D} \in \partial D$ trên $\{\tau_D < \infty\}$ khi $X_0 \in D$ (@prop:ctm-hitting-times). Ta viết $\tau$ thay cho $\tau_D$. Nếu nhiễu tác động theo mọi hướng, quỹ đạo không thể ở lâu trong một tập bị chặn.

::: proposition prop:fkac-exit-finite (Thời điểm thoát có trung bình hữu hạn)
Giả sử có một $\varepsilon > 0$ sao cho $\xi^T a(y) \xi \ge \varepsilon \lvert \xi \rvert^2$ với mọi $y \in \bar D$ và $\xi \in \mathbb{R}^d$. Khi đó $\sup_{x \in D} \mathbb{E}_x \tau_D < \infty$.
:::

::: proof
Lấy $R$ sao cho $D$ nằm trong hình cầu $\lvert y \rvert < R$, và đặt $\beta = \sup_{\bar D} \lvert b \rvert$. Đặt $k = 2(\beta + 1)/\varepsilon$, $M = e^{kR}/k$ và $h(y) = -M e^{k y_1}$. Khi đó, trên $\bar D$,
$$ \begin{aligned} \mathcal{L} h(y) &= -M e^{k y_1} \big( k \, b_1(y) + \tfrac12 k^2 a_{11}(y) \big) \\ &\le -M k e^{k y_1} \big( \tfrac12 k \varepsilon - \beta \big) \\ &= -M k e^{k y_1} \le -M k e^{-kR} = -1 , \end{aligned} $$
vì $a_{11} \ge \varepsilon$ và $y_1 \ge -R$. Lấy $\psi \in C^2_c$ bằng $1$ ở gần $\bar D$, khi đó $\psi h \in C^2_c$ bằng $h$ ở gần $\bar D$. Với $x \in D$, phần 1 của @thm:fkac-dynkin tại $\tau \wedge n$ cho
$$ \begin{aligned} &\mathbb{E}_x (\tau \wedge n) \\ &\qquad \le -\mathbb{E}_x \int_0^{\tau \wedge n} \mathcal{L} h(X_s) \, ds \\ &\qquad = h(x) - \mathbb{E}_x h(X_{\tau \wedge n}) \\ &\qquad \le 2 \sup_{\bar D} \lvert h \rvert \le \frac{2 e^{2kR}}{k} , \end{aligned} $$
vì $X_s \in D$ với $s < \tau$. Cho $n \to \infty$ (@thm:mct-monotone).
:::

Bài toán Dirichlet đòi hỏi tìm một hàm có $\mathcal{L} u$ cho trước ở trong $D$ và có các giá trị cho trước trên $\partial D$.

::: theorem thm:fkac-dirichlet (Bài toán Dirichlet)
Giả sử $a$ thỏa mãn giả thiết của @prop:fkac-exit-finite. Giả sử $f$ liên tục trên $\partial D$, còn $g$ bị chặn và liên tục trên $D$. Nếu $u \in C^2(D) \cap C(\bar D)$ là nghiệm của
$$ \mathcal{L} u = -g \quad \text{trong } D , \qquad u = f \quad \text{trên } \partial D , $$ {#eq:fkac-dirichlet}
thì với mọi $x \in D$, ta có
$$ u(x) = \mathbb{E}_x \Big[ f(X_\tau) + \int_0^\tau g(X_s) \, ds \Big] . $$ {#eq:fkac-dirichlet-formula}
:::

::: proof
Với $n \ge 1$, đặt $D_n = \{y \in D : \operatorname{dist}(y, D^c) > 1/n\}$, khi đó $\bar D_n$ là một tập con compact của $D$. Làm trơn hàm chỉ thị của $\{\operatorname{dist}(y, \bar D_n) < 2\delta\}$ bằng một hạch có bán kính $\delta$ nhỏ, ta được $\psi_n \in C^\infty_c$ với $\psi_n = 1$ ở gần $\bar D_n$ và có giá trong $D$. Khi đó $u_n = \psi_n u \in C^2_c(\mathbb{R}^d)$ bằng $u$ ở gần $\bar D_n$. Cố định $x \in D_n$, và gọi $\tau_n \le \tau$ là thời điểm thoát khỏi $D_n$. Theo @prop:fkac-exit-finite và phần 1 của @thm:fkac-dynkin, ta có
$$ \begin{aligned} \mathbb{E}_x u(X_{\tau_n}) &= u(x) + \mathbb{E}_x \int_0^{\tau_n} \mathcal{L} u(X_s) \, ds \\ &= u(x) - \mathbb{E}_x \int_0^{\tau_n} g(X_s) \, ds . \end{aligned} $$
Các thời điểm $\tau_n$ tăng dần tới một $\tau' \le \tau$ nào đó. Vì $\operatorname{dist}(X_{\tau_n}, D^c) = 1/n$ nên $X_{\tau'} \in D^c$, do đó $\tau' = \tau$, và $X_{\tau_n} \to X_\tau \in \partial D$. Vì $u$ bị chặn và liên tục trên $\bar D$ và các tích phân không vượt quá $\tau \sup \lvert g \rvert$, định lý hội tụ bị trội cho @eq:fkac-dirichlet-formula.
:::

::: proposition prop:fkac-ball-exit (Thời gian thoát trung bình khỏi một hình cầu)
Cho $X = x + B$ trong $\mathbb{R}^d$, và gọi $D$ là hình cầu $\lvert y \rvert < R$. Khi đó $\mathbb{E}_x \tau = (R^2 - \lvert x \rvert^2)/d$ với $\lvert x \rvert < R$.
:::

::: proof
Ở đây $\mathcal{L} = \frac12 \Delta$, và $u(y) = (R^2 - \lvert y \rvert^2)/d$ có $\frac12 \Delta u = -1$ và $u = 0$ trên $\lvert y \rvert = R$. @thm:fkac-dirichlet với $f = 0$ và $g = 1$ cho $u(x) = \mathbb{E}_x \tau$.
:::

P4 đã tìm ra giá trị này bằng công thức Dynkin cho chuyển động Brown (@ex:ctm-ball). Trong hình tròn đơn vị, $\mathbb{E}_x \tau = (1 - \lvert x \rvert^2)/2$, và trên $(-1, 1)$, giá trị này là $1 - x^2$.

::: example ex:fkac-exit-laplace (Một phép biến đổi của thời điểm thoát)
Lấy $X = B$ trên $D = (-1, 1)$. Hàm $v(y) = \cosh(\sqrt 2 \, y)/\cosh \sqrt 2$ có $\frac12 v'' = v$ và $v(\pm 1) = 1$. Lấy $\psi \in C^2_c$ bằng $1$ trên $[-2, 2]$. Áp dụng phần 2 của @thm:fkac-dynkin cho hàm $f(s, y) = e^{-s} \psi(y) v(y)$ tại $\tau \wedge n$, với $(\partial_s + \frac12 \partial_{yy}) f = 0$ trong $D$, ta được $\mathbb{E}_0 \, e^{-(\tau \wedge n)} v(B_{\tau \wedge n}) = v(0)$. Khi $n \to \infty$, định lý hội tụ bị chặn cho
$$ \mathbb{E}_0 \, e^{-\tau} = v(0) = \frac{1}{\cosh \sqrt 2} = 0.4591 , $$
vì $v(B_\tau) = 1$. Phép biến đổi @eq:ctm-exit-transform của P4 với $a = b = 1$ cho cùng giá trị đó.
:::

@thm:fkac-dirichlet giả thiết đã có một nghiệm. Theo chiều ngược lại, trung bình @eq:fkac-dirichlet-formula không nhất thiết dần tới các giá trị $f$ ở biên. Với chuyển động Brown, đặt $\sigma_D = \inf\{t > 0 : B_t \notin D\}$, và gọi $z \in \partial D$ là chính quy (regular) nếu $\mathbb{P}_z(\sigma_D = 0) = 1$. Kết quả sau ở đây chỉ phát biểu mà không chứng minh [@kakutani1944; @karatzasshreve1991, Section 4.2]: với một miền bị chặn $D$ và $f$ liên tục trên $\partial D$, hàm $u(x) = \mathbb{E}_x f(B_\tau)$ điều hòa trong $D$, và $u(x) \to f(z)$ khi $x \to z$ với mọi $f$ như vậy khi và chỉ khi $z$ chính quy. Một điểm $z$ là chính quy nếu có một hình nón đỉnh $z$ nằm trong $D^c$ ở gần $z$. Trong hình tròn bỏ tâm $\{0 < \lvert y \rvert < 1\}$ của P4, Mục 12.8 (@eq:ctm-kakutani), quỹ đạo phẳng không bao giờ trở lại $0$, nên $0$ không chính quy. Trong $\mathbb{R}^3$, gai Lebesgue (Lebesgue's thorn) có phần bù ở gần $0$ là một mũi nhọn mảnh đến mức quỹ đạo xuất phát từ $0$ không chạm vào nó tại các thời điểm nhỏ, nên $0$ không chính quy dù $D^c$ liên thông.

::: example ex:fkac-disk (Thời điểm thoát khỏi hình tròn bằng mô phỏng)
Hàm `MeanExit` chạy các quỹ đạo Brown phẳng với bước $h = 2.5 \cdot 10^{-5}$ cho đến khi $x^2 + y^2 \ge 1$, với hạt giống $123$. Xuất phát từ $0$, $4000$ quỹ đạo cho thời gian thoát trung bình $0.4990$, với sai số chuẩn $0.0055$, so với $\frac12$. Xuất phát từ $(0.5, 0)$, chúng cho $0.3737$, với sai số chuẩn $0.0054$, so với $0.375$. Lưới chỉ nhìn thấy sự thoát ở cuối một bước, và điều đó thêm một độ chệch nhỏ về phía trên. @fig:fkac-exit cho thấy các quỹ đạo và đường cong.
:::

::: algorithm alg:fkac-exit (Sự thoát khỏi hình tròn đơn vị)
Hàm `DiskExit` đi theo quỹ đạo cho đến khi nó ở ngoài hình tròn và trả về số bước.

```go file=examples/P6/feynmankac/feynmankac.go region=exit
n := 0
for x*x+y*y < 1 {
    x += sq * src.Normal()
    y += sq * src.Normal()
    n++
}
```
:::

::: figure fig:fkac-exit {fig=p6-fkac-exit width=0.95 panels=2}
(a) Năm quỹ đạo đầu tiên của @ex:fkac-disk xuất phát từ $0$ trong hình tròn đơn vị, mỗi quỹ đạo được vẽ cho đến lúc thoát, với các điểm thoát là các chấm trên đường tròn đơn vị. (b) Thời gian thoát trung bình $(1 - r^2)/2$ từ điểm cách tâm một khoảng $r$ (đường cong), với hai ước lượng của @ex:fkac-disk tại $r = 0$ và $r = 0.5$ (các chấm) kèm các thanh dài hai sai số chuẩn về mỗi phía.
:::

::: check chk:fkac-dirichlet
1. Trong một chiều, @prop:fkac-exit-finite cho gì với $X = B$ trên $(-1, 1)$, và kết quả đó so với $\sup_x \mathbb{E}_x \tau = 1$ thế nào?
2. Cho $D$ là hình cầu đơn vị trong $\mathbb{R}^3$, $X = x + B$ và $\lvert x \rvert = \frac12$. Tìm $\mathbb{E}_x \tau$, và kiểm tra rằng $\mathbb{E}_x \lvert X_\tau \rvert^2 = \lvert x \rvert^2 + 3 \, \mathbb{E}_x \tau$.
:::
