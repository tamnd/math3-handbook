---
title: Phương trình cấp n
source: content/N4-ordinary-differential-equations/02-linear-systems/06-lsys-order-n.md
source_hash: "45a7f46a"
translator: agent
reviewed_by: ""
---

Phương trình tuyến tính cấp $n$ hệ số hằng,
$$ y^{(n)} + a_{n-1} y^{(n-1)} + \dots + a_1 y' + a_0 y = g(t) , $$
là hệ $\mathbf{x}' = C\mathbf{x} + g(t)\mathbf{e}_n$ với ma trận đồng hành @eq:lsys-companion. Vậy nó có đúng một nghiệm với mỗi lựa chọn $y(t_0), \dots, y^{(n-1)}(t_0)$, trên toàn bộ khoảng mà $g$ liên tục, và các nghiệm thuần nhất của nó tạo thành một không gian có số chiều $n$ theo @cor:lsys-solution-space. Cấu trúc của phương trình cho một đường đến các nghiệm nhanh hơn hàm mũ của $C$.

## Phương trình đặc trưng

Viết $D$ cho đạo hàm $d/dt$, và với một đa thức $p(x) = x^n + a_{n-1}x^{n-1} + \dots + a_0$ viết $p(D)y = y^{(n)} + a_{n-1}y^{(n-1)} + \dots + a_0 y$. Phương trình là $p(D)y = g$. Các quy tắc đại số đúng cho các toán tử này: $p(D)q(D) = (pq)(D)$, vì các đạo hàm giao hoán với nhau và với các hằng số.

Vì $De^{\lambda t} = \lambda e^{\lambda t}$, ta có $p(D)e^{\lambda t} = p(\lambda)e^{\lambda t}$. Vậy $e^{\lambda t}$ là nghiệm của phương trình thuần nhất đúng khi $p(\lambda) = 0$. Đây là **phương trình đặc trưng** của $p(D)y = 0$, và $p$ là đa thức đặc trưng của ma trận đồng hành (@exr:lsys-companion). Khi $\lambda$ là một nghiệm bội, ta cần thêm nghiệm, và chúng đến từ một quy tắc chuyển hàm mũ qua toán tử.

::: lemma lem:lsys-shift (Quy tắc dịch chuyển)
Với mỗi số phức $\lambda$ và mỗi hàm $u$ thuộc lớp $C^n$, $p(D)(e^{\lambda t}u) = e^{\lambda t}\,p(D + \lambda)u$.
:::

::: proof
Theo quy tắc đạo hàm của tích, $D(e^{\lambda t}u) = e^{\lambda t}(Du + \lambda u) = e^{\lambda t}(D + \lambda)u$. Áp dụng điều này $k$ lần cho $D^k(e^{\lambda t}u) = e^{\lambda t}(D + \lambda)^k u$. Cộng các đẳng thức này với các hệ số của $p$.
:::

