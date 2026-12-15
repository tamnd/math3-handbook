---
title: Bài tập
source: content/N1-calculus/12-techniques/exercises.md
source_hash: "b1a44c94"
translator: agent
reviewed_by: ""
---

::: exercise exr:tech-table-practice {level=1}
Tính các tích phân bằng bảng của @sec:tech-table và ba quy tắc mở rộng nó.

1. $\int_0^1 (e^x + 2x) \, dx$
2. $\int_0^{\pi/4} \cos 2x \, dx$
3. $\int_1^e \frac{\ln x}{x} \, dx$
4. $\int_0^1 2x \, e^{x^2} \, dx$
5. $\int_0^3 \frac{dx}{\sqrt{1 + x}}$
:::

::: exercise exr:tech-parts-practice {level=1}
Tính các tích phân bằng tích phân từng phần.

1. $\int_0^1 x \, e^x \, dx$
2. $\int_1^e x \ln x \, dx$
3. $\int_0^\pi x^2 \sin x \, dx$
4. $\int_0^{\pi/2} e^x \cos x \, dx$
:::

::: exercise exr:tech-pf-practice {level=1}
Tính các tích phân bằng phân thức đơn giản.

1. $\int_2^3 \frac{dx}{x^2 - 1}$
2. $\int_0^1 \frac{x^2}{x + 1} \, dx$
3. $\int_1^2 \frac{dx}{x^2 (x + 1)}$
4. $\int_0^1 \frac{dx}{x^2 + x + 1}$. Đưa về dạng bình phương đủ, và dùng $\arctan \sqrt 3 = \pi/3$ và $\arctan(1/\sqrt 3) = \pi/6$ (@exr:elem-special-values).
:::

::: exercise exr:tech-improper-practice {level=1}
Xét xem mỗi tích phân suy rộng có hội tụ không. Tính giá trị khi nó hội tụ.

1. $\int_1^\infty \frac{dx}{x^3}$
2. $\int_0^1 \ln x \, dx$
3. $\int_0^\infty x \, e^{-x} \, dx$
4. $\int_2^\infty \frac{dx}{x \ln x}$
5. $\int_{-1}^{1} \frac{dx}{x^2}$
:::

::: exercise exr:tech-trig-powers {level=2}
Tính các tích phân bằng @eq:tech-half-angle.

1. $\int_0^{\pi/2} \sin^4 x \, dx$
2. $\int_0^{\pi/2} \cos^5 x \, dx$. Viết $\cos^5 = (1 - \sin^2)^2 \cos$.
3. $\int_0^{\pi} \sin^2 x \cos^2 x \, dx$
:::

::: exercise exr:tech-weierstrass {level=2}
Cho $g(t) = 2 \arctan t$ với $t \in \mathbb{R}$.

1. Chứng minh rằng $\cos g(t) = \frac{1 - t^2}{1 + t^2}$ và $\sin g(t) = \frac{2t}{1 + t^2}$. Dùng $\cos 2\theta = \frac{1 - \tan^2 \theta}{1 + \tan^2 \theta}$ và $\sin 2\theta = \frac{2 \tan \theta}{1 + \tan^2 \theta}$, là các hệ quả của @prop:elem-addition.
2. Tính $\int_0^{\pi/2} \frac{dx}{2 + \cos x}$ bằng phép đổi biến $x = g(t)$.
3. Giải thích vì sao phép đổi biến này biến mỗi tích phân của một hàm hữu tỉ theo $\sin x$ và $\cos x$ thành tích phân của một hàm hữu tỉ theo $t$.
:::

::: exercise exr:tech-quadratic-recursion {level=2}
Với mỗi số nguyên $k \ge 1$ đặt $J_k = \int_0^1 \frac{dx}{(1 + x^2)^k}$.

