---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/exercises.md
source_hash: "c4c088cf"
translator: agent
reviewed_by: ""
---

::: exercise exr:eums-b4 {level=1}
1. Chỉ ra rằng $B_4(x) = x^4 - 2x^3 + x^2 - \frac{1}{30}$ và $B_4 - B_4(x) = -x^2 (1 - x)^2$.
2. Từ đó suy ra rằng $\sum_{k=0}^{N-1} k^3 = \Big( \frac{N(N - 1)}{2} \Big)^2$ với mỗi số nguyên $N \ge 1$.
:::

::: exercise exr:eums-harmonic-block {level=1}
Tính $\sum_{k=101}^{200} \frac1k$ từ $\ln 2$ với hai số hạng hiệu chỉnh $\frac{f(b) - f(a)}{2}$ và $T_1$. Theo @thm:eums-sign-of-error, tổng này nằm giữa hai số nào?
:::

::: exercise exr:eums-factorial {level=1}
Tính $\ln 100!$ đến sáu chữ số thập phân bằng @thm:eums-stirling, và chứng minh rằng cả sáu chữ số đều đúng.
:::

::: exercise exr:eums-polynomial {level=1}
Cho $f$ là một đa thức bậc $d$.

1. Chỉ ra rằng tích phân trong @eq:eums-euler-maclaurin bằng 0 với mọi số nguyên $a < b$ nếu $m \ge d$ và $m \ge 1$. Chỉ ra điều tương tự với $m = d - 1$ nếu $d \ge 3$ là số lẻ.
2. Tìm $\sum_{k=1}^{n} k^5$ dưới dạng một đa thức theo $n$.
:::

::: exercise exr:eums-half {level=2}
1. Chỉ ra rằng $B_n(\frac12) = -(1 - 2^{1-n}) B_n$ với mỗi $n \ge 0$.
2. Cho $f$ có bốn đạo hàm liên tục trên $[a, b]$, đặt $h = \frac{b - a}{n}$, và gọi $M_n = h \sum_{k=1}^{n} f \big( a + (k - \frac12) h \big)$ là tổng trung điểm. Chỉ ra rằng $M_n = \int_a^b f \, dx - \frac{h^2}{24} (f'(b) - f'(a)) + O(h^4)$ khi $n \to \infty$.
:::

::: exercise exr:eums-multiplication {level=2}
1. Chỉ ra rằng $B_n(mx) = m^{n-1} \sum_{k=0}^{m-1} B_n \big( x + \frac km \big)$ với mọi số nguyên $m \ge 1$ và $n \ge 0$ và mọi $x \in \mathbb{C}$.
2. Với $n$ chẵn, tìm $B_n(\frac13)$ dưới dạng một bội của $B_n$.
3. Cho $n \ge 2$. Quy tắc hình thang với $m$ đoạn cho giá trị nào đối với hàm $\tilde B_n$ trên $[0, 1]$?
:::

::: exercise exr:eums-simpson {level=2}
Cho $f$ có sáu đạo hàm liên tục trên $[a, b]$, và đặt $h = \frac{b - a}{n}$. Quy tắc Simpson là $S_n = \frac{4 Q_{2n}(f) - Q_n(f)}{3}$.

1. Chỉ ra rằng $S_n = \int_a^b f \, dx + \frac{h^4}{2880} (f'''(b) - f'''(a)) + O(h^6)$ khi $n \to \infty$.
2. Với $f(x) = \frac1x$ trên $[1, 2]$ và $n = 4$, quy tắc cho $S_4 = 0.6931545307$. Hãy trừ đi phần chính của $S_4 - \ln 2$. Bạn được bao nhiêu chữ số thập phân của $\ln 2$ trước và sau phép trừ?
:::

::: exercise exr:eums-sqrt {level=2}
1. Chỉ ra rằng $\sum_{k=1}^{n} \sqrt k - \frac23 n^{3/2} - \frac12 n^{1/2}$ tiến tới $\zeta(-\frac12)$ khi $n \to \infty$.
2. Tính số này từ bốn số hạng $\sqrt1, \sqrt2, \sqrt3, \sqrt4$ và một số hạng hiệu chỉnh. Chứng minh rằng sai số không vượt quá $1.7 \cdot 10^{-5}$.
3. Dùng phương trình hàm để viết số này thành một bội của $\zeta(\frac32)$.
:::

