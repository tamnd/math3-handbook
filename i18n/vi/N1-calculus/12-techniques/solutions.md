---
title: Lời giải
source: content/N1-calculus/12-techniques/solutions.md
source_hash: "db26970a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tech-table
1. $\int_0^1 \frac{dx}{2x + 1} = \big[ \tfrac12 \ln(2x + 1) \big]_0^1 = \tfrac12 \ln 3 \approx 0.5493$, và $\int_0^{\pi/2} \cos 2x \, dx = \big[ \tfrac12 \sin 2x \big]_0^{\pi/2} = 0$.
2. $\ln(1 + e^x)$, theo quy tắc cho $g'/g$ với $g = 1 + e^x > 0$.
3. Hàm $1/x$ không xác định tại 0, và $\ln \lvert x \rvert$ cũng không xác định tại 0. Dạng thứ hai của định lý cơ bản cần một nguyên hàm trên toàn bộ khoảng đóng. Tích phân $\int_{-1}^1 dx/x$ không tồn tại theo nghĩa tích phân Riemann, vì $1/x$ không bị chặn gần 0.
:::

::: answer chk:tech-partial-fractions
1. $\frac{1}{x^2 - 4} = \frac{1/4}{x - 2} - \frac{1/4}{x + 2}$. Quy tắc che cho $\frac{1}{2 + 2}$ tại $x = 2$ và $\frac{1}{-2 - 2}$ tại $x = -2$.
2. $\tfrac14 \big[ \ln(x - 2) - \ln(x + 2) \big]_3^5 = \tfrac14 (\ln 3 - \ln 7 + \ln 5) = \tfrac14 \ln \tfrac{15}{7} \approx 0.1905$.
3. Nó đã là một phân thức đơn giản $\frac{Bx + C}{(x^2 + 1)^2}$ với $B = 1$ và $C = 0$. Quy tắc cho $g^r g'$ với $g = x^2 + 1$ và $r = -2$ cho nguyên hàm $-\frac{1}{2 (x^2 + 1)}$.
:::

::: answer chk:tech-trigonometric
1. $\cos^2 x = \tfrac12 (1 + \cos 2x)$ cho $\frac\pi4$. Với $\sin x \cos x = \tfrac12 \sin 2x$, tích phân thứ hai là $\big[ -\tfrac14 \cos 2x \big]_0^{\pi/2} = \tfrac12$.
2. $\sin 2x \sin 3x = \tfrac12 (\cos x - \cos 5x)$, và cả hai hàm côsin có tích phân bằng 0 trên $[0, \pi]$. Vậy tích phân bằng 0, như @eq:tech-orthogonality nói.
3. Với $x = \sin \theta$ và $\theta \in [0, \pi/6]$, $dx = \cos \theta \, d\theta$ và $\sqrt{1 - \sin^2 \theta} = \cos \theta$, vì ở đó $\cos \theta > 0$. Tích phân là $\int_0^{\pi/6} d\theta = \frac\pi6$. Bảng cũng cho $\arcsin \tfrac12 - \arcsin 0 = \frac\pi6$.
:::

::: answer chk:tech-improper
1. $\int_0^b x e^{-x^2} \, dx = \tfrac12 (1 - e^{-b^2}) \to \tfrac12$. Với $c < 1$, $\int_0^c \frac{dx}{\sqrt{1 - x}} = 2 - 2 \sqrt{1 - c} \to 2$.
2. Có tại $\infty$: $0 < \frac{1}{x^3 + x} \le \frac{1}{x^3}$, và @prop:improper-comparison áp dụng được. Không tại 0: trên $(0, 1]$, $\frac{1}{x^3 + x} = \frac{1}{x (1 + x^2)} \ge \frac{1}{2x}$, và $\int_0^1 \frac{dx}{x}$ phân kỳ.
3. Không. Phần 1 của @exr:tech-tail-not-zero cho một hàm liên tục $f \ge 0$ có tích phân hội tụ và $f(n) = 1$ với mọi $n \ge 2$. Nếu $f$ giảm, hoặc nếu $f(x)$ có giới hạn, thì giới hạn đó bằng 0 (phần 2 và 3).
:::

