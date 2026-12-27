---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/exercises.md
source_hash: "ffa96f33"
translator: agent
reviewed_by: ""
---

::: exercise exr:asxp-square-root {level=1}
Tìm ba số hạng đầu tiên của khai triển của $\sqrt{x^2 + x}$ khi $x \to \infty$. Tính $\sqrt{110}$ từ các số hạng đó, và so sánh sai số với số hạng tiếp theo.
:::

::: exercise exr:asxp-exponential {level=1}
1. Chỉ ra rằng $e^{-x} \sim 0 + \frac0x + \frac{0}{x^2} + \cdots$ khi $x \to \infty$.
2. Tìm ba hàm khác nhau có khai triển $1 + \frac1x + \frac{1}{x^2} + \cdots$ khi $x \to \infty$.
:::

::: exercise exr:asxp-exponential-integral {level=1}
Đặt $E(x) = \int_x^\infty \frac{e^{-t}}{t} \, dt$ với $x > 0$.

1. Lấy tích phân từng phần $N$ lần để tìm $N$ số hạng đầu tiên của một khai triển khi $x \to \infty$, với một tích phân cho số hạng dư.
2. Chỉ ra rằng số hạng dư có giá trị tuyệt đối nhỏ hơn số hạng bị bỏ đầu tiên.
3. Theo các tổng với bốn và với năm số hạng, $E(10)$ nằm giữa hai số nào?
:::

::: exercise exr:asxp-tan-x {level=1}
Với $k \ge 1$, gọi $x_k$ là nghiệm của $\tan x = x$ trong $(k\pi, k\pi + \frac\pi2)$, và đặt $q = (k + \frac12) \pi$. Chỉ ra rằng
$$ x_k = q - \frac1q - \frac{2}{3q^3} + O(q^{-5}) \qquad (k \to \infty) , $$
và tính $x_1$ theo cách này.
:::

::: exercise exr:asxp-erfc {level=2}
Cho $\operatorname{erfc} x = \frac{2}{\sqrt\pi} \int_x^\infty e^{-v^2} \, dv$ là hàm của @def:gmfn-erf.

1. Chỉ ra rằng $\operatorname{erfc} x = \frac{e^{-x^2}}{x \sqrt\pi} \int_0^\infty \frac{e^{-u}}{\sqrt{1 + u/x^2}} \, du$ với $x > 0$.
2. Từ đó suy ra rằng $\operatorname{erfc} x \sim \frac{e^{-x^2}}{x \sqrt\pi} \sum_{n \ge 0} (-1)^n (\frac12)_n \, x^{-2n}$ khi $x \to \infty$. Chỉ ra rằng sai số sau $N$ số hạng có dấu của số hạng bị bỏ đầu tiên, và có giá trị tuyệt đối nhỏ hơn số hạng này.
3. Tại $x = 3$, lấy bao nhiêu số hạng là tốt nhất?
:::

::: exercise exr:asxp-derivative {level=2}
1. Tìm một hàm trơn $f$ trên $(0, \infty)$ với $f \sim 0 + \frac0x + \frac{0}{x^2} + \cdots$ khi $x \to \infty$, sao cho với mọi $r > 0$, đạo hàm của $f$ không bị chặn trong khoảng $(r, \infty)$.
2. Cho $f$ có đạo hàm liên tục với $x \ge x_0$. Giả sử $f \sim \sum_{n \ge 0} a_n x^{-n}$ và $f' \sim \sum_{n \ge 0} b_n x^{-n}$ khi $x \to \infty$. Chỉ ra rằng $b_0 = b_1 = 0$ và $b_{n+1} = -n a_n$ với $n \ge 1$.
:::

::: exercise exr:asxp-log-laplace {level=2}
1. Tìm khai triển của $F(x) = \int_0^\infty e^{-xt} \ln(1 + t) \, dt$ khi $x \to \infty$.
2. Chỉ ra rằng $F(x) = \frac{1}{x^2} \, S \big( \frac1x \big)$. Từ đó suy ra điều gì về sai số sau $N$ số hạng?
3. Tính $F(10)$ với số số hạng tốt nhất.
:::

::: exercise exr:asxp-arctan-laplace {level=2}
Đặt $G(x) = \int_0^\infty \frac{e^{-xt}}{1 + t^2} \, dt$ với $x > 0$.

1. Chỉ ra rằng $G(x) \sim \sum_{n \ge 0} \frac{(-1)^n (2n)!}{x^{2n+1}}$ khi $x \to \infty$, và rằng sai số sau $N$ số hạng có giá trị tuyệt đối không vượt quá $\frac{(2N)!}{x^{2N+1}}$.
2. Giá trị $N$ nào cho cận tốt nhất tại $x = 10$? Tính $G(10)$ với giá trị đó.
3. Chỉ ra rằng $G'' + G = \frac1x$, và tìm lại khai triển từ phương trình này.
:::

