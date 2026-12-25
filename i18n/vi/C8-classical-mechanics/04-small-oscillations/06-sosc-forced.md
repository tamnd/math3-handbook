---
title: "Dao động cưỡng bức"
source: content/C8-classical-mechanics/04-small-oscillations/06-sosc-forced.md
source_hash: "fb1e3ea7"
translator: agent
reviewed_by: ""
---

Trong các tọa độ chuẩn, mỗi dao động chuẩn đáp ứng một lực tuần hoàn như một lò xo.

## Một lực, nhiều dao động tử

Cho một lực tác dụng lên hệ tuyến tính hóa với tốc độ $\Omega > 0$, với một cột không đổi $f$ nói lực tác dụng mạnh đến đâu lên mỗi tọa độ. Cho ma sát tác dụng theo dạng đơn giản nhất, $-\gamma T_0q'$ với $\gamma \ge 0$. Phương trình là
$$ T_0q'' + \gamma T_0q' + U_0q = \cos(\Omega t)\,f . $$ {#eq:sosc-forced}
Đặt $q = \sum_k y_ks_k$ và nhân với $s_k$. Theo @eq:sosc-orthogonal phương trình tách ra:
$$ y_k'' + \gamma y_k' + \lambda_ky_k = f_k\cos\Omega t , \qquad f_k = s_k \cdot f . $$ {#eq:sosc-forced-modes}
Một lực đặt lên một điểm mà ở đó dao động chuẩn $k$ đứng yên có $f_k = 0$ và không kích thích dao động chuẩn này.