::: exercise exr:eums-glaisher {level=2}
1. Chỉ ra rằng có một số $A > 0$ thỏa mãn
$$ 1^1 \cdot 2^2 \cdot 3^3 \cdots n^n = A \; n^{n^2/2 + n/2 + 1/12} \; e^{-n^2/4} \, \Big( 1 + O \Big( \frac{1}{n^2} \Big) \Big) , \qquad n \to \infty . $$
2. Với $n = 10$, lôgarit của tích là $102.0828305519$. Tính $A$ đến sáu chữ số thập phân.
:::

::: exercise exr:eums-odd {level=2}
Chỉ ra rằng $\sum_{k=1}^{n} \frac{1}{2k - 1} = \frac12 \ln n + \ln 2 + \frac\gamma2 + \frac{1}{48 n^2} + O \big( \frac{1}{n^4} \big)$ khi $n \to \infty$, và thử công thức với $n = 10$.
:::

::: exercise exr:eums-central-binomial {level=2}
Chỉ ra rằng
$$ \binom{2n}{n} = \frac{4^n}{\sqrt{\pi n}} \Big( 1 - \frac{1}{8n} + \frac{1}{128 n^2} + O \Big( \frac{1}{n^3} \Big) \Big) , \qquad n \to \infty . $$
Sai số lớn bao nhiêu với $n = 10$?
:::

::: exercise exr:eums-half-ratio {level=2}
Đặt $q(x) = \Gamma(x + \frac12) / \Gamma(x)$ với $x > 0$.

1. Dùng @thm:eums-stirling để chỉ ra rằng có các số $d_1, d_2, d_3$ sao cho $\ln q(x) = \frac12 \ln x + \frac{d_1}{x} + \frac{d_2}{x^2} + \frac{d_3}{x^3} + O(x^{-4})$ khi $x \to \infty$.
2. Chỉ ra rằng $q(x) \, q(x + \frac12) = x$, và tìm $d_1, d_2, d_3$ từ phương trình này.
3. Từ đó suy ra rằng $q(x) = \sqrt x \, \big( 1 - \frac{1}{8x} + \frac{1}{128 x^2} + \frac{5}{1024 x^3} + O(x^{-4}) \big)$.
:::

::: exercise exr:eums-alternating {level=2}
1. Định nghĩa các đa thức $E_n(x)$ bởi $\frac{2 e^{xt}}{e^t + 1} = \sum_{n \ge 0} \frac{E_n(x)}{n!} t^n$ với $|t| < \pi$. Chỉ ra rằng $E_n(0) = -\frac{2 (2^{n+1} - 1) B_{n+1}}{n + 1}$ với $n \ge 0$.
2. Cho $f \colon [0, \infty) \to \mathbb{C}$ có bốn đạo hàm liên tục với $\int_0^\infty |f^{(4)}(x)| \, dx < \infty$. Giả sử $f$, $f'$ và $f'''$ tiến tới 0 tại vô cùng. Áp dụng @eq:eums-even-form cho $2 f(2x)$ và cho $f(x)$, và chỉ ra rằng
$$ \sum_{k=0}^{\infty} (-1)^k f(k) = \frac{f(0)}{2} - \frac{f'(0)}{4} + \frac{f'''(0)}{48} + R , \qquad |R| \le \frac{17}{720} \int_0^\infty |f^{(4)}(x)| \, dx . $$
3. So sánh các hệ số với $\frac{E_n(0)}{2 \, n!}$, và tính $\pi = 4 \big( 1 - \frac13 + \frac15 - \cdots \big)$ từ mười số hạng và ba số hạng hiệu chỉnh.
:::

::: exercise exr:eums-binet-second {level=3}
Chứng minh công thức thứ hai của Binet: với $\operatorname{Re} z > 0$,
$$ \mu(z) = 2 \int_0^\infty \frac{\arctan(t/z)}{e^{2\pi t} - 1} \, dt , \qquad \text{trong đó } \arctan \frac tz = \frac{1}{2i} \big( \operatorname{Log}(z + it) - \operatorname{Log}(z - it) \big) . $$
:::

::: exercise exr:eums-smooth-periodic {level=3}
Cho $f$ có chu kỳ 1 và có $k \ge 2$ đạo hàm liên tục trên $\mathbb{R}$. Gọi $D_n$ là giá trị của quy tắc hình thang với $n$ đoạn trừ đi tích phân của $f$ trên $[0, 1]$.

