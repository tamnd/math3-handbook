---
title: "Mạch điện"
source: content/C6-signal-processing/01-lti-systems/08-ltis-continuous.md
source_hash: "0d5b0f3f"
translator: agent
reviewed_by: ""
---

Các bộ làm trơn của Mục 1.1 là những chương trình. Một điện trở và một tụ điện làm cùng công việc đó trên một điện áp.

## Một điện trở và một tụ điện

Một tụ điện có điện dung $C$ và điện áp $v$ giữ điện tích $Cv$, nên dòng điện $Cv'$ chảy vào nó. Một điện trở $R$ mang dòng điện $(u - v)/R$ khi điện áp ở hai đầu của nó là $u$ và $v$. Trong mạch của @fig:ltis-rc hai dòng điện này bằng nhau, nên điện áp $v(t)$ trên tụ điện thỏa mãn
$$ RC\, v'(t) + v(t) = u(t) . $$ {#eq:ltis-rc}
Tích $RC$ là một khoảng thời gian.

Với thời gian liên tục, một tín hiệu là một hàm $f(t)$, và tích chập là tích phân $\int h(s)\, u(t - s)\, ds$ của @def:fub-convolution, ở đây với $h$ khả tích và $u$ bị chặn.

::: figure fig:ltis-rc {fig=c6-ltis-rc width=1}
(a) Mạch gồm một điện trở và một tụ điện. (b) Đáp ứng của nó khi đầu vào nhảy từ $0$ lên $1$ tại thời điểm $0$, với $RC = 1$ ms, và các giá trị của hệ thức truy hồi @eq:ltis-rc-recursion ở tốc độ $8000$ mẫu mỗi giây. Các chấm nằm trên đường cong.
:::

::: proposition prop:ltis-rc (Mạch điện như một bộ lọc) {lean="none: Mathlib has no existence and uniqueness of bounded solutions of a linear differential equation with a piecewise continuous input, given by an integral against an exponential kernel"}
Cho $u$ bị chặn và liên tục từng khúc trên $\mathbb{R}$. Trong các hàm $v$ liên tục và bị chặn, có đúng một hàm thỏa mãn @eq:ltis-rc tại mọi điểm mà $u$ liên tục, đó là
$$ v(t) = \int_0^\infty h(s)\, u(t-s)\, ds, \qquad h(t) = \frac{1}{RC}\, e^{-t/RC} \ \text{ với } t > 0, \quad h(t) = 0 \ \text{ với } t < 0 . $$ {#eq:ltis-rc-response}
Âm $u(t) = e^{2\pi i \xi t}$ cho $v = \hat h(\xi)\, u$ với
$$ \hat h(\xi) = \frac{1}{1 + 2\pi i RC\, \xi} . $$ {#eq:ltis-rc-frequency}
:::

::: proof
Nhân @eq:ltis-rc với $\frac{1}{RC} e^{t/RC}$. Vế trái trở thành đạo hàm của $e^{t/RC} v(t)$, nên với $t_0 < t$
$$ e^{t/RC}\, v(t) - e^{t_0/RC}\, v(t_0) = \frac{1}{RC} \int_{t_0}^t e^{r/RC}\, u(r)\, dr . $$ {#eq:ltis-rc-integrated}
Đẳng thức này vẫn đúng khi đi qua các bước nhảy của $u$, vì $v$ liên tục. Nếu $v$ bị chặn thì số hạng thứ hai dần tới $0$ khi $t_0 \to -\infty$. Chia cho $e^{t/RC}$ và đặt $r = t - s$ ta được @eq:ltis-rc-response. Ngược lại, hàm $v$ của @eq:ltis-rc-response bị chặn bởi $\sup \lvert u \rvert$, vì $h \ge 0$ và $\int h = 1$. Nó thỏa mãn @eq:ltis-rc-integrated, và lấy đạo hàm ta được @eq:ltis-rc.

Với âm thuần, $v(t) = e^{2\pi i \xi t} \int_0^\infty h(s)\, e^{-2\pi i \xi s}\, ds$, và tích phân bằng $\frac{1}{RC} \cdot \frac{1}{1/RC + 2\pi i \xi}$.
:::

Vậy đáp ứng tần số là biến đổi Fourier của $h$ trên đường thẳng (@def:ftr-fourier-transform), với $\xi$ tính bằng héc khi $t$ tính bằng giây. Độ lợi là $(1 + (2\pi RC\, \xi)^2)^{-1/2}$. Công suất giảm còn một nửa, tức $-3.01$ dB, tại chỗ $2\pi RC\, \xi = 1$. Với $RC = 1$ ms, điều này xảy ra tại $\xi = \frac{1}{2\pi RC} = 159.155$ héc.

## Mạch điện tại các thời điểm lấy mẫu

Bây giờ cho đầu vào không đổi giữa các mẫu, như khi một bộ chuyển đổi biến các số thành điện áp. Ta chỉ nhìn tụ điện tại các thời điểm $nT$.

::: proposition prop:ltis-rc-sampled (Mạch điện là một bộ lọc đệ quy) {lean="none: the recursion needs the solution formula of the circuit equation from prop:ltis-rc, which the Lean files do not state"}
Cho $T > 0$ và $a = e^{-T/RC}$. Cho $v$ là một nghiệm liên tục của @eq:ltis-rc với một đầu vào có $u(t) = x[n]$ trên $[nT, (n+1)T)$. Khi đó với mọi $n$, ta có đẳng thức chính xác
$$ v((n+1)T) = a\, v(nT) + (1 - a)\, x[n] . $$ {#eq:ltis-rc-recursion}
:::

::: proof
Dùng @eq:ltis-rc-integrated với $t_0 = nT$ và $t = (n+1)T$. Vế phải bằng $x[n]\, (e^{(n+1)T/RC} - e^{nT/RC})$. Chia cho $e^{(n+1)T/RC}$.
:::

Đây là hệ thức truy hồi của Mục 1.1 với thừa số $a$ thay cho $0.9$, chỉ khác là $x[n]$ tác động lên mẫu tiếp theo.

::: example ex:ltis-circuit (Mạch điện và hệ thức truy hồi của nó)
Lấy $RC = 1$ ms và $8000$ mẫu mỗi giây, nên $T = \frac{1}{8000}$ s và $a = e^{-1/8} = 0.8825$. Với bước nhảy từ $0$ lên $1$, hệ thức truy hồi cho $1 - a^n$, và mạch điện cho $1 - e^{-t/RC}$. Hai giá trị này trùng nhau tại mọi $t = nT$, như @fig:ltis-rc cho thấy. Với một đầu vào ngẫu nhiên gồm 200 bậc, phép thử trong `examples/C6/lti/` thấy hai bên khớp nhau đến $10^{-12}$.
:::

Sự trùng khớp chỉ chính xác với các đầu vào không đổi giữa các mẫu. Một âm không phải là đầu vào như vậy. Âm có tần số $\xi$ héc có $\omega = 2\pi \xi T$ radian trên mẫu. Tại $4000$ héc, nơi $\omega = \pi$, hệ thức truy hồi có độ lợi $-24.09$ dB còn mạch điện có độ lợi $-28.01$ dB.

::: check chk:ltis-continuous
1. Đầu vào của mạch luôn là $5$ vôn tại mọi thời điểm. Theo @eq:ltis-rc-frequency, điện áp trên tụ điện là bao nhiêu?
2. Một mạch có $R = 1000$ ôm và $C = 10^{-6}$ fara. Công suất của nó giảm còn một nửa tại tần số nào?
:::