::: proposition prop:sosc-forced (Đáp ứng với một lực tuần hoàn)
1. Cho $\gamma = 0$, và cho $\Omega^2 \ne \lambda_k$ với mỗi $k$ có $f_k \ne 0$. Khi đó
$$ q(t) = \cos(\Omega t)\sum_{f_k \ne 0}\frac{f_k}{\lambda_k - \Omega^2}\,s_k $$ {#eq:sosc-response}
là một nghiệm của @eq:sosc-forced có chu kỳ của lực.
2. Cho $\gamma = 0$, và cho $\Omega^2 = \lambda_k$ với một $k$ nào đó có $f_k \ne 0$. Khi đó mọi nghiệm của @eq:sosc-forced không bị chặn, và không nghiệm nào tuần hoàn.
3. Cho $\gamma > 0$, và cho $U_0$ xác định dương. Khi đó có đúng một nghiệm có chu kỳ $2\pi/\Omega$, và mọi nghiệm tiến đến nó khi $t \to \infty$. Trong nghiệm đó $y_k$ là một dao động với biên độ
$$ \frac{\lvert f_k\rvert}{\sqrt{(\nu_k^2 - \Omega^2)^2 + \gamma^2\Omega^2}} . $$ {#eq:sosc-amplitude}
Nếu $f_k \ne 0$ và $\gamma^2 < 2\nu_k^2$, thì biên độ này lớn nhất tại $\Omega = \sqrt{\nu_k^2 - \gamma^2/2}$.
:::

::: proof
1. Hàm $y_k = f_k\cos(\Omega t)/(\lambda_k - \Omega^2)$ là nghiệm của @eq:sosc-forced-modes khi $f_k \ne 0$, và $y_k = 0$ là nghiệm khi $f_k = 0$.

2. Theo @prop:lsys-resonance một nghiệm của phương trình với $k$ này là $f_kt\sin(\Omega t)/(2\Omega)$. Mỗi nghiệm khác sai khác nó một $A\cos(\Omega t - \delta)$, vốn bị chặn. Vậy $y_k$ không bị chặn với mọi nghiệm, và $q$ cũng vậy. Một hàm tuần hoàn liên tục thì bị chặn.

3. Với mỗi $k$ phương trình @eq:sosc-forced-modes có một nghiệm tuần hoàn với biên độ @eq:sosc-amplitude, theo công thức @eq:lsys-amplitude nhân với $\lvert f_k\rvert$. Hai nghiệm sai khác nhau một nghiệm của $y'' + \gamma y' + \nu_k^2y = 0$. Các nghiệm đặc trưng của phương trình này có phần thực âm, vì $\gamma > 0$ và $\nu_k^2 > 0$, nên hiệu tiến đến $0$. Một hàm tuần hoàn tiến đến $0$ thì bằng $0$, nên chỉ có một nghiệm tuần hoàn. Vị trí của cực đại là một phần của @prop:lsys-resonance.
:::

::: lean prop:sosc-forced
:::

Tại cộng hưởng không có ma sát, nghiệm tăng như $t$. Trong một hệ thực, ma sát hoặc các số hạng phi tuyến chặn sự tăng này lại.

## Hai khối lượng

::: example ex:sosc-resonance (Một lực lên một trong hai khối lượng)
Lấy chuỗi của @eq:sosc-chain với $n = 2$ và $k/m = 1$, và cho lực $\cos\Omega t$ tác dụng lên khối lượng thứ nhất. Các dao động chuẩn có $\lambda_1 = 1$ với $s_1 = \frac{1}{\sqrt2}(1, 1)$ và $\lambda_2 = 3$ với $s_2 = \frac{1}{\sqrt2}(1, -1)$. Vậy $f_1 = f_2 = \frac{1}{\sqrt2}$, và @eq:sosc-response cho
$$ q_1 = \frac{2 - \Omega^2}{(1 - \Omega^2)(3 - \Omega^2)}\cos\Omega t , \qquad q_2 = \frac{1}{(1 - \Omega^2)(3 - \Omega^2)}\cos\Omega t . $$ {#eq:sosc-two-masses}
Các biên độ tăng không bị chặn khi $\Omega$ tiến đến $1$ hoặc $\sqrt3$. Khi có ma sát hai đỉnh là hữu hạn (@fig:sosc-resonance). Với $\Omega = \sqrt2$ khối lượng thứ nhất, khối lượng mà ta đẩy, lại đứng yên. Khối lượng thứ hai chuyển động như $-\cos\sqrt2t$, và lò xo giữa chúng triệt tiêu lực tại mỗi thời điểm. Số $\sqrt2$ là tần số của khối lượng thứ hai khi khối lượng thứ nhất bị giữ. Theo @prop:sosc-interlace nó nằm giữa $1$ và $\sqrt3$.
:::

::: figure fig:sosc-resonance {fig=c8-sosc-resonance width=0.85}
Biên độ của khối lượng thứ nhất trong @ex:sosc-resonance theo tốc độ $\Omega$ của lực, không có ma sát và với $\gamma = 0.1$. Các đường nét đứt đánh dấu các tần số chuẩn $1$ và $\sqrt3$. Không có ma sát, biên độ không bị chặn gần chúng, và nó bằng $0$ tại $\Omega = \sqrt2$.
:::

::: pitfall pit:sosc-resonance (Tại cộng hưởng không có đáp ứng tuần hoàn)
Công thức @eq:sosc-response có mẫu số bằng không tại $\Omega^2 = \lambda_k$. Điều này không có nghĩa là một chuyển động tuần hoàn có biên độ vô hạn, vì không có nghiệm tuần hoàn nào cả. Chuyển động $t\sin(\Omega t)/(2\Omega)$ xuất phát từ trạng thái nghỉ và hữu hạn tại mỗi thời điểm, và nó tăng theo $t$.
:::

::: check chk:sosc-forced
1. Lực trong @ex:sosc-resonance tác dụng như nhau lên cả hai khối lượng, $f = (1, 1)$. Tại những tốc độ $\Omega$ nào có cộng hưởng?
2. Phân tử của @ex:sosc-co2 chịu một lực $\cos(\Omega t)\,(1, 0, 0)$ dọc theo đường thẳng, không có ma sát. Dao động không làm gì?
3. Với $y'' + 0.1y' + y = \cos\Omega t$, tìm biên độ tại $\Omega = 1$, và so sánh nó với biên độ khi $\Omega$ gần $0$.
:::