1. Tích phân từng phần $1 \cdot (1 + x^2)^{-k}$, và chứng minh rằng $2k \, J_{k+1} = 2^{-k} + (2k - 1) J_k$.
2. Tính $J_1$, $J_2$ và $J_3$. So sánh $J_2$ với @ex:tech-tan-substitution.
3. Chứng minh theo cùng cách rằng một nguyên hàm của $(1 + x^2)^{-k-1}$ là $\frac{x}{2k (1 + x^2)^k}$ cộng với $\frac{2k - 1}{2k}$ lần một nguyên hàm của $(1 + x^2)^{-k}$.
:::

::: exercise exr:tech-sin-over-x {level=2}
1. Tích phân từng phần trên $[1, b]$ và chứng minh rằng $\int_1^\infty \frac{\sin x}{x} \, dx$ hội tụ.
2. Chứng minh rằng $|\sin x| \ge \sin^2 x = \frac{1 - \cos 2x}{2}$, và suy ra $\int_1^\infty \frac{|\sin x|}{x} \, dx$ phân kỳ.
3. Hàm $\frac{\sin x}{x}$ dần tới 1 khi $x \to 0^+$. Giải thích vì sao $\int_0^\infty \frac{\sin x}{x} \, dx$ hội tụ, nhưng không hội tụ tuyệt đối.
:::

::: exercise exr:tech-gamma-recursion {level=2}
1. Chứng minh rằng $\Gamma(x + 1) = x \, \Gamma(x)$ với mọi số thực $x > 0$. Tích phân từng phần trên $[c, b]$, với $0 < c < b$, và dùng @prop:exp-dominates-polynomials cho giới hạn tại $\infty$.
2. Tính $\Gamma(\tfrac52)$ và $\Gamma(\tfrac72)$.
3. Chứng minh rằng $\Gamma(n + \tfrac12) = \frac{(2n)!}{4^n \, n!} \sqrt \pi$ với mọi số nguyên $n \ge 0$.
:::

::: exercise exr:tech-which-converge {level=2}
Xét xem mỗi tích phân suy rộng có hội tụ không. Tính giá trị khi có thể.

1. $\int_1^\infty \frac{dx}{x \sqrt{1 + x}}$
2. $\int_0^1 \frac{dx}{x (1 + x)}$
3. $\int_0^\infty \frac{dx}{\sqrt x \, (1 + x)}$. Đổi biến $x = u^2$.
4. $\int_0^1 \frac{\ln x}{\sqrt x} \, dx$
5. $\int_1^\infty \frac{\ln x}{x^2} \, dx$
6. $\int_0^{\pi/2} \frac{dx}{\sin x}$. Dùng $\sin x \le x$ với $x \ge 0$.
:::

::: exercise exr:tech-tail-not-zero {level=2}
1. Xây dựng một hàm liên tục $f \ge 0$ trên $[1, \infty)$ với $f(n) = 1$ với mọi số nguyên $n \ge 2$ sao cho $\int_1^\infty f$ hội tụ. Dùng một tam giác chiều cao 1 và diện tích $1/n^2$ tại mỗi $n$.
2. Chứng minh rằng nếu $f \ge 0$ giảm trên $[a, \infty)$ và $\int_a^\infty f$ hội tụ thì $f(x) \to 0$ khi $x \to \infty$. So sánh $f(x)$ với $\frac{2}{x - a} \int_{(a+x)/2}^{x} f$.
3. Chứng minh rằng nếu $\int_a^\infty f$ hội tụ và $f(x)$ dần tới một giới hạn $L$ khi $x \to \infty$ thì $L = 0$.
:::

::: exercise exr:tech-zeta-tails {level=2}
Dùng @eq:tech-tail-bounds.

1. Cần bao nhiêu số hạng của $\sum 1/k^2$ để phần đuôi nhỏ hơn $10^{-6}$?
2. Chứng minh rằng $\sum_{k=1}^{n} \frac{1}{k^2} + \frac{1}{n + 1} \le \sum_{k=1}^{\infty} \frac{1}{k^2} \le \sum_{k=1}^{n} \frac{1}{k^2} + \frac1n$. Khoảng kẹp này rộng bao nhiêu khi $n = 1000$?
3. Cần bao nhiêu số hạng của $\sum 1/k^4$ để phần đuôi nhỏ hơn $10^{-6}$?
:::

