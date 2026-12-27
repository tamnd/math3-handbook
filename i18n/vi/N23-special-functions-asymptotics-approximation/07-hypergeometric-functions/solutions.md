---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/solutions.md
source_hash: "caf4f84a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hygf-opening
1. Ở đây $k^2 = \sin^2 30^\circ = \frac14$, và $1 + \frac{1}{16} + \frac{9}{1024} = 1.071289$. Giá trị đúng là $1.073182$.
2. Tỉ số là $\frac{2n + 1}{2n + 3} z = \frac{(n + 1/2)(n + 1)}{(n + 3/2)(n + 1)} z$. Vậy $a = \frac12$, $b = 1$, $c = \frac32$.
3. Chuỗi này không có dạng với ba tham số. Tỉ số là $\frac{n^2 + 1}{(n + 1)^2 + 1} z = \frac{(n + i)(n - i)(n + 1)}{(n + 1 + i)(n + 1 - i)(n + 1)} z$. Tỉ số này có ba thừa số ở trên, còn ở dưới có hai thừa số ngoài $n + 1$. Vậy chuỗi là ${}_3F_2(i, -i, 1; 1 + i, 1 - i; z)$ theo ký hiệu của @def:hygf-general.
:::

::: answer chk:hygf-series
1. Giá trị là $\frac{\Gamma(4) \Gamma(1)}{\Gamma(2) \Gamma(3)} = \frac{6}{2} = 3$.
2. Với $\operatorname{Re} c > 3$. Độ lớn của các số hạng là $n^{2 - \operatorname{Re} c}$, theo @eq:hygf-coefficient-size, trên toàn bộ đường tròn $|z| = 1$.
3. Công thức @eq:hygf-raise-b viết hàm này qua $F(a, \frac12; 2; z)$ và $F(a + 1, \frac12; 3; z)$. Với cả hai hàm này, $\operatorname{Re} c > \operatorname{Re} b > 0$.
:::

::: answer chk:hygf-transformations
1. Số hạng đầu tiên là $1$, và tỉ số là $\frac{(k - 10)(k - 5)}{(k + 1)(k + 1)}$. Vậy tổng là $F(-5, -10; 1; 1) = \frac{(11)_5}{5!} = 3003 = \binom{15}{5}$.
2. Ở đây $c - a - b = -\frac32$. Lũy thừa là $(1 - x)^{-3/2}$, và thừa số là $\frac{\Gamma(1/2) \Gamma(3/2)}{\Gamma(1)^2} = \frac\pi2$.
3. Ta có $\ln 2 = F(1, 1; 2; -1) = \frac12 F(1, 1; 2; \frac12) = \sum_{n \ge 0} \frac{1}{(n + 1) \, 2^{n+1}}$.
:::

::: answer chk:hygf-ode
1. Phương trình là $z (1 - z) w'' + (1 - 2z) w' - \frac14 w = 0$. Cả hai số mũ tại 0 đều bằng 0. Vậy $F$ là một nghiệm, và là nghiệm chỉnh hình duy nhất, sai khác một thừa số. Nghiệm thứ hai chứa $\ln z$.
2. Hệ số là $\frac{ab}{c} \big( (b - a) + (a + 1) - (b + 1) \big) = 0$.
3. Hai nghiệm là $F(1, \frac12; \frac12; z) = \frac{1}{1 - z}$ và $z^{1/2} F(\frac32, 1; \frac32; z) = \frac{\sqrt z}{1 - z}$.
:::

::: answer chk:hygf-connection
1. Giá trị là $\frac\pi2 \cdot \frac{\Gamma(1) \Gamma(1)}{\Gamma(3/2) \Gamma(1/2)} = 1$, và đây là $\int_0^{\pi/2} \cos \varphi \, d\varphi$. Không áp dụng được định lý, vì $c - a - b = 1$ là một số nguyên.
2. Theo @eq:hygf-connection-infinity, tham số nhỏ hơn, là $\frac13$, cho số hạng chính $\frac{\Gamma(2) \Gamma(2/3)}{\Gamma(1) \Gamma(5/3)} \, x^{-1/3} = \frac32 \, x^{-1/3}$.
3. Hằng số là $-(2 \psi(1) + 2 \gamma) = 0$. Dạng đóng cho $-\frac{\ln(1 - x)}{x} + \ln(1 - x) = -\frac{(1 - x) \ln(1 - x)}{x} \to 0$.
:::

::: answer chk:hygf-quadratic
1. Với môđun $0.8$, môđun bù là $0.6$, và $k = \frac{1 - 0.6}{1 + 0.6} = \frac14$. Vậy $K(0.8) = \frac54 \, K(\frac14)$.
2. Vế trái là $1 + \frac x2 + \frac{x^2}{3} + \cdots$ với $x = 4z - 8z^2 + \cdots$, nên các hệ số của vế trái là $2$ và $-4 + \frac{16}{3} = \frac43$. Vế phải là $(1 + 2z + z^2)(1 + \frac{z^2}{3} + \cdots)$, và có cùng các hệ số.
3. Ta có $1 + 2 e^{-\pi} + 2 e^{-4\pi} = 1.086434811$. Phần còn lại là $2 e^{-9\pi} + \cdots \approx 1.1 \cdot 10^{-12}$.
:::

::: answer chk:hygf-confluent
1. Ta có $\operatorname{erf} x = \frac{2x}{\sqrt\pi} \, e^{-x^2} M(1, \frac32, x^2) = \frac{2x}{\sqrt\pi} \, e^{-x^2} \big( 1 + \frac{2x^2}{3} + \frac{4x^4}{15} + \cdots \big)$.
2. Ta có $M(2, 5, -x) = e^{-x} M(3, 5, x)$, nên số hạng chính là $\frac{\Gamma(5)}{\Gamma(3)} \, x^{-2} = \frac{12}{x^2}$.
3. Khai triển dừng nếu $a - c + 1$ thuộc $\{0, -1, -2, \dots\}$. Khi đó $(1 + t)^{c - a - 1}$ là một đa thức, và tích phân trong @eq:hygf-kummer-u là một tổng hữu hạn các tích phân gamma. Với $a - c + 1 = 0$, tổng này là $U = z^{-a}$.
:::

