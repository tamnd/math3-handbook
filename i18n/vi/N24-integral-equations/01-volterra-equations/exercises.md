---
title: "Bài tập"
source: content/N24-integral-equations/01-volterra-equations/exercises.md
source_hash: "f7da24a4"
translator: agent
reviewed_by: ""
---

::: exercise exr:volt-golden {level=1}
Đặt $k(t, s) = 1 + t - s$.

1. Tìm nhân giải bằng biến đổi Laplace.
2. Giải $u(t) = 1 + \int_0^t (1 + t - s) u(s) \, ds$.
:::

::: exercise exr:volt-oscillator {level=1}
Cho $f \in C[0, T]$, và cho $u'' + u = f$ với $u(0) = u'(0) = 0$.

1. Viết bài toán này thành một phương trình Volterra đối với $u$.
2. Từ nhân giải, suy ra $u(t) = \int_0^t \sin(t - s) f(s) \, ds$.
:::

::: exercise exr:volt-product-kernel {level=1}
Đặt $k(t, s) = ts$. Tính các nhân lặp và nhân giải. Sau đó giải $u(t) = t + \int_0^t t s \, u(s) \, ds$.
:::

::: exercise exr:volt-hyperbolic {level=1}
Giải $u(t) = t + \int_0^t (t - s) u(s) \, ds$ bằng hai cách: bằng một phương trình vi phân, và bằng các nhân lặp.
:::

::: exercise exr:volt-mittag-integers {level=2}
1. Chỉ ra rằng $E_2(z^2) = \cosh z$ với $z \in \mathbb{C}$. Hàm $E_2(-t^2)$ với $t$ thực là hàm nào?
2. Chỉ ra rằng $E_\beta(\lambda t^\beta)$ là nghiệm của @eq:volt-power-equation cả khi $\beta = 2$.
3. Với những $t > 0$ nào thì $E_2(-t) = 0$? Với $0 < \beta < 1$ không có $t$ nào như vậy, theo @exr:volt-mittag-positive, và $E_1(-t) = e^{-t}$ không bao giờ bằng 0.
:::

::: exercise exr:volt-rank-one {level=2}
Cho $p, q \in C[0, T]$, và đặt $k(t, s) = p(t) q(s)$.

1. Tìm các nhân lặp và nhân giải.
2. Giải $u(t) = 1 + \int_0^t \frac{1 + s}{1 + t} u(s) \, ds$, và kiểm tra nghiệm.
:::

::: exercise exr:volt-bounded-data {level=2}
Cho $g$ và $k$ bị chặn và đo được Borel trên $[0, T]$ và $\Delta$, với $|g| \le G$ và $|k| \le M$.

1. Chỉ ra rằng $u = g + Ku$ có đúng một nghiệm bị chặn đo được Borel, và $|u(t)| \le G e^{Mt}$.
2. Chỉ ra bằng một ví dụ rằng $u$ có thể có bước nhảy dù $g$ liên tục.
:::

::: exercise exr:volt-integro-differential {level=2}
Cho $u'(t) = -u(t) + \int_0^t e^{-(t - s)} u(s) \, ds$ với $u(0) = 1$.

1. Viết bài toán này thành một phương trình Volterra $u = 1 + a * u$, và giải phương trình ấy.
2. Tìm $\lim_{t \to \infty} u(t)$. So sánh với $\frac{1}{1 - \int_0^\infty a}$.
:::

::: exercise exr:volt-third-derivative {level=2}
Xét $\int_0^t \frac{(t - s)^2}{2} u(s) \, ds = f(t)$ trên $[0, T]$.

1. Với những $f$ nào thì có nghiệm $u \in C[0, T]$? Tìm nghiệm đó.
2. Giải phương trình với $f(t) = \sin t - t$. Điều gì xảy ra với $f(t) = t^2$?
3. Tìm các hàm $u_n$ sao cho $\max |u_n| \to \infty$ và các dữ kiện $f_n$ tiến đều tới 0.
:::

::: exercise exr:volt-uniform-life {level=2}
Đặt $f = 1$ trên $(0, 1)$ và $f = 0$ trên $(1, \infty)$.