::: exercise exr:tech-harmonic-compute {level=2 compute=true}
Dùng chương trình của @sec:tech-integral-test, hoặc tự viết chương trình của bạn.

1. In $H_n - \ln n$ với $n = 10, 100, 1000, 10^4, 10^5, 10^6$, và kiểm tra rằng các sai số $\varepsilon_n$ gần với $\frac{1}{2n}$.
2. Tìm $n$ nhỏ nhất với $H_n \ge 10$, và so sánh với $e^{10 - \gamma}$.
3. Chương trình cộng các số hạng từ $k = n$ ngược về $k = 1$. Hãy cộng chúng theo thứ tự ngược lại với số thực dấu phẩy động 32 bit khi $n = 10^7$, và so sánh. Giải thích sự khác biệt.
:::

::: exercise exr:tech-gaussian-moments {level=2}
1. Tích phân từng phần và chứng minh rằng $\int_{-\infty}^{\infty} x^2 e^{-x^2} \, dx = \frac{\sqrt \pi}{2}$.
2. Chứng minh rằng $\int_0^\infty x^{2n} e^{-x^2} \, dx = \frac12 \Gamma(n + \tfrac12)$ với mọi số nguyên $n \ge 0$. Đổi biến $t = x^2$.
3. Chứng minh rằng $\int_{-\infty}^{\infty} x^2 \frac{e^{-x^2/2}}{\sqrt{2\pi}} \, dx = 1$. Trong tập sách về xác suất, điều này nói rằng luật chuẩn của @ex:tech-normal-density có phương sai bằng 1.
:::

::: exercise exr:tech-limit-comparison {level=2}
Cho $f$ và $g$ liên tục và dương trên $[a, \infty)$, với $f(x)/g(x) \to L$ khi $x \to \infty$ với một $L > 0$ nào đó.

1. Chứng minh rằng $\int_a^\infty f$ hội tụ khi và chỉ khi $\int_a^\infty g$ hội tụ. Dùng @prop:improper-comparison với $\frac L2 g \le f \le 2L g$ khi $x$ lớn.
2. Xét sự hội tụ của $\int_1^\infty \frac{dx}{\sqrt{x^3 + 1}}$ và của $\int_1^\infty \frac{x + 1}{x^2 + 5} \, dx$.
3. Xét sự hội tụ của $\int_1^\infty \frac{\sqrt{x + 1} - \sqrt x}{x} \, dx$.
:::

::: exercise exr:tech-euler-constant {level=3}
Đặt $d_n = H_n - \ln n$ và $\varepsilon_n = d_n - \gamma$, như trong @sec:tech-integral-test. Với $k \ge 1$ đặt $t_k = \frac12 \big( \frac1k + \frac{1}{k + 1} \big) - \int_k^{k+1} \frac{dx}{x}$, là diện tích giữa dây cung và đồ thị của $1/x$.

1. Chứng minh rằng $d_k - d_{k+1} = \frac12 \big( \frac1k - \frac{1}{k + 1} \big) - t_k$, và suy ra $\varepsilon_n = \frac{1}{2n} - \sum_{k \ge n} t_k$.
2. Dùng tính lồi để chứng minh rằng $t_k \ge 0$, và rằng $\int_k^{k+1} \frac{dx}{x} \ge \frac{2}{2k + 1}$, giá trị tại trung điểm. Suy ra $0 \le t_k \le \frac{1}{2k (k + 1)(2k + 1)}$.
3. Chứng minh rằng $\frac{1}{2k (k + 1)(2k + 1)} \le \frac18 \big( \frac{1}{k^2} - \frac{1}{(k + 1)^2} \big)$, và suy ra $\frac{1}{2n} - \frac{1}{8n^2} \le \varepsilon_n \le \frac{1}{2n}$.
4. Với $H_{10} - \ln 10 \approx 0.6263832$, chứng minh rằng $0.5763 < \gamma < 0.5777$.
:::