::: answer chk:hygf-barnes
1. Với $0 < \delta < 2$. Các cực điểm của tập thứ nhất là $-2, -3, \dots$. Trong bài, ta lấy $\delta < 1$.
2. Đường lấy tích phân là một đường thẳng đứng ở bên trái 0. Thặng dư của $\Gamma(-s) \, x^s$ tại $n$ là $-\frac{(-x)^n}{n!}$. Ta dời đường sang phải, và dấu trừ mất đi vì các cực điểm nằm bên phải đường này.
3. Trong @eq:hygf-barnes-lemma, cho $a = c = 1$ và $b = d = 2$. Tích phân bằng $2 \pi \, \frac{\Gamma(2) \Gamma(3)^2 \Gamma(4)}{\Gamma(6)} = 2 \pi \cdot \frac{24}{120} = \frac{2\pi}{5}$.
:::

::: answer chk:hygf-saalschutz
1. Với $n = k + 1$, số hạng đầu tiên là 1 và tỉ số là $\frac{(k + 1)^2}{(k + 2)^2} = \frac{(k + 1)^3}{(k + 2)^2 (k + 1)}$. Vậy tổng là ${}_3F_2(1, 1, 1; 2, 2; 1)$.
2. Với $z = -4$, thuật toán lấy $\frac{1}{1 - z} = 0.2$. Với $z = 2 + i$, thuật toán lấy $\frac1z$, có giá trị tuyệt đối $0.447$. Với $z = 0.9 + 0.1i$, thuật toán lấy $1 - z$, có giá trị tuyệt đối $0.141$.
3. Với $k$ cố định, ta có $\frac{(-n)_k}{(1 + a + b - c - n)_k} \to 1$. Theo $\frac{(x)_n}{(y)_n} \sim \frac{\Gamma(y)}{\Gamma(x)} n^{x - y}$, vế phải tiến tới $\frac{\Gamma(c) \Gamma(c - a - b)}{\Gamma(c - a) \Gamma(c - b)}$, là giá trị của Gauss. Để có một chứng minh, ta còn phải chỉ ra rằng có thể đổi chỗ giới hạn và tổng.
:::

::: answer chk:hygf-link-q-vandermonde
1. Vế trái là $\binom31_q = 1 + q + q^2$. Ở vế phải, số hạng $j = 0$ là $\binom11_q = 1$, và số hạng $j = 1$ là $q \binom21_q = q (1 + q)$.
2. Số đường thẳng là $\binom31_2 = 1 + 2 + 4 = 7$.
:::

## Lời giải

::: solution exr:hygf-arctan
1. Chuỗi là $\frac12 \operatorname{Log} \frac{1 + z}{1 - z} = z \sum \frac{z^{2n}}{2n + 1}$. Tỉ số của hai số hạng là $\frac{2n + 1}{2n + 3} z^2 = \frac{(n + 1/2)(n + 1)}{(n + 3/2)(n + 1)} z^2$. Với $ix$ thay cho $z$, chuỗi trở thành $i \sum \frac{(-1)^n x^{2n+1}}{2n + 1} = i \arctan x$. Vậy $\arctan x = x \, F(\frac12, 1; \frac32; -x^2)$ với $|x| < 1$, và theo định lý đồng nhất, với mọi $x$ thực.
2. Với $z = \frac13$, ta có $\frac{1 + z}{1 - z} = 2$. Vậy $\ln 2 \approx \frac23 \big( 1 + \frac{1}{27} + \frac{1}{405} + \frac{1}{5103} \big) = 0.6931348$. Sai số là $-1.2 \cdot 10^{-5}$.
3. Ta dùng @eq:hygf-pfaff cho $F(1, \frac12; \frac32; -x^2)$. Biến mới là $\frac{-x^2}{-x^2 - 1} = \frac{x^2}{1 + x^2}$, nên $\arctan x = \frac{x}{1 + x^2} F(1, 1; \frac32; \frac{x^2}{1 + x^2})$. Các hệ số là $\frac{n!}{(3/2)_n}$ với $(\frac32)_n = \frac{3 \cdot 5 \cdots (2n + 1)}{2^n} = \frac{(2n + 1)!}{4^n \, n!}$. Với $x = \frac12$, bốn số hạng cho $0.4 \big( 1 + \frac23 \cdot 0.2 + \frac{8}{15} \cdot 0.04 + \frac{16}{35} \cdot 0.008 \big) = 0.463330$, còn giá trị đúng là $0.463648$.
:::

::: solution exr:hygf-derivative
1. Với $|z| < 1$, ta lấy đạo hàm từng số hạng. Hệ số của $z^m$ trong đạo hàm là $\frac{(a)_{m+1} (b)_{m+1}}{(c)_{m+1} \, m!}$, và $(a)_{m+1} = a \, (a + 1)_m$. Từ đó có công thức, và định lý đồng nhất mở rộng công thức này. Sau $n$ bước, $F^{(n)}(a, b; c; z) = \frac{(a)_n (b)_n}{(c)_n} F(a + n, b + n; c + n; z)$.
2. Ta có $\frac{dK}{dk} = \frac\pi2 \cdot \frac14 \cdot 2k \, F(\frac32, \frac32; 2; k^2) = \frac{\pi k}{4} F(\frac32, \frac32; 2; k^2)$.
:::

::: solution exr:hygf-erf
1. Ta có $\int_0^x e^{-t^2} \, dt = \sum \frac{(-1)^n x^{2n+1}}{n! \, (2n + 1)}$, và $\frac{(1/2)_n}{(3/2)_n} = \frac{1/2}{n + 1/2} = \frac{1}{2n + 1}$.
2. Tương tự, tích phân bằng $x \, M(\frac12, \frac32, x^2)$. Theo @eq:hygf-m-asymptotic, tích phân này có dáng điệu như $x \cdot \frac{\Gamma(3/2)}{\Gamma(1/2)} \, e^{x^2} (x^2)^{-1} = \frac{e^{x^2}}{2x}$.
:::