::: exercise exr:asxp-borel {level=2}
Cho $(a_n)$ là một dãy số thực. Dùng @thm:asxp-borel-ritt để dựng một hàm trơn $f \colon \mathbb{R} \to \mathbb{R}$ sao cho $f^{(n)}(0) = a_n$ với mọi $n \ge 0$. (@exr:tay-borel có một chứng minh không dùng số phức.)
:::

::: exercise exr:asxp-liouville {level=2}
Xét $w'' = xw$ với $x > 0$. Đặt $\xi = \frac23 x^{3/2}$ và $w(x) = x^{-1/4} \, W(\xi)$.

1. Chỉ ra rằng $\frac{d^2 W}{d\xi^2} = \big( 1 - \frac{5}{36 \xi^2} \big) W$.
2. Tìm khai triển của một nghiệm $w$ giảm về 0, đến số hạng chứa $\xi^{-2}$.
3. Các nghiệm thực của $w'' = xw$ có dáng điệu thế nào khi $x \to -\infty$?
:::

::: exercise exr:asxp-x-to-x {level=2}
Gọi $x(y) > 1$ là nghiệm của $x^x = y$ với $y > 1$. Đặt $L = \ln y$, $\ell = \ln L$ và $m = \ln \ell$.

1. Chỉ ra rằng $x(y) = \frac{L}{W(L)}$ với hàm $W$ của Lambert.
2. Chỉ ra rằng $x(y) = \frac L\ell \big( 1 + \frac m\ell + O \big( \frac{m^2}{\ell^2} \big) \big)$ khi $y \to \infty$.
3. Kiểm tra hai số hạng này với $y = 10^{10}$. Trong trường hợp này, bạn biết nghiệm.
:::

::: exercise exr:asxp-gamma-quotient {level=2}
Cho $a, b$ là các số thực, và giả sử $s = b - a$ không phải là số nguyên dương. Gọi $c_n$ là các hệ số của $e^{at} \big( \frac{e^t - 1}{t} \big)^{s-1} = \sum_{n \ge 0} c_n t^n$ ở gần 0.

1. Cho $H$ là một đường đến từ $-\infty - i$ trên đường thẳng $\operatorname{Im} t = -1$, đi vòng quanh 0 ở phía bên phải, và đi ra $-\infty + i$ trên đường thẳng $\operatorname{Im} t = 1$. Chỉ ra rằng với $x > -a$
$$ \frac{1}{\Gamma(1 - s)} \cdot \frac{\Gamma(x + a)}{\Gamma(x + b)} = \frac{1}{2\pi i} \int_H e^{(x + a) t} (e^t - 1)^{s-1} \, dt . $$
2. Từ đó suy ra, như trong @thm:asxp-loop, rằng khi $x \to +\infty$
$$ \frac{\Gamma(x + a)}{\Gamma(x + b)} \sim x^{-s} \sum_{n=0}^{\infty} (-1)^n (s)_n \, c_n \, x^{-n} . $$
3. Tính $c_1$, và kiểm tra hai số hạng với $a = \frac13$, $b = -\frac13$ tại $x = 10$.
:::

::: exercise exr:asxp-series-ends {level=3}
Cho $a$ là một số thực, và xét $w'' = \big( 1 + \frac{a}{x^2} \big) w$ với $x > 0$.

1. Với những $a$ nào thì các chuỗi trong @thm:asxp-irregular kết thúc?
2. Viết ra các nghiệm $w_-$ ứng với ba số $a \ge 0$ nhỏ nhất thuộc loại này.
3. Chỉ ra rằng trong mọi trường hợp khác, các chuỗi phân kỳ với mỗi $x$.
:::

::: exercise exr:asxp-half {level=3}
Theo @prop:asxp-euler-error, sai số của tổng riêng tốt nhất của $S(x)$ nằm giữa khoảng $\frac12$ lần và 1 lần số hạng bị bỏ đầu tiên. Chỉ ra rằng sai số này bằng khoảng một nửa số hạng đó. Với $x = \frac1N$
$$ S \Big( \frac1N \Big) - s_N \Big( \frac1N \Big) = \frac12 \, (-1)^N \frac{N!}{N^N} \, (1 + \eta_N) \qquad \text{với} \qquad |\eta_N| \le \frac{\sqrt{N + 2}}{N} . $$
Bạn có thể dùng kết quả này để cải thiện tổng riêng tốt nhất như thế nào? Hãy thử tại $x = 0.1$.
:::

