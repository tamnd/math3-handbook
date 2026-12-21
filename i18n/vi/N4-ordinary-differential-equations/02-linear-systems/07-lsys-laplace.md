---
title: Phép biến đổi Laplace
source: content/N4-ordinary-differential-equations/02-linear-systems/07-lsys-laplace.md
source_hash: "b1cac5ea"
translator: agent
reviewed_by: ""
---

Phép biến đổi Laplace biến một phương trình tuyến tính hệ số hằng cùng các giá trị ban đầu của nó thành một phương trình đại số. Nó phù hợp với các bài toán bắt đầu tại thời điểm $0$ với một lực được bật lên hoặc nhảy, như trong các mạch điện và điều khiển. Ta xét các hàm trên $[0, \infty)$ không tăng quá nhanh.

## Phép biến đổi

Một hàm $f \colon [0, \infty) \to \mathbb{C}$ có [cấp mũ]{.idx} $\alpha$ nếu có các hằng số $M$ và $\alpha$ với $|f(t)| \le Me^{\alpha t}$ với mọi $t \ge 0$. Nó liên tục từng khúc nếu mỗi khoảng bị chặn chỉ chứa hữu hạn bước nhảy của $f$, với các giới hạn một phía tại mỗi bước nhảy, và $f$ liên tục ở những chỗ khác.