::: solution exr:hygf-incomplete
1. Ta lấy tích phân từng số hạng chuỗi của $t^{a-1} e^{-t}$. Kết quả là $\gamma(a, x) = \sum \frac{(-1)^n x^{a+n}}{n! \, (a + n)}$, và $\frac{(a)_n}{(a + 1)_n} = \frac{a}{a + n}$. Dạng thứ hai là phép biến đổi Kummer.
2. Trong $\Gamma(a, x) = \int_x^\infty s^{a-1} e^{-s} \, ds$, đặt $s = x (1 + t)$. Ta được $x^a e^{-x} \int_0^\infty e^{-xt} (1 + t)^{a-1} \, dt = x^a e^{-x} \, U(1, a + 1, x)$. Theo @eq:hygf-u-asymptotic,
$$ \Gamma(a, x) \sim x^{a-1} e^{-x} \sum_{n=0}^{\infty} (1 - a)_n (-x)^{-n} = x^{a-1} e^{-x} \Big( 1 + \frac{a - 1}{x} + \frac{(a - 1)(a - 2)}{x^2} + \cdots \Big) . $$
:::

::: solution exr:hygf-legendre-poly
1. Đặt $t = \frac{1 - x}{2}$ và $P_n(x) = w(t)$. Khi đó $1 - x^2 = 4t (1 - t)$, $P_n' = -\frac12 w'$ và $P_n'' = \frac14 w''$. Phương trình Legendre @eq:frob-legendre với $\lambda = n (n + 1)$ trở thành $t (1 - t) w'' + (1 - 2t) w' + n (n + 1) w = 0$. Đây là @eq:hygf-ode với $a = -n$, $b = n + 1$, $c = 1$. Theo @prop:hygf-ode, $w$ là một bội của $F(-n, n + 1; 1; t)$, và tại $t = 0$ cả hai đều bằng 1, vì $P_n(1) = 1$.
2. Ta có $P_n(-1) = F(-n, n + 1; 1; 1) = \frac{(-n)_n}{(1)_n} = (-1)^n$.
3. Với $x > -1$, ta dùng @eq:hygf-pfaff với $1 - t = \frac{1 + x}{2}$ và $\frac{t}{t - 1} = \frac{x - 1}{x + 1}$:
$$ P_n(x) = \Big( \frac{1 + x}{2} \Big)^n F \Big( -n, -n; 1; \frac{x - 1}{x + 1} \Big) = \Big( \frac{1 + x}{2} \Big)^n \sum_{k=0}^{n} \binom nk^2 \Big( \frac{x - 1}{x + 1} \Big)^k . $$
Cả hai vế của khẳng định là các đa thức, nên khẳng định đúng với mọi $x$.
:::

::: solution exr:hygf-hermite
Đa thức $y = H_{2n}$ thỏa mãn phương trình $y'' - 2xy' + 4ny = 0$ (@exr:frob-hermite-recurrence), và là hàm chẵn. Vậy $y = w(u)$ với $u = x^2$ và một đa thức $w$. Từ $y' = 2x w'$ và $y'' = 2w' + 4u w''$, ta được $u w'' + (\frac12 - u) w' + n w = 0$. Đây là @eq:hygf-kummer-equation với $a = -n$, $c = \frac12$. Hệ thức truy hồi $(k + 1)(k + c) u_{k+1} = (k + a) u_k$ cho thấy mỗi nghiệm chỉnh hình tại 0 là một bội của $M(-n, \frac12, u)$. Thừa số là $H_{2n}(0)$. Đây là đạo hàm cấp $2n$ của $e^{-x^2}$ tại 0, nên bằng $(2n)!$ nhân với hệ số $\frac{(-1)^n}{n!}$ của $x^{2n}$.

Đa thức $H_{2n+1}$ là hàm lẻ, nên có dạng $x \, w(x^2)$. Phương trình $y'' - 2xy' + (4n + 2) y = 0$ trở thành $u w'' + (\frac32 - u) w' + n w = 0$. Vậy $w = w(0) \, M(-n, \frac32, u)$, và $w(0) = H_{2n+1}'(0)$. Ta có $H_{2n+1} = -e^{x^2} g$, trong đó $g$ là đạo hàm cấp $2n + 1$ của $e^{-x^2}$, và $g(0) = 0$. Vậy
$$ H_{2n+1}'(0) = -g'(0) = -\frac{(-1)^{n+1} (2n + 2)!}{(n + 1)!} = (-1)^n \, \frac{2 (2n + 1)!}{n!} . $$
:::

