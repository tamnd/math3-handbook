---
title: "Lời giải"
source: content/N24-integral-equations/01-volterra-equations/solutions.md
source_hash: "c939a29e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:volt-opening
1. Kỳ vọng của tuổi thọ là 2, nên ta đoán $h = \frac12$. Vế phải là $\frac12 e^{-t/2} + \int_0^t \frac12 e^{-(t-s)/2} \cdot \frac12 \, ds = \frac12 e^{-t/2} + \frac12 (1 - e^{-t/2}) = \frac12$.
2. Tích phân trong @eq:volt-lamps không âm, nên $h(t) \ge f(t)$. Nói bằng lời: việc bóng đèn đầu tiên hỏng là một trong các lần thay.
3. Với $t$ nhỏ, các số $f(t)$ và $h(t)$ xấp xỉ $t$. Tích phân xấp xỉ $\int_0^t (t - s) s \, ds = \frac{t^3}{6}$, và số này nhỏ hơn nhiều.
:::

::: answer chk:volt-memory
1. Lấy tích phân từ 0 đến $t$: ta được $u(t) = g(t) + \int_0^t p(s) u(s) \, ds$ với $g(t) = u_0 + \int_0^t f(s) \, ds$. Nhân là $k(t, s) = p(s)$.
2. Ở đây $p = 1$, $q = 0$ và $f = 1$, nên $k = -1$ và $g = 1$. Với $v = e^{-t}$, vế phải là $1 - (1 - e^{-t}) = e^{-t}$.
3. Ta có $(Ku)(0) = 0$. Vậy một phương trình loại một có nghiệm liên tục đòi hỏi $f(0) = 0$.
:::

::: answer chk:volt-resolvent
1. Ta có $k_2(t, s) = \int_s^t b(x) b(s) \, dx = b(s) \int_s^t b(x) \, dx$, và $k_n(t, s) = b(s) \frac{1}{(n-1)!} \big( \int_s^t b(x) \, dx \big)^{n-1}$. Tổng là $r(t, s) = b(s) \exp \int_s^t b(x) \, dx$.
2. Ta có $u(t) = t - \int_0^t \sin(t - s) \, s \, ds = t - (t - \sin t) = \sin t$.
3. Trong phép hợp thành, biến $x$ chỉ chạy từ $s$ đến $t$. Điều này cho thừa số $\frac{1}{(n-1)!}$ trong @eq:volt-iterated-bound. Với một tích phân trên toàn bộ $[0, T]$, cận sẽ là $M^n T^{n-1}$, và chuỗi có thể phân kỳ.
:::

::: answer chk:volt-weak
1. Nhân $k_n$ bị chặn với mọi $m$ khi và chỉ khi $n\beta \ge 1$. Vậy câu trả lời là $n \ge 3$. Với $m = 1$, nhân $k_2$ là một hằng số dương nhân với $(t - s)^{-1/3}$.
2. Số hạng đầu tiên của chuỗi là $\frac{\lambda t^\beta}{\Gamma(\beta + 1)}$, nên giới hạn là $\frac{\lambda}{\Gamma(\beta + 1)}$.
3. Ta có $k_1(t, s) = -(t - s)$ và $k_n(t, s) = (-1)^n \frac{(t - s)^{2n-1}}{(2n-1)!}$, nên $r(t, s) = -\sin(t - s)$. Đây là phần 2 của @ex:volt-resolvents.
:::

::: answer chk:volt-comparison
1. Theo @cor:volt-gronwall, $v(t) \le 2 E_1(3t) = 2 e^{3t}$.
2. Nếu $k \ge 0$ và $v \ge g + Kv$, thì $v \ge g + Rg$. Hàm $-v$ thỏa mãn $-v \le -g + K(-v)$. Vậy @thm:volt-comparison cho $-v \le -g - Rg$.
3. Nhân giải của $\tilde k$ không âm, nên $\tilde u = g + \tilde R g \ge 0$. Do đó $\tilde u = g + \tilde K \tilde u \ge g + K \tilde u$. Theo câu 2, $\tilde u \ge g + Rg = u$.
:::

::: answer chk:volt-first-kind
1. Ở đây $k(t, t) = 1$ và $\partial_1 k = k$. Vậy $u + Ku = f' = 1$, và $Ku = t$ cho $u = 1 - t$. Kiểm tra: $\int_0^t e^{t - s} (1 - s) \, ds = e^t \big[ s e^{-s} \big]_0^t = t$.
2. Phương trình có nghiệm với các hàm $f$ liên tục tuyệt đối có $f(0) = 0$, theo @thm:volt-first-kind. Vì $k(t, t) = 1$ và $\partial_1 k = 1$, phương trình loại hai là $u(t) + \int_0^t u(s) \, ds = f'(t)$.
3. Ở đây $k(t, t) = -t$ và $\partial_1 k = 1$, nên $-t u(t) + \int_0^t u(s) \, ds = f'(t)$. Sau phép chia, nhân là $\frac1t$. Nhân này không liên tục trên $\Delta$, và thậm chí không bị chặn ở gần $t = 0$.
:::