::: answer chk:tech-integral-test
1. Đặt $f(x) = \frac{x}{x^2 + 1}$. Khi đó $f'(x) = \frac{1 - x^2}{(x^2 + 1)^2} \le 0$ với $x \ge 1$, nên $f$ giảm trên $[1, \infty)$. Vì $\int_1^b f = \tfrac12 \ln \frac{b^2 + 1}{2} \to \infty$, chuỗi phân kỳ.
2. Tổng riêng là $1 + \tfrac18 + \tfrac{1}{27} + \tfrac{1}{64} + \tfrac{1}{125} \approx 1.18566$. Phần đuôi nằm giữa $\int_6^\infty x^{-3} \, dx = \tfrac{1}{72}$ và $\int_5^\infty x^{-3} \, dx = \tfrac{1}{50}$. Vậy $1.19955 < \sum 1/k^3 < 1.20567$. Tổng khoảng $1.20206$.
3. $H_{1000} \approx \ln 1000 + \gamma + \frac{1}{2000} \approx 6.9078 + 0.5772 + 0.0005 = 7.4855$.
:::

::: answer chk:tech-gaussian
1. Đổi biến $u = 2x$ trên $[-b, b]$ (@cor:ftc-linear-substitution). Tích phân bằng $\tfrac12 \int_{-\infty}^\infty e^{-u^2} \, du = \frac{\sqrt \pi}{2}$.
2. $-\tfrac12 e^{-x^2}$ là một nguyên hàm, nên tích phân bằng $\tfrac12$. Thừa số $x$, sai khác hằng số $-2$, là đạo hàm của hàm trong $-x^2$, nên quy tắc cho $e^{g} g'$ áp dụng được. Không có thừa số $x$ thì không có nguyên hàm dưới dạng biểu thức đóng.
3. Bổ đề được áp dụng trên $J = (-T, T)$, một khoảng mở chứa 0, và @prop:zero-derivative-constant được áp dụng trên $\mathbb{R}$. Cả hai đều cần $t$ ở cả hai phía của 0. Chứng minh có thể tránh $t$ âm: trên $[0, T]$ các hàm $G$ và $H$ liên tục, và đạo hàm của chúng trên $(0, T)$ có tổng bằng 0, nên định lý giá trị trung bình cho $G(t) + H(t) = G(0) + H(0)$ với $t \in [0, T]$.
:::

::: answer chk:tech-gamma-stirling
1. $\Gamma(4) = 3! = 6$. Phép đổi biến $u = 2t$ cho $\int_0^\infty t^3 e^{-2t} \, dt = \frac{1}{16} \int_0^\infty u^3 e^{-u} \, du = \frac{6}{16} = \frac38$.
2. $W_4 = \frac\pi2 \cdot \frac{1 \cdot 3}{2 \cdot 4} = \frac{3\pi}{16}$ và $W_5 = \frac{2 \cdot 4}{3 \cdot 5} = \frac{8}{15}$.
3. $\sqrt{40\pi} \, (20/e)^{20} \approx 2.4228 \times 10^{18}$. Tỉ số của $20!$ với nó khoảng $1.0042$, nên sai số khoảng $0.4$ phần trăm, gần với $\frac{1}{12 \cdot 20} \approx 0.0042$.
:::

## Bài tập

::: solution exr:tech-table-practice
1. $\big[ e^x + x^2 \big]_0^1 = e + 1 - 1 = e$.
2. $\big[ \tfrac12 \sin 2x \big]_0^{\pi/4} = \tfrac12$.
3. $\big[ \tfrac12 (\ln x)^2 \big]_1^e = \tfrac12$, theo quy tắc cho $g^r g'$ với $g = \ln$.
4. $\big[ e^{x^2} \big]_0^1 = e - 1$.
5. $\big[ 2 \sqrt{1 + x} \big]_0^3 = 4 - 2 = 2$.
:::

