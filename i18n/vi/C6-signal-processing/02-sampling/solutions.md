---
title: "Lời giải"
source: content/C6-signal-processing/02-sampling/solutions.md
source_hash: "9785f57b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:smpl-opening
1. Đó là các số $|1 - 8j|$ và $1 + 8j$, tính theo kHz: $1, 7, 9, 15, 17, 23, 25$.
2. $49 - 2 \cdot 24 = 1$, và số này nằm trong $(-12, 12]$. Bánh xe có vẻ quay tới, mỗi giây một vòng.
:::

::: answer chk:smpl-spectrum
1. Các bản sao dời đi $\pm 5000$ trải từ $5000 - 3000 = 2000$ trở ra. Vậy tổng có thể sai khi $2000 \le |\xi| \le 2500$.
2. $\sum_n (-1)^n e^{-\pi n^2} = \sum_k e^{-\pi(k + 1/2)^2}$. Giá trị là $0.9136$. Ở vế phải, hai số hạng là đủ, $2e^{-\pi/4} = 0.9119$, và hai số hạng tiếp theo thêm $0.0017$.
:::

::: answer chk:smpl-space
1. Các hàm $\operatorname{sinc}(t)$ và $\operatorname{sinc}(t - 3)$ trực giao, nên tích phân thứ nhất bằng $0$. Với $F = 2$ và $n = 0$, chuẩn của $\sqrt2 \operatorname{sinc}(2t)$ bằng $1$, nên tích phân thứ hai bằng $\frac12$.
2. Cả hai đều bằng $0$. Ở đây hai sai số bằng nhau, dù không dùng bộ lọc nào.
:::

::: answer chk:smpl-oversampling
1. Có. Các độ lớn $|\operatorname{sinc}(\frac n2)| = \frac{2}{\pi|n|}$ trên các $n$ lẻ có tổng vô hạn. Các sai số có độ lớn $\varepsilon$ mang dấu của $\operatorname{sinc}(\frac n2)$ cộng dồn lại mà không có chặn nào. Một $\hat g$ trơn hơn trong chứng minh của @thm:smpl-missing sửa được điều này.
2. Với một $E$ vô hạn, hàm $V$ không còn là một đa thức sai khác một thừa số. Nó có thể bằng $0$ trên cả tập $\frac\pi\lambda < |\omega| \le \pi$ mà không cần $v = 0$. Chẳng hạn, cho $E$ là tập mọi số nguyên và $v$ là các mẫu của $f$.
:::

::: answer chk:smpl-hold
1. Tại các bội $kF$ với $k \ne 0$. Một hằng số vẫn là hằng số đó, và mọi bản sao của tần số $0$ của nó rơi vào các không điểm của thừa số.
2. Nó được chia cho $4$.
:::

::: answer chk:smpl-quantization
1. Bước là $\frac{2}{4096} = 0.000488$ vôn, và sai số lớn nhất là một nửa của bước, $0.000244$ vôn.
2. Khi không có nhiễu rung, đầu ra là $0$ và sai số luôn là $-0.3\, \Delta$. Khi có trừ nhiễu rung, sai số có phân phối đều trên $(-\frac\Delta2, \frac\Delta2]$.
:::

::: answer chk:smpl-sigma-delta
1. Các bit là $1, 1, -1, 1, 1, 1, -1, 1$ với các trạng thái $-\frac12, -1, \frac12, 0$ rồi lại như thế một lần nữa. Trung bình là $\frac{6 - 2}{8} = \frac12$.
2. Mỗi bước cộng $x[n] - q[n] \ge 1.1 - 1 = 0.1$ vào trạng thái. Vậy trạng thái tăng mãi mà không có chặn nào. Mỗi bước, một bit không trả được quá $1$.
:::

::: answer chk:smpl-irregular
1. $B = 10$ và $\frac aB = 3$ là một số nguyên, nên tốc độ là $20$ kHz. Vì $33 - 40 = -7$, âm đó gập về $7$ kHz.
2. Hàm $h - h(t_j)$ sẽ bằng $0$ tại đầu mút trái của một khoảng có độ dài đến $\delta$. Sau khi lấy đối xứng, khoảng có độ dài $2\delta$, nên thừa số sẽ là $2\delta W$. Khi đó phương pháp cần các khoảng cách dưới $\frac{1}{2W}$.
:::