::: answer chk:volt-convolution
1. Ta có $(1 * 1)(t) = t$ và $(1 * 1 * 1)(t) = \frac{t^2}{2}$. Biến đổi của $a = 1$ là $\frac1z$, nên $\hat r(z) = \frac{1/z}{1 - 1/z} = \frac{1}{z - 1}$ và $r(t) = e^t$.
2. Với mỗi $c$, hàm $e^{-ct} e^{t^2}$ tiến tới $\infty$, và tích phân của hàm này là vô hạn. Nhưng $a \in L^1_{\mathrm{loc}}$, nên $a$ có nhân giải theo phần 1.
3. Theo chứng minh của @prop:volt-convolution-resolvent, $r = \sum_{n \ge 0} A^n a = a + a * a + a * a * a + \cdots$ trong $L^1(0, T)$ với mỗi $T$. Mọi số hạng đều $\ge 0$, nên $r \ge a$ hầu khắp nơi.
:::

::: answer chk:volt-paley-wiener
1. Hàm $\hat a(z) = \frac{\lambda}{(1 + z)^2}$ bằng 1 nếu $(1 + z)^2 = \lambda$. Với $\lambda > 0$, các không điểm là $-1 \pm \sqrt\lambda$, và cả hai có phần thực âm khi và chỉ khi $\lambda < 1$. Với $\lambda < 0$, các không điểm là $-1 \pm i \sqrt{|\lambda|}$, có phần thực $-1$. Với $\lambda = 0$, không có không điểm nào. Vậy nhân ổn định khi và chỉ khi $\lambda < 1$.
2. Trên $[0, \infty)$, hàm $\hat a$ nhận giá trị thực và liên tục. Hàm này lớn hơn 1 tại 0, và tiến tới 0. Vậy hàm này bằng 1 tại một $z > 0$ nào đó.
3. Bây giờ mọi hàm tịnh tiến $f_h$ với $h \in \mathbb{R}$ đều dùng được. Vậy $|\chi(h)| \le 1$ và $|\chi(-h)| \le 1$, và $\chi(h) \chi(-h) = 1$ cho $|\chi(h)| = 1$. Số $z$ thuần ảo. Các đặc trưng là $\varphi_\infty$ và các giá trị của $\alpha + \hat f$ trên đường thẳng $\operatorname{Re} z = 0$, tức là các giá trị của biến đổi Fourier.
:::

::: answer chk:volt-renewal
1. Với $\lambda = 1$: ta có $G = e^{-t}$, $c = 0$, $q = 0$ và $p = e^{-t}$. Vậy $h = e^{-t} + 1 - e^{-t} = 1$. Với mỗi $\lambda$, hằng số $h = \lambda$ là nghiệm của phương trình, vì $\lambda e^{-\lambda t} + \int_0^t \lambda e^{-\lambda(t - s)} \lambda \, ds = \lambda$.
2. Tập mọi $t > 0$ với $e^{-zt} = 1$ là tập đếm được khi $z \ne 0$. Một phân phối có mật độ cho tập này xác suất 0. Với một tuổi thọ luôn bằng 2, phương trình $e^{-2z} = 1$ có các nghiệm $z = \pi i m$ với $m \in \mathbb{Z}$. Vậy có vô hạn không điểm trên đường thẳng $\operatorname{Re} z = 0$.
3. Kỳ vọng là 2, và $f$ bị chặn và tiến tới 0. Vậy giới hạn là $\frac12$.
:::

## Bài tập

::: solution exr:volt-golden
1. Ở đây $a(t) = 1 + t$, nên $\hat a(z) = \frac1z + \frac{1}{z^2}$ và $\hat r(z) = \frac{z + 1}{z^2 - z - 1}$. Các không điểm của mẫu số là $\varphi = \frac{1 + \sqrt5}{2}$ và $\psi = \frac{1 - \sqrt5}{2}$. Hai số này thỏa mãn $\varphi + 1 = \varphi^2$ và $\psi + 1 = \psi^2$. Phân tích thành phân thức đơn giản cho
$$ r(t, s) = \frac{1}{\sqrt5} \Big( \varphi^2 e^{\varphi(t - s)} - \psi^2 e^{\psi(t - s)} \Big) . $$
Trên đường chéo, giá trị này là $\frac{\varphi^2 - \psi^2}{\sqrt5} = \varphi + \psi = 1$, và ta cũng có $k(t, t) = 1$.
2. Biến đổi của $u = 1 + 1 * r$ là $\frac1z (1 + \hat r(z)) = \frac{z}{z^2 - z - 1}$. Vậy $u(t) = \frac{1}{\sqrt5} \big( \varphi e^{\varphi t} - \psi e^{\psi t} \big)$, và $u(0) = 1$. Các đạo hàm của $u$ tại 0 là các số Fibonacci $1, 1, 2, 3, 5, \dots$.
:::