::: solution exr:tech-parts-practice
1. $\int_0^1 x e^x \, dx = \big[ x e^x \big]_0^1 - \int_0^1 e^x \, dx = e - (e - 1) = 1$.
2. Với $f = \ln x$ và $g = x^2/2$: $\big[ \tfrac12 x^2 \ln x \big]_1^e - \int_1^e \tfrac12 x \, dx = \tfrac{e^2}{2} - \tfrac{e^2 - 1}{4} = \tfrac{e^2 + 1}{4} \approx 2.0973$.
3. Hai bước cho nguyên hàm $-x^2 \cos x + 2x \sin x + 2 \cos x$. Giá trị của nó là $\pi^2 - 2$ tại $\pi$ và $2$ tại 0, nên tích phân bằng $\pi^2 - 4 \approx 5.8696$.
4. Như trong @ex:tech-exp-sine, hai bước cho nguyên hàm $\tfrac12 e^x (\sin x + \cos x)$. Tích phân bằng $\tfrac12 e^{\pi/2} - \tfrac12 = \frac{e^{\pi/2} - 1}{2} \approx 1.9052$.
:::

::: solution exr:tech-pf-practice
1. $\frac{1}{x^2 - 1} = \frac12 \big( \frac{1}{x - 1} - \frac{1}{x + 1} \big)$, nên tích phân bằng $\tfrac12 \big[ \ln \frac{x - 1}{x + 1} \big]_2^3 = \tfrac12 \big( \ln \tfrac12 - \ln \tfrac13 \big) = \tfrac12 \ln \tfrac32 \approx 0.2027$.
2. Chia trước: $\frac{x^2}{x + 1} = x - 1 + \frac{1}{x + 1}$. Tích phân bằng $\tfrac12 - 1 + \ln 2 = \ln 2 - \tfrac12 \approx 0.1931$.
3. $\frac{1}{x^2 (x + 1)} = \frac{1}{x^2} - \frac1x + \frac{1}{x + 1}$. Tích phân bằng $\tfrac12 - \ln 2 + (\ln 3 - \ln 2) = \tfrac12 + \ln \tfrac34 \approx 0.2123$.
4. $x^2 + x + 1 = (x + \tfrac12)^2 + \tfrac34$, nên một nguyên hàm là $\frac{2}{\sqrt 3} \arctan \frac{2x + 1}{\sqrt 3}$. Tích phân bằng $\frac{2}{\sqrt 3} \big( \frac\pi3 - \frac\pi6 \big) = \frac{\pi}{3 \sqrt 3} \approx 0.6046$.
:::

::: solution exr:tech-improper-practice
1. $\int_1^b x^{-3} \, dx = \tfrac12 (1 - b^{-2}) \to \tfrac12$. Nó hội tụ.
2. $\int_c^1 \ln x \, dx = \big[ x \ln x - x \big]_c^1 = -1 - c \ln c + c \to -1$, vì $c \ln c \to 0$ theo @prop:elem-log-slow. Nó hội tụ về $-1$.
3. Tích phân từng phần, $\int_0^b x e^{-x} \, dx = 1 - (b + 1) e^{-b} \to 1$. Nó hội tụ về $1 = \Gamma(2)$.
4. $\int_2^b \frac{dx}{x \ln x} = \ln \ln b - \ln \ln 2 \to \infty$. Nó phân kỳ.
5. $\int_c^1 x^{-2} \, dx = \frac1c - 1 \to \infty$ khi $c \to 0^+$. Phần trên $[0, 1]$ phân kỳ, nên toàn bộ tích phân phân kỳ. Công thức $\big[ -\frac1x \big]_{-1}^{1} = -2$ là sai, vì hàm dưới dấu tích phân dương.
:::