::: solution exr:hygf-powers
1. Đặt $z = \sinh t$, $s = -\sinh^2 t$ và $y(t) = F(a, -a; \frac12; s)$. Khi đó $(\frac{ds}{dt})^2 = 4 \sinh^2 t \cosh^2 t = -4s (1 - s)$ và $\frac{d^2 s}{dt^2} = -2 (\cosh^2 t + \sinh^2 t) = -2 (1 - 2s)$. Vậy
$$ y'' = -4 \Big( s (1 - s) F'' + \big( \tfrac12 - s \big) F' \Big) = -4 \cdot (-a^2) \, F = 4a^2 y , $$
theo @eq:hygf-ode với $a + b + 1 = 1$. Ngoài ra, $y(0) = 1$ và $y'(0) = 0$. Vậy $y = \cosh 2at = \frac12 (e^{2at} + e^{-2at})$, và $e^{\pm t} = \sqrt{1 + z^2} \pm z$.
2. Cùng phép tính đó với $s = \sin^2 \varphi$ cho $y'' = 4ab \, y = -4a^2 y$, nên $y = \cos 2a\varphi$. Với $|\varphi| < \frac\pi2$, biến $s$ thuộc $[0, 1)$.
3. Ta lấy $a = n$ và lấy $\frac\varphi2$ thay cho $\varphi$, với $\sin^2 \frac\varphi2 = \frac{1 - \cos \varphi}{2}$. Điều này chứng minh công thức với $|\varphi| < \pi$. Cả hai vế là các hàm chỉnh hình của $\varphi \in \mathbb{C}$, vì ở đây $F$ là một đa thức. Vậy công thức đúng với mọi $\varphi$. Với $n = 3$, đa thức là $1 - 18s + 48s^2 - 32s^3$ với $s = \frac{1 - x}{2}$, và đây là $4x^3 - 3x$ với $x = \cos \varphi$.
:::

::: solution exr:hygf-ellipse
1. Như trong @sec:hygf-opening, chuỗi nhị thức cho $\sqrt{1 - k^2 \sin^2 \varphi} = \sum \frac{(-1/2)_n}{n!} k^{2n} \sin^{2n} \varphi$. Tích phân của $\sin^{2n} \varphi$ bằng $\frac\pi2 \cdot \frac{(1/2)_n}{n!}$. Vậy $E(k) = \frac\pi2 F(-\frac12, \frac12; 1; k^2)$.
2. Ta dùng @thm:hygf-quadratic với $a = -\frac12$, $b = \frac12$ và $z = h$. Ta có $1 + h = \frac{2\alpha}{\alpha + \beta}$ và
$$ \frac{4h}{(1 + h)^2} = \frac{4 (\alpha - \beta)}{\alpha + \beta} \cdot \frac{(\alpha + \beta)^2}{4 \alpha^2} = \frac{\alpha^2 - \beta^2}{\alpha^2} = e^2 . $$
Vậy $F(-\frac12, \frac12; 1; e^2) = (1 + h)^{-1} F(-\frac12, -\frac12; 1; h^2)$, và $\frac{2 \pi \alpha}{1 + h} = \pi (\alpha + \beta)$.
3. Ở đây $h^2 = \frac19$, và $3 \pi \big( 1 + \frac14 \cdot \frac19 + \frac{1}{64} \cdot \frac{1}{81} + \frac{1}{256} \cdot \frac{1}{729} \big) = 9.6884459$. Giá trị đúng là $9.6884482$. Khi $\beta \to 0$, ta có $h \to 1$. Theo @thm:hygf-gauss, hàm liên tục tại 1, với giá trị $\frac4\pi$ trong @ex:hygf-gauss-values. Vậy độ dài tiến tới $\pi \alpha \cdot \frac4\pi = 4\alpha$. Elip trở thành một đoạn thẳng có độ dài $2\alpha$, được đi qua hai lần.
:::

::: solution exr:hygf-kummer-sum
Đặt $c = a - b + 1$.

1. Ta viết giá trị này là $F(b, a; c; -1)$. Khi đó $c - a = 1 - b$, và tích phân Euler hội tụ. Với $u = t^2$, tích phân đó là
$$ \frac{\Gamma(c)}{\Gamma(a) \Gamma(1 - b)} \int_0^1 t^{a-1} (1 - t^2)^{-b} \, dt = \frac{\Gamma(c)}{\Gamma(a) \Gamma(1 - b)} \cdot \frac12 \cdot \frac{\Gamma(\frac a2) \, \Gamma(1 - b)}{\Gamma(\frac a2 - b + 1)} . $$
Ta có $\frac12 \Gamma(\frac a2) = \frac1a \Gamma(\frac a2 + 1)$ và $a \Gamma(a) = \Gamma(a + 1)$.
2. Công thức nhân đôi (@thm:gz-duplication) nói rằng $\Gamma(a + 1) = \frac{2^a}{\sqrt\pi} \, \Gamma(\frac{a+1}{2}) \, \Gamma(\frac a2 + 1)$. Vậy kết quả của phần 1 có dạng @eq:hygf-kummer-sum. Trước hết ta cố định $a$ với $\operatorname{Re} a > 0$. Theo phần 2 của @thm:hygf-continuation, cả hai vế chỉnh hình theo $b$ trên mặt phẳng bỏ đi $a + 1, a + 2, \dots$. Hai vế bằng nhau với $\operatorname{Re} b < 1$, nên hai vế bằng nhau với mọi $b$ như vậy. Sau đó ta cố định $b$. Cả hai vế chỉnh hình theo $a$ trên mặt phẳng bỏ đi $b - 1, b - 2, \dots$, và hai vế bằng nhau với $\operatorname{Re} a > 0$.
3. Tổng là $F(-n, -n; 1; -1) = \frac{\sqrt\pi \; 2^n}{\Gamma(\frac{1 - n}{2}) \, \Gamma(\frac n2 + 1)}$. Với $n$ lẻ, tổng này bằng 0. Với $n = 2m$, công thức phản xạ cho $\Gamma(\frac12 - m) = \frac{(-1)^m \pi}{\Gamma(m + 1/2)}$, và tổng bằng $(-1)^m \, \frac{4^m (1/2)_m}{m!} = (-1)^m \binom{2m}{m}$.
:::

::: solution exr:hygf-gauss-second
1. Đặt $c = \frac{a + b + 1}{2}$ và $b' = c - b = \frac{a - b + 1}{2}$. Tại $z = \frac12$, biến trong @eq:hygf-pfaff là $\frac{z}{z - 1} = -1$, nên $F(a, b; c; \frac12) = 2^a F(a, b'; c; -1)$. Ta có $a - b' + 1 = c$, nên có thể áp dụng @eq:hygf-kummer-sum với $b'$ thay cho $b$. Vì $\frac a2 - b' + 1 = \frac{b + 1}{2}$, kết quả là khẳng định cần chứng minh.
2. Ta có $K(\frac{1}{\sqrt2}) = \frac\pi2 F(\frac12, \frac12; 1; \frac12) = \frac{\pi^{3/2}}{2 \, \Gamma(3/4)^2} = 1.8540746773$.
:::

::: solution exr:hygf-binomial
Cho $m \ge r$. Số hạng đầu tiên là $\binom mr$, và tỉ số của hai số hạng là $\frac{(k - n)(k + m + 1)}{(k + 1)(k + m - r + 1)}$. Theo @eq:hygf-vandermonde, tổng là
$$ \binom mr F(-n, m + 1; m - r + 1; 1) = \binom mr \, \frac{(-r)_n}{(m - r + 1)_n} . $$
Với $n > r$, tổng bằng 0. Với $n \le r$, ta có $(-r)_n = \frac{(-1)^n r!}{(r - n)!}$ và $(m - r + 1)_n = \frac{(m - r + n)!}{(m - r)!}$, và tổng bằng $\frac{(-1)^n m!}{(r - n)! \, (m - r + n)!} = (-1)^n \binom{m}{r - n}$.