::: solution exr:volt-oscillator
1. Theo phần 2 của @prop:volt-from-ode với $q = 1$ và $u_0 = u_1 = 0$, ta có $u(t) = g(t) - \int_0^t (t - s) u(s) \, ds$ với $g(t) = \int_0^t (t - s) f(s) \, ds$.
2. Đặt $a(t) = -t$, với nhân giải $r = -\sin t$. Theo ký hiệu tích chập, $g = -a * f$. Vậy $u = g + r * g = -(a + r * a) * f = -r * f$, vì $r = a + a * r$. Đó là $\int_0^t \sin(t - s) f(s) \, ds$.
:::

::: solution exr:volt-product-kernel
Ta có $k_2(t, s) = \int_s^t t x \cdot x s \, dx = t s \, \frac{t^3 - s^3}{3}$. Giả sử $k_n(t, s) = t s \frac{1}{(n-1)!} \big( \frac{t^3 - s^3}{3} \big)^{n-1}$. Khi đó $k_{n+1}(t, s) = t s \int_s^t \frac{x^2}{(n-1)!} \big( \frac{x^3 - s^3}{3} \big)^{n-1} \, dx = t s \frac{1}{n!} \big( \frac{t^3 - s^3}{3} \big)^n$, nên công thức đúng với mọi $n$. Tổng là $r(t, s) = t s \, e^{(t^3 - s^3)/3}$. Nghiệm là
$$ u(t) = t + t \int_0^t s^2 e^{(t^3 - s^3)/3} \, ds = t + t \, (e^{t^3/3} - 1) = t \, e^{t^3/3} . $$
:::

::: solution exr:volt-hyperbolic
*Bằng một phương trình vi phân.* Theo phần 2 của @prop:volt-from-ode với $q = -1$, $f = 0$, $u_0 = 0$ và $u_1 = 1$, phương trình có nghĩa là $u'' = u$, $u(0) = 0$ và $u'(0) = 1$. Vậy $u = \sinh t$.

*Bằng các nhân lặp.* Như trong @ex:volt-resolvents, $k_n(t, s) = \frac{(t - s)^{2n-1}}{(2n-1)!}$ và $r(t, s) = \sinh(t - s)$. Vậy $u(t) = t + \int_0^t \sinh(t - s) \, s \, ds = t + (\sinh t - t) = \sinh t$.
:::

::: solution exr:volt-mittag-integers
1. Ta có $E_2(z^2) = \sum_n \frac{z^{2n}}{\Gamma(2n + 1)} = \sum_n \frac{z^{2n}}{(2n)!} = \cosh z$. Với $z = it$, đẳng thức này là $E_2(-t^2) = \cos t$.
2. Nhân $\lambda (t - s)$ liên tục. Bằng quy nạp với @eq:volt-beta-integral, $k_n(t, s) = \frac{\lambda^n (t - s)^{2n-1}}{(2n-1)!}$. Theo @thm:volt-resolvent, nghiệm là $1 + \sum_{n \ge 1} \lambda^n \int_0^t \frac{(t - s)^{2n-1}}{(2n-1)!} \, ds = \sum_{n \ge 0} \frac{\lambda^n t^{2n}}{(2n)!} = E_2(\lambda t^2)$.
3. Ta có $E_2(-t) = \cos \sqrt t$, nên các không điểm là $t = \pi^2 (m + \frac12)^2$ với $m = 0, 1, 2, \dots$. Không điểm đầu tiên là $\frac{\pi^2}{4} = 2.467$.
:::

::: solution exr:volt-rank-one
1. Đặt $w(t, s) = \int_s^t p(x) q(x) \, dx$. Khi đó $k_2(t, s) = \int_s^t p(t) q(x) p(x) q(s) \, dx = p(t) q(s) \, w(t, s)$. Bằng quy nạp, $k_n = p(t) q(s) \frac{w(t, s)^{n-1}}{(n-1)!}$, vì đạo hàm của $\frac{w(x, s)^n}{n!}$ theo $x$ là $p(x) q(x) \frac{w(x, s)^{n-1}}{(n-1)!}$. Vậy $r(t, s) = p(t) q(s) \, e^{w(t, s)}$.
2. Ở đây $p(t) = \frac{1}{1 + t}$ và $q(s) = 1 + s$, nên $r(t, s) = \frac{1 + s}{1 + t} e^{t - s}$. Vì $\int_0^t (1 + s) e^{-s} \, ds = 2 - (2 + t) e^{-t}$,
$$ u(t) = 1 + \frac{2 e^t - 2 - t}{1 + t} = \frac{2 e^t - 1}{1 + t} . $$
Kiểm tra: hàm $(1 + s) u(s) = 2 e^s - 1$ có tích phân $2 e^t - 2 - t$ trên $(0, t)$.
:::