::: exercise exr:asxp-log-factor {level=3}
Cho $f$ là một hàm khả tích địa phương trên $(0, \infty)$ với $\int_0^\infty |f(t)| e^{-ct} \, dt < \infty$ đối với một $c \ge 0$ nào đó. Cho $0 < \lambda_0 < \lambda_1 < \cdots$ với $\lambda_n \to \infty$, và giả sử với mỗi $N \ge 0$
$$ f(t) = \sum_{n=0}^{N-1} a_n t^{\lambda_n - 1} \ln t + O \big( t^{\lambda_N - 1} |\ln t| \big) \qquad (t \to 0+) . $$

1. Chỉ ra rằng $\int_0^\infty e^{-zt} t^{\lambda - 1} \ln t \, dt = z^{-\lambda} \big( \Gamma'(\lambda) - \Gamma(\lambda) \operatorname{Log} z \big)$ với $\lambda > 0$ và $\operatorname{Re} z > 0$.
2. Tìm khai triển của $\int_0^\infty e^{-zt} f(t) \, dt$ với $|\operatorname{Arg} z| \le \frac\pi2 - \delta$, cùng với sai số sau $N$ số hạng.
3. Tìm hai số hạng đối với $f(t) = \frac{\ln t}{1 + t}$, và kiểm tra chúng tại $z = 10$.
:::

::: exercise exr:asxp-watson-unique {level=4 source=watson1912}
Cho $\delta \in (0, \frac\pi2)$ và $r > 0$, và cho $f$ là một hàm chỉnh hình với $0 < |z| < r$, $|\arg z| < \frac\pi2 + \delta$. Giả sử có các hằng số $C, A > 0$ sao cho trong miền này
$$ |f(z)| \le C A^N N! \, |z|^N \qquad \text{với mọi } N \ge 0 \text{ và mọi } z . $$

1. Chỉ ra rằng $f = 0$. Vậy một hàm trong hình quạt này được xác định bởi khai triển $\sum a_n z^n$ của nó nếu sai số sau $N$ số hạng có môđun không vượt quá $C A^N N! \, |z|^N$ với mọi $N$.
2. Dùng $e^{-1/z}$ để chỉ ra rằng phát biểu này sai đối với hình quạt $|\arg z| < \frac\pi2 - \delta$.

Watson chứng minh điều này năm 1911 [@watson1912]. Một miền nhỏ hơn cũng đủ, đó là một đĩa tiếp xúc với trục ảo tại 0 [@sokal1980].
:::

::: exercise exr:asxp-table {level=2 compute=true}
1. Viết một chương trình tính các tổng riêng $s_N(x)$, và tính các tổng này với $x = 0.05$, $x = 0.1$, $x = 0.2$ và $N \le 25$.
2. Tính $S(x)$ đến mười hai chữ số thập phân bằng một cách không dùng chuỗi.
3. Với mỗi $x$, tìm $N$ tốt nhất và sai số tương ứng. Những $N \le 25$ nào cho sai số lớn hơn một phần trăm của $S(x)$?
:::

::: exercise exr:asxp-lean {level=2 lean=true}
Chứng minh @prop:asxp-unique trong Lean đối với các lũy thừa của $\frac1x$ khi $x \to \infty$. Cho $f \colon \mathbb{R} \to \mathbb{R}$, và cho $(a_n)$ và $(b_n)$ là các dãy số thực. Nếu với mỗi $N$, cả $f(x) - \sum_{n<N} a_n x^{-n}$ và $f(x) - \sum_{n<N} b_n x^{-n}$ đều là $O(x^{-N})$ khi $x \to \infty$, thì $a_n = b_n$ với mọi $n$. Ký hiệu $O$ là `Asymptotics.IsBigO` trong Mathlib, với bộ lọc `Filter.atTop`.
:::

## Cùng trao đổi

- Một người bạn nói rằng một chuỗi phân kỳ không có ý nghĩa gì. Bạn có bảng của @sec:asxp-opening trên một trang giấy. Bạn cho người bạn xem điều gì, và bạn đặt câu hỏi nào?
- Theo @thm:asxp-borel-ritt, mỗi dãy hệ số đều thuộc về một hàm. Điều này làm cho phát biểu $f \sim \sum a_n x^n$ mạnh hơn hay yếu hơn so với điều bạn nghĩ lúc đầu?
- Trong vật lý, một phép tính thường cho vài hệ số đầu tiên của một chuỗi, và không ai biết chuỗi có hội tụ hay không. Bạn muốn biết điều gì trước khi tin vào tổng của các số hạng này?
