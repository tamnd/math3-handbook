---
title: Điều mà không bộ điều khiển nào làm được
source: content/C24-control-theory/01-feedback/07-fbck-limits.md
source_hash: "8711c5cf"
translator: agent
reviewed_by: ""
---

Các chứng minh của Mục 1.5 cho phép độ lợi lớn tùy ý. Một động cơ thật có một lực lớn nhất, và một cảm biến thật báo về muộn. Lấy $x' = x + u$ từ $x(0) = 2$. Ngay cả điều khiển mạnh nhất $u = -1$ cũng cho $x' = x - 1 \ge 1$ lúc ban đầu, và $x$ không bao giờ quay về. Mỗi giới hạn trong hai giới hạn này loại bỏ một số điểm xuất phát hoặc một số luật điều khiển, và ta có thể nói chính xác đó là những cái nào.

## Một cận cho điều khiển

::: proposition prop:fbck-bounded (Điều khiển bị chặn) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $x' = a x + u$ với $a > 0$ và $U = [-1, 1]$, tức là các điều khiển là các hàm đo được với $|u| \le 1$.

1. Một điểm xuất phát $x^0$ có thể được giữ cho bị chặn trên $[0, \infty)$ khi và chỉ khi $|x^0| \le 1 / a$.
2. Điểm đó có thể được đưa về $0$ trong một thời gian hữu hạn khi và chỉ khi $|x^0| < 1 / a$. Với $0 \le x^0 < 1 / a$, thời gian nhỏ nhất là $T = \frac{1}{a} \ln \frac{1}{1 - a x^0}$, và điều khiển $u = -1$ đạt được thời gian đó.
3. Với $|x^0| = 1 / a$, điều khiển duy nhất giữ cho $x$ bị chặn là $u = -a x^0$ hầu khắp nơi, và khi đó $x(t) = x^0$ với mọi $t$.
:::