::: solution exr:volt-bounded-data
1. Nếu $w$ bị chặn và đo được Borel, thì $k(t, s) w(s)$ cũng vậy trên $\Delta$, và $Kw$ bị chặn và đo được Borel theo định lý Fubini. Nếu $|w(s)| \le C \frac{s^n}{n!}$, thì $|(Kw)(t)| \le M C \frac{t^{n+1}}{(n+1)!}$. Vậy $|(K^n w)(t)| \le \frac{(Mt)^n}{n!} \sup |w|$ với mọi $n \ge 0$. Chuỗi $u = \sum_{n \ge 0} K^n g$ hội tụ đều, và tổng của chuỗi đo được Borel với $|u(t)| \le G e^{Mt}$. Ta có thể áp dụng $K$ cho từng số hạng, nên $Ku = u - g$. Nếu $w$ là hiệu của hai nghiệm bị chặn, thì $w = Kw = K^n w$ với mọi $n$. Cận tiến tới 0, nên $w = 0$.
2. Đặt $T = 2$, $g = 1$, và $k(t, s) = 0$ với $t < 1$, $k(t, s) = 1$ với $t \ge 1$. Khi đó $u = 1$ trên $[0, 1)$, và $u(1) = 1 + \int_0^1 u(s) \, ds = 2$.
:::

::: solution exr:volt-integro-differential
1. Lấy tích phân từ 0 đến $t$. Theo định lý Fubini, $\int_0^t \int_0^x e^{-(x - s)} u(s) \, ds \, dx = \int_0^t (1 - e^{-(t - s)}) u(s) \, ds$. Vậy $u(t) = 1 + \int_0^t \big( -1 + 1 - e^{-(t - s)} \big) u(s) \, ds$, và $a(t) = -e^{-t}$. Theo @ex:volt-exponential-kernel với $\lambda = -1$, $r(t) = -e^{-2t}$. Vậy $u(t) = 1 - \int_0^t e^{-2s} \, ds = \frac12 (1 + e^{-2t})$. Theo chiều ngược lại, phương trình tích phân cho thấy $u$ thuộc $C^1$, và đạo hàm của phương trình tích phân là phương trình đã cho.
2. Giới hạn là $\frac12$, và $\frac{1}{1 - \int_0^\infty a} = \frac{1}{1 + 1} = \frac12$. @exr:volt-limit cho thấy đây là một quy tắc tổng quát.
:::

::: solution exr:volt-third-derivative
1. Cho $u \in C[0, T]$ và đặt $w(t) = \int_0^t \frac{(t - s)^2}{2} u(s) \, ds$. Theo @eq:volt-beta-integral, đây là hàm mà ta được từ $u$ sau ba lần lấy tích phân từ 0. Vậy $w \in C^3[0, T]$, $w''' = u$ và $w(0) = w'(0) = w''(0) = 0$. Ngược lại, một hàm $f \in C^3[0, T]$ với $f(0) = f'(0) = f''(0) = 0$ được xác định bởi $f'''$, và do đó $f = w$ với $u = f'''$. Đó là các điều kiện cần tìm, và nghiệm là $u = f'''$.
2. Với $f(t) = \sin t - t$, ta có $f(0) = f'(0) = f''(0) = 0$, và $u(t) = -\cos t$. Với $f(t) = t^2$, ta có $f''(0) = 2$, nên không có nghiệm nào trong $C[0, T]$, dù $f$ có đạo hàm mọi cấp.
3. Đặt $u_n(t) = n \cos nt$. Ba lần lấy tích phân từ 0 cho $\sin nt$, rồi $\frac{1 - \cos nt}{n}$, và sau đó $f_n(t) = \frac{t}{n} - \frac{\sin nt}{n^2}$. Vậy $|f_n| \le \frac{T + 1}{n}$, và $\max |u_n| = n$.
:::

