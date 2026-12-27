---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/exercises.md
source_hash: "d749d622"
translator: agent
reviewed_by: ""
---

::: exercise exr:gmfn-values {level=1}
Tính $\Gamma(\frac72)$ và $\Gamma(-\frac32)$ từ $\Gamma(\frac12) = \sqrt\pi$.
:::

::: exercise exr:gmfn-quartic-integral {level=1}
Chỉ ra rằng $\int_0^1 \frac{dx}{\sqrt{1 - x^4}} = \frac14 B(\frac14, \frac12) = \frac{\Gamma(1/4)^2}{4 \sqrt{2\pi}}$, và tính số này từ $\Gamma(\frac14) = 3.6256099$.
:::

::: exercise exr:gmfn-product-log-convex {level=1}
1. Cho $f$ và $g$ là các hàm lồi loga trên một khoảng $I$, và cho $c > 0$. Chỉ ra rằng $fg$ và $x \mapsto c^x f(x)$ là lồi loga.
2. Đưa ra một hàm lồi loga $f$ mà $1/f$ không lồi loga.
:::

::: exercise exr:gmfn-digamma-half-integers {level=1}
Chỉ ra rằng $\psi(n + \frac12) = -\gamma - 2 \ln 2 + 2 \sum_{k=1}^{n} \frac{1}{2k - 1}$ với mỗi số nguyên $n \ge 0$, và tính $\psi(\frac72)$.
:::

::: exercise exr:gmfn-sum-log-convex {level=2}
1. Cho $a, b, c, d > 0$ và $0 \le \lambda \le 1$. Chỉ ra rằng $a^\lambda b^{1-\lambda} + c^\lambda d^{1-\lambda} \le (a + c)^\lambda (b + d)^{1-\lambda}$.
2. Từ đó suy ra rằng tổng của hai hàm lồi loga trên một khoảng là lồi loga.
3. Từ đó suy ra rằng giới hạn của một dãy hàm lồi loga là lồi loga nếu giới hạn này dương. Làm thế nào để từ đây có một chứng minh của @prop:gmfn-gamma-log-convex mà không dùng bất đẳng thức Hölder?
:::

::: exercise exr:gmfn-log-integral {level=2}
1. Chỉ ra rằng $\int_0^\infty e^{-t} \ln t \, dt = -\gamma$.
2. Chỉ ra rằng $\int_0^\infty e^{-t} (\ln t)^2 \, dt = \gamma^2 + \frac{\pi^2}{6}$.
3. Từ phần 1 suy ra rằng $\gamma = \int_0^1 \frac{1 - e^{-t}}{t} \, dt - \int_1^\infty \frac{e^{-t}}{t} \, dt$.
:::

::: exercise exr:gmfn-raabe {level=2}
1. Chỉ ra rằng $\int_0^1 \ln \sin \pi x \, dx = -\ln 2$. Dùng $\sin \pi x = 2 \sin \frac{\pi x}{2} \cos \frac{\pi x}{2}$.
2. Chỉ ra rằng $\int_0^1 \ln \Gamma(x) \, dx = \frac12 \ln 2\pi$.
3. Từ đó suy ra công thức Raabe $\int_x^{x+1} \ln \Gamma(t) \, dt = x \ln x - x + \frac12 \ln 2\pi$ với $x > 0$.
:::

::: exercise exr:gmfn-cosine-product {level=2}
Tính $\prod_{n=0}^{\infty} \Big( 1 - \frac{z^2}{(n + \frac12)^2} \Big)$ với mỗi $z \in \mathbb{C}$ bằng @thm:gmfn-rational-product. Viết đáp số mà không dùng hàm gamma.
:::

::: exercise exr:gmfn-odd-series {level=2}
Tính $\sum_{n=0}^{\infty} \frac{1}{(2n + 1)(4n + 1)}$.
:::