::: theorem thm:lsys-order-n-basis (Các nghiệm của $p(D)y = 0$)
Cho $p(x) = (x - \lambda_1)^{m_1} \cdots (x - \lambda_r)^{m_r}$ với các số phức phân biệt $\lambda_j$. $n$ hàm
$$ t^k e^{\lambda_j t} \qquad (j = 1, \dots, r, \quad 0 \le k < m_j) $$ {#eq:lsys-basis}
tạo thành một cơ sở của các nghiệm phức của $p(D)y = 0$. Nếu các hệ số của $p$ là thực, ta được một cơ sở của các nghiệm thực khi thay mỗi cặp $t^k e^{(a \pm ib)t}$ với $b > 0$ bằng $t^k e^{at}\cos bt$ và $t^k e^{at}\sin bt$.
:::

::: proof
Các hàm này là nghiệm. Viết $p(x + \lambda_j) = s(x)\,x^{m_j}$ với một đa thức $s$. Theo @lem:lsys-shift, $p(D)(t^k e^{\lambda_j t}) = e^{\lambda_j t} s(D) D^{m_j} t^k = 0$ với $k < m_j$.

Các hàm này độc lập. Ta chứng minh bằng quy nạp theo $r$ rằng nếu $\sum_{j=1}^{r} q_j(t)e^{\lambda_j t} = 0$ với mọi $t$, với các đa thức $q_j$ và các $\lambda_j$ phân biệt, thì mọi $q_j = 0$. Với $r = 1$, chia cho $e^{\lambda_1 t}$. Ở bước quy nạp, nhân với $e^{-\lambda_r t}$ và áp dụng $D^{d + 1}$, trong đó $d$ là bậc của $q_r$. Việc này loại bỏ $q_r$, và theo @lem:lsys-shift nó để lại $\sum_{j < r} e^{(\lambda_j - \lambda_r)t} (D + \lambda_j - \lambda_r)^{d + 1} q_j = 0$. Với $\mu \ne 0$, đa thức $(D + \mu)^{d + 1}q$ có cùng bậc với $q$, với hệ số cao nhất được nhân với $\mu^{d + 1}$. Các số mũ $\lambda_j - \lambda_r$ với $j < r$ phân biệt, nên theo giả thiết quy nạp $(D + \lambda_j - \lambda_r)^{d + 1}q_j = 0$, do đó $q_j = 0$ với $j < r$. Khi đó $q_r = 0$ nữa.

Vậy @eq:lsys-basis cho $n$ nghiệm độc lập. Không gian các nghiệm phức có số chiều $n$, theo phép đưa về một hệ và @cor:lsys-solution-space với các giá trị ban đầu phức, nên chúng là một cơ sở. Với hệ số thực, $p(a - ib) = \overline{p(a + ib)}$, nên các nghiệm $a \pm ib$ đi thành cặp với bội bằng nhau. Hàm $t^k e^{at}\cos bt$ là một nửa tổng của $t^k e^{(a + ib)t}$ và $t^k e^{(a - ib)t}$, và $t^k e^{at}\sin bt$ là $1/(2i)$ nhân với hiệu của chúng. Vậy hai hàm thực sinh ra cùng không gian phức như cặp kia, và danh sách mới lại là một cơ sở của các nghiệm phức. Các phần tử của nó là thực. Một nghiệm thực $y$ là một tổ hợp phức của chúng, và khi đó $y = \operatorname{Re} y$ là tổ hợp với phần thực của các hệ số.
:::

::: example ex:lsys-three-springs (Ba mức giảm chấn)
Với lò xo $y'' + cy' + y = 0$, phương trình đặc trưng là $\lambda^2 + c\lambda + 1 = 0$, với các nghiệm $\lambda = -c/2 \pm \sqrt{c^2/4 - 1}$.

- Với $c = 3$, các nghiệm là thực, $-0.382$ và $-2.618$, và $y = c_1 e^{-0.382t} + c_2 e^{-2.618t}$. Lò xo [giảm chấn quá mức]{.idx}: nó trườn chậm về trạng thái nghỉ và cắt $0$ nhiều nhất một lần.
- Với $c = 2$, nghiệm $-1$ là nghiệm kép, và $y = (c_1 + c_2 t)e^{-t}$. Lò xo [giảm chấn tới hạn]{.idx}.
- Với $c = 1$, các nghiệm là $-\frac12 \pm \frac{\sqrt 3}{2}i$, và $y = e^{-t/2}(c_1 \cos \frac{\sqrt 3}{2}t + c_2 \sin \frac{\sqrt 3}{2}t)$. Lò xo [giảm chấn dưới tới hạn]{.idx}: nó dao động với biên độ giảm dần.

Theo ngôn ngữ của @sec:lsys-planar, đây là một điểm nút, một điểm nút suy biến và một điểm tiêu.
:::

## Hệ số bất định

Với một số hạng cưỡng bức $g$ là một đa thức nhân với một hàm mũ, tồn tại một nghiệm riêng cùng loại, và ta tìm nó bằng cách giải các phương trình tuyến tính cho các hệ số của nó. Đây là phương pháp **hệ số bất định**.

::: proposition prop:lsys-undetermined (Hệ số bất định)
Cho $g(t) = q(t)e^{\mu t}$ với một đa thức $q$ bậc $d$ và một số phức $\mu$, và cho $m \ge 0$ là bội của $\mu$ như một nghiệm của $p$ ($m = 0$ nếu $p(\mu) \ne 0$). Khi đó $p(D)y = g$ có đúng một nghiệm dạng $y = t^m Q(t)e^{\mu t}$ với một đa thức $Q$ bậc không quá $d$.
:::

::: proof
Viết $p(x + \mu) = s(x)x^m$ với $s(0) \ne 0$. Theo @lem:lsys-shift, ta cần $s(D)D^m(t^m Q) = q$. Cho $V$ là không gian các đa thức bậc không quá $d$. Ánh xạ $Q \mapsto D^m(t^m Q)$ biến $t^k$ thành $\frac{(k + m)!}{k!}t^k$, nên nó ánh xạ $V$ lên $V$ một đối một. Ánh xạ $s(D)$ biến $t^k$ thành $s(0)t^k$ cộng các số hạng bậc thấp hơn, nên nó là tam giác trên $V$ với đường chéo khác không $s(0)$, và cũng khả nghịch. Hợp của chúng khả nghịch trên $V$, và có đúng một $Q$.
:::

Một lực sin hay côsin là phần thực của một hàm mũ, $\cos \omega t = \operatorname{Re} e^{i\omega t}$, và phần thực của nghiệm phức là nghiệm của phương trình thực. @ex:lsys-forced-spring đã làm điều này cho lò xo.

::: example ex:lsys-undetermined (Hai lực)
1. Với $y'' - y = e^t$, số $\mu = 1$ là một nghiệm đơn của $p(x) = x^2 - 1$, nên ta thử $y = Ate^t$. Ở đây $p(x + 1) = x^2 + 2x$, và $(D^2 + 2D)(At) = 2A = 1$. Vậy $y = \frac12 te^t$, và nghiệm tổng quát là $\frac12 te^t + c_1 e^t + c_2 e^{-t}$.
2. Với $y'' + y = \cos t$, số $\mu = i$ là một nghiệm đơn của $x^2 + 1$. Thử $y = \operatorname{Re}(Ate^{it})$: $p(x + i) = x^2 + 2ix$ cho $2iA = 1$, $A = -\frac{i}{2}$, và $y = \operatorname{Re}(-\frac{i}{2}te^{it}) = \frac12 t\sin t$.
:::

Nghiệm thứ hai tăng không bị chặn, dù lực vẫn bị chặn. Lực đẩy đúng tần số riêng của lò xo, và mỗi lần dao động cộng thêm vào lần trước.

## Cộng hưởng

Biên độ của trạng thái dừng của lò xo $y'' + cy' + \omega_0^2 y = \cos \omega t$ là @eq:lsys-amplitude,
$$ a(\omega) = \frac{1}{\sqrt{(\omega_0^2 - \omega^2)^2 + c^2\omega^2}} . $$
Một biên độ lớn tại một tần số cưỡng bức gần tần số riêng của một hệ là **cộng hưởng**.

::: proposition prop:lsys-resonance (Đường cong cộng hưởng)
Cho $\omega_0 > 0$ và $c > 0$. Nếu $c^2 < 2\omega_0^2$ thì biên độ $a(\omega)$ đạt cực đại trên $\omega > 0$ tại $\omega_r = \sqrt{\omega_0^2 - c^2/2}$, với
$$ a(\omega_r) = \frac{1}{c\sqrt{\omega_0^2 - c^2/4}} . $$ {#eq:lsys-resonance-peak}
Nếu $c^2 \ge 2\omega_0^2$ thì $a$ giảm trên $(0, \infty)$. Với $c = 0$ và $\omega = \omega_0$, phương trình có nghiệm không bị chặn $t\sin(\omega_0 t)/(2\omega_0)$.
:::

::: proof
Đặt $u = \omega^2$ và $h(u) = (\omega_0^2 - u)^2 + c^2 u$, để $a = h^{-1/2}$. Khi đó $h'(u) = 2(u - \omega_0^2) + c^2$, bằng không tại $u = \omega_0^2 - c^2/2$, âm trước điểm đó và dương sau điểm đó. Nếu điểm này dương thì $h$ đạt cực tiểu tại đó, với $h = c^4/4 + c^2(\omega_0^2 - c^2/2) = c^2(\omega_0^2 - c^2/4)$. Trong trường hợp còn lại, $h$ tăng trên $u > 0$. Trường hợp $c = 0$ là phần thứ hai của @ex:lsys-undetermined với $\omega_0$ thay cho $1$.
:::

::: lean prop:lsys-resonance
:::

Với ma sát nhỏ, đỉnh nằm gần $\omega_0$ và có độ cao khoảng $1/(c\omega_0)$, nên giảm ma sát đi một nửa thì đỉnh cao gấp đôi. @fig:lsys-resonance vẽ các đường cong. Các kỹ sư thiết kế cầu, nhà và máy móc sao cho tần số của các lực chúng gặp phải nằm xa các đỉnh.

::: figure fig:lsys-resonance {fig=n4-lsys-resonance width=0.75}
Biên độ $a(\omega)$ của trạng thái dừng của $y'' + cy' + y = \cos \omega t$ với $c = 0.25$, $0.5$ và $1$. Các đỉnh nằm tại $\omega_r = \sqrt{1 - c^2/2}$, được đánh dấu bằng chấm, với độ cao $4.03$, $2.07$ và $1.15$. Tại $\omega = 0$, mọi đường cong bắt đầu tại $1$, độ giãn tĩnh.
:::

Không có ma sát và với $\omega$ gần $\omega_0$ nhưng không bằng nó, nghiệm xuất phát từ trạng thái nghỉ là tổng của hai côsin với tần số gần nhau. Với $y'' + y = \cos 0.9t$ và $y(0) = y'(0) = 0$, hệ số bất định cho nghiệm riêng $\cos(0.9t)/0.19$, và các giá trị ban đầu thêm vào $-\cos(t)/0.19$:
$$ y = \frac{\cos 0.9t - \cos t}{0.19} = \frac{2}{0.19}\sin(0.05t)\sin(0.95t) . $$
Dao động nhanh $\sin 0.95t$ nằm trong đường bao chậm $\pm 10.5\sin 0.05t$. Đây là [hiện tượng phách]{.idx}, cùng sự trao đổi mà @fig:lsys-opening đã cho thấy với hai vật nặng ghép với nhau. @fig:lsys-beats vẽ hiện tượng này.

::: figure fig:lsys-beats {fig=n4-lsys-beats width=0.9}
Hiện tượng phách: nghiệm của $y'' + y = \cos 0.9t$ xuất phát từ trạng thái nghỉ, và đường bao $\pm(2/0.19)\sin 0.05t$ của nó (nét đứt). Biên độ tăng lên $10.5$ tại $t = 10\pi$ và giảm về $0$ tại $t = 20\pi$.
:::

::: check chk:lsys-order-n
1. Cho một cơ sở của các nghiệm thực của $y''' - y = 0$.
2. Phương pháp hệ số bất định dùng dạng nào cho $y'' - 2y' + y = te^t$?
3. Với những $c$ nào thì lò xo $y'' + cy' + 4y = \cos \omega t$ có một đỉnh cộng hưởng tại một $\omega > 0$ nào đó?
:::