::: solution exr:tech-trig-powers
1. $\sin^4 x = \tfrac14 (1 - \cos 2x)^2 = \tfrac14 \big( 1 - 2 \cos 2x + \tfrac12 + \tfrac12 \cos 4x \big)$. Trên $[0, \pi/2]$ các hàm côsin có tích phân bằng 0, nên tích phân bằng $\tfrac14 \cdot \tfrac32 \cdot \tfrac\pi2 = \tfrac{3\pi}{16}$.
2. Với $s = \sin x$, quy tắc cho $g^r g'$ cho $\big[ s - \tfrac23 s^3 + \tfrac15 s^5 \big]_0^1 = 1 - \tfrac23 + \tfrac15 = \tfrac{8}{15}$.
3. $\sin^2 x \cos^2 x = \tfrac14 \sin^2 2x = \tfrac18 (1 - \cos 4x)$. Tích phân trên $[0, \pi]$ bằng $\tfrac\pi8$.
:::

::: solution exr:tech-weierstrass
1. Đặt $\theta = \arctan t$, nên $\tan \theta = t$ và $\cos \theta > 0$. Từ $\cos^2 \theta + \sin^2 \theta = 1$ ta được $\cos^2 \theta = \frac{1}{1 + t^2}$. Các công thức cộng cho $\cos 2\theta = \cos^2 \theta - \sin^2 \theta = \cos^2 \theta \, (1 - t^2) = \frac{1 - t^2}{1 + t^2}$ và $\sin 2\theta = 2 \sin \theta \cos \theta = 2t \cos^2 \theta = \frac{2t}{1 + t^2}$.
2. $g(0) = 0$, $g(1) = \frac\pi2$ và $g'(t) = \frac{2}{1 + t^2}$. Vì $2 + \cos g(t) = \frac{3 + t^2}{1 + t^2}$, @thm:substitution cho $\int_0^1 \frac{2 \, dt}{3 + t^2} = \frac{2}{\sqrt 3} \big[ \arctan \frac{t}{\sqrt 3} \big]_0^1 = \frac{2}{\sqrt 3} \cdot \frac\pi6 = \frac{\pi}{3 \sqrt 3} \approx 0.6046$.
3. Các hàm $\cos g$, $\sin g$ và $g'$ là các hàm hữu tỉ theo $t$, và tổng, tích và thương của các hàm hữu tỉ là hữu tỉ. Vậy hàm dưới dấu tích phân mới là hữu tỉ, và @cor:tech-rational-antiderivative áp dụng được.
:::

::: solution exr:tech-quadratic-recursion
1. Với $f = (1 + x^2)^{-k}$ và $g = x$: $J_k = \big[ x (1 + x^2)^{-k} \big]_0^1 + 2k \int_0^1 \frac{x^2}{(1 + x^2)^{k+1}} \, dx$. Viết $x^2 = (1 + x^2) - 1$. Khi đó $J_k = 2^{-k} + 2k (J_k - J_{k+1})$, chính là công thức.
2. $J_1 = \arctan 1 = \frac\pi4$. Khi đó $J_2 = \frac{1/2 + \pi/4}{2} = \frac14 + \frac\pi8 \approx 0.6427$, như trong @ex:tech-tan-substitution, và $J_3 = \frac{1/4 + 3 J_2}{4} = \frac14 + \frac{3\pi}{32} \approx 0.5445$.
3. Quy tắc tích cho $\big( x (1 + x^2)^{-k} \big)' = (1 + x^2)^{-k} - 2k x^2 (1 + x^2)^{-k-1} = (1 - 2k)(1 + x^2)^{-k} + 2k (1 + x^2)^{-k-1}$. Giải ra $(1 + x^2)^{-k-1}$.
:::

