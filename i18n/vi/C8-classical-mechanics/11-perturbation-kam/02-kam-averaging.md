---
title: "Phép trung bình hóa"
source: content/C8-classical-mechanics/11-perturbation-kam/02-kam-averaging.md
source_hash: "33a59e2c"
translator: agent
reviewed_by: ""
---

Một biến chậm chỉ cảm nhận một dao động nhanh qua trung bình của nó. Mục này làm cho câu ấy chính xác, cho một cận sai số, và dùng nó để giải thích vì sao một con lắc bị rung có thể đứng ngược.

## Định lý

Xét phương trình $x' = \varepsilon f(x, t)$, trong đó $f$ có chu kỳ $2\pi$ theo $t$. Trong một chu kỳ $x$ di chuyển khoảng $\varepsilon$. Vậy $f$ thấy gần như cùng một $x$ trong suốt một chu kỳ, và ta có thể mong rằng chỉ trung bình là đáng kể:
$$ \bar f(x) = \frac1{2\pi}\int_0^{2\pi}f(x, t)\,dt . $$ {#eq:kam-mean}

::: theorem thm:kam-averaging (Trung bình hóa)
Cho $D \subseteq \mathbb{R}^m$ mở, và cho $f \colon D \times \mathbb{R} \to \mathbb{R}^m$ thuộc lớp $C^1$ và có chu kỳ $2\pi$ theo $t$, với $\lvert f\rvert \le B$ và $\lVert\partial f/\partial x\rVert \le L$ với các hằng số $B, L > 0$. Cho $Y$ là nghiệm của $Y' = \bar f(Y)$, $Y(0) = x_0$ trên $[0, T]$, và cho $D$ chứa các hình cầu đóng bán kính $\rho > 0$ quanh mọi điểm $Y(\tau)$. Đặt
$$ C = 2\pi B(1 + LT)e^{LT} . $$ {#eq:kam-averaging-constant}
Khi đó với $0 < \varepsilon < \rho/C$ nghiệm của $x' = \varepsilon f(x, t)$, $x(0) = x_0$ tồn tại trên $[0, T/\varepsilon]$, và
$$ \lvert x(t) - Y(\varepsilon t)\rvert \le C\varepsilon \qquad \text{với } 0 \le t \le \frac T\varepsilon . $$ {#eq:kam-averaging-bound}
:::

::: lean thm:kam-averaging
:::

Bạn chứng minh điều này trong @exr:kam-averaging. Ý chính thì ngắn. Cho $y(t) = Y(\varepsilon t)$ và $g = f - \bar f$. Tích phân $G(x, t) = \int_0^tg(x, s)\,ds$ tuần hoàn theo $t$, vì $g$ có trung bình $0$. Vậy nó vẫn bị chặn, dù thời gian dài. Điểm $y(s)$ di chuyển với tốc độ nhiều nhất là $\varepsilon B$, và điều này thêm một số hạng bị chặn thứ hai. Do đó $\varepsilon\int_0^tg(y(s), s)\,ds$ có cỡ $\varepsilon$, và bất đẳng thức Gronwall làm phần còn lại. Ta còn phải chứng tỏ rằng $x$ không rời $D$ trước thời điểm $T/\varepsilon$.

Định lý kiểm soát các thời gian cỡ $1/\varepsilon$, và không kiểm soát các thời gian dài hơn. Hằng số tăng theo $T$ như $Te^{LT}$.

::: example ex:kam-averaging (Một sự tắt dần có gợn sóng)
Cho $x' = -\varepsilon x(1 + 2\cos t)$ và $x(0) = 1$. Phương trình lấy trung bình là $Y' = -Y$. Cả hai đều có công thức:
$$ x(t) = e^{-\varepsilon(t + 2\sin t)} , \qquad Y(\varepsilon t) = e^{-\varepsilon t} . $$ {#eq:kam-ripples}
Hiệu nhiều nhất là $e^{2\varepsilon} - 1$, và nó nhỏ hơn $3\varepsilon$ với $0 < \varepsilon \le 0.1$. Ở đây cận đúng với mọi $t \ge 0$, nhưng đây là may mắn: cả hai nghiệm đều dần tới $0$. @fig:kam-averaging cho thấy hai đường cong và hiệu chia cho $\varepsilon$.
:::

::: figure fig:kam-averaging {fig=c8-kam-averaging width=0.95}
Phương trình $x' = -\varepsilon x(1 + 2\cos t)$. (a) Nghiệm (màu nhấn) và trung bình $e^{-\varepsilon t}$ của nó (nét đứt) với $\varepsilon = 0.1$, đến thời điểm $30$. (b) Hiệu chia cho $\varepsilon$, theo $\varepsilon t$, với $\varepsilon = 0.1$ và $\varepsilon = 0.02$ (màu nhạt). Cả hai đường cong ở giữa $-3$ và $3$. Chương trình kiểm tra điều này.
:::

::: example ex:kam-van-der-pol (Chu trình giới hạn của van der Pol)
Cho $x'' + x = \varepsilon(1 - x^2)x'$. Với $\varepsilon = 0$ các nghiệm là $x = r\cos(t + \theta)$, $x' = -r\sin(t + \theta)$ với $r$ và $\theta$ không đổi. Với $\varepsilon > 0$ ta dùng cùng các công thức với $r$ và $\theta$ thay đổi. Từ $r^2 = x^2 + x'^2$ ta được $rr' = \varepsilon(1 - x^2)x'^2$, nên với $\beta = t + \theta$
$$ r' = \varepsilon r\sin^2\beta\,(1 - r^2\cos^2\beta) , \qquad \theta' = \varepsilon\sin\beta\cos\beta\,(1 - r^2\cos^2\beta) . $$ {#eq:kam-van-der-pol}
Các trung bình theo $t$ là $\frac r2\bigl( 1 - \frac{r^2}4 \bigr)$ và $0$. Bán kính lấy trung bình là nghiệm của $R' = \frac R2\bigl( 1 - \frac{R^2}4 \bigr)$, nên
$$ R(\tau)^2 = \frac4{1 + (4/R(0)^2 - 1)e^{-\tau}} . $$ {#eq:kam-van-der-pol-radius}
Mỗi nghiệm với $R(0) > 0$ dần tới $R = 2$. Vậy cho đến thời điểm $T/\varepsilon$ dao động tử ở trong khoảng $C\varepsilon$ quanh một chuyển động có biên độ dần tới $2$, dù điểm xuất phát là gì. @thm:kam-averaging áp dụng được với một miền $D$ mà ở đó $r$ bị chặn và cách $0$ một khoảng dương.
:::

## Nhiều góc nhanh

Trong @eq:kam-equations các biến nhanh là các góc, và có $n$ góc. Ta thay trung bình theo thời gian bằng trung bình trên xuyến.

::: definition def:kam-averaging-principle (Nguyên lý trung bình hóa)
Xét $\varphi' = \nu(I) + \varepsilon f(\varphi, I)$, $I' = \varepsilon g(\varphi, I)$ trên $T^n \times D$. Ta gọi là **nguyên lý trung bình hóa** quy tắc thay phương trình thứ hai, cho đến các thời gian cỡ $1/\varepsilon$, bằng
$$ J' = \varepsilon\,\bar g(J) , \qquad \bar g(J) = \frac1{(2\pi)^n}\int_{[0, 2\pi]^n}g(\varphi, J)\,d\varphi_1 \cdots d\varphi_n . $$ {#eq:kam-torus-mean}
:::

::: lean def:kam-averaging-principle
:::

Đây là một nguyên lý chứ không phải một định lý. Với một $\nu$ không cộng hưởng, @prop:larn-weyl làm cho nó có vẻ hợp lý: các trung bình theo thời gian là các trung bình trên xuyến. Với $n = 1$ và $\nu(I) \ge \nu_0 > 0$ nó là một định lý. Ta có thể lấy góc làm thời gian mới, và khi đó @thm:kam-averaging áp dụng được, sai khác các số hạng cỡ $\varepsilon^2$ trong $dI/d\varphi$. Với $n \ge 2$ nó có thể sai.

::: example ex:kam-averaging-fails (Một cộng hưởng)
Cho $n = 2$, $\nu = (1, 1)$, và cho $I' = \varepsilon(1 + \cos(\varphi_1 - \varphi_2))$ với một biến chậm. Trung bình trên xuyến là $1$, nên nguyên lý cho $J' = \varepsilon$. Nhưng $\varphi_1 - \varphi_2$ không đổi. Nếu nó bằng $0$ thì $I' = 2\varepsilon$, và nếu nó bằng $\pi$ thì $I' = 0$. Tại thời điểm $1/\varepsilon$ sai số có cỡ $1$.
:::

Với một hệ Hamilton $g = -\partial H_1/\partial\varphi$. Trung bình của nó trên xuyến là $0$, vì $H_1$ tuần hoàn theo mỗi góc. Vậy nguyên lý nói rằng các tác dụng không thay đổi một lượng hữu hạn cho đến thời điểm $1/\varepsilon$. Khi đó cận @eq:kam-trivial quá lớn. Các ngoại lệ là các cộng hưởng, và ta trở lại với chúng trong @sec:kam-resonances.

## Con lắc bị rung

Trong Chương 4 ta đã thấy rằng một con lắc có thể đứng ngược nếu trụ của nó chuyển động lên xuống đủ nhanh. Chứng minh ấy dành cho các góc nhỏ, và nó là một phép tính vết. Phép trung bình hóa cho lý do, và nó đúng với mọi góc.

Cho $\phi$ là góc tính từ vị trí thẳng đứng hướng lên, và cho trụ có độ cao $d\cos\Omega t$. Theo @eq:sosc-pivot
$$ \phi'' = \frac{g - d\,\Omega^2\cos\Omega t}\ell\sin\phi . $$ {#eq:kam-kapitza}
Ta giữ cố định tốc độ lớn nhất $a = d\,\Omega$ của trụ và cho $\Omega$ tăng. Khi đó biên độ $d = a/\Omega$ nhỏ. Số hạng với $\Omega^2$ không nhỏ, nhưng nó là một đạo hàm. Vậy ta dùng
$$ w = \phi' + \frac a\ell\sin\Omega t\sin\phi $$ {#eq:kam-kapitza-w}
thay cho $\phi'$. Trong thời gian $s = \Omega t$ số hạng lớn biến mất:
$$ \frac{d\phi}{ds} = \frac1\Omega\Bigl( w - \frac a\ell\sin s\sin\phi \Bigr) , \qquad \frac{dw}{ds} = \frac1\Omega\Bigl( \frac g\ell\sin\phi + \frac a\ell\sin s\cos\phi\,\bigl( w - \frac a\ell\sin s\sin\phi \bigr) \Bigr) . $$ {#eq:kam-kapitza-system}
Đây là dạng của @thm:kam-averaging với $\varepsilon = 1/\Omega$.

::: proposition prop:kam-kapitza (Thế lấy trung bình)
Cố định $g, \ell, a > 0$, $T > 0$ và các giá trị $\phi(0)$ và $\phi'(0)$. Cho $\psi$ là nghiệm của
$$ \psi'' = -V'(\psi) , \qquad V(\psi) = \frac g\ell\cos\psi + \frac{a^2}{4\ell^2}\sin^2\psi , $$ {#eq:kam-kapitza-potential}
với $\psi(0) = \phi(0)$ và $\psi'(0) = \phi'(0)$.

1. Tồn tại $C$ và $\Omega_0$ sao cho $\lvert\phi(t) - \psi(t)\rvert \le C/\Omega$ với $0 \le t \le T$ và $\Omega \ge \Omega_0$.
2. Nếu $d^2\Omega^2 > 2g\ell$, thì $V$ có một cực tiểu địa phương ngặt tại $\psi = 0$, và các cực đại gần nhất ở $\cos\psi = 2g\ell/(d^2\Omega^2)$.
3. Nếu $d^2\Omega^2 \le 2g\ell$, thì $V$ có một cực đại địa phương ngặt tại $\psi = 0$.
:::

::: lean prop:kam-kapitza
:::

Bạn chứng minh điều này trong @exr:kam-kapitza. Điều kiện chính là điều kiện của @prop:sosc-kapitza. Số hạng mới có một ý nghĩa. Phần nhanh của $\phi'$ là $-\frac a\ell\sin\Omega t\sin\phi$, và trung bình của nửa bình phương của nó là $\frac{a^2}{4\ell^2}\sin^2\phi$. Vậy thế lấy trung bình là thế năng cộng với động năng trung bình của chuyển động nhanh, cả hai chia cho $m\ell^2$. Năng lượng này bằng $0$ tại $\phi = 0$ và lớn với một con lắc nằm ngang. Nó đẩy con lắc về phía đường thẳng đứng.

@fig:kam-kapitza cho thấy thế ở cả hai phía của ngưỡng $a^2 = 2g\ell$.

::: figure fig:kam-kapitza {fig=c8-kam-kapitza width=0.95}
Con lắc lấy trung bình với $g/\ell = \ell = 1$. (a) Thế $V$. Với $a = 1$ (màu nhạt) vị trí thẳng đứng $\psi = 0$ là một cực đại, và với $a = 2$ nó là một cực tiểu giữa hai cực đại tại $\pm60^\circ$. (b) Góc $\phi$ với $a = 2$, $\Omega = 20$ và $\phi(0) = 0.5$ (màu nhấn), và trung bình $\psi$ của nó (nét đứt).
:::

::: example ex:kam-kapitza (Một con lắc đứng ngược)
Cho $g/\ell = \ell = 1$ và $a = 2$. Khi đó $V = \cos\psi + \sin^2\psi$. Các cực đại ở $\cos\psi = \frac12$, tức là ở $\pm60^\circ$, với $V = 1.25$ so với $V(0) = 1$. Cho con lắc xuất phát từ trạng thái nghỉ với $\phi(0) = 0.5$. Hiệu lớn nhất giữa $\phi$ và $\psi$ với $0 \le t \le 10$ là, theo một lần chạy với phương pháp Runge-Kutta:

| $\Omega$ | 20 | 40 | 80 | 160 |
| --- | --- | --- | --- | --- |
| $d$ | 0.1 | 0.05 | 0.025 | 0.0125 |
| $\max\lvert\phi - \psi\rvert$ | 0.124 | 0.064 | 0.033 | 0.016 |

Nó giảm một nửa khi $\Omega$ tăng gấp đôi, như khẳng định 1 nói. @fig:kam-kapitza cho thấy lần chạy đầu tiên trong số này.
:::

Mệnh đề là một phát biểu cho một thời gian $T$ cố định. Nó không nói rằng vị trí thẳng đứng ổn định với mọi thời gian. Một chứng minh ổn định với mọi thời gian cần các đường cong bất biến, chẳng hạn các đường cong của @thm:kam-twist.

::: check chk:kam-averaging
1. Lấy trung bình $x' = \varepsilon x^2\cos^2t$ và giải phương trình lấy trung bình với $x(0) = 1$. Với những $T$ nào bạn dùng được @thm:kam-averaging?
2. Chứng minh dùng việc $f$ có một chu kỳ ở đâu? Xét $x' = \varepsilon f(t)$ với một $f$ bị chặn không có giá trị trung bình.
3. Một thanh dài $\ell = 0.2$ m có một trụ với $d\,\Omega = 3$ m/s. Nó có thể nghiêng bao xa so với phương thẳng đứng mà vẫn chịu một lực trung bình hướng về phương ấy? Lấy $g = 9.81$ m/s$^2$.
:::