::: answer chk:smpl-rate
1. $\cos(\frac{3\pi \cdot 2n}{4}) = \cos(\frac{3\pi n}{2}) = \cos(\frac{\pi n}{2})$. Âm này bị gập, vì $\frac{3\pi}{4} > \frac\pi2$.
2. $\frac{32000}{48000} = \frac23$, nên $L = 2$ và $M = 3$. Băng tần kết thúc tại số nhỏ hơn trong hai số $24000$ và $16000$ Hz, tức $16000$ Hz.
:::

## Lời giải

::: solution exr:smpl-five-thousand
Ở đây $r = 5000 > 4000$, nên $\nu_0 = 3000$ và $s = -1$. Bạn nghe thấy $3000$ Hz, và các mẫu là các mẫu của $-\sin(2\pi \cdot 3000\, t)$. Với $n = 0, 1, 2$, cả hai danh sách đều là $0$, $\sin(\frac{5\pi}{4}) = -\sin(\frac{3\pi}{4}) = -0.7071$ và $\sin(\frac{5\pi}{2}) = -\sin(\frac{3\pi}{2}) = 1$.
:::

::: solution exr:smpl-eighty-decibels
Ta cần $6.0206\, B + 1.7609 \ge 80$, nên $B \ge 12.995$. Điều này cho $B = 13$, với tỉ số $6.0206 \cdot 13 + 1.7609 = 80.03$ dB.
:::

::: solution exr:smpl-every-second
1. $w[n] = \frac12(1 + (-1)^n)$, và $(-1)^n = e^{-i\pi n}$. Vậy biến đổi là $\frac12 \sum_n x[n]\, e^{-in\omega} + \frac12 \sum_n x[n]\, e^{-in(\omega + \pi)}$.
2. Số hạng thứ hai bằng $0$ khi $|\omega| < \frac\pi2$, vì khi đó $\omega + \pi$ cách mọi bội của $2\pi$ một khoảng lớn hơn $\frac\pi2$. Bộ lọc lý tưởng có độ lợi $2$ khi $|\omega| < \frac\pi2$ và $0$ ở những chỗ khác trả lại $\hat x(\omega)$.
:::

::: solution exr:smpl-radio-band
$B = 20$ và $\frac aB = 4.4$, nên $m = 4$. Tốc độ là $\frac{2 \cdot 108}{5} = 43.2$ MHz, cho dải rộng hơn từ $\frac45 \cdot 108 = 86.4$ đến $108$ MHz. Vì $100 - 2 \cdot 43.2 = 13.6 < 21.6$, đài đó gập về $13.6$ MHz.
:::

::: solution exr:smpl-folding
*Phần 1.* $2\pi(\nu - jF)\frac nF = 2\pi\nu\frac nF - 2\pi jn$. Côsin có chu kỳ $2\pi$ và là hàm chẵn.

*Phần 2.* Cho $q = \lfloor \nu/F \rfloor$, nên $\nu = qF + r$. Nếu $r \le \frac F2$, lấy $j = q$, và $|\nu - jF| = r$. Nếu $r > \frac F2$, lấy $j = q + 1$, và $|\nu - jF| = F - r < \frac F2$. Vậy $\nu_0$ có dạng ta muốn.

Cho $|\nu - jF|$ và $|\nu - kF|$ đều nằm trong $[0, \frac F2]$ với $j \ne k$. Theo bất đẳng thức tam giác, $F \le |j - k| F \le |\nu - jF| + |\nu - kF| \le F$. Vậy dấu bằng xảy ra ở mọi chỗ, và cả hai số đều bằng $\frac F2$. Do đó giá trị là duy nhất, kể cả khi hai số nguyên $j$ cùng cho nó. Giá trị $0$ chỉ ứng với một $j$.

*Phần 3.* Nếu $r \le \frac F2$ thì $\nu = qF + \nu_0$, và $\sin(2\pi\nu\frac nF) = \sin(2\pi qn + 2\pi\nu_0\frac nF) = \sin(2\pi\nu_0\frac nF)$. Nếu $r > \frac F2$ thì $\nu = (q + 1)F - \nu_0$, và cũng bước đó cho $\sin(-2\pi\nu_0\frac nF)$. Với $\nu_0 = 0$ mọi giá trị đều bằng $0$, và với $\nu_0 = \frac F2$ chúng là $\sin(\pi n) = 0$.

*Phần 4.* Lấy $n = 1$. Góc $\frac{2\pi\nu_0}{F}$ nằm trong $[0, \pi]$, nơi côsin giảm nghiêm ngặt. Vậy các $\nu_0$ khác nhau cho các mẫu khác nhau.
:::