::: solution exr:volt-uniform-life
1. Với $0 < t < 1$, phương trình là $h(t) = 1 + \int_0^t h(s) \, ds$, nên $h(t) = e^t$. Với $1 < t < 2$, phương trình là
$$ h(t) = \int_{t - 1}^t h(s) \, ds = \int_{t-1}^1 e^s \, ds + \int_1^t h(s) \, ds . $$
Trên $[1, 2]$, đây là một phương trình loại hai với vế phải liên tục, nên nó chỉ có một nghiệm khả tích. Hàm $e^t - t e^{t-1}$ là nghiệm của phương trình này. Tích phân thứ nhất là $e - e^{t-1}$. Vì $\big( (s - 1) e^{s-1} \big)' = s e^{s-1}$, tích phân thứ hai là $e^t - e - (t - 1) e^{t-1}$. Tổng là $e^t - t e^{t-1}$.
2. Giá trị là $e$ ở bên trái điểm 1 và $e - 1$ ở bên phải. Vậy $h$ nhảy xuống một đoạn bằng 1. Đó là bước nhảy của $f$: bóng đèn đầu tiên không thể hỏng sau thời điểm 1. Tốc độ của các lần thay về sau không có bước nhảy.
3. Kỳ vọng là $\mu = \frac12$, và $f$ bị chặn và tiến tới 0. Theo @thm:volt-renewal, giới hạn là 2. Tại $t = 2$, giá trị $e^2 - 2e = 1.9525$ đã ở gần giới hạn này.
:::

::: solution exr:volt-erfc-lambda
1. Gọi $K$ là toán tử của phương trình. Theo @eq:volt-beta-integral, nhân của $K^2$ là $\frac{\lambda^2}{\pi} \cdot \Gamma(\frac12)^2 = \lambda^2$, và $(K1)(t) = \lambda \int_0^t \frac{ds}{\sqrt{\pi (t - s)}} = 2 \lambda \sqrt{t/\pi}$. Vậy $u = 1 + K(1 + Ku)$ nói rằng
$$ u(t) = 1 + 2 \lambda \sqrt{\frac t\pi} + \lambda^2 \int_0^t u(s) \, ds . $$
Với $t > 0$, ta có thể lấy đạo hàm: $u'(t) = \lambda^2 u(t) + \frac{\lambda}{\sqrt{\pi t}}$.
2. Vậy $(e^{-\lambda^2 t} u(t))' = \frac{\lambda}{\sqrt{\pi t}} e^{-\lambda^2 t}$. Hàm $u$ liên tục với $u(0) = 1$, và vế phải khả tích. Với $w = \lambda \sqrt s$,
$$ e^{-\lambda^2 t} u(t) = 1 + \int_0^t \frac{\lambda}{\sqrt{\pi s}} e^{-\lambda^2 s} \, ds = 1 + \frac{2}{\sqrt\pi} \int_0^{\lambda \sqrt t} e^{-w^2} \, dw = \operatorname{erfc}(-\lambda \sqrt t) . $$
Phương trình có nghiệm theo @thm:volt-weak-resolvent, và ta đã chỉ ra rằng nghiệm phải là hàm này.
3. Với $\lambda > 0$, ta có $\operatorname{erfc}(-\lambda \sqrt t) \to 2$. Vậy $u(t) e^{-\lambda^2 t} \to 2$, nên $u$ tăng theo hàm mũ.
:::

::: solution exr:volt-nonlinear
1. Tập $D$ compact. Cho $M$ là một số dương với $|k| \le M$ trên $D$, và cho $L > 0$. Đặt $\tau = \min \big( T, \frac bM, \frac{1}{2L} \big)$. Gọi $X$ là tập mọi hàm thực $u \in C[0, \tau]$ với $|u - g| \le b$. Tập này đóng trong $C[0, \tau]$ và khác rỗng, nên đó là một không gian mêtric đầy đủ với khoảng cách $\max |u - v|$. Với $u \in X$, đặt $(Nu)(t) = g(t) + \int_0^t k(t, s, u(s)) \, ds$. Với $s = t\sigma$, tích phân là $t \int_0^1 k(t, t\sigma, u(t\sigma)) \, d\sigma$, và hàm này liên tục theo $t$. Ngoài ra $|Nu - g| \le \tau M \le b$, nên $Nu \in X$. Với $u, v \in X$, ta có $|(Nu)(t) - (Nv)(t)| \le \tau L \max |u - v| \le \frac12 \max |u - v|$. Theo @thm:cmap-banach, $N$ có đúng một điểm bất động trong $X$.
2. Trên $C[0, T]$, lấy chuẩn $\lVert u \rVert = \max_t e^{-2Lt} |u(t)|$. Chuẩn này tương đương với chuẩn thông thường, nên không gian đầy đủ. Bây giờ
$$ e^{-2Lt} |(Nu)(t) - (Nv)(t)| \le \int_0^t L \, e^{-2L(t - s)} \, e^{-2Ls} |u(s) - v(s)| \, ds \le \frac12 \lVert u - v \rVert , $$
và @thm:cmap-banach áp dụng được trên toàn bộ $C[0, T]$.
3. Một nghiệm $u \in C[0, 1]$ thuộc $C^1[0, 1]$ với $u' = u^2$ và $u(0) = 1$. Vậy $u \ge 1$, và $(1/u)' = -1$. Từ đó $\frac{1}{u(t)} = 1 - t$, và tại $t = 1$ giá trị này là 0. Điều đó không thể xảy ra. Hàm $x^2$ không có cận $L$ nào dùng được cho mọi $x$.
:::