::: exercise exr:gmfn-digamma-shape {level=2}
1. Chỉ ra rằng $\psi$ tăng ngặt và lõm ngặt trên $(0, \infty)$.
2. Chỉ ra rằng $\psi'(x) > \frac1x$ với $x > 0$.
3. Đặt $\varepsilon = 0.005$. Chỉ ra rằng $(1 - \varepsilon)(\psi^2 + \psi') > \varepsilon (4\pi |\psi| + 4\pi^2)$ trên $(0, \infty)$. Từ đó suy ra rằng hàm $f$ trong @pit:gmfn-convex-not-enough là lồi. Xét riêng $x \le 4$ và $x \ge 4$.
:::

::: exercise exr:gmfn-p-ellipsoids {level=2}
1. Cho $p > 0$ và $r_1, \dots, r_d > 0$. Tìm thể tích của tập $\sum_i |x_i / r_i|^p \le 1$.
2. Cho $p_1, \dots, p_d > 0$. Chỉ ra rằng thể tích của tập $\sum_i |x_i|^{p_i} \le 1$ là $\prod_i 2\Gamma(1 + \frac{1}{p_i}) \, / \, \Gamma \big( 1 + \sum_i \frac{1}{p_i} \big)$.
3. Tính diện tích của tập $x^2 + y^4 \le 1$, và kiểm tra lại bằng một tích phân một biến.
:::

::: exercise exr:gmfn-modulus {level=2}
Cho $x > 0$ và $y \in \mathbb{R}$.

1. Chỉ ra rằng $|\Gamma(x + iy)| \le \Gamma(x)$.
2. Chỉ ra rằng $\frac{\Gamma(x)^2}{|\Gamma(x + iy)|^2} = \prod_{n=0}^{\infty} \Big( 1 + \frac{y^2}{(x + n)^2} \Big)$. Khi nào bất đẳng thức ở phần 1 là một đẳng thức?
:::

::: exercise exr:gmfn-entire-solutions {level=3}
1. Cho $F$ là một hàm nguyên thỏa mãn $F(z + 1) = z F(z)$ với mọi $z$. Chỉ ra rằng $F = \Gamma P$ với một hàm nguyên $P$ có chu kỳ 1 và bằng 0 tại mọi số nguyên.
2. Chỉ ra rằng theo cách này, mỗi hàm $P$ như vậy cho một nghiệm $F$ là hàm nguyên.
3. Cho $F$ là một nghiệm, đồng thời là hàm nguyên và bị chặn trong dải $1 \le \operatorname{Re} z < 2$. @thm:gmfn-wielandt nói gì về $F$?
:::

::: exercise exr:gmfn-gauss-error {level=3}
Cho $x > 0$ cố định.

1. Chỉ ra rằng $\Gamma(x) / L_n(x) = \prod_{k=n+1}^{\infty} \big( 1 - \frac1k \big)^{-x} \big( 1 + \frac xk \big)^{-1}$.
2. Chỉ ra rằng $\Gamma(x) = L_n(x) \Big( 1 + \frac{x(x + 1)}{2n} + O \big( \frac{1}{n^2} \big) \Big)$ khi $n \to \infty$, trong đó hằng số của $O$ phụ thuộc vào $x$.
3. Tính $L_{100}(\frac12)$ với số hạng hiệu chỉnh của phần 2, và so sánh sai số với các sai số trong @ex:gmfn-gamma-half.
:::

::: exercise exr:gmfn-kummer {level=3}
Kummer đã tìm ra chuỗi Fourier của $\ln \Gamma$ [@kummer1847b]: với $0 < x < 1$,
$$ \ln \Gamma(x) = \frac12 \ln 2\pi + \sum_{n=1}^{\infty} \frac{\cos 2\pi n x}{2n} + \sum_{n=1}^{\infty} \frac{\gamma + \ln 2\pi n}{\pi n} \sin 2\pi n x . $$ {#eq:gmfn-kummer}

1. Chỉ ra rằng chuỗi Fourier của hàm có chu kỳ 1 và bằng $\ln \Gamma$ trên $(0, 1)$ hội tụ tới $\ln \Gamma(x)$ tại mỗi $x \in (0, 1)$. Tìm số hạng hằng.
2. Tìm các hệ số của các côsin. Dùng $\ln \Gamma(x) + \ln \Gamma(1 - x)$ và đồng nhất thức $\cot \pi x \, \sin 2\pi n x = 1 + 2 \sum_{k=1}^{n-1} \cos 2\pi k x + \cos 2\pi n x$.
3. Chỉ ra rằng $\int_0^1 \frac{1 - \cos v}{v} \, dv - \int_1^\infty \frac{\cos v}{v} \, dv = \gamma$, trong đó tích phân thứ hai là tích phân suy rộng. So sánh với phần 3 của @exr:gmfn-log-integral và lấy tích phân của $e^{iz}/z$ trên biên của một phần tư hình vành khăn.
4. Tìm các hệ số của các sin từ $\ln \Gamma(x) = -\gamma x - \ln x + \sum_{k \ge 1} \big( \frac xk - \ln (1 + \frac xk) \big)$.
:::

::: exercise exr:gmfn-lemniscate {level=4 source=olver2026}
Đặt $K(k) = \int_0^{\pi/2} \frac{d\theta}{\sqrt{1 - k^2 \sin^2 \theta}}$ với $0 \le k < 1$.

1. Chỉ ra rằng $K(\frac{1}{\sqrt2}) = \sqrt2 \int_0^1 \frac{dx}{\sqrt{1 - x^4}}$, và từ đó suy ra $K(\frac{1}{\sqrt2}) = \frac{\Gamma(1/4)^2}{4 \sqrt\pi} = 1.8540746773$.
2. Từ đó suy ra rằng trung bình cộng-nhân của $1$ và $\frac{1}{\sqrt2}$ là $\frac{2 \pi^{3/2}}{\Gamma(1/4)^2}$.
3. Tính $\Gamma(\frac14)$ tới 10 chữ số bằng ba bước của trung bình cộng-nhân.
:::

::: exercise exr:gmfn-contour-compute {level=2 compute=true}
Dùng @eq:gmfn-contour-rule với $z = 2 + 3i$, trong đó $1/\Gamma(z) = -5.41664322231 - 6.03321714871 \, i$.

1. Tính sai số với $n = 8, 16, 24, 32$, trong đó $\mu = \frac{\pi n}{24}$ và $h = \frac6n$.
2. Với $n = 24$, tính sai số khi $\mu = 5.45$ và $h = 0.185$. Sau đó thử tìm một cặp tốt hơn trên một lưới với các bước $0.05$ đối với $\mu$ và $0.005$ đối với $h$.
3. Giữ cố định $\mu = \pi$ và $h = \frac14$ rồi tăng $n$. Vì sao sai số dừng lại ở khoảng $2 \cdot 10^{-7}$?
:::

::: exercise exr:gmfn-lean {level=2 lean=true}
Cho $f \colon \mathbb{R} \to \mathbb{R}$ là một hàm thỏa mãn $f(1) = 1$ và $f(x + 1) = x f(x)$ với mọi $x > 0$.

1. Chứng minh trong Lean rằng $f(n + 1) = n!$ với mỗi số tự nhiên $n$. Chứng minh là một phép quy nạp và không dùng tính lồi.
2. Giả sử thêm rằng $f$ dương trên $(0, \infty)$ và $\ln f$ lồi trên đó. Chứng minh $f(\frac12) = \sqrt\pi$ từ `Real.eq_Gamma_of_log_convex` và `Real.Gamma_one_half_eq`.
:::

## Cùng trao đổi

1. Giả thiết của Bohr và Mollerup nằm trên trục thực, còn giả thiết của Wielandt nằm trong một dải của mặt phẳng phức. Giả thiết nào dễ kiểm tra hơn đối với một tích phân, đối với một tích vô hạn, và đối với một giới hạn?
2. Vì sao ta nói “$\operatorname{Log} \Gamma$” mà không nói “lôgarit của $\Gamma$”? Tìm một hàm khác mà chương trình tính hàm đó có thể mắc cùng lỗi này.
3. Với những số $z$ nào bạn sẽ dùng từng phương pháp trong ba phương pháp của @sec:gmfn-computing? Điều gì thay đổi nếu bạn cần 100 chữ số chứ không phải 15?