Với $m < r$, ta không thể dùng tỉ số, vì một số số hạng bằng 0. Nhưng $\binom{m + k}{r}$ và $\binom{m}{r - n}$ là các đa thức của $m$. Với $n$ và $r$ cố định, cả hai vế là các đa thức của $m$ và bằng nhau với mọi $m \ge r$, nên hai vế bằng nhau với mọi $m$.
:::

::: solution exr:hygf-wronskian
1. Theo @lem:gmfn-parameter, ta có thể lấy đạo hàm dưới dấu tích phân. Ta được $U'(a, c, z) = -\frac{1}{\Gamma(a)} \int_0^\infty e^{-zt} t^a (1 + t)^{c-a-1} \, dt = -\frac{\Gamma(a + 1)}{\Gamma(a)} U(a + 1, c + 1, z)$. Từ chuỗi, ta có $M' = \frac ac M(a + 1, c + 1, z)$.
2. Đặt $W = MU' - M'U$. Khi đó $z W' = M \cdot zU'' - zM'' \cdot U = (z - c) W$, theo @eq:hygf-kummer-equation. Vậy $W = C z^{-c} e^z$. Khi $x \to \infty$, @thm:hygf-confluent-asymptotic cho
$$ M' U \sim \frac ac \cdot \frac{\Gamma(c + 1)}{\Gamma(a + 1)} \, e^x x^{a-c} \cdot x^{-a} = \frac{\Gamma(c)}{\Gamma(a)} \, e^x x^{-c} , \qquad M U' \sim -\frac{\Gamma(c)}{\Gamma(a)} \, a \, e^x x^{-c-1} . $$
Vậy $C = -\frac{\Gamma(c)}{\Gamma(a)}$.
3. Định thức Wronski khác 0, nên $w = \alpha M + \beta U$ trên $(0, \infty)$. Ta nhân với $e^{-x} x^{c-a}$ rồi cho $x \to \infty$. Số hạng chứa $U$ tiến tới 0, và số hạng chứa $M$ tiến tới $\alpha \frac{\Gamma(c)}{\Gamma(a)}$. Vậy $\alpha = 0$.
:::

::: solution exr:hygf-legendre-relation
Ta viết $K, E$ cho các giá trị tại $k$ và $K', E'$ cho các giá trị tại $k'$. Ở đây dấu phẩy không phải là ký hiệu đạo hàm.