::: solution exr:volt-small-kernel
1. Phần 3 của @prop:volt-convolution-resolvent với $c = 0$ nói rằng $r \in L^1(0, \infty)$. Từ $r = a + a * r$ và @prop:fub-convolution-l1, ta có $\lVert r \rVert_1 \le q + q \lVert r \rVert_1$. Vì $\lVert r \rVert_1$ hữu hạn, $\lVert r \rVert_1 \le \frac{q}{1 - q}$.
2. Ta có $u = g + r * g$, nên $|u(t)| \le \big( 1 + \lVert r \rVert_1 \big) \sup |g| \le \big( 1 + \frac{q}{1 - q} \big) \sup |g| = \frac{1}{1 - q} \sup |g|$.
3. Đặt $a(t) = q e^{-t}$. Theo @ex:volt-exponential-kernel, $r(t) = q e^{(q - 1) t}$ và $\lVert r \rVert_1 = \frac{q}{1 - q}$. Với $g = 1$, ta có $u(t) = 1 + \int_0^t r(s) \, ds \to \frac{1}{1 - q}$.
:::

::: solution exr:volt-mass-one
1. Theo câu 3 của @chk:volt-convolution, $r \ge 0$. Nếu $r$ khả tích, thì ta lấy tích phân của $r = a + a * r$ trên $(0, \infty)$ bằng định lý Tonelli. Ta được $\int r = 1 + 1 \cdot \int r$, và đẳng thức này sai.
2. Hàm $u(t) = 1 + \int_0^t r(s) \, ds$ tăng vì $r \ge 0$. Theo phần 1, hàm này tiến tới $\infty$.
3. Đặt $\varphi(c) = \int_0^\infty e^{-ct} a(t) \, dt$ với $c \ge 0$. Theo định lý hội tụ bị trội, $\varphi$ liên tục, và $\varphi(c) \to 0$ khi $c \to \infty$. Hàm này giảm nghiêm ngặt, vì $a$ không bằng 0 hầu khắp nơi. Vì $\varphi(0) > 1$, có đúng một $c > 0$ với $\varphi(c) = 1$. Nhân $r = a + a * r$ với $e^{-ct}$. Ta được $e^{-ct} r = e^{-ct} a + (e^{-ct} a) * (e^{-ct} r)$. Vậy $e^{-ct} r$ là nhân giải của $e^{-ct} a$, một nhân có tích phân bằng 1. Theo phần 1, nhân giải này không khả tích.
:::

::: solution exr:volt-mittag-positive
1. Đặt $a(t) = -\frac{t^{\beta-1}}{\Gamma(\beta)}$. Với $z > 0$ thực, ta có $\hat a(z) = -z^{-\beta}$. Cả hai vế đều chỉnh hình với $\operatorname{Re} z > 0$, theo @lem:volt-half-plane cho các hàm $e^{-ct} a$ với $c > 0$. Vậy hai vế bằng nhau trên nửa mặt phẳng này theo @thm:cif-identity. Với $c > 1$, ta có $\int_0^\infty e^{-ct} |a| \, dt = c^{-\beta} < 1$, và @prop:volt-convolution-resolvent cho $\hat r = \hat a / (1 - \hat a)$ với $\operatorname{Re} z > 1$. Theo @prop:volt-mittag-leffler, $F = 1 + 1 * r$. Vậy
$$ \hat F(z) = \frac1z \big( 1 + \hat r(z) \big) = \frac{1}{z (1 - \hat a(z))} = \frac{1}{z (1 + z^{-\beta})} = \Phi(z) . $$
2. Với $\zeta$ trong mặt phẳng có vết cắt, acgumen của $\zeta^\beta$ thuộc $(-\pi\beta, \pi\beta)$, nên $\zeta^\beta \ne -1$, và $\Phi$ chỉnh hình. Từ mỗi phía của vết cắt, $\Phi$ thác triển liên tục lên vết cắt. Cho $z > 0$. Lấy chu tuyến đi một vòng theo đường tròn $|\zeta| = R$ từ phía dưới đến phía trên của vết cắt, rồi đi dọc theo phía trên đến $-\varepsilon$. Chu tuyến đi quanh đường tròn $|\zeta| = \varepsilon$ theo chiều âm và quay lại dọc theo phía dưới. Với $\varepsilon$ nhỏ và $R$ lớn, công thức Cauchy nói rằng $\Phi(z)$ bằng $\frac{1}{2\pi i}$ nhân với tích phân của $\frac{\Phi(\zeta)}{\zeta - z}$. Để thấy điều này, trước hết hãy đặt hai phía của vết cắt lên các tia có góc $\pm(\pi - \delta)$, tại đó $\Phi$ chỉnh hình, rồi cho $\delta \to 0$. Trên đường tròn lớn, $|\Phi(\zeta)| \le \frac{R^{\beta - 1}}{R^\beta - 1}$, và phần này của tích phân tiến tới 0. Trên đường tròn nhỏ, hàm dưới dấu tích phân không vượt quá một hằng số nhân với $\varepsilon^{\beta - 1}$, và độ dài là $2\pi\varepsilon$. Vậy phần này cũng tiến tới 0.

   Gọi $\Phi_\pm(x)$ là các giá trị của $\Phi$ tại $-x = x e^{\pm i\pi}$ với $x > 0$. Hai phía của vết cắt cho $\Phi(z) = -\frac{1}{2\pi i} \int_0^\infty \frac{\Phi_+(x) - \Phi_-(x)}{x + z} \, dx$. Ở đây