::: solution exr:smpl-folded-phase
1. Theo chứng minh của @prop:smpl-folding, $2\pi\nu\frac nF = 2\pi s\nu_0\frac nF$ cộng với một bội của $2\pi$. Vậy $\cos(2\pi\nu\frac nF + \varphi) = \cos(2\pi s\nu_0\frac nF + \varphi) = \cos(2\pi\nu_0\frac nF + s\varphi)$, vì côsin là hàm chẵn và $s = \pm1$. Với $\varphi = -\frac\pi2$, vế trái là một sin, và vế phải là $\cos(2\pi\nu_0\frac nF - s\frac\pi2) = s\sin(2\pi\nu_0\frac nF)$.
2. Các mẫu của sin thứ hai là các mẫu của $-\sin(2\pi \cdot 3000\, t)$. Mọi mẫu của tổng bằng $0$, dù âm thanh thì to.
3. Các mẫu là $\cos(\pi n + \varphi) = (-1)^n \cos\varphi$. Chúng cho $\cos\varphi$ và không cho gì thêm. Nói riêng, $\varphi$ và $-\varphi$ trông như nhau, còn $\varphi = \frac\pi2$ cho sự im lặng.
:::

::: solution exr:smpl-hold
1. Biến đổi là $\int_{n/F}^{(n+1)/F} e^{-2\pi it\xi} \, dt$. Khoảng này có trung điểm $\frac{n + 1/2}{F}$, nên giá trị là $e^{-2\pi i(n + 1/2)\xi/F}$ nhân với $\int_{-1/(2F)}^{1/(2F)} e^{-2\pi it\xi} \, dt = \frac1F \operatorname{sinc}(\frac \xi F)$. Nhân với $x[n]$ rồi cộng lại. Tổng các chuẩn $L^1$ là $\frac1F \sum_n |x[n]| < \infty$, nên ta được phép cộng các biến đổi theo từng số hạng. Tổng của $x[n]\, e^{-2\pi in\xi/F}$ là $\hat x(\frac{2\pi\xi}{F})$.
2. Hàm $\Lambda(s)$ bằng $1 - |s|$ khi $|s| \le 1$ và bằng $0$ ở những chỗ khác. Tổng có giá trị $x[n]$ tại $\frac nF$ và tuyến tính ở giữa, nên nó là $Lx$. Biến đổi của $\Lambda$ là $\operatorname{sinc}(\xi)^2$, và biến đổi của $\Lambda(Ft - n)$ là $\frac1F e^{-2\pi in\xi/F} \operatorname{sinc}(\frac \xi F)^2$. Cộng lại như trên.
3. Vì $a < t < b$, thừa số $(t - a)(t - b)$ khác $0$, và $c$ tồn tại. Hàm $\varphi$ bằng $0$ tại $a$, $t$ và $b$. Theo định lý Rolle, $\varphi'$ có một không điểm trong $(a, t)$ và một không điểm trong $(t, b)$, nên $\varphi''$ có một không điểm $\tau$ nằm giữa chúng. Trên $[a, b]$, $\varphi'' = f'' - 2c$, nên $c = \frac12 f''(\tau)$. Do đó
$$ |f(t) - Lx(t)| = \frac12 |f''(\tau)|\, (t - a)(b - t) \le \frac M2 \cdot \frac{1}{4F^2} = \frac{M}{8F^2} , $$
vì tích $(t - a)(b - t)$ lớn nhất tại điểm giữa của khoảng.
:::

::: solution exr:smpl-lost-sample-three
1. Theo @eq:smpl-one-lost, $f(0) = \frac12 \sum_{n \ne 0} \operatorname{sinc}(\frac n3) f(n)$. Thừa số bằng $0$ với các bội của $3$, nên các mẫu đó không đóng góp gì.
2. Hàm này có đúng băng tần cần thiết, vì $\operatorname{sinc}(\frac t6)^2$ có biến đổi là một hàm tam giác trên $[-\frac16, \frac16]$. Các giá trị là

| $n$ | 1 | 2 | 4 | 5 |
| --- | --- | --- | --- | --- |
| $\operatorname{sinc}(\frac n3)$ | 0.8270 | 0.4135 | -0.2067 | -0.1654 |
| $f(n)$ | 0.9119 | 0.6839 | 0.1710 | 0.0365 |