1. Lấy đạo hàm dưới dấu tích phân, ta được
$$ \frac{dE}{dk} = -\int_0^{\pi/2} \frac{k \sin^2 \varphi}{\sqrt{1 - k^2 \sin^2 \varphi}} \, d\varphi = \frac1k \int_0^{\pi/2} \frac{(1 - k^2 \sin^2 \varphi) - 1}{\sqrt{1 - k^2 \sin^2 \varphi}} \, d\varphi = \frac{E - K}{k} . $$
Đối với $K$, ta dùng công thức thứ ba của @eq:hygf-neighbors với $a = b = \frac12$, $c = 1$ và $z = k^2$. Khi đó $\theta = \frac k2 \frac{d}{dk}$. Ta nhân với $\frac\pi2$ và được $\frac12 E = k'^2 \cdot \frac k2 \frac{dK}{dk} + \frac12 k'^2 K$.
2. Vì $\frac{dk'}{dk} = -\frac{k}{k'}$, phần 1 tại $k'$ cho $\frac{dE'}{dk} = -\frac{k (E' - K')}{k'^2}$ và $\frac{dK'}{dk} = -\frac{E' - k^2 K'}{k k'^2}$. Đạo hàm của vế trái, nhân với $k k'^2$, là
$$ \begin{aligned} & k'^2 (E - K) K' - E (E' - k^2 K') - k^2 (E' - K') K + E' (E - k'^2 K) \\ & \quad - (E - k'^2 K) K' + K (E' - k^2 K') . \end{aligned} $$
Hệ số của $EK'$ là $k'^2 + k^2 - 1 = 0$, và hệ số của $E'K$ là $-k^2 - k'^2 + 1 = 0$. Hệ số của $KK'$ là $-k'^2 + k^2 + k'^2 - k^2 = 0$, và $EE'$ triệt tiêu.
3. Vế trái là $(E - K) K' + E' K$. Khi $k \to 0$, ta có $E - K = O(k^2)$ từ chuỗi, và $K' = O(|\ln k|)$ theo @eq:hygf-k-logarithm. Vậy số hạng thứ nhất tiến tới 0. Ngoài ra, $E' \to E(1) = 1$ và $K \to \frac\pi2$.
4. Với $k = k'$, hệ thức là $2EK - K^2 = \frac\pi2$. Vậy $E(\frac{1}{\sqrt2}) = \frac{\pi/2 + K^2}{2K} = 1.3506438810$.
:::

::: solution exr:hygf-cubes
1. Đặt $P = T_C(k)$. Với mỗi số nguyên $m$, ta có $\frac{1}{m!} = \frac{m + 1}{(m + 1)!}$, kể cả khi $m$ âm. Vậy $T_c(k) = (C + k)(C - k) P$. Tương tự, $(a + k + 1)(b + k + 1)(C + k + 1) \, T_C(k + 1) = -(a - k)(b - k)(C - k) P$. Từ đó ta được $G(k + 1) = \frac12 (a - k)(b - k)(C - k) P$ và
$$ G(k + 1) - G(k) = \tfrac12 P \big( (a - k)(b - k)(C - k) + (a + k)(b + k)(C + k) \big) = P \big( abC + k^2 (a + b + C) \big) . $$
Vế trái của khẳng định là $P$ nhân với $C (a + C)(b + C) - (a + b + C)(C^2 - k^2)$, và biểu thức này cũng bằng $abC + k^2 (a + b + C)$.
2. Ta lấy tổng theo mọi $k \in \mathbb{Z}$. Chỉ có hữu hạn số $G(k)$ khác 0, nên vế phải cho 0. Với $S_c = \sum_k T_c(k)$, ta được $S_C = \frac{a + b + C}{C (a + C)(b + C)} \, S_c$. Công thức trong khẳng định thỏa mãn cùng hệ thức truy hồi đó. Với $c = 0$, chỉ còn lại số hạng $k = 0$. Số hạng này là $\frac{1}{(a!)^2 (b!)^2}$, và công thức cho cùng giá trị đó.
3. Với $a = b = c = n$, ta có $T_n(k) = \frac{(-1)^k}{((2n)!)^3} \binom{2n}{n + k}^3$. Vậy $\sum_k (-1)^k \binom{2n}{n + k}^3 = \frac{(3n)!}{(n!)^3}$. Với $n + k$ thay cho $k$, dấu thay đổi theo thừa số $(-1)^n$.
:::

::: solution exr:hygf-triangle
Ta có $c - a - b = \mu$, $a - b = \nu$ và $1 - c = \lambda$, và cả ba số thuộc $(0, 1)$. Ngoài ra, $0 < b < a < c < 1$, vì $c - a = \frac12 (1 - \lambda + \mu - \nu) > 0$.

1. *Hàm $f$ không có không điểm.* Theo tích phân Euler, $f(z)$ bằng một hằng số dương nhân với $\int_0^1 t^{b-1} (1 - t)^{c-b-1} (1 - zt)^{-a} \, dt$. Với $z \in \mathbb{H}$, acgumen của $(1 - zt)^{-a}$ nằm giữa $0$ và $\pi a < \pi$. Vậy $\operatorname{Im} f > 0$ trên $\mathbb{H}$, và $\arg f$ thuộc $(0, \pi a)$. Trên $(-\infty, 1)$, hàm dưới dấu tích phân dương, nên $f > 0$. *Các giới hạn.* Tại các điểm của $(-\infty, 1)$, hàm $f$ chỉnh hình. Tại 1, giới hạn $C_1 > 0$ đến từ @eq:hygf-connection-one, vì $\mu > 0$. Tại $x > 1$, mọi hàm trong @eq:hygf-connection-infinity có giới hạn liên tục. Giới hạn của $f$ ở đó khác 0: với $\frac1x < t < 1$, hàm dưới dấu tích phân có một giới hạn với acgumen $\pi a$, nên theo bổ đề Fatou, phần ảo của giới hạn là dương. Hàm $g$ là $z^\lambda$ nhân với một hàm cùng loại, với các tham số $a + \lambda$, $b + \lambda$, $1 + \lambda$ và cùng các số $\mu$ và $\nu$. Vậy $g$ cũng có các giới hạn liên tục, và $g(0) = 0$. *Vô cùng.* Vì $b < a$, số hạng thứ hai của @eq:hygf-connection-infinity là số hạng lớn hơn. Với $z \in \mathbb{H}$, ta có $z^\lambda = e^{i\pi\lambda} (-z)^\lambda$. Vậy $f \sim B (-z)^{-b}$ và $g \sim e^{i\pi\lambda} B' (-z)^{-b}$ với
$$ B = \frac{\Gamma(c) \Gamma(\nu)}{\Gamma(a) \Gamma(c - b)} > 0 , \qquad B' = \frac{\Gamma(2 - c) \Gamma(\nu)}{\Gamma(a - c + 1) \Gamma(1 - b)} > 0 , $$
và $s(z) \to s(\infty) = e^{i\pi\lambda} \frac{B'}{B}$.

2. Đặt $W = fg' - f'g$. Từ @eq:hygf-ode, ta có $\frac{W'}{W} = -\frac{c - (a + b + 1) z}{z (1 - z)} = -\frac cz - \frac{\mu - 1}{1 - z}$. Vậy $W$ là một hằng số nhân với $z^{-c} (1 - z)^{\mu - 1}$, và giới hạn khi $z \to 0$ cho hằng số $1 - c = \lambda$. Do đó
$$ s'(z) = \frac{W}{f^2} = \frac{\lambda \, z^{-c} (1 - z)^{\mu - 1}}{f(z)^2} . $$
Trên $(0, 1)$, đạo hàm này dương. Vậy $s$ tăng từ $0$ đến $s(1)$, và ảnh là đoạn thẳng giữa hai điểm này. Với $z = -r$, trong đó $r > 0$ và $\arg z = \pi$, ta có $s = e^{i\pi\lambda} \rho(r)$ với một hàm thực $\rho$, và công thức của $s'$ cho $\rho'(r) > 0$. Vậy ảnh của $(-\infty, 0)$ là đoạn thẳng từ $0$ đến $s(\infty)$, trên tia có góc $\pi\lambda$.

3. *Một đường tròn.* Trên $(1, \infty)$, phương trình có các nghiệm thực $G_1 = F(a, b; 1 - \mu; 1 - z)$ và $H = (z - 1)^\mu F(c - a, c - b; 1 + \mu; 1 - z)$. Vì $1 - \mu > b > 0$, tích phân Euler cho thấy $G_1 > 0$. Trên $\mathbb{H}$, các hàm $f$ và $g$ là hai tổ hợp độc lập tuyến tính của $G_1$ và $H$ với các hằng số phức. Vậy $s$ là một phép biến đổi Möbius của hàm thực $\frac{H}{G_1}$. Đạo hàm của $\frac{H}{G_1}$ là một định thức Wronski chia cho $G_1^2$, nên chỉ có một dấu. Theo @thm:conf-circles, ảnh là một cung tròn hoặc một đoạn thẳng, và $s$ là đơn ánh trên $(1, \infty)$. *Góc quay.* Với $x > 1$, giới hạn của $\arg(1 - z)$ từ phía $\mathbb{H}$ là $-\pi$. Vậy $\arg s'(x) = \pi (1 - \mu) - 2 \arg f(x)$. Tại $x = 1$, ta có $\arg f = 0$. Khi $x \to \infty$, $\arg f$ tiến tới $\pi b$, vì $f \sim B (-z)^{-b}$ và $\arg f$ luôn thuộc $[0, \pi a]$. Vậy hướng thay đổi từ $\pi (1 - \mu)$ đến
$$ \pi (1 - \mu) - 2 \pi b = \pi (\lambda + \nu) . $$
Tiếp tuyến quay một góc $-2\pi b = -\pi (1 - \lambda - \mu - \nu)$. Góc này khác 0, nên ảnh không phải là một đoạn thẳng.

4. *Đường biên.* Gọi $\Gamma$ là ảnh của đường thẳng thực cùng với điểm $\infty$. Đường này gồm đoạn thẳng từ $0$ đến $s(1)$, cung từ $s(1)$ đến $s(\infty)$, và đoạn thẳng trở về $0$. Dọc theo cung, hướng thuộc $[\pi (\lambda + \nu), \pi (1 - \mu)]$, là một phần của $(0, \pi)$. Vậy $\operatorname{Im} s$ tăng dọc theo cung từ $0$ đến $\operatorname{Im} s(\infty) =: h$. Tương tự, hướng trừ đi $\pi\lambda$ thuộc $(0, \pi)$. Vậy $\operatorname{Im}(e^{-i\pi\lambda} s)$ tăng đến giá trị $0$ tại $s(\infty)$, và cung nằm bên phải đoạn thẳng thứ hai. Gọi $T$ là miền gồm các điểm có $0 < \operatorname{Im} w < h$ nằm giữa đoạn thẳng thứ hai và cung. Một tia nằm ngang hướng sang phải từ một điểm của $T$ cắt $\Gamma$ một lần, trên cung và theo chiều đi lên. Từ các điểm khác $w \notin \Gamma$ có độ cao thuộc $(0, h)$, tia đó cắt $\Gamma$ hai lần theo hai chiều ngược nhau, hoặc không cắt lần nào. Vậy $n(\Gamma, w) = 1$ với $w \in T$ và $n(\Gamma, w) = 0$ với các điểm khác đó. Ở các độ cao khác, chỉ số cũng bằng 0, vì chỉ số là hằng số địa phương.

*Phép đếm.* Cho $\phi$ là một phép biến đổi Möbius từ đĩa đơn vị lên $\mathbb{H}$, và $S = s \circ \phi$. Theo phần 1, $S$ liên tục trên đĩa đóng, và trên đường tròn, $S$ chạy dọc theo $\Gamma$. Cho $w \notin \Gamma$. Với $r$ gần 1, ảnh của đường tròn $|\zeta| = r$ có cùng chỉ số đối với $w$ như $\Gamma$. Theo @eq:argp-winding, chỉ số này là số nghiệm của $S(\zeta) = w$ với $|\zeta| < r$. Vậy $s$ nhận mỗi giá trị trong $T$ đúng một lần, và không nhận giá trị nào ở ngoài $T \cup \Gamma$. Hàm $s$ cũng không nhận giá trị nào trên $\Gamma$. Nếu không, theo định lý ánh xạ mở (@thm:argp-open-mapping), $s$ nhận mọi giá trị ở gần điểm này, và một số giá trị trong đó nằm ngoài $T \cup \Gamma$.

*Các góc.* Tại $s(0) = 0$, góc là $\pi\lambda$. Tại $s(1)$, hướng thay đổi từ $0$ đến $\pi (1 - \mu)$, nên góc trong là $\pi\mu$. Tại $s(\infty)$, hướng thay đổi từ $\pi (\lambda + \nu)$ đến $\pi (1 + \lambda)$, nên góc trong là $\pi\nu$.
:::

::: solution exr:hygf-apery
1. Tỉ số $\frac{\lambda(n, k + 1)}{\lambda(n, k)}$ là $\frac{(n - k)^2 (n + k + 1)^2}{(k + 1)^4}$. Vậy $u_n = {}_4F_3(-n, -n, n + 1, n + 1; 1, 1, 1; 1)$.
2. Đặt $N = 2n + 1$ và $p = 34n^3 + 51n^2 + 27n + 5$. Với $k = 0$, cả ba giá trị của $\lambda$ đều bằng 1, và cả hai vế là $-4N^3$. Cho $1 \le k \le n + 1$ và đặt $P = \Big( \frac{(n + k - 1)!}{(k!)^2 \, (n + 1 - k)!} \Big)^2$. Khi đó
$$ \begin{aligned} \lambda(n + 1, k) &= P (n + k)^2 (n + k + 1)^2 , & \lambda(n, k) &= P (n + k)^2 (n + 1 - k)^2 , \\ \lambda(n - 1, k) &= P (n - k)^2 (n + 1 - k)^2 , & \lambda(n, k - 1) &= P k^4 . \end{aligned} $$
Phần còn lại là một đồng nhất thức giữa các đa thức. Đặt $u = n (n + 1)$, $x = u + k^2$ và $v = u - k^2 + k$. Khi đó
$$ (n + k)(n + k + 1) = x + Nk , \quad (n - k)(n + 1 - k) = x - Nk , \quad (n + k)(n + 1 - k) = v , \quad N^2 = 4u + 1 , $$
$$ (n + 1)^3 + n^3 = N (u + 1) , \qquad (n + 1)^3 - n^3 = 3u + 1 , \qquad p = N (17u + 5) . $$
Vậy vế trái, chia cho $PN$, là $(u + 1)(x^2 + N^2 k^2) + 2 (3u + 1) xk - (17u + 5) v^2$. Vế phải, chia cho $PN$, là $4 (2k^2 + k - N^2) v^2 - 4 (2k^2 - 3k + 1 - N^2) k^4$. Nếu thay $x$, $v$ và $N^2$ vào thì cả hai đều là
$$ -16u^3 + (40k^2 - 28k - 4) u^2 - (16k^4 - 40k^3 + 8k) u - 4k^4 + 12k^3 - 4k^2 . $$
3. Ta lấy tổng theo $k$ từ 0 đến $n + 1$. Ở vế phải còn lại $B(n, n + 1) - B(n, -1) = 0$. Từ $u_0 = 1$ và $u_1 = 5$, ta được $8u_2 = 117 \cdot 5 - 1$, nên $u_2 = 73$. Sau đó $27 u_3 = 535 \cdot 73 - 8 \cdot 5$ cho $u_3 = 1445$, và $64 u_4 = 1463 \cdot 1445 - 27 \cdot 73$ cho $u_4 = 33001$.
4. Đặt $r_n = \frac{u_{n+1}}{u_n}$. Khi đó $r_n = \frac{p}{(n + 1)^3} - \frac{n^3}{(n + 1)^3} \cdot \frac{1}{r_{n-1}}$. Với $n \ge 1$, ta có $p - 14 (n + 1)^3 = 20n^3 + 9n^2 - 15n - 9 > 0$. Vì $r_0 = 5$, phép quy nạp cho $r_n \ge 5$ với mọi $n$. Số $r = (1 + \sqrt2)^4 = 17 + 12 \sqrt2$ thỏa mãn phương trình $r = 34 - \frac1r$. Ta trừ hai phương trình cho nhau:
$$ |r_n - r| \le \varepsilon_n + \Big| \frac{1}{r_{n-1}} - \frac1r \Big| \le \varepsilon_n + \frac{|r_{n-1} - r|}{25} , \qquad \varepsilon_n = \Big| \frac{p}{(n + 1)^3} - 34 \Big| + \Big( 1 - \frac{n^3}{(n + 1)^3} \Big) \frac15 . $$
Ở đây $\varepsilon_n \to 0$. Dãy $r_n$ bị chặn, nên giới hạn trên $q$ của $|r_n - r|$ hữu hạn, và $q \le \frac{q}{25}$. Do đó $q = 0$.
:::

::: solution exr:hygf-circle
1. Các giá trị tuyệt đối bằng 1 đối với $z$ và $\frac1z$. Chúng bằng $2 \sin \frac\varphi2$ đối với $1 - z$ và $1 - \frac1z$, và bằng $\frac{1}{2 \sin(\varphi/2)}$ đối với $\frac{z}{z - 1}$ và $\frac{1}{1 - z}$. Vậy với mọi $\varphi$ khác $60^\circ$, có một giá trị nhỏ hơn 1.
2. Các điều kiện trong bảng đều đúng, vì $a - b = \frac16$ và $c - a - b = \frac{5}{12}$. Hàm `F` của gói lấy $1 - z$ hoặc $1 - \frac1z$ với $15^\circ$, lấy chuỗi Taylor với $60^\circ$, và lấy $\frac{z}{z - 1}$ hoặc $\frac{1}{1 - z}$ với các góc khác.

| $\varphi$ | $F(\frac12, \frac13; \frac54; e^{i\varphi})$ |
| --- | --- |
| $15^\circ$ | $1.1875244362 + 0.1549887179 \, i$ |
| $60^\circ$ | $1.0083229402 + 0.1414775747 \, i$ |
| $90^\circ$ | $0.9565006370 + 0.1091537178 \, i$ |
| $120^\circ$ | $0.9260538649 + 0.0735413682 \, i$ |
| $180^\circ$ | $0.9045815178$ |

3. Theo @eq:hygf-coefficient-size, các hệ số là $u_n \approx 0.191 \, n^{-17/12}$. Các số hạng $u_n z^n$ quay, và phép lấy tổng từng phần cho thấy sai số sau $n$ số hạng xấp xỉ $\frac{u_n}{|1 - z|}$. Tại năm góc đã cho, sai số này đạt $10^{-10}$ ở một giá trị $n$ từ 2 triệu đến 10 triệu, tùy theo góc.
:::

::: solution exr:hygf-lean
Bước chính là công thức $(k + 1) \, u_{k+1}(a, b, c) = \frac{ab}{c} \, u_k(a + 1, b + 1, c + 1)$. Công thức này được suy ra từ $(a)_{k+1} = a \, (a + 1)_k$. Trong Lean, phép chia cho 0 cho kết quả 0, nên không cần giả thiết nào về $c$.

```lean
import Mathlib.RingTheory.Polynomial.Pochhammer
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Analysis.SpecialFunctions.OrdinaryHypergeometric

open Polynomial Finset

variable {K : Type*} [Field K] [CharZero K]

/-- The coefficient of `z ^ n` in `F(a, b; c; z)`. -/
noncomputable def u (a b c : K) (n : ℕ) : K :=
  (ascPochhammer K n).eval a * (ascPochhammer K n).eval b /
    ((ascPochhammer K n).eval c * n.factorial)

omit [CharZero K] in
theorem poch_succ (a : K) (n : ℕ) :
    (ascPochhammer K (n + 1)).eval a = a * (ascPochhammer K n).eval (a + 1) := by
  rw [ascPochhammer_succ_left, eval_mul, eval_X, eval_comp, eval_add, eval_X, eval_one]

theorem u_succ (a b c : K) (n : ℕ) :
    u a b c (n + 1) * (n + 1) = a * b / c * u (a + 1) (b + 1) (c + 1) n := by
  have h : (n : K) + 1 ≠ 0 := by exact_mod_cast n.succ_ne_zero
  simp only [u, poch_succ, Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ]
  rw [div_mul_div_comm, ← mul_div_mul_right _ (c * _) h, div_mul_eq_mul_div]
  congr 1 <;> ring

theorem derivative_partial_sum (a b c : K) (n : ℕ) :
    derivative (∑ k ∈ range (n + 1), C (u a b c k) * X ^ k)
      = C (a * b / c) * ∑ k ∈ range n, C (u (a + 1) (b + 1) (c + 1) k) * X ^ k := by
  rw [derivative_sum, sum_range_succ', mul_sum]
  simp only [pow_zero, mul_one, derivative_C, add_zero]
  refine sum_congr rfl fun k _ => ?_
  rw [derivative_C_mul_X_pow, Nat.add_sub_cancel, ← mul_assoc, ← C_mul,
    Nat.cast_succ, u_succ]

omit [CharZero K] in
/-- For `a = -n` the coefficients after the index `n` are 0. -/
theorem u_eq_zero (b c : K) {n k : ℕ} (h : n < k) : u (-(n : K)) b c k = 0 := by
  rw [u, ascPochhammer_eval_neg_natCast_of_lt h, zero_mul, zero_div]
```
:::
