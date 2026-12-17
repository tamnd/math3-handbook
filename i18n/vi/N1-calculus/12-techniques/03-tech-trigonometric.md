---
title: Tích phân lượng giác và phép đổi biến lượng giác
source: content/N1-calculus/12-techniques/03-tech-trigonometric.md
source_hash: "70a1a2a1"
translator: agent
reviewed_by: ""
---

Mục này dùng sin, côsin và số $\pi$ của Chương 16 trong toàn bộ mục. Ta cần bốn sự kiện từ chương đó: $\sin' = \cos$ và $\cos' = -\sin$ (@thm:sin-cos-derivatives), $\sin^2 x + \cos^2 x = 1$ (@prop:sin-sq-add-cos-sq), các công thức cộng @eq:elem-addition, và các giá trị $\sin 0 = 0$, $\sin(\pi/2) = 1$, $\cos(\pi/2) = 0$, $\sin \pi = 0$ và $\cos \pi = -1$ (@prop:elem-periodic).

## Lũy thừa của sin và côsin

Các công thức cộng với $y = x$ cho $\cos 2x = \cos^2 x - \sin^2 x$ và $\sin 2x = 2 \sin x \cos x$. Cùng với $\sin^2 x + \cos^2 x = 1$, công thức thứ nhất cho
$$ \sin^2 x = \frac{1 - \cos 2x}{2} , \qquad \cos^2 x = \frac{1 + \cos 2x}{2} . $$ {#eq:tech-half-angle}
Các công thức này hạ bậc một lũy thừa chẵn. Một lũy thừa lẻ còn dư một thừa số để đổi biến.

::: example ex:tech-sine-powers (Lũy thừa của sin)
1. Theo @eq:tech-half-angle, $\int_0^\pi \sin^2 x \, dx = \Big[ \frac x2 - \frac{\sin 2x}{4} \Big]_0^\pi = \frac\pi2$. Tương tự $\int_0^\pi \cos^2 x \, dx = \frac\pi2$. Tổng của hai tích phân là $\int_0^\pi 1 \, dx = \pi$, đúng như phải thế.
2. Với một lũy thừa lẻ, viết $\sin^3 x = (1 - \cos^2 x) \sin x$. Quy tắc 3 của @sec:tech-table với $g = \cos$ cho nguyên hàm $-\cos x + \frac13 \cos^3 x$. Vậy $\int_0^\pi \sin^3 x \, dx = \big( 1 - \tfrac13 \big) - \big( -1 + \tfrac13 \big) = \frac43$.
3. Với $\sin^2 x \cos^3 x = \sin^2 x (1 - \sin^2 x) \cos x$, lấy $g = \sin$: nguyên hàm là $\frac13 \sin^3 x - \frac15 \sin^5 x$, và $\int_0^{\pi/2} \sin^2 x \cos^3 x \, dx = \frac13 - \frac15 = \frac{2}{15}$.
:::

Các tích $\sin(mx) \cos(nx)$, $\sin(mx) \sin(nx)$ và $\cos(mx) \cos(nx)$ biến thành tổng nhờ các công thức cộng. Chẳng hạn $2 \sin(mx) \sin(nx) = \cos((m - n)x) - \cos((m + n)x)$. Với các số nguyên $m, n \ge 1$ điều này cho
$$ \int_0^{2\pi} \sin(mx) \sin(nx) \, dx = \begin{cases} 0 & m \ne n , \\ \pi & m = n , \end{cases} $$ {#eq:tech-orthogonality}
vì $\int_0^{2\pi} \cos(kx) \, dx = \big[ \sin(kx)/k \big]_0^{2\pi} = 0$ với mọi số nguyên $k \ne 0$. Sự kiện này là điểm khởi đầu của chuỗi Fourier, được nghiên cứu trong một tập sách sau.

## Tích phân từng phần hai lần

Chương 11 đã hứa tính tích phân của $e^x \sin x$. Tích phân từng phần với $f = \sin$ và $g' = \exp$ cho một tích phân chứa côsin. Lần tích phân từng phần thứ hai đưa trở lại tích phân ban đầu, và ta giải ra nó.

::: example ex:tech-exp-sine (Tích phân của exp nhân sin)
Đặt $I = \int_0^\pi e^x \sin x \, dx$ và $J = \int_0^\pi e^x \cos x \, dx$. Theo @thm:integration-by-parts với $g = \exp$ (@thm:exp-derivative),
$$ I = \big[ e^x \sin x \big]_0^\pi - \int_0^\pi e^x \cos x \, dx = 0 - J , \qquad J = \big[ e^x \cos x \big]_0^\pi + \int_0^\pi e^x \sin x \, dx = -e^\pi - 1 + I . $$
Vậy $I = -J = e^\pi + 1 - I$, và
$$ \int_0^\pi e^x \sin x \, dx = \frac{e^\pi + 1}{2} \approx 12.0703 . $$
Cùng các bước đó trên $[0, x]$ cho nguyên hàm $\frac12 e^x (\sin x - \cos x)$. Kiểm tra bằng quy tắc tích: đạo hàm của nó là $\frac12 e^x (\sin x - \cos x) + \frac12 e^x (\cos x + \sin x) = e^x \sin x$.
:::

## Phép đổi biến x = sin θ

Diện tích của một hình tròn bán kính 1 là $\pi$. Trong ngôn ngữ tích phân, diện tích của một phần tư hình tròn đó là $\int_0^1 \sqrt{1 - x^2} \, dx$, và giá trị này phải là $\pi/4$. Hàm dưới dấu tích phân không có nguyên hàm trong bảng. Phép đổi biến $x = \sin \theta$ khử căn bậc hai, vì $1 - \sin^2 \theta = \cos^2 \theta$. @fig:tech-trig-substitution cho thấy tam giác đằng sau phép đổi biến này.

::: figure fig:tech-trig-substitution {fig=n1-trig-substitution width=1}
(a) Điểm $(\cos \theta, \sin \theta)$ trên đường tròn đơn vị, với $\theta = 0.7$. Trong tam giác vuông có cạnh huyền bằng 1, cạnh đối diện với $\theta$ là $x = \sin \theta \approx 0.644$, và cạnh còn lại là $\sqrt{1 - x^2} = \cos \theta \approx 0.765$. (b) Phần tư hình tròn là miền nằm dưới $\sqrt{1 - x^2}$ trên $[0, 1]$. Diện tích của nó là $\int_0^1 \sqrt{1 - x^2} \, dx = \pi/4 \approx 0.785$.
:::

::: example ex:tech-quarter-disk (Diện tích của một phần tư hình tròn)
Áp dụng @thm:substitution với $g(\theta) = \sin \theta$ trên $[0, \pi/2]$ và $f(x) = \sqrt{1 - x^2}$ trên $[0, 1]$. Hàm $g$ có đạo hàm liên tục $\cos$, nó ánh xạ $[0, \pi/2]$ vào $[0, 1]$, và $g(0) = 0$, $g(\pi/2) = 1$. Trên $[0, \pi/2]$ côsin không âm (@prop:elem-periodic), nên $\sqrt{1 - \sin^2 \theta} = \cos \theta$. Do đó
$$ \int_0^1 \sqrt{1 - x^2} \, dx = \int_0^{\pi/2} \sqrt{1 - \sin^2 \theta} \, \cos \theta \, d\theta = \int_0^{\pi/2} \cos^2 \theta \, d\theta = \Big[ \frac\theta2 + \frac{\sin 2\theta}{4} \Big]_0^{\pi/2} = \frac\pi4 . $$
Với @cor:ftc-linear-substitution, hình tròn bán kính $r$ có diện tích $4 \int_0^r \sqrt{r^2 - x^2} \, dx = 4 r^2 \int_0^1 \sqrt{1 - u^2} \, du = \pi r^2$. Vậy số $\pi$ của Chương 16, được định nghĩa bằng chuỗi côsin, chính là số $\pi$ của hình học phổ thông.
:::

Các căn bậc hai khác cần các phép đổi biến khác. Với $1 + x^2$, lấy $x = \tan \theta$, vì $1 + \tan^2 \theta = 1/\cos^2 \theta$ theo @eq:elem-tan-derivative. Với $x^2 - 1$, lấy $x = \cosh t$ với các hàm hyperbolic của Chương 16, vì $\cosh^2 t - 1 = \sinh^2 t$ (@prop:elem-hyperbolic).

::: example ex:tech-tan-substitution (Phép đổi biến x = tan θ)
Lấy $g(\theta) = \tan \theta$ trên $[0, \pi/4]$, với $g(0) = 0$, $g(\pi/4) = 1$ và $g'(\theta) = 1/\cos^2 \theta$. Với $f(x) = 1/(1 + x^2)^2$ ta được $f(\tan \theta) \, g'(\theta) = \cos^4 \theta / \cos^2 \theta = \cos^2 \theta$. Vậy
$$ \int_0^1 \frac{dx}{(1 + x^2)^2} = \int_0^{\pi/4} \cos^2 \theta \, d\theta = \Big[ \frac\theta2 + \frac{\sin 2\theta}{4} \Big]_0^{\pi/4} = \frac\pi8 + \frac14 \approx 0.6427 . $$
@exr:tech-quadratic-recursion tìm được cùng giá trị đó bằng tích phân từng phần.
:::

::: pitfall pit:tech-square-root-sign
Đẳng thức $\sqrt{\cos^2 \theta} = \cos \theta$ chỉ đúng ở những nơi $\cos \theta \ge 0$. Nói chung $\sqrt{\cos^2 \theta} = \lvert \cos \theta \rvert$. Với $x = \sin \theta$ trên $[0, \pi]$, hàm $\sqrt{1 - \sin^2 \theta} \cos \theta$ bằng $\cos^2 \theta$ trên $[0, \pi/2]$ và bằng $-\cos^2 \theta$ trên $[\pi/2, \pi]$. Tích phân của nó trên $[0, \pi]$ bằng 0, và điều này khớp với $\int_{\sin 0}^{\sin \pi} \sqrt{1 - x^2} \, dx = \int_0^0 = 0$. Nếu bạn viết $\cos^2 \theta$ trên toàn khoảng, bạn được $\pi/2$, và kết quả đó sai.
:::

::: check chk:tech-trigonometric
1. Tính $\int_0^{\pi/2} \cos^2 x \, dx$ và $\int_0^{\pi/2} \sin x \cos x \, dx$.
2. Tính $\int_0^{\pi} \sin(2x) \sin(3x) \, dx$.
3. Dùng $x = \sin \theta$ để tính $\int_0^{1/2} \frac{dx}{\sqrt{1 - x^2}}$, và so sánh với dòng của $\arcsin$ trong bảng.
:::