Hai số hạng ứng với $n$ và $-n$ bằng nhau, nên thừa số $\frac12$ bị triệt tiêu. Các số hạng có $|n| \le 2$ cho $0.7541 + 0.2828 = 1.0369$, và các số hạng có $|n| \le 5$ cho $0.9955$. Giá trị đúng là $1$.
:::

::: solution exr:smpl-downsampling
Các tổng hội tụ tuyệt đối, nên ta được phép đổi thứ tự của chúng:
$$ \frac1M \sum_{j=0}^{M-1} \hat x\Big( \frac{\omega + 2\pi j}{M} \Big) = \sum_k x[k]\, e^{-ik\omega/M} \cdot \frac1M \sum_{j=0}^{M-1} e^{-2\pi ijk/M} . $$
Nếu $M$ chia hết $k$ thì mọi số hạng của tổng bên trong bằng $1$, và trung bình bằng $1$. Nếu không, đó là một tổng cấp số nhân có công bội $z = e^{-2\pi ik/M} \ne 1$ với $z^M = 1$, nên nó là $\frac{z^M - 1}{z - 1} = 0$. Chỉ còn lại $k = Mn$, và kết quả là $\sum_n x[Mn]\, e^{-in\omega}$.

Trong ví dụ, $\hat x(\omega) = \frac{1}{1 - ae^{-i\omega}}$. Đặt $z = e^{-i\omega/2}$. Công thức cho $\frac12 \big( \frac{1}{1 - az} + \frac{1}{1 + az} \big) = \frac{1}{1 - a^2z^2} = \frac{1}{1 - a^2e^{-i\omega}}$. Đây là biến đổi của $x[2n] = (a^2)^n$, đúng như phải có.
:::

::: solution exr:smpl-exchange-rates
Vế trái tại $n$ là $(\uparrow_L x)[Mn]$. Nó bằng $x[\frac{Mn}{L}]$ nếu $L$ chia hết $Mn$, và bằng $0$ trong trường hợp còn lại. Vế phải là $(\downarrow_M x)[\frac nL] = x[\frac{Mn}{L}]$ nếu $L$ chia hết $n$, và bằng $0$ trong trường hợp còn lại. Nếu $L$ và $M$ không có ước chung nào lớn hơn $1$ thì $L$ chia hết $Mn$ đúng khi nó chia hết $n$, và hai vế bằng nhau.

Cho $d > 1$ là ước của cả hai, và lấy $n = \frac Ld$. Khi đó $L$ chia hết $Mn = \frac Md L$ nhưng không chia hết $n$. Vế trái là $x[\frac Md]$, còn vế phải là $0$. Vậy chúng khác nhau với một $x$ nào đó. Khi $L = M = 2$, vế trái là $x$, còn vế phải là $x$ với giá trị $0$ tại mọi thời điểm lẻ.
:::

::: solution exr:smpl-sigma-delta-state
1. Cho $v = u[n-1] + x[n]$. Khi đó $|v| \le 2$. Nếu $0 \le v \le 2$ thì $q[n] = 1$ và $u[n] = v - 1 \in [-1, 1]$. Nếu $-2 \le v < 0$ thì $q[n] = -1$ và $u[n] = v + 1 \in [-1, 1)$. Quy nạp từ $u[0]$, ta chứng minh được phần thứ nhất của bổ đề.
2. Cho $y = u[n] - x[n]$, nên $|y| \le 2$. Ta cần $u[n-1] = y + q[n]$. Đặt $q[n] = -1$ nếu $y \ge 0$ và $q[n] = 1$ nếu $y < 0$. Trong cả hai trường hợp $|u[n-1]| \le 1$, như trong phần thứ nhất, và $u[n] = u[n-1] + x[n] - q[n]$. Bắt đầu với $u[0]$ và đi lùi qua $n = 0, -1, -2, \dots$. Ta được mọi trạng thái và mọi bit với $n \le 0$.
3. Theo cách dựng, $u[n-1] + x[n] = u[n] + q[n]$. Nếu $q[n] = 1$ thì số này ít nhất bằng $0$, đúng như quy tắc đòi hỏi. Nếu $q[n] = -1$ thì số này là $u[n] - 1$, một số âm trừ khi $u[n] = 1$. Vậy ngoại lệ duy nhất là $u[n] = 1$. Khi đó $v = 0$ và quy tắc lấy bit $1$, nhưng bước lùi lấy $-1$. Bổ đề và @thm:smpl-sigma-delta chỉ dùng phương trình của các trạng thái, nên ngoại lệ này không gây hại gì.
:::