::: solution exr:tech-sin-over-x
1. $\int_1^b \frac{\sin x}{x} \, dx = \big[ -\frac{\cos x}{x} \big]_1^b - \int_1^b \frac{\cos x}{x^2} \, dx$. Số hạng biên dần tới $\cos 1$, vì $\lvert \cos b / b \rvert \le 1/b$. Tích phân cuối hội tụ tuyệt đối, vì $\lvert \cos x \rvert / x^2 \le 1/x^2$ (@prop:tech-absolute-convergence). Vậy tích phân hội tụ.
2. $\lvert \sin x \rvert \le 1$ cho $\lvert \sin x \rvert \ge \sin^2 x$. Khi đó $\int_1^b \frac{\lvert \sin x \rvert}{x} \, dx \ge \frac12 \int_1^b \frac{dx}{x} - \frac12 \int_1^b \frac{\cos 2x}{x} \, dx$. Tích phân cuối có giới hạn khi $b \to \infty$, theo cách làm của phần 1, và $\frac12 \ln b \to \infty$. Vậy tích phân phân kỳ.
3. Đặt $f(0) = 1$ và $f(x) = \frac{\sin x}{x}$ với $x > 0$. Khi đó $f$ liên tục trên $[0, 1]$, nên $\int_0^1 f$ là một tích phân thông thường, và tích phân suy rộng trên $(0, 1]$ có cùng giá trị theo tính liên tục của hàm tích phân. Trên $[1, \infty)$ tích phân hội tụ theo phần 1. Tích phân của $\lvert f \rvert$ phân kỳ theo phần 2. Giá trị là $\frac\pi2$, điều mà một tập sách sau chứng minh.
:::

::: solution exr:tech-gamma-recursion
1. Trên $[c, b]$, $\int_c^b t^x e^{-t} \, dt = \big[ -t^x e^{-t} \big]_c^b + x \int_c^b t^{x-1} e^{-t} \, dt$. Khi $c \to 0^+$, $c^x e^{-c} \to 0$ vì $x > 0$. Khi $b \to \infty$, $b^x e^{-b} \le b^n e^{-b} \to 0$ với một số nguyên $n \ge x$ và $b \ge 1$. Vậy $\Gamma(x + 1) = x \Gamma(x)$.
2. $\Gamma(\tfrac52) = \tfrac32 \cdot \tfrac12 \sqrt \pi = \tfrac34 \sqrt \pi \approx 1.3293$ và $\Gamma(\tfrac72) = \tfrac52 \Gamma(\tfrac52) = \tfrac{15}{8} \sqrt \pi \approx 3.3234$.
3. Theo quy nạp, $\Gamma(n + \tfrac12) = (n - \tfrac12)(n - \tfrac32) \cdots \tfrac12 \sqrt \pi = \frac{1 \cdot 3 \cdots (2n - 1)}{2^n} \sqrt \pi$. Nhân cả tử số và mẫu số với $2 \cdot 4 \cdots (2n) = 2^n n!$.
:::

::: solution exr:tech-which-converge
1. Nó hội tụ, vì hàm dưới dấu tích phân không vượt quá $x^{-3/2}$. Với $u = \sqrt{1 + x}$ tích phân bằng $\int_{\sqrt 2}^\infty \frac{2 \, du}{u^2 - 1} = \ln \frac{\sqrt 2 + 1}{\sqrt 2 - 1} = 2 \ln(1 + \sqrt 2) \approx 1.7627$.
2. Nó phân kỳ, vì hàm dưới dấu tích phân không nhỏ hơn $\frac{1}{2x}$ trên $(0, 1]$.
3. Với $x = u^2$ tích phân trở thành $\int_0^\infty \frac{2 \, du}{1 + u^2} = \pi$. Nó hội tụ.
4. Một nguyên hàm là $2 \sqrt x \ln x - 4 \sqrt x$, và $\sqrt x \ln x \to 0$ khi $x \to 0^+$ theo @prop:elem-log-slow. Tích phân hội tụ về $-4$.
5. Một nguyên hàm là $-\frac{\ln x + 1}{x}$, dần tới 0 tại $\infty$. Tích phân hội tụ về 1.
6. $0 < \sin x \le x$ trên $(0, \pi/2]$, nên $\frac{1}{\sin x} \ge \frac1x$, và tích phân phân kỳ tại 0.
:::