1. Chỉ ra rằng $|D_n| \le \frac{2 \zeta(k)}{(2\pi n)^k} \int_0^1 |f^{(k)}(x)| \, dx$.
2. Cho $k$ chẵn. Chỉ ra rằng không có cận $|D_n| \le C_f \, n^{-p}$ nào với $p > k + 2$ đúng cho tất cả các hàm $f$ như vậy. Hãy xét hàm $\tilde B_{k+2}$.
3. Đặt $f(x) = \sum_{j \ge 1} e^{-\sqrt j} \cos 2\pi j x$. Chỉ ra rằng $f$ có đạo hàm mọi cấp, rằng $n^p D_n \to 0$ với mỗi $p$, và rằng không có $q < 1$ nào thỏa mãn $D_n = O(q^n)$.
:::

::: exercise exr:eums-abel-plana-sharp {level=3}
Đặt $f(z) = \frac{\sin 2\pi z}{1 + z}$.

1. Chỉ ra rằng $f$ thỏa mãn @eq:eums-abel-plana-growth với $\delta = 0$, và không thỏa mãn với bất kỳ $\delta > 0$ nào.
2. Chỉ ra rằng $\int_0^\infty f(x) \, dx = \int_0^\infty \frac{e^{-2\pi y}}{1 + y^2} \, dy$, trong đó vế trái là giới hạn của các tích phân trên $[0, X]$.
3. Chỉ ra rằng vế trái của @eq:eums-abel-plana bằng 0 và vế phải bằng $-\frac\pi2$.
4. Bước nào trong chứng minh của @thm:eums-abel-plana không còn đúng?
:::

::: exercise exr:eums-exponential-sum {level=4 source=berndt1989}
Chỉ ra rằng
$$ \sum_{n=1}^{\infty} \frac{n}{e^{2\pi n} - 1} = \frac{1}{24} - \frac{1}{8\pi} . $$
Nếu bạn dùng @eq:eums-tail tại $n = 0$ và bỏ số hạng dư của công thức đó, bạn được $\frac1{12} - \frac{1}{4\pi}$ cho tổng này, với mỗi $m \ge 1$. Số này gấp đôi giá trị đúng. Vậy số hạng dư có độ lớn bằng chính tổng.
:::

::: exercise exr:eums-zeta-zero {level=2 compute=true}
1. Viết một chương trình tính $Z_m(s)$ và cận của @prop:eums-zeta-error. Tính $|Z_5(\frac12 + it)|$ với $N = 10$ và cận tương ứng, với $t = 14.1$, $t = 14.134725$ và $t = 14.17$.
2. Ba số này chứng minh được gì về $|\zeta(\frac12 + it)|$? Chúng có chứng minh rằng $\zeta$ có một không điểm ở gần $\frac12 + 14.134725 \, i$ không?
3. Giá trị và cận tại $t = 14.134725$ thay đổi như thế nào nếu bạn lấy $m = 10$?
:::

::: exercise exr:eums-lean {level=2 lean=true}
Chứng minh bước đầu tiên của công thức Euler-Maclaurin trên $[0, 1]$. Với $f \colon \mathbb{R} \to \mathbb{R}$ có đạo hàm $f'$ liên tục,
$$ \int_0^1 \Big( x - \frac12 \Big) f'(x) \, dx = \frac{f(0) + f(1)}{2} - \int_0^1 f(x) \, dx . $$
Dùng định lý `intervalIntegral.integral_mul_deriv_eq_deriv_mul` của Mathlib.
:::

## Cùng trao đổi

- Chuỗi Stirling phân kỳ với mọi $z$, vậy mà đó vẫn là cách thông thường để tính $\Gamma$. Hãy giải thích cho một người bạn vì sao một chuỗi phân kỳ có thể cho 28 chữ số thập phân đúng, và vì sao chuỗi ấy không thể cho 100 chữ số tại cùng điểm đó.
- Quy tắc hình thang là quy tắc đầu tiên trong mọi khóa học về tích phân, và thường bị coi là một quy tắc kém. Đối với những tích phân nào thì đó là quy tắc tốt nhất mà bạn biết?
- Euler tính $\zeta(2)$ đến nhiều chữ số thập phân bằng công thức này trước khi ông biết rằng số đó bằng $\pi^2/6$. Con số ấy nói với ông điều gì mà một chứng minh về sự hội tụ không nói được?