::: solution exr:smpl-nyquist-loss
1. Chọn các số $c_n$ bất kỳ với $n \in E$. Hàm $\sum_{n \in E} c_n \operatorname{sinc}(Ft - n)$ có băng tần giới hạn trong $[-\frac F2, \frac F2]$. Các mẫu của nó là $c_n$ với $n \in E$ và $0$ với mọi $n$ khác. Cộng nó vào $f$. Các mẫu đã biết không thay đổi, còn các mẫu bị mất thay đổi một lượng tùy ý.
2. Vì $f$ khả tích, $\hat f$ liên tục. Nó bằng $0$ với hầu hết $|\xi| > \frac F2$, nên $\hat f(\frac F2) = 0$ do tính liên tục. Vì các mẫu có tổng độ lớn hữu hạn, $\hat x$ cũng liên tục. Theo phần 2 của @thm:smpl-spectrum, $\hat x(\omega) = F\hat f(\frac{F\omega}{2\pi})$ với hầu hết $\omega \in [-\pi, \pi]$, và do đó với mọi $\omega$ như vậy. Tại $\omega = \pi$, điều này cho $\sum_n x[n](-1)^n = 0$. Nếu mất một mẫu, hãy giải phương trình này để tìm nó.
3. Hàm đó là
$$ \frac{\sin \pi t}{\pi} \Big( \frac1t - \frac{1}{t - 1} \Big) = -\frac{\sin \pi t}{\pi t(t - 1)} . $$
Nó liên tục và giảm như $\frac{1}{t^2}$, nên nó khả tích. Các mẫu của nó ở tốc độ $1$ bằng $1$ tại $n = 0$ và $n = 1$ và bằng $0$ ở những chỗ khác, và tổng của chúng với các dấu $(-1)^n$ bằng $0$, đúng như phải có. Vậy hàm này và hàm $0$ trùng nhau tại mọi $n$ trừ $0$ và $1$.
:::

::: solution exr:smpl-constant-input
1. Mọi đầu ra bằng nhau, nên trung bình là $Q(x) = m\Delta$ khi $\theta < \frac12$ và $(m + 1)\Delta$ khi $\theta \ge \frac12$. Nó chỉ bằng $x$ khi $\theta = 0$. Đo thêm nhiều lần cũng không giúp gì.
2. Đặt $U = \frac D\Delta + \frac12$, có phân phối đều trên $[0, 1)$. Khi đó $Q(x + D) = \Delta\lfloor m + \theta + U \rfloor = \Delta(m + \lfloor \theta + U \rfloor)$. Phần nguyên cuối cùng bằng $1$ nếu $U \ge 1 - \theta$, điều này có xác suất $\theta$, và bằng $0$ trong trường hợp còn lại. Vậy trung bình là $\Delta(m + \theta) = x$, và phương sai là $\theta(1 - \theta)\Delta^2$.
3. Phương sai của trung bình của $N$ đầu ra là $\frac{\theta(1 - \theta)\Delta^2}{N} \le \frac{\Delta^2}{4N}$, với dấu bằng khi $\theta = \frac12$. Độ lệch chuẩn không quá $\frac{\Delta}{2\sqrt N}$, nên $N = 2500$. Khi có trừ nhiễu rung, phương sai là $\frac{\Delta^2}{12N}$ với mọi $x$, và $\frac{10000}{12} = 833.3$ cho $N = 834$.
:::

::: solution exr:smpl-bad-folding
1. Hàm $\psi(\xi - k)$ bằng $0$ ở ngoài $[k - \frac12, k + \frac12]$. Vậy với $k \ge 1$, biến đổi của $f_M$ bằng $0$ trong $[-\frac12, \frac12]$, sai khác một tập có độ đo không, và $P_1 f_M = 0$. $M$ mảnh này không chồng lên nhau, nên $\lVert f_M \rVert^2 = M\lVert \psi \rVert^2$.
2. Cho $g$ là hàm có $\hat g = \psi$. Khi đó $f_M(t) = g(t) \sum_{k=1}^{M} e^{2\pi ikt}$, và $f_M(n) = M g(n)$ với $n$ nguyên. Vì $g \in \mathcal{B}_1$, chuỗi lấy mẫu của nó là $g$. Vậy $Sf_M = Mg$, với chuẩn $M\lVert \psi \rVert$.
3. Phổ của $f_M$ và phổ của $Mg$ không chồng lên nhau, nên
$$ \lVert f_M - Sf_M \rVert^2 = M\lVert \psi \rVert^2 + M^2\lVert \psi \rVert^2 = (1 + M)\, \lVert f_M \rVert^2 . $$
$M$ mảnh gập về cùng một chỗ, và ở đó các biên độ của chúng cộng lại, chứ không phải các năng lượng. Để có một hàm thực, dùng $k = \pm1, \dots, \pm M$ và một $\psi$ thực và chẵn. Khi đó thừa số là $\sqrt{1 + 2M}$.
:::