::: solution exr:tech-tail-not-zero
1. Với $n \ge 2$ cho $f$ là hình lều chiều cao 1 trên $[n - n^{-2}, n + n^{-2}]$, và cho $f = 0$ ở những chỗ khác. Các hình lều không chồng lên nhau, vì $n^{-2} \le \frac14$. Hình lều tại $n$ có diện tích $n^{-2}$. Vậy $\int_1^b f \le \sum_{n \ge 2} n^{-2} < 1$ với mọi $b$. Hàm tích phân tăng và bị chặn, nên nó có giới hạn.
2. Đặt $F(x) = \int_a^x f$, với giới hạn $I$. Với $x > a$ đặt $m = \frac{a + x}{2}$. Vì $f$ giảm, $f \ge f(x)$ trên $[m, x]$, nên $0 \le f(x) \cdot \frac{x - a}{2} \le F(x) - F(m)$. Khi $x \to \infty$, $F(x) - F(m) \to I - I = 0$, và do đó $f(x) \le \frac{2}{x - a} (F(x) - F(m)) \to 0$.
3. Giả sử $L > 0$. Khi đó $f \ge \frac L2$ trên một khoảng $[x_0, \infty)$ nào đó, nên $\int_{x_0}^b f \ge \frac L2 (b - x_0) \to \infty$, mâu thuẫn. Trường hợp $L < 0$ tương tự với $-f$.
:::

::: solution exr:tech-zeta-tails
1. Phần đuôi sau $n$ số hạng nằm giữa $\frac{1}{n + 1}$ và $\frac1n$. Vậy bạn cần khoảng một triệu số hạng: $n = 10^6$ cho phần đuôi nhỏ hơn $10^{-6}$ một chút, và $n < 10^6 - 1$ cho phần đuôi lớn hơn $10^{-6}$.
2. Cộng tổng riêng vào các cận của phần đuôi. Độ rộng là $\frac1n - \frac{1}{n + 1} = \frac{1}{n (n + 1)} \approx 10^{-6}$ khi $n = 1000$. Với $\sum_{k=1}^{1000} 1/k^2 \approx 1.6439346$ ta được $1.6449336 \le \sum 1/k^2 \le 1.6449346$.
3. Phần đuôi sau $n$ số hạng nằm giữa $\frac{1}{3 (n + 1)^3}$ và $\frac{1}{3n^3}$. Với $n = 70$ cận trên khoảng $9.7 \times 10^{-7}$, và với $n = 68$ cận dưới khoảng $1.01 \times 10^{-6}$. Vậy 70 số hạng là đủ, còn 68 số hạng thì không.
:::

::: solution exr:tech-harmonic-compute
1. Bảng của @sec:tech-integral-test tiếp tục với $\varepsilon_n \approx 5.0 \times 10^{-6}$ khi $n = 10^5$ và $\varepsilon_n \approx 5.0 \times 10^{-7}$ khi $n = 10^6$. Ở mỗi dòng $n \varepsilon_n$ gần với $\frac12$.
2. $n$ nhỏ nhất là 12367. Vì $e^{10 - \gamma} \approx 12366.97$, ước lượng $H_n \approx \ln n + \gamma$ dự đoán được nó, và số hạng $\frac{1}{2n}$ quá nhỏ để làm nó dịch chuyển.
3. Với số thực dấu phẩy động 32 bit, tổng từ $k = 1$ trở lên dừng ở $15.403683$ sau $2097151$ số hạng. Từ đó trở đi, $1/k$ nhỏ hơn một nửa khoảng cách giữa các số dấu phẩy động kề nhau gần 15.4, nên mỗi phép cộng làm tròn về lại cùng một số. Tổng từ $k = 10^7$ trở xuống cho khoảng $16.68603$, gần giá trị đúng $H_{10^7} \approx 16.69531$. Khi bạn cộng các số hạng nhỏ trước, chúng cộng lại thành một giá trị mà số dấu phẩy động giữ được.
:::