$$ \Phi_+(x) = \frac{-x^{\beta-1} e^{i\pi\beta}}{1 + x^\beta e^{i\pi\beta}} = \frac{-x^{\beta - 1} (e^{i\pi\beta} + x^\beta)}{|1 + x^\beta e^{i\pi\beta}|^2} , \qquad \Phi_- = \overline{\Phi_+} . $$
   Vậy $\Phi_+ - \Phi_- = 2i \operatorname{Im} \Phi_+ = -2i \, \frac{x^{\beta-1} \sin \pi\beta}{x^{2\beta} + 2 x^\beta \cos \pi\beta + 1}$. Đó là công thức cần chứng minh.
3. Đặt $\varrho(x) = \frac{\sin \pi\beta}{\pi} \cdot \frac{x^{\beta - 1}}{x^{2\beta} + 2 x^\beta \cos \pi\beta + 1}$. Mẫu số là $|1 + x^\beta e^{i\pi\beta}|^2 > 0$. Ở gần 0, hàm $\varrho$ có dáng điệu như $x^{\beta - 1}$, và với $x$ lớn thì như $x^{-\beta - 1}$. Vậy $\varrho > 0$ khả tích. Hàm $w(t) = \int_0^\infty e^{-xt} \varrho(x) \, dx$ bị chặn và liên tục với $t \ge 0$. Theo định lý Tonelli và phần 2, $\hat w(z) = \int_0^\infty \frac{\varrho(x)}{x + z} \, dx = \Phi(z)$ với $z > 0$. Vậy $\hat w = \hat F$ với $z > 1$ thực, và do đó với $\operatorname{Re} z > 1$ theo @thm:cif-identity. Biến đổi xác định hàm, nên $F = w$ hầu khắp nơi. Cả hai đều liên tục, nên $F = w$ trên $(0, \infty)$. Đó là @eq:volt-mittag-integral. Hàm dưới dấu tích phân dương và giảm theo $t$, và $w(t) \to 0$ khi $t \to \infty$ theo định lý hội tụ bị trội. Vì $E_\beta(-t) = F(t^{1/\beta})$, ta suy ra các khẳng định.
:::