::: hint exr:smpl-second-order
1. $u[n] = v[n] - v[n-1]$. Lấy hiệu của đẳng thức này tại $n$ và tại $n - 1$.
2. Lấy tổng từng phần hai lần, với $h = \frac1\lambda$ và $G_n = g_1(Wt - nh)$. Sai phân cấp hai $G_n - 2G_{n+1} + G_{n+2}$ là tích phân của $g_1''$ nhân với một hàm tam giác có chiều cao $h$ trên một khoảng có độ dài $2h$. Lấy mọi $n$ cùng lúc, các hàm tam giác cộng lại thành hằng số $h$. Vậy tổng các độ lớn không quá $h\int |g_1''|$. Thừa số $\frac1\lambda$ đứng trước chuỗi cho thừa số $h$ thứ hai.
3. Hãy theo dõi cặp $(u[n], v[n])$ như một điểm trong mặt phẳng. Chừng nào bit không đổi và đầu vào là hằng, điểm này chuyển động dọc theo một parabol. Tìm một miền mà không bước nào ra khỏi được, trước hết bằng một chương trình với đầu vào hằng.
:::

::: hint exr:smpl-landau
Cho $A$ là toán tử giữ các tần số trong $T$, rồi giữ các thời điểm trong một khoảng $I$ có độ dài $R$, rồi lại giữ các tần số trong $T$. Vết của nó là $|T|R$. Chứng minh rằng tổng bình phương các trị riêng của nó bằng $|T|R$ trừ một số hạng nhỏ so với $R$. Vậy khoảng $|T|R$ trị riêng gần $1$, và hầu hết các trị riêng khác gần $0$. Nếu số thời điểm lấy mẫu ở gần $I$ ít hơn số trị riêng gần $1$ thì một tổ hợp của các hàm riêng bằng $0$ tại mọi thời điểm này. Năng lượng của nó gần như nằm trọn trong $I$, và tổng bình phương các mẫu của nó nhỏ, vì các thời điểm cách nhau ít nhất $d$. Điều này mâu thuẫn với tính ổn định.
:::

::: solution exr:smpl-sigma-delta-run
Chương trình nằm trong `examples/C6/sampling/sigmadelta.go`, và bảng trong @sec:smpl-sigma-delta có các kết quả: $0.2126$, $0.0832$, $0.0264$, $0.0081$ và $0.0051$. Một lưới thời điểm $t$ khác làm thay đổi chữ số cuối. Khi dùng dấu của từng mẫu mà không có bộ nhớ, các sai số là $1.2207$, $1.2133$, $1.2113$, $1.2108$ và $1.2105$. Chúng không nhỏ đi khi tốc độ tăng. Lúc đó các bit mô tả hàm bằng $1$ ở nơi $f \ge 0$ và bằng $-1$ ở những chỗ khác, một hàm đã quên mất $f$ lớn bao nhiêu.
:::

::: solution exr:smpl-lean
```lean
import Mathlib

theorem smpl_sinc_le_one (x : ℝ) : |Real.sinc x| ≤ 1 :=
  Real.abs_sinc_le_one x

theorem smpl_sinc_zero : Real.sinc 0 = 1 :=
  Real.sinc_zero

theorem smpl_sinc_int (n : ℤ) (hn : n ≠ 0) : Real.sinc (Real.pi * n) = 0 := by
  have h : Real.pi * n ≠ 0 :=
    mul_ne_zero Real.pi_ne_zero (Int.cast_ne_zero.mpr hn)
  rw [Real.sinc_of_ne_zero h, mul_comm, Real.sin_int_mul_pi, zero_div]
```

Mathlib chứng minh chặn thứ nhất từ $|\sin x| \le |x|$. Mệnh đề thứ ba dùng định nghĩa của `Real.sinc` ở ngoài $0$.
:::