::: solution exr:tech-gaussian-moments
1. Trên $[0, b]$, với $f = x$ và $g = -\frac12 e^{-x^2}$: $\int_0^b x^2 e^{-x^2} \, dx = -\tfrac12 b e^{-b^2} + \tfrac12 \int_0^b e^{-x^2} \, dx \to \frac{\sqrt \pi}{4}$. Theo tính đối xứng, toàn bộ tích phân bằng $\frac{\sqrt \pi}{2}$.
2. Trên $[c, b]$, @thm:substitution với $g(x) = x^2$ cho $\int_c^b x^{2n} e^{-x^2} \, dx = \frac12 \int_c^b (x^2)^{n - 1/2} e^{-x^2} \, 2x \, dx = \frac12 \int_{c^2}^{b^2} t^{n - 1/2} e^{-t} \, dt$. Cho $c \to 0^+$ và $b \to \infty$.
3. Đổi biến $x = \sqrt 2 \, u$. Tích phân trở thành $\frac{1}{\sqrt{2\pi}} \int 2u^2 e^{-u^2} \sqrt 2 \, du = \frac{2 \sqrt 2}{\sqrt{2\pi}} \cdot \frac{\sqrt \pi}{2} = 1$.
:::

::: solution exr:tech-limit-comparison
1. Lấy $x_0$ sao cho $\lvert f/g - L \rvert < \frac L2$ với $x \ge x_0$. Khi đó $\frac L2 g \le f \le \frac{3L}{2} g \le 2L g$ trên $[x_0, \infty)$, và @prop:improper-comparison cho cả hai chiều. Trên $[a, x_0]$ cả hai tích phân đều là tích phân thông thường.
2. $\frac{1}{\sqrt{x^3 + 1}} \big/ x^{-3/2} \to 1$, nên tích phân thứ nhất hội tụ. $\frac{x + 1}{x^2 + 5} \big/ \frac1x \to 1$, nên tích phân thứ hai phân kỳ.
3. $\sqrt{x + 1} - \sqrt x = \frac{1}{\sqrt{x + 1} + \sqrt x}$, nên hàm dưới dấu tích phân chia cho $\frac12 x^{-3/2}$ dần tới 1. Tích phân hội tụ.
:::

::: solution exr:tech-euler-constant
1. $d_k - d_{k+1} = \ln(k + 1) - \ln k - \frac{1}{k + 1} = \int_k^{k+1} \frac{dx}{x} - \frac{1}{k + 1}$. Thay định nghĩa của $t_k$ vào. Vì $d_k \to \gamma$, $\varepsilon_n = d_n - \gamma = \sum_{k \ge n} (d_k - d_{k+1})$, và các phần đầu rút gọn thành $\frac{1}{2n}$.
2. Hàm $1/x$ lồi trên $(0, \infty)$, vì đạo hàm cấp hai $2/x^3$ của nó dương. Vậy đồ thị của nó nằm dưới dây cung trên $[k, k + 1]$, điều này cho $t_k \ge 0$, và nằm trên tiếp tuyến tại $m = k + \frac12$, điều này cho $\int_k^{k+1} \frac{dx}{x} \ge \frac1m$, vì phần tuyến tính của tiếp tuyến có tích phân bằng 0. Khi đó $t_k \le \frac{2k + 1}{2k (k + 1)} - \frac{2}{2k + 1} = \frac{1}{2k (k + 1)(2k + 1)}$.
3. Vế phải là $\frac{2k + 1}{8 k^2 (k + 1)^2}$. Bất đẳng thức quy về $4k (k + 1) \le (2k + 1)^2$, điều này đúng. Lấy tổng theo $k \ge n$: vế phải rút gọn thành $\frac{1}{8n^2}$.
4. $\varepsilon_{10}$ nằm giữa $0.05 - 0.00125$ và $0.05$, nên $\gamma = d_{10} - \varepsilon_{10}$ nằm giữa $0.57638$ và $0.57763$.
:::

