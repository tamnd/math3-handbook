---
title: "Các định lý của Sturm"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/03-strm-sturm.md
source_hash: "4187a5ed"
translator: agent
reviewed_by: ""
---

Với một $\lambda$ cố định, phương trình $-(p y')' + q y = \lambda w y$ là $(p y')' + Q y = 0$ với $Q = \lambda w - q$. Năm 1836, Sturm nghiên cứu các không điểm của các nghiệm của nó mà không giải nó. Các kết quả của ông so sánh hai phương trình: một hệ số $Q$ lớn hơn làm cho các nghiệm dao động nhanh hơn. Mục này chứng minh định lý so sánh và định lý tách, và áp dụng chúng cho khoảng cách giữa các không điểm. Trong mục này, $p$ thuộc lớp $C^1$ với $p > 0$, và $Q$ liên tục, trên một khoảng $J$.

## Các không điểm là đơn

Cho $y \ne 0$ là nghiệm của $(p y')' + Q y = 0$ trên $J$. Nếu $y(t_0) = 0$ thì $y'(t_0) \ne 0$, vì nếu không thì $y = 0$ theo tính duy nhất của bài toán giá trị ban đầu. Vậy mọi không điểm đều đơn: $y$ đổi dấu tại đó. Các không điểm không có điểm tụ trong $J$. Nếu $t_n \to t_0$ trong $J$ là các không điểm phân biệt, thì $y(t_0) = 0$ do tính liên tục, và $y'(t_0) = \lim \big( y(t_n) - y(t_0) \big) / (t_n - t_0) = 0$, điều này sai. Do đó một khoảng compact chỉ chứa hữu hạn không điểm, và mỗi không điểm $t_1$ không phải là không điểm cuối cùng có một không điểm kế tiếp $t_2$, với $y \ne 0$ trên $(t_1, t_2)$. Ta gọi $t_1$ và $t_2$ là hai không điểm liên tiếp.

## Định lý so sánh

::: theorem thm:strm-comparison (Định lý so sánh Sturm)
Cho $p$ thuộc lớp $C^1$ với $p > 0$, và cho $Q_1 \le Q_2$ liên tục trên $J$. Cho $u \ne 0$ là nghiệm của $(p u')' + Q_1 u = 0$, với hai không điểm liên tiếp $t_1 < t_2$ trong $J$, và cho $v$ là nghiệm của $(p v')' + Q_2 v = 0$. Khi đó $v$ có một không điểm trong $(t_1, t_2)$, hoặc $Q_1 = Q_2$ trên $[t_1, t_2]$ và $v$ là một bội hằng của $u$.
:::

::: proof
Giả sử $v$ không có không điểm nào trong $(t_1, t_2)$. Sau khi đổi dấu $u$ hoặc $v$, ta có thể giả sử $u > 0$ và $v > 0$ trên $(t_1, t_2)$. Đặt $W = p \, (u' v - u v')$. Như trong @prop:strm-lagrange,
$$ W' = (p u')' v - u (p v')' = (Q_2 - Q_1) \, u v \ge 0 \quad \text{on } (t_1, t_2) , $$ {#eq:strm-picone}
nên $W$ không giảm trên $[t_1, t_2]$. Vì $u(t_1) = 0$ và $u > 0$ ở bên phải $t_1$, ta có $u'(t_1) > 0$, và $W(t_1) = p(t_1) u'(t_1) v(t_1) \ge 0$. Tương tự, $u'(t_2) < 0$ và $W(t_2) = p(t_2) u'(t_2) v(t_2) \le 0$. Một hàm không giảm, bắt đầu tại một giá trị $\ge 0$ và kết thúc tại một giá trị $\le 0$ thì bằng $0$ trên $[t_1, t_2]$. Khi đó $W' = 0$, nên $(Q_2 - Q_1) u v = 0$ trên $(t_1, t_2)$, và $Q_1 = Q_2$ ở đó vì $u v > 0$. Do tính liên tục, $Q_1 = Q_2$ trên $[t_1, t_2]$. Bây giờ $u$ và $v$ là nghiệm của cùng một phương trình, và định thức Wronski $u' v - u v' = W / p$ của chúng bằng $0$, nên $v$ là một bội của $u$ theo @prop:lvar-wronskian-zero.
:::

Trong trường hợp ngoại lệ, $v = c u$ có chính các không điểm $t_1$ và $t_2$. Vậy trong mọi trường hợp, $v$ có một không điểm trong khoảng đóng $[t_1, t_2]$, đây là dạng mà Chương 6 đã dùng định lý này. @fig:strm-comparison cho thấy trường hợp đơn giản nhất. Hàm $\sin t$ là nghiệm của $y'' + y = 0$ và có hai không điểm liên tiếp $0$ và $\pi$. Mỗi nghiệm $\sin(2t - \varphi)$ của $y'' + 4 y = 0$ có một không điểm trong $(0, \pi)$, thực ra là một hoặc hai không điểm, vì các không điểm của nó cách nhau $\pi/2$.

::: figure fig:strm-comparison {fig=n4-strm-comparison width=1.0}
Nghiệm $\sin t$ của $y'' + y = 0$ (nét liền) và nghiệm $\sin 2t$ của $y'' + 4 y = 0$ (nét đứt) trên $[0, 2\pi]$. Phương trình thứ hai có hệ số lớn hơn, và giữa hai không điểm liên tiếp của $\sin t$, mỗi nghiệm của nó có một không điểm.
:::

## Định lý tách

::: theorem thm:strm-separation (Định lý tách Sturm)
Cho $u$ và $v$ là hai nghiệm độc lập tuyến tính của $(p y')' + Q y = 0$ trên $J$. Giữa hai không điểm liên tiếp của $u$ có đúng một không điểm của $v$.
:::

::: proof
@thm:strm-comparison với $Q_1 = Q_2 = Q$ cho một không điểm của $v$ trong $(t_1, t_2)$, vì $v$ không phải là một bội của $u$. Nếu $v$ có hai không điểm trong $(t_1, t_2)$, thì cùng định lý đó với vai trò của $u$ và $v$ đổi cho nhau sẽ cho một không điểm của $u$ giữa chúng, điều này sai.
:::

Vậy các không điểm của hai nghiệm độc lập xen kẽ nhau. @fig:strm-interlace cho thấy hai nghiệm của $y'' + (1 + t) y = 0$ trên $[0, 10]$, một phương trình Airy sau một phép tịnh tiến $t$. Nghiệm $u$ với $u(0) = 0$, $u'(0) = 1$ có các không điểm $0$, $2.16$, $3.74$, $5.09$, $6.31$, $7.43$, $8.48$ và $9.47$. Nghiệm $v$ với $v(0) = 1$, $v'(0) = 0$ có các không điểm $1.33$, $3.08$, $4.51$, $5.78$, $6.94$, $8.02$ và $9.03$, mỗi khoảng trống có một không điểm. Theo @thm:lvar-abel, định thức Wronski $u v' - u' v$ của chúng là hằng số, ở đây bằng $-1$.

::: figure fig:strm-interlace {fig=n4-strm-interlace width=1.0}
Các nghiệm $u$ (nét liền, $u(0) = 0$, $u'(0) = 1$) và $v$ (nét đứt, $v(0) = 1$, $v'(0) = 0$) của $y'' + (1 + t) y = 0$ trên $[0, 10]$, với các không điểm được đánh dấu. Các không điểm của $u$ và $v$ xen kẽ nhau. Hệ số tăng từ $1$ lên $11$, và khoảng cách giữa các không điểm giảm từ $2.16$ xuống $0.99$.
:::

## Khoảng cách giữa các không điểm

So sánh với phương trình hệ số hằng $y'' + c y = 0$, có các nghiệm $\sin\big( \sqrt{c} \, (t - t_1) \big)$ với các không điểm cách nhau $\pi / \sqrt{c}$, ta được các chặn cho khoảng cách.

::: example ex:strm-spacing (Các chặn cho khoảng cách)
Cho $u \ne 0$ là nghiệm của $u'' + Q u = 0$ với $0 < m \le Q \le M$ trên $J$, và cho $t_1 < t_2$ là hai không điểm liên tiếp của $u$. Khi đó
$$ \frac{\pi}{\sqrt{M}} \le t_2 - t_1 \le \frac{\pi}{\sqrt{m}} . $$
Với chặn dưới, áp dụng @thm:strm-comparison cho $u$ và cho $v = \sin\big( \sqrt{M} (t - t_1) \big)$, là nghiệm của $v'' + M v = 0$. Định lý cho một không điểm của $v$ trong $(t_1, t_2)$, hoặc $v$ là một bội của $u$ và $t_2$ là một không điểm của $v$. Không điểm đầu tiên của $v$ sau $t_1$ là $t_1 + \pi / \sqrt{M}$, nên $t_1 + \pi / \sqrt{M} \le t_2$. Với chặn trên, $\sin\big( \sqrt{m} (t - t_1) \big)$ có hai không điểm liên tiếp $t_1$ và $t_1 + \pi / \sqrt{m}$, và định lý với vai trò đổi cho nhau cho một không điểm của $u$ trong $(t_1, t_1 + \pi/\sqrt{m}]$. Không điểm đầu tiên như vậy là $t_2$.
:::

Trên một khoảng ngắn quanh một điểm $t$, hệ số $1 + t$ của @fig:strm-interlace gần với một hằng số, và các khoảng cách ở đó gần với $\pi / \sqrt{1 + t}$. Trên toàn bộ $[0, 10]$, ví dụ cho $\pi / \sqrt{11} = 0.947 \le t_2 - t_1 \le \pi$, và các khoảng cách $2.16, 1.58, 1.35, \dots, 0.99$ nằm trong phạm vi này.

Chương 6 đã áp dụng định lý so sánh cho phương trình Bessel ở dạng chuẩn tắc @eq:frob-bessel-normal, có hệ số $1 + (\frac14 - \nu^2)/x^2$ lớn hơn $1$ khi $\nu = 0$ và nhỏ hơn $1$ khi $\nu = 1$. @fig:strm-bessel-zeros cho thấy kết quả: khoảng cách giữa các không điểm của $J_0$ nhỏ hơn $\pi$, khoảng cách giữa các không điểm của $J_1$ lớn hơn $\pi$, và cả hai dần tới $\pi$. Các không điểm của $J_0$ và $J_1$ xen kẽ nhau, như @ex:frob-interlace đã chứng minh. Định lý tách không cho điều này, vì $J_0$ và $J_1$ là nghiệm của hai phương trình khác nhau.

::: figure fig:strm-bessel-zeros {fig=n4-strm-bessel-zeros width=1.0}
Các hàm $\sqrt{x} \, J_0$ (nét liền) và $\sqrt{x} \, J_1$ (nét đứt) trên $[0, 20]$, với các không điểm của chúng. Các không điểm của $J_0$ là $2.405, 5.520, 8.654, \dots$ với các khoảng cách $3.115, 3.134, 3.138, \dots$ nhỏ hơn $\pi$. Các không điểm của $J_1$ là $3.832, 7.016, 10.173, \dots$ với các khoảng cách $3.184, 3.158, 3.150, \dots$ lớn hơn $\pi$.
:::

## Phương trình dao động

::: definition def:strm-oscillatory (Phương trình dao động)
Phương trình $(p y')' + Q y = 0$ trên $[t_0, \infty)$ là một **phương trình dao động** khi một nghiệm $y \ne 0$ của nó có vô số không điểm. Trong trường hợp ngược lại, nó là không dao động.
:::

::: lean def:strm-oscillatory
:::

Theo @thm:strm-separation, nếu một nghiệm có vô số không điểm thì mọi nghiệm cũng vậy, vì mỗi khoảng trống của nghiệm thứ nhất chứa một không điểm của nghiệm thứ hai. Các không điểm của một nghiệm dao động dần tới vô cùng, vì một khoảng bị chặn chỉ chứa hữu hạn không điểm. Nếu $Q \ge m > 0$ và $p = 1$, phương trình là dao động theo @ex:strm-spacing, với các khoảng cách nhiều nhất là $\pi / \sqrt{m}$. Trường hợp ranh giới là phương trình Euler.

::: example ex:strm-kneser (Phương trình Euler quyết định)
Phương trình $y'' + \frac{c}{t^2} y = 0$ trên $[1, \infty)$ có các nghiệm $t^r$ với $r (r - 1) + c = 0$, như trong @ex:strm-euler. Với $c > \frac14$, chúng là $\sqrt{t} \cos(\mu \ln t - \varphi)$ với $\mu = \sqrt{c - \frac14}$, các hàm này có vô số không điểm. Với $c \le \frac14$, chúng là $c_1 t^{r_1} + c_2 t^{r_2}$, hoặc $\sqrt{t} (c_1 + c_2 \ln t)$ khi $c = \frac14$, và mỗi hàm có nhiều nhất một không điểm trong $[1, \infty)$. Bây giờ cho $y'' + Q y = 0$ với $Q$ liên tục. Nếu $Q(t) \ge c / t^2$ với một $c > \frac14$ nào đó và mọi $t$ đủ lớn, định lý so sánh đặt một không điểm của $y$ giữa hai không điểm bất kỳ của nghiệm Euler, nên phương trình là dao động. Nếu $Q(t) \le \frac{1}{4 t^2}$ với $t \ge 1$ và $y$ có hai không điểm $t_1 < t_2$, thì nghiệm $\sqrt{t}$ của phương trình Euler với $c = \frac14$ sẽ có một không điểm trong $[t_1, t_2]$, điều này sai. Vậy khi đó mọi nghiệm có nhiều nhất một không điểm trong $[1, \infty)$.
:::

Tiêu chuẩn Kneser trong ví dụ cho thấy rằng độ lớn của $Q$ so với $\frac{1}{4 t^2}$ quyết định sự dao động, chứ không phải việc $Q$ có dương hay không. Phương trình $y'' + \frac{1}{5 t^2} y = 0$ có hệ số dương và là không dao động. Phương trình Bessel ở dạng @eq:frob-bessel-normal có $Q \to 1$, và nó là dao động với mỗi $\nu$.

::: check chk:strm-sturm
1. Chứng minh rằng mọi nghiệm của $y'' + (2 + \sin t) y = 0$ có một không điểm trong mỗi khoảng có độ dài $\pi$.
2. Một nghiệm của $y'' + e^t y = 0$ có thể có các không điểm $0$ và $1$ mà không có không điểm nào ở giữa không?
3. Phương trình $y'' + \frac{1}{t^2} y = 0$ trên $[1, \infty)$ có dao động không?
:::