::: proof
Theo @eq:fbck-variation với $\Phi(t, s) = e^{a (t - s)}$, ta có $x(t) = e^{a t} w(t)$ với $w(t) = x^0 + \int_0^t e^{-a s} u(s) \, ds$. Vì $|u| \le 1$,
$$ \Big| \int_0^t e^{-a s} u(s) \, ds \Big| \le \int_0^t e^{-a s} \, ds = \frac{1 - e^{-a t}}{a} . $$ {#eq:fbck-bounded-integral}
Ánh xạ $x \mapsto -x$, $u \mapsto -u$ biến nghiệm thành nghiệm. Vậy ta có thể giả sử $x^0 \ge 0$.

*Điểm xuất phát lớn.* Cho $x^0 > 1 / a$. Theo @eq:fbck-bounded-integral, $w(t) \ge x^0 - 1 / a > 0$, nên $x(t) \ge e^{a t} (x^0 - 1 / a)$. Vậy $x$ không bao giờ bằng $0$ và không bị chặn.

*Biên.* Cho $x^0 = 1 / a$. Khi đó
$$ x(t) = e^{a t} (\frac{e^{-a t}}{a} + \int_0^t e^{-a s} (1 + u(s)) \, ds) = \frac{1}{a} + e^{a t} \int_0^t e^{-a s} (1 + u(s)) \, ds . $$
Hàm dưới dấu tích phân không âm, nên $x(t) \ge 1 / a$, và $x$ không bao giờ tới $0$. Nếu $1 + u$ không bằng $0$ hầu khắp nơi, thì tích phân có một giá trị $\eta > 0$ tại một thời điểm $t_1$ nào đó. Với $t \ge t_1$, tích phân không nhỏ hơn $\eta$, nên $x(t) \ge 1 / a + e^{a t} \eta$, và $x$ không bị chặn. Nếu $u = -1$ hầu khắp nơi, thì $x(t) = 1 / a$ với mọi $t$. Điều này chứng minh phần 3 và trường hợp biên của phần 1 và phần 2.

*Điểm xuất phát nhỏ.* Cho $0 \le x^0 < 1 / a$. Điều khiển $u = -1$ cho $x(t) = 1 / a - e^{a t} (1 / a - x^0)$, hàm này giảm và bằng $0$ tại thời điểm $T$. Sau $T$, điều khiển $u = 0$ giữ $x = 0$. Vậy $x$ ở lại trong $[0, x^0]$. Với mọi điều khiển, @eq:fbck-bounded-integral cho $x(t) \ge e^{a t} (x^0 - (1 - e^{-a t}) / a)$, và vế phải chính là nghiệm với $u = -1$. Nghiệm đó dương trước $T$, nên không điều khiển nào tới $0$ sớm hơn.
:::

Vậy tập $[-1 / a, 1 / a]$ các điểm xuất phát mà ta có thể giữ co lại khi $a$ tăng. Một sự mất ổn định nhanh hơn cần một động cơ mạnh hơn. Với $a = 1$ và $x^0 = 0.6$, thời gian nhỏ nhất là $T = \ln 2.5 = 0.91629$. @fig:fbck-bounded vẽ nghiệm này và hai nghiệm ở biên và ở trên biên.

::: figure fig:fbck-bounded {fig=c24-fbck-bounded width=0.8}
Hệ $x' = x + u$ với điều khiển $u = -1$ từ các điểm xuất phát $0.6$, $1$ và $1.2$. Nghiệm thứ nhất tới $0$ tại $\ln 2.5$ và ở lại đó với $u = 0$. Nghiệm thứ hai ở lại tại $1$, và nghiệm thứ ba tăng. Dải tô màu chứa các điểm xuất phát $|x^0| \le 1$ có thể được giữ cho bị chặn.
:::

Khi không có cận, ta có thể giữ mọi điểm xuất phát. Luật điều khiển $u = -2 a x$ cho $x(t) = x^0 e^{-a t}$, và điều khiển vòng hở $u(t) = -a x^0 (1 - t / T) - x^0 / T$ cho $x(t) = x^0 (1 - t / T)$, bằng $0$ tại thời điểm $T$. Cả hai đều dùng điều khiển có độ lớn lớn hơn $a |x^0|$ lúc ban đầu, nên chúng vi phạm cận khi $x^0$ lớn.

## Một độ trễ trong vòng

Cho bộ điều khiển thấy trạng thái với độ trễ $\tau > 0$, và dùng luật điều khiển $u(t) = -\kappa x(t - \tau)$. Vòng kín là
$$ x'(t) = a x(t) - \kappa x(t - \tau) . $$ {#eq:fbck-delay}
Hàm $e^{\lambda t}$, với $\lambda$ phức, là nghiệm của @eq:fbck-delay khi và chỉ khi
$$ g(\lambda) = \lambda - a + \kappa e^{-\lambda \tau} = 0 . $$
Ta chỉ hỏi luật điều khiển có để lại các nghiệm mũ không tắt dần hay không. Mục này không hỏi khi đó mọi nghiệm có tắt dần hay không.

::: proposition prop:fbck-delay (Độ trễ giới hạn độ lợi) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $a > 0$ và $\tau > 0$. Có một số thực $\kappa$ sao cho @eq:fbck-delay không có nghiệm $e^{\lambda t}$ nào với $\operatorname{Re} \lambda \ge 0$ khi và chỉ khi $a \tau < 1$. Nếu $a \tau < 1$, mọi $\kappa$ với $a < \kappa < 1 / \tau$ đều có tính chất này.
:::

::: proof
Viết $\lambda = \mu + i \omega$. Phần thực và phần ảo của $g(\lambda) = 0$ là
$$ \mu - a + \kappa e^{-\mu \tau} \cos \omega \tau = 0 , \qquad \omega = \kappa e^{-\mu \tau} \sin \omega \tau . $$ {#eq:fbck-delay-parts}

*Nếu $a \tau < 1$.* Lấy $a < \kappa < 1 / \tau$, và cho $\mu \ge 0$. Nếu $\omega \ne 0$, thì $|\sin \omega \tau| < |\omega| \tau$, và phương trình thứ hai cho $|\omega| < \kappa \tau |\omega|$, nên $\kappa \tau > 1$. Điều này sai, nên $\omega = 0$. Với $\mu \ge 0$ thực, ta có $g(0) = \kappa - a > 0$ và $g'(\mu) = 1 - \kappa \tau e^{-\mu \tau} > 0$. Vậy $g(\mu) > 0$, và $g$ không có nghiệm nào với $\operatorname{Re} \lambda \ge 0$.

*Nếu $a \tau \ge 1$ và $\kappa \tau \le e^{a \tau - 1}$.* Đặt $\mu_0 = a - 1 / \tau \ge 0$. Khi đó $\tau g(\mu_0) = \kappa \tau e^{1 - a \tau} - 1 \le 0$, và $g(\mu) \to \infty$ khi $\mu \to \infty$. Định lý giá trị trung gian cho một nghiệm thực $\mu \ge \mu_0 \ge 0$ của $g$. Trường hợp này chứa mọi $\kappa \le 0$.

*Nếu $a \tau \ge 1$ và $\kappa \tau > e^{a \tau - 1}$.* Ta tìm một nghiệm của $g$ với $\theta = \omega \tau \in (0, \pi)$. Phương trình thứ hai của @eq:fbck-delay-parts nói rằng $\kappa e^{-\mu \tau} = \omega / \sin \theta$, và khi đó phương trình thứ nhất nói rằng $\mu = a - \omega \cot \theta$. Cả hai đều đúng khi và chỉ khi
$$ h(\theta) = \frac{\theta e^{a \tau - \theta \cot \theta}}{\sin \theta} = \kappa \tau , \qquad \mu = a - \frac{\theta \cot \theta}{\tau} . $$
Hàm $h$ liên tục trên $(0, \pi)$. Khi $\theta \to 0$, $\theta / \sin \theta \to 1$ và $\theta \cot \theta \to 1$, nên $h(\theta) \to e^{a \tau - 1}$. Khi $\theta \to \pi$, $\sin \theta \to 0$ từ phía trên và $\theta \cot \theta \to -\infty$, nên $h(\theta) \to \infty$. Vậy $h(\theta) = \kappa \tau$ với một $\theta$ nào đó trong $(0, \pi)$. Ngoài ra $\theta \cot \theta < 1$ trên $(0, \pi)$, vì $\tan \theta > \theta$ trên $(0, \pi / 2)$ và $\cot \theta \le 0$ trên $[\pi / 2, \pi)$. Vậy $\mu > a - 1 / \tau \ge 0$.
:::

Tại biên $a \tau = 1$, khoảng $a < \kappa < 1 / \tau$ là rỗng. Độ lợi $\kappa = a$ cho $g(0) = 0$, nên hằng số $x = 1$ là nghiệm của @eq:fbck-delay và không tắt dần. Với $a = 1$ và $\tau = 0.5$, chứng minh cho phép $1 < \kappa < 2$. Máy tính tìm được nghiệm của $g$ có phần thực lớn nhất: $-0.71557 \pm 1.28797 i$ với $\kappa = 1.5$, $-0.32582 \pm 1.94496 i$ với $\kappa = 2$, và $0.23217 \pm 2.55847 i$ với $\kappa = 3$. Một nghiệm của $g$ đi qua trục ảo tại $\omega = 2.331122$, nơi $\tan(\omega \tau) = \omega / a$ và $\kappa = (a^2 + \omega^2)^{1/2} = 2.536559$. Độ lợi lớn hơn không phải lúc nào cũng tốt hơn: trong ví dụ này, độ lợi $\kappa = 3$ cho các nghiệm của $g$ có phần thực dương, và vòng kín dao động với biên độ lớn dần.

::: check chk:fbck-limits
1. Với $x' = 2 x + u$ và $|u| \le 1$, những điểm xuất phát nào có thể được đưa về $0$? Điểm $x^0 = 0.25$ cần bao lâu?
2. Với $a = 2$ và $\tau = 1$, có một $\kappa$ nào mà với nó mọi nghiệm mũ của @eq:fbck-delay đều tắt dần không?
3. Chỉ ra rằng với $\kappa = a$, số $\lambda = 0$ là một nghiệm của $g$ với mọi $\tau$. Vì sao điều này không mâu thuẫn với mệnh đề khi $a \tau < 1$?
:::