1. Chỉ ra rằng mật độ đổi mới là $h(t) = e^t$ trên $(0, 1)$ và $h(t) = e^t - t e^{t - 1}$ trên $(1, 2)$.
2. Bước nhảy của $h$ tại $t = 1$ lớn bao nhiêu? Giải thích bước nhảy này bằng bóng đèn đầu tiên.
3. Tìm $\lim_{t \to \infty} h(t)$, và so sánh với $h(2)$.
:::

::: exercise exr:volt-erfc-lambda {level=2}
Cho $\lambda \in \mathbb{R}$, và cho $u \in C[0, T]$ là nghiệm của $u(t) = 1 + \int_0^t \frac{\lambda}{\sqrt{\pi (t - s)}} u(s) \, ds$.

1. Thay phương trình vào chính nó một lần, và tìm một phương trình vi phân cho $u$ trên $(0, T]$.
2. Giải phương trình vi phân ấy, và chỉ ra rằng $u(t) = e^{\lambda^2 t} \operatorname{erfc}(-\lambda \sqrt t)$. Không dùng @prop:volt-mittag-leffler.
3. Khi $t \to \infty$, hàm $u$ có dáng điệu thế nào với $\lambda > 0$?
:::

::: exercise exr:volt-nonlinear {level=3}
Cho $g \in C[0, T]$ và $b > 0$. Gọi $D$ là tập mọi $(t, s, x)$ với $0 \le s \le t \le T$, $x \in \mathbb{R}$ và $|x - g(s)| \le b$. Cho $g$ là hàm thực, và cho $k \colon D \to \mathbb{R}$ liên tục với $|k(t, s, x) - k(t, s, y)| \le L |x - y|$. Xét
$$ u(t) = g(t) + \int_0^t k(t, s, u(s)) \, ds . $$

1. Chỉ ra rằng có một $\tau \in (0, T]$ sao cho phương trình có đúng một nghiệm $u \in C[0, \tau]$ với $|u - g| \le b$. Dùng @thm:cmap-banach.
2. Cho $k$ xác định và liên tục với mọi $(t, s, x)$ sao cho $0 \le s \le t \le T$ và $x \in \mathbb{R}$, và thỏa mãn cùng bất đẳng thức ấy. Chỉ ra rằng có đúng một nghiệm trong $C[0, T]$.
3. Chỉ ra rằng $u(t) = 1 + \int_0^t u(s)^2 \, ds$ không có nghiệm nào trong $C[0, 1]$.
:::

::: exercise exr:volt-small-kernel {level=3}
Cho $a \in L^1(0, \infty)$ với $q = \int_0^\infty |a(t)| \, dt < 1$.

1. Không dùng @thm:volt-paley-wiener, chỉ ra rằng $r \in L^1(0, \infty)$ và $\lVert r \rVert_1 \le \frac{q}{1 - q}$.
2. Chỉ ra rằng $|u(t)| \le \frac{1}{1 - q} \sup |g|$ với hầu khắp $t$, nếu $u = g + a * u$ và $g$ bị chặn.
3. Chỉ ra rằng không thể thay các số $\frac{q}{1 - q}$ và $\frac{1}{1 - q}$ bằng các số nhỏ hơn.
:::

::: exercise exr:volt-mass-one {level=3}
Cho $a \ge 0$ và $\int_0^\infty a(t) \, dt = 1$.

1. Không dùng @thm:volt-paley-wiener, chỉ ra rằng $r$ không khả tích trên $(0, \infty)$.
2. Chỉ ra rằng nghiệm của $u = 1 + a * u$ tăng và tiến tới $\infty$.
3. Bây giờ cho $1 < \int_0^\infty a(t) \, dt < \infty$. Chỉ ra rằng có đúng một $c > 0$ thỏa mãn $\int_0^\infty e^{-ct} a(t) \, dt = 1$, và $e^{-ct} r(t)$ không khả tích.
:::

