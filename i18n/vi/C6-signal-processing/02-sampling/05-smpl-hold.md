---
title: "Giữ mẫu và nối mẫu"
source: content/C6-signal-processing/02-sampling/05-smpl-hold.md
source_hash: "a94f8798"
translator: agent
reviewed_by: ""
---

Một chiếc loa cần điện áp tại mọi thời điểm, chứ không cần một danh sách. Mỗi giá trị của chuỗi lấy mẫu lại cần tất cả các mẫu, trong quá khứ và trong tương lai. Vì vậy bộ chuyển đổi trong điện thoại làm một việc đơn giản hơn. Nó giữ điện áp bằng mẫu vừa có cho đến khi mẫu tiếp theo đến. Đường bậc thang này cách hàm đúng bao xa?

## Bậc thang và đoạn thẳng

Lấy các mẫu $3$, $5$, $4$ tại các thời điểm $0$, $1$, $2$. Đường bậc thang bằng $3$ trên $[0, 1)$ và bằng $5$ trên $[1, 2)$. Nối các điểm bằng đoạn thẳng thì được $4$ tại thời điểm $\frac12$ và $4.5$ tại thời điểm $\frac32$.

::: definition def:smpl-hold (Khâu giữ bậc không)
Cho $x$ là một tín hiệu ở tốc độ $F$. **Khâu giữ bậc không** của $x$ là hàm $Hx$ với $Hx(t) = x[n]$ khi $\frac nF \le t < \frac{n + 1}{F}$. Hàm $Lx$ liên tục, có các giá trị $x[n]$ tại các thời điểm $\frac nF$, và tuyến tính giữa các thời điểm đó.
:::

::: lean def:smpl-hold
:::

::: proposition prop:smpl-hold (Thừa số của khâu giữ và của phép nối) {lean="none: the Fourier transforms of the hold and line signals need the Fourier transform of a box and a triangle in sinc form, which Mathlib does not have"}
Cho $F > 0$, và cho $x$ là một tín hiệu có $\sum_n |x[n]| < \infty$. Với mọi $\xi$ thực
$$ \widehat{Hx}(\xi) = \frac1F\, e^{-\pi i \xi/F} \operatorname{sinc}\Big( \frac \xi F \Big)\, \hat x\Big( \frac{2\pi \xi}{F} \Big) \quad \text{và} \quad \widehat{Lx}(\xi) = \frac1F \operatorname{sinc}\Big( \frac \xi F \Big)^2 \hat x\Big( \frac{2\pi \xi}{F} \Big) . $$ {#eq:smpl-hold}
Nếu $x[n] = f(\frac nF)$ với một hàm thực $f$ có đạo hàm cấp hai liên tục và $|f''| \le M$ thì $|f(t) - Lx(t)| \le \frac{M}{8F^2}$ với mọi $t$.
:::

Ý tưởng của chứng minh là: $Hx$ là một tổng các hàm hộp, mỗi mẫu một hàm, còn $Lx$ là một tổng các hàm tam giác, và một hàm tam giác là tích chập của hai hàm hộp. @exr:smpl-hold yêu cầu viết ra các chi tiết.

Nếu $f$ thỏa mãn các giả thiết trong phần 1 của @thm:smpl-spectrum thì ta thay được @eq:smpl-spectrum vào @eq:smpl-hold. Khi đó $\widehat{Hx}(\xi) = e^{-\pi i \xi/F} \operatorname{sinc}(\frac \xi F) \sum_k \hat f(\xi + kF)$. Vậy đường bậc thang có ba tác dụng. Thừa số $e^{-\pi i \xi/F}$ là một độ trễ nửa bước. Thừa số $\operatorname{sinc}(\frac \xi F)$ làm yếu các âm cao của băng tần. Còn các bản sao với $k \ne 0$ thì nhỏ hơn nhưng vẫn còn đó. @fig:smpl-hold cho thấy các thừa số.

::: figure fig:smpl-hold {fig=c6-smpl-hold width=0.95}
(a) Một hàm (nét mảnh), các mẫu của nó, khâu giữ bậc không của các mẫu (nét liền) và các đoạn thẳng nối các mẫu (nét đứt), với $F = 1$. (b) Thừa số $|\operatorname{sinc}(\frac \xi F)|$ của khâu giữ (nét liền) và $\operatorname{sinc}(\frac \xi F)^2$ của các đoạn thẳng (nét đứt).
:::

Tính theo [[decibel|đêxiben]], một độ lợi $g$ là $20 \log_{10} g$. Tại $\xi = \frac F2$, khâu giữ có độ lợi $\operatorname{sinc}(\frac12) = \frac2\pi$, tức $-3.92$ dB. Các đoạn thẳng có độ lợi bằng bình phương của số đó, tức $-7.84$ dB.

::: example ex:smpl-hold (Một âm sau khâu giữ)
Âm $\cos(2\pi \cdot 1000\, t)$ được lấy mẫu với $8000$ mẫu mỗi giây rồi được giữ. Trong băng tần có âm tại $1000$ Hz với độ lợi $\operatorname{sinc}(\frac18) = 0.974$, tức mất $0.22$ dB. Các bản sao của âm nằm tại $8000 - 1000 = 7000$ Hz với độ lợi $|\operatorname{sinc}(\frac78)| = 0.139$ và tại $9000$ Hz với $|\operatorname{sinc}(\frac98)| = 0.108$, rồi tại $15000$ và $17000$ Hz, và cứ thế tiếp tục. Chúng chính là các góc nhọn của đường bậc thang.
:::

Có hai cách sửa. Một bộ lọc đặt sau bộ chuyển đổi loại bỏ các bản sao, và một độ lợi $\frac{1}{\operatorname{sinc}(\xi/F)}$ trong băng tần bù lại phần suy giảm. Cách sửa thứ hai là một tốc độ cao hơn. Nếu $F$ lớn gấp bốn lần thì băng tần của bản nhạc kết thúc tại $\frac{F}{8}$, nơi khâu giữ chỉ làm mất $0.22$ dB, và bản sao đầu tiên ở rất xa. Vì vậy các bộ chuyển đổi trước hết tính thêm các mẫu mới nằm giữa các mẫu cũ (@sec:smpl-rate) rồi mới giữ.

::: check chk:smpl-hold
1. Thừa số của khâu giữ bằng $0$ tại những tần số nào? Khâu giữ làm gì với một tín hiệu hằng?
2. Cận cho sai số của phép nối bằng đoạn thẳng thay đổi thế nào khi tốc độ tăng gấp đôi?
:::