::: solution exr:volt-limit
1. Theo @thm:volt-paley-wiener, $r \in L^1(0, \infty)$ và $\int_0^\infty r = \hat r(0) = \frac{\hat a(0)}{1 - \hat a(0)}$. Viết $g = g_\infty + g_0$. Khi đó $g_0$ bị chặn và tiến tới 0, và
$$ g(t) + (r * g)(t) = g_\infty \Big( 1 + \int_0^t r(s) \, ds \Big) + g_0(t) + (r * g_0)(t) . $$
Theo @cor:volt-bounded, tổng của hai số hạng cuối tiến tới 0. Số hạng thứ nhất tiến tới $g_\infty (1 + \hat r(0)) = \frac{g_\infty}{1 - \hat a(0)}$, và $\hat a(0) = \int_0^\infty a(t) \, dt$.
2. Gọi $V$ là không gian Banach của mọi hàm $g$ liên tục và bị chặn trên $[0, \infty)$ với chuẩn $\sup |g|$. Với $t > 0$, đặt $T_t g = (r * g)(t) = \int_0^t r(s) g(t - s) \, ds$. Đây là một ánh xạ tuyến tính bị chặn $V \to \mathbb{C}$. Ta chỉ ra rằng $\lVert T_t \rVert = \int_0^t |r(s)| \, ds$. Bất đẳng thức $\le$ là hiển nhiên. Đối với bất đẳng thức còn lại, đặt $\sigma(s) = \overline{r(s)} / |r(s)|$ trên $(0, t)$ tại những điểm có $r(s) \ne 0$, và $\sigma(s) = 0$ tại các điểm khác. Theo @thm:lsp-dense, có các hàm liên tục $c_n$ tiến tới $\sigma$ trong $L^1(\mathbb{R})$. Một dãy con hội tụ hầu khắp nơi. Thay $c_n$ bằng $c_n / \max(1, |c_n|)$. Khi đó $|c_n| \le 1$, và dãy con vẫn tiến tới $\sigma$ hầu khắp nơi, vì $|\sigma| \le 1$. Đặt $g_n(x) = c_n(t - x)$ với $x \ge 0$. Khi đó $|g_n| \le 1$, và $T_t g_n = \int_0^t r(s) c_n(s) \, ds$ tiến tới $\int_0^t |r|$ dọc theo dãy con, theo định lý hội tụ bị trội.

   Với $g \in V$, nghiệm là $u = g + r * g$. Nghiệm này liên tục, và bị chặn theo giả thiết. Vậy $\sup_t |T_t g| < \infty$ với mỗi $g \in V$. Theo @thm:baire-uniform-boundedness, $\sup_t \lVert T_t \rVert < \infty$. Vậy $\int_0^\infty |r| < \infty$, và @thm:volt-paley-wiener cho @eq:volt-pw-condition.
:::

::: solution exr:volt-normal-life
1. Xác suất để phân phối chuẩn cho một số dương là $\frac12 \operatorname{erfc} \big( -\frac{2}{\sigma \sqrt2} \big)$, và $c \sigma \sqrt{2\pi}$ là nghịch đảo của số này. Đó là $1.000032$ với $\sigma = \frac12$ và $1.023280$ với $\sigma = 1$. Vì $\int_0^\infty (t - 2) f(t) \, dt = c \sigma^2 e^{-2/\sigma^2}$, các kỳ vọng là $\mu = 2.000067$ và $\mu = 2.055248$.
2. Hàm `RenewalDensity` trong `examples/N24/volterra` cho các giá trị sau. Các bước $0.01$ và $0.005$ cho cùng bốn chữ số.

| $t$ | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h$, $\sigma = \frac12$ | 0.1080 | 0.8082 | 0.3167 | 0.5966 | 0.5256 | 0.5046 | 0.4998 | 0.5000 |
| $h$, $\sigma = 1$ | 0.2643 | 0.5071 | 0.5101 | 0.4737 | 0.4878 | 0.4867 | 0.4865 | 0.4866 |

3. Các số $\frac1\mu$ là $0.49998$ và $0.48656$, và các giá trị tại $t = 20$ khớp với chúng đến bốn chữ số. Với $\sigma = 1$, tốc độ ổn định trước. Thời điểm của lần thay thứ $n$ có độ lệch chuẩn khoảng $\sigma \sqrt n$. Với $\sigma$ lớn hơn, thời điểm của các lần thay khác nhau chồng lấn lên nhau sớm hơn, và các dao động biến mất.
:::

::: solution exr:volt-lean
Các cận có tổng $M \sum_n \frac{(MT)^n}{n!} = M e^{MT}$. Trong Mathlib, chuỗi mũ là `NormedSpace.expSeries_div_hasSum_exp`. Tiêu chuẩn so sánh là `Summable.of_norm_bounded`, và `tsum_of_norm_bounded` cho cận của tổng.

```lean
import Mathlib.Analysis.SpecialFunctions.Exponential

open Nat

theorem resolvent_series (a : ℕ → ℝ) (M T : ℝ)
    (h : ∀ n : ℕ, |a n| ≤ M ^ (n + 1) * T ^ n / n !) :
    Summable a ∧ |∑' n, a n| ≤ M * Real.exp (M * T) := by
  have hs : HasSum (fun n : ℕ => M ^ (n + 1) * T ^ n / n !)
      (M * Real.exp (M * T)) := by
    have h1 := (NormedSpace.expSeries_div_hasSum_exp (M * T)).mul_left M
    rw [← Real.exp_eq_exp_ℝ] at h1
    refine h1.congr_fun ?_
    intro n
    ring
  have hb : ∀ n, ‖a n‖ ≤ M ^ (n + 1) * T ^ n / n ! := h
  exact ⟨.of_norm_bounded hs.summable hb, tsum_of_norm_bounded hs hb⟩
```
:::