::: definition def:lsys-laplace (Phép biến đổi Laplace)
Cho $f$ liên tục từng khúc trên $[0, \infty)$ và có cấp mũ $\alpha$. **Phép biến đổi Laplace** của $f$ là hàm
$$ F(s) = \mathcal{L}\{f\}(s) = \int_0^\infty e^{-st} f(t) \, dt \qquad (s > \alpha) . $$ {#eq:lsys-laplace}
:::

::: lean def:lsys-laplace
:::

Tích phân này là một [[improper-integral]], và nó hội tụ tuyệt đối với $s > \alpha$, vì $|e^{-st}f(t)| \le Me^{-(s - \alpha)t}$ và $\int_0^\infty Me^{-(s - \alpha)t} \, dt = M/(s - \alpha)$. Cùng chặn đó cho $|F(s)| \le M/(s - \alpha)$, nên $F(s) \to 0$ khi $s \to \infty$. Phép biến đổi là tuyến tính: $\mathcal{L}\{af + bg\} = aF + bG$.

::: example ex:lsys-laplace-table (Những phép biến đổi đầu tiên)
1. Với $f = e^{at}$, $a$ phức, $F(s) = \int_0^\infty e^{-(s - a)t} \, dt = \dfrac{1}{s - a}$ với $s > \operatorname{Re} a$. Với $a = 0$, $\mathcal{L}\{1\} = 1/s$.
2. Với $a = \pm ib$ và tính tuyến tính, $\mathcal{L}\{\cos bt\} = \frac12\big(\frac{1}{s - ib} + \frac{1}{s + ib}\big) = \dfrac{s}{s^2 + b^2}$ và $\mathcal{L}\{\sin bt\} = \dfrac{b}{s^2 + b^2}$, với $s > 0$.
3. Với $f = t^n$, tích phân từng phần cho $\mathcal{L}\{t^n\} = \frac{n}{s}\mathcal{L}\{t^{n-1}\}$, nên $\mathcal{L}\{t^n\} = \dfrac{n!}{s^{n+1}}$ với $s > 0$.
4. Quy tắc dịch chuyển: $\mathcal{L}\{e^{at}f\}(s) = F(s - a)$, suy ra trực tiếp từ định nghĩa. Vậy $\mathcal{L}\{t^n e^{at}\} = n!/(s - a)^{n + 1}$.
:::

## Đạo hàm trở thành tích

::: theorem thm:lsys-laplace-derivative (Phép biến đổi của một đạo hàm)
Cho $f$ liên tục trên $[0, \infty)$ và có cấp mũ $\alpha$, và cho $f'$ liên tục từng khúc và có cấp mũ. Khi đó với $s > \alpha$,
$$ \mathcal{L}\{f'\}(s) = sF(s) - f(0) . $$ {#eq:lsys-laplace-derivative}
:::

::: proof
Cho $T > 0$, và cho $t_1 < \dots < t_k$ là các bước nhảy của $f'$ trong $(0, T)$. Trên mỗi khoảng giữa chúng, $f$ khả vi liên tục, và tích phân từng phần trên mỗi khúc cho
$$ \int_0^T e^{-st}f'(t) \, dt = \Big[e^{-st}f(t)\Big]_0^T + s\int_0^T e^{-st}f(t) \, dt , $$
vì $f$ liên tục, nên các số hạng biên tại các bước nhảy triệt tiêu nhau. Ta có $|e^{-sT}f(T)| \le Me^{-(s - \alpha)T} \to 0$ khi $T \to \infty$. Cho $T \to \infty$: vế trái dần tới $\mathcal{L}\{f'\}(s)$, và vế phải dần tới $-f(0) + sF(s)$.
:::

Áp dụng hai lần, định lý cho $\mathcal{L}\{f''\} = s^2F - sf(0) - f'(0)$ khi $f$ và $f'$ liên tục, và tổng quát
$$ \mathcal{L}\{f^{(n)}\} = s^n F(s) - s^{n-1}f(0) - s^{n-2}f'(0) - \dots - f^{(n-1)}(0) . $$
Vậy phép biến đổi của $p(D)y$ là $p(s)Y(s)$ trừ đi một đa thức theo $s$ tạo từ các giá trị ban đầu.

Để đi ngược từ $Y$ về $y$, ta cần phép biến đổi là đơn ánh. Ta phát biểu điều này mà không chứng minh: nếu hai hàm liên tục có cấp mũ có cùng phép biến đổi với mọi $s$ đủ lớn thì chúng bằng nhau. Với điều đó, đọc ngược một bảng các phép biến đổi cho ta nghiệm.

::: example ex:lsys-laplace-solve (Một bài toán giá trị ban đầu)
Giải $y'' + 3y' + 2y = 1$ với $y(0) = y'(0) = 0$. Nghiệm có cấp mũ theo @thm:lsys-variation-constants và @eq:lsys-exp-bound, nên ta có thể biến đổi cả hai vế:
$$ s^2Y + 3sY + 2Y = \frac{1}{s}, \qquad Y(s) = \frac{1}{s(s + 1)(s + 2)} = \frac{1/2}{s} - \frac{1}{s + 1} + \frac{1/2}{s + 2} , $$
theo phân tích thành phân thức đơn giản. Bảng cho $y(t) = \frac12 - e^{-t} + \frac12 e^{-2t}$. Nó có $y(0) = 0$, $y'(0) = 0$, và $y \to \frac12$, điểm cân bằng của phương trình cưỡng bức.
:::

Phương pháp này làm trong một bước điều mà @sec:lsys-order-n làm trong ba bước: các nghiệm thuần nhất, một nghiệm riêng và việc khớp các giá trị ban đầu. Công việc chuyển sang việc phân tích một hàm hữu tỉ thành phân thức đơn giản. Các nghiệm của mẫu số của nó là các nghiệm của đa thức đặc trưng và của mẫu số của $G$.

## Tích chập

::: proposition prop:lsys-convolution (Phép biến đổi của một tích chập)
Cho $f$ và $g$ liên tục từng khúc có cấp mũ $\alpha$, và cho
$$ (f * g)(t) = \int_0^t f(t - u)g(u) \, du . $$
Khi đó $f * g$ có cấp mũ $\alpha'$ với mọi $\alpha' > \alpha$, và $\mathcal{L}\{f * g\}(s) = F(s)G(s)$ với $s > \alpha$.
:::

::: proof
Với $|f|, |g| \le Me^{\alpha t}$, ta được $|(f * g)(t)| \le M^2 te^{\alpha t}$, không vượt quá một hằng số nhân với $e^{\alpha' t}$ khi $\alpha' > \alpha$. Với $s > \alpha$, viết $F(s)G(s)$ thành tích phân kép của $e^{-s(v + u)}f(v)g(u)$ trên góc phần tư $u, v \ge 0$, và đặt $t = u + v$. Miền mới là $0 \le u \le t$, và định lý Fubini (@thm:fubini-region, trên các tam giác $t \le T$, rồi cho $T \to \infty$) cho
$$ F(s)G(s) = \int_0^\infty e^{-st} \int_0^t f(t - u)g(u) \, du \, dt = \mathcal{L}\{f * g\}(s) . $$
Việc đổi thứ tự được phép vì tích phân của $|e^{-s(u+v)}f(v)g(u)|$ không vượt quá $M^2/(s - \alpha)^2$.
:::

Với phương trình $p(D)y = g$ có các giá trị ban đầu bằng không, $p(s)Y(s) = G(s)$, nên
$$ Y(s) = H(s)G(s), \qquad H(s) = \frac{1}{p(s)} . $$ {#eq:lsys-transfer}
Hàm $H$ là [hàm truyền]{.idx} của phương trình, và phép biến đổi ngược $h$ của nó là [đáp ứng xung]{.idx}. Theo @prop:lsys-convolution, nghiệm là $y = h * g$, một tích phân của lực với đáp ứng xung. Đây lại là biến thiên hằng số: với hệ $\mathbf{x}' = A\mathbf{x} + \mathbf{b}$, phép biến đổi của $e^{tA}$ là $(sI - A)^{-1}$ với $s$ lớn, và tích phân trong @eq:lsys-variation là tích chập của $e^{tA}$ với $\mathbf{b}$. Trên trục ảo, $H(i\omega)$ là biên độ phức $Y$ của @ex:lsys-forced-spring, và $|H(i\omega)|$ là đường cong cộng hưởng.

## Đầu vào bậc thang

[Hàm bậc thang đơn vị]{.idx} $u(t)$ bằng $0$ với $t < 0$ và bằng $1$ với $t \ge 0$; một bộ pin được bật lên tại $t = 0$ cho điện áp $E\,u(t)$. Lấy mạch @eq:lsys-rlc với $L = 1$, $R = 0.5$, $C = 1$ và $E = 1$, ở trạng thái nghỉ tại $t = 0$. Với $q(0) = q'(0) = 0$,
$$ (s^2 + 0.5s + 1)Q(s) = \frac{1}{s}, \qquad Q(s) = \frac{1}{s} - \frac{s + 0.5}{s^2 + 0.5s + 1} . $$
Đưa về dạng bình phương đủ, $s^2 + 0.5s + 1 = (s + 0.25)^2 + \beta^2$ với $\beta = \sqrt{15}/4 \approx 0.968$, và dùng quy tắc dịch chuyển:
$$ q(t) = 1 - e^{-t/4}\Big(\cos \beta t + \frac{1}{4\beta}\sin \beta t\Big) . $$ {#eq:lsys-rlc-step}
Điện tích tăng vượt qua giá trị cuối $1$ của nó, rồi giảm xuống dưới giá trị này, và ổn định dần, như @fig:lsys-laplace-step cho thấy. Cực đại đầu tiên ở $\beta t = \pi$, tại đó $q = 1 + e^{-\pi/(4\beta)} \approx 1.44$. Độ vọt lố $44$ phần trăm là cái giá của điện trở nhỏ.

::: figure fig:lsys-laplace-step {fig=n4-lsys-laplace-step width=0.8}
Đầu vào bậc thang $E\,u(t)$ với $E = 1$ (nét đứt) và điện tích $q(t)$ của mạch RLC với $L = 1$, $R = 0.5$ và $C = 1$ (nét liền). Điện tích vọt lên $1.44$ tại $t = \pi/\beta \approx 3.24$ và ổn định tại $1$ với các dao động giảm như $e^{-t/4}$.
:::

::: pitfall pit:lsys-laplace-initial
Phép biến đổi bắt đầu tại $t = 0$, và @eq:lsys-laplace-derivative lấy $f(0)$ từ bên phải. Một bài toán có giá trị ban đầu tại một thời điểm $t_0$ khác cần phép dịch $t \mapsto t - t_0$ trước. Và phép biến đổi không thấy gì của $f$ với $t < 0$: hai hàm bằng nhau trên $[0, \infty)$ có cùng phép biến đổi.
:::

::: check chk:lsys-laplace
1. Tìm $\mathcal{L}\{e^{-t}\cos 2t\}$.
2. Giải $y' + y = 1$ với $y(0) = 0$ bằng phép biến đổi.
3. Hàm truyền của $y'' + 4y = g$ là gì, và đáp ứng xung là gì?
:::