::: exercise exr:volt-mittag-positive {level=3}
Cho $0 < \beta < 1$, và cho $\zeta^\beta$ và $\zeta^{\beta - 1}$ là các lũy thừa chính trên $\mathbb{C} \setminus (-\infty, 0]$.

1. Đặt $F(t) = E_\beta(-t^\beta)$. Chỉ ra rằng $\hat F(z) = \Phi(z)$ với $\operatorname{Re} z > 1$, trong đó $\Phi(z) = \frac{z^{\beta - 1}}{z^\beta + 1}$.
2. Dùng công thức Cauchy trên một chu tuyến quanh vết cắt để chỉ ra rằng với $z > 0$
$$ \Phi(z) = \frac{\sin \pi\beta}{\pi} \int_0^\infty \frac{1}{x + z} \cdot \frac{x^{\beta - 1}}{x^{2\beta} + 2 x^\beta \cos \pi\beta + 1} \, dx . $$
3. Từ đó suy ra với $t > 0$
$$ E_\beta(-t^\beta) = \frac{\sin \pi\beta}{\pi} \int_0^\infty e^{-xt} \, \frac{x^{\beta - 1}}{x^{2\beta} + 2 x^\beta \cos \pi\beta + 1} \, dx . $$ {#eq:volt-mittag-integral}
Kết luận rằng $E_\beta(-t) > 0$ với $t > 0$, và $E_\beta(-t)$ giảm về 0 khi $t \to \infty$.
:::

::: exercise exr:volt-limit {level=4}
Cho $a \in L^1(0, \infty)$, và cho $u = g + a * u$ với $g$ bị chặn và đo được.

1. Cho $a$ thỏa mãn @eq:volt-pw-condition, và cho $g(t) \to g_\infty$ khi $t \to \infty$. Chỉ ra rằng
$$ g(t) + (r * g)(t) \to \frac{g_\infty}{1 - \int_0^\infty a(t) \, dt} . $$
2. Giả sử $u$ bị chặn với mỗi hàm $g$ liên tục và bị chặn trên $[0, \infty)$. Chỉ ra rằng $a$ thỏa mãn @eq:volt-pw-condition. Dùng nguyên lý bị chặn đều (@thm:baire-uniform-boundedness).
:::

::: exercise exr:volt-normal-life {level=2 compute=true}
Tuổi thọ của một bóng đèn có phân phối chuẩn với kỳ vọng 2 và độ lệch chuẩn $\sigma$, cắt tại 0. Vậy $f(t) = c \, e^{-(t - 2)^2 / (2\sigma^2)}$ với $t > 0$, và $c$ làm cho tích phân bằng 1.

1. Với $\sigma = \frac12$ và $\sigma = 1$, tính $c \sigma \sqrt{2\pi}$ và kỳ vọng $\mu$ của tuổi thọ.
2. Tính $h(t)$ với $t = 1, 2, 3, 4, 6, 8, 10, 20$ bằng @alg:volt-trapezoid. Kiểm tra các số bằng bước nhỏ đi một nửa.
3. So sánh các giá trị tại $t = 20$ với $\frac1\mu$. Tốc độ nào trong hai tốc độ ổn định trước, và vì sao?
:::

::: exercise exr:volt-lean {level=2 lean=true}
Cho $M, T \in \mathbb{R}$, và cho $a_0, a_1, \dots$ là các số thực với $|a_n| \le \frac{M^{n+1} T^n}{n!}$. Đây là các cận @eq:volt-iterated-bound cho $k_{n+1}$. Chứng minh bằng Lean rằng $\sum a_n$ hội tụ và $\big| \sum_n a_n \big| \le M e^{MT}$.
:::

## Cùng trao đổi

1. Nhân của một phương trình Volterra cho một tài khoản tiết kiệm, hoặc cho nhiệt độ của một ngôi nhà có tường dày, sẽ là gì?
2. Một nhân $k(t, s)$ trên $[0, T]$ luôn có nhân giải. Vì sao ta vẫn cần định lý Paley-Wiener?
3. Với những phân phối nào của tuổi thọ thì $1 - \hat f(z)$ có một không điểm $z \ne 0$ trên đường thẳng $\operatorname{Re} z = 0$?