::: solution exr:tech-central-binomial
1. Từ $n W_n = (n - 1) W_{n-2}$ ta được $n W_n W_{n-1} = (n - 1) W_{n-1} W_{n-2}$. Vậy $n W_n W_{n-1}$ là hằng số, bằng $1 \cdot W_1 W_0 = \frac\pi2$.
2. $1 \cdot 3 \cdots (2n - 1) = \frac{(2n)!}{2^n n!}$ và $2 \cdot 4 \cdots (2n) = 2^n n!$. Vậy $W_{2n} = \frac\pi2 \cdot \frac{(2n)!}{4^n (n!)^2}$.
3. Đặt $b = \binom{2n}{n} 4^{-n}$. Khi đó $W_{2n}^2 \ge W_{2n} W_{2n+1} = \frac{\pi}{2 (2n + 1)}$ và $W_{2n}^2 \le W_{2n} W_{2n-1} = \frac{\pi}{4n}$. Với $W_{2n} = \frac\pi2 b$ các bất đẳng thức này cho $\frac{1}{\pi (n + 1/2)} \le b^2 \le \frac{1}{\pi n}$.
4. $182570 \le 184756 \le 187079$.
:::

::: solution exr:tech-dirichlet-test
1. Vì $F(a) = 0$, $\int_a^b f g = F(b) g(b) - \int_a^b F g'$. Số hạng đầu dần tới 0, vì $\lvert F(b) \rvert \le M$ và $g(b) \to 0$. Vì $g' \le 0$, $\lvert F g' \rvert \le -M g'$, và $\int_a^b (-M g') = M (g(a) - g(b)) \le M g(a)$. Vậy $\int_a^\infty F g'$ hội tụ tuyệt đối, và $\int_a^\infty f g$ hội tụ.
2. Lấy $f = \sin$, với $\lvert F(x) \rvert = \lvert \cos 1 - \cos x \rvert \le 2$, và $g(x) = x^{-p}$.
3. Với $p > 1$, $\lvert \sin x \rvert x^{-p} \le x^{-p}$, nên nó hội tụ tuyệt đối. Với $0 < p \le 1$, $\lvert \sin x \rvert x^{-p} \ge \lvert \sin x \rvert / x$ trên $[1, \infty)$, nên nó không hội tụ tuyệt đối, theo @exr:tech-sin-over-x.
:::

::: hint exr:tech-stirling-bounds
1. $r_n = s_n / \sqrt{2\pi}$, và $\ln s_n = 1 - \sum_{k < n} a_k$, còn $\ln \sqrt{2\pi} = 1 - \sum_{k \ge 1} a_k$.
2. Đặt $u = \frac{1}{2k + 1}$. Khi đó $1 + \frac1k = \frac{1 + u}{1 - u}$ và $k + \frac12 = \frac{1}{2u}$. Đặt $\varphi(u) = \ln \frac{1 + u}{1 - u} - 2u - \frac23 \cdot \frac{u^3}{1 - u^2}$ trên $[0, 1)$. Chứng minh rằng $\varphi(0) = 0$ và $\varphi'(u) = -\frac43 \cdot \frac{u^4}{(1 - u^2)^2} \le 0$. Suy ra $a_k \le \frac{u^2}{3 (1 - u^2)} = \frac{1}{12 k (k + 1)}$.
3. Rút gọn $\sum_{k \ge n} \frac{1}{k (k + 1)} = \frac1n$.
4. Hai giá trị khoảng $3.0363 \times 10^{64}$ và $3.0414 \times 10^{64}$.
:::