::: exercise exr:tech-central-binomial {level=3}
Cho $W_n$ là các tích phân của @eq:tech-wallis-integrals.

1. Chứng minh rằng $n \, W_n W_{n-1} = \frac\pi2$ với mọi $n \ge 1$.
2. Chứng minh rằng $W_{2n} = \frac\pi2 \binom{2n}{n} 4^{-n}$.
3. Dùng $W_{2n+1} \le W_{2n} \le W_{2n-1}$ để chứng minh rằng
$$ \frac{4^n}{\sqrt{\pi (n + \frac12)}} \le \binom{2n}{n} \le \frac{4^n}{\sqrt{\pi n}} . $$
4. Kiểm tra các cận khi $n = 10$, trong đó $\binom{20}{10} = 184756$.
:::

::: exercise exr:tech-dirichlet-test {level=3}
Cho $f$ liên tục trên $[a, \infty)$, và cho $F(x) = \int_a^x f$ bị chặn, với $|F| \le M$. Cho $g$ có đạo hàm liên tục trên $[a, \infty)$, giảm, và dần tới 0.

1. Tích phân từng phần và chứng minh rằng $\int_a^\infty f g$ hội tụ. Dùng $|F g'| \le -M g'$ và @prop:improper-comparison.
2. Suy ra $\int_1^\infty \frac{\sin x}{x^p} \, dx$ hội tụ với mọi $p > 0$.
3. Với những $p > 0$ nào thì nó hội tụ tuyệt đối?
:::

::: exercise exr:tech-stirling-bounds {level=4 source=stirling1730}
Đặt $a_k = (k + \tfrac12) \ln(1 + \tfrac1k) - 1$, như trong chứng minh của @thm:stirling.

1. Chứng minh rằng tỉ số $r_n = \frac{n!}{\sqrt{2\pi n} \, (n/e)^n}$ bằng $e^{\sum_{k \ge n} a_k}$.
2. Chứng minh rằng $a_k \le \frac{1}{12 k (k + 1)}$.
3. Suy ra $1 \le r_n \le e^{1/(12n)}$ với mọi $n \ge 1$.
4. Tính $\sqrt{100\pi} \, (50/e)^{50}$ và tích của nó với $e^{1/600}$, và so sánh chúng với $50! \approx 3.0414 \times 10^{64}$. Cận nào gần hơn?
:::

## Cùng trao đổi

- Bảng của @sec:tech-table có một lý do cho mỗi dòng, và @sec:tech-table kết thúc với các tích phân không có nguyên hàm dưới dạng biểu thức đóng. Hãy thảo luận với một bạn học xem "biểu thức đóng" nghĩa là gì, và vì sao $\ln$ và $\arctan$ được tính là biểu thức đóng còn $\int_0^x e^{-t^2} \, dt$ thì không.
- Một tích phân suy rộng là giới hạn của các tích phân, và một chuỗi vô hạn là giới hạn của các tổng. Hãy lập danh sách các kết quả của chương này có một kết quả song sinh trong Chương 4, và giải thích cho một người bạn những kết quả nào không còn đúng với tích phân.
- Tiêu chuẩn tích phân so sánh một tổng với một tích phân theo cả hai chiều. Hãy thảo luận vì sao chứng minh cần $f$ giảm, và tìm một hàm $f \ge 0$ sao cho $\sum f(k)$ hội tụ nhưng $\int_1^\infty f$ phân kỳ.
- Trong chứng minh của @thm:stirling, hằng số $\sqrt{2\pi}$ đến từ tích Wallis, và tích này đến từ các tích phân của $\sin^n$. Hãy thảo luận vì sao một câu hỏi về giai thừa lại dẫn tới số $\pi$.
- Một dự án nhỏ: viết một chương trình in ra $n!$, ước lượng Stirling và tỉ số của chúng với $n = 1, \dots, 170$. Điều gì hỏng sau $n = 170$ với số thực dấu phẩy động 64 bit, và lôgarit khắc phục điều đó như thế nào?
