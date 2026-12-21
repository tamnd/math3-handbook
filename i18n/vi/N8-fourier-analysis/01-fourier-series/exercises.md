---
title: "Bài tập"
source: content/N8-fourier-analysis/01-fourier-series/exercises.md
source_hash: "f8510ea9"
translator: agent
reviewed_by: ""
---

::: exercise exr:fser-de-moivre {level=1}
Viết $\cos \theta$ và $\sin \theta$ qua $e^{\pm i \theta}$, và tìm các hệ số của $\cos^2 \theta$ và của $\sin^3 \theta$. Suy ra $\sin^3 \theta = \frac14 (3 \sin \theta - \sin 3\theta)$.
:::

::: exercise exr:fser-pulse {level=1}
Cho $0 < a < \pi$ và $f = \mathbf{1}_{[-a, a]}$ trên $[-\pi, \pi]$.

1. Chứng minh rằng $\hat f(0) = a/\pi$ và $\hat f(n) = \sin(n a)/(\pi n)$ với $n \ne 0$.
2. Sóng vuông bằng $2 \cdot \mathbf{1}_{[0, \pi]} - 1$ hầu khắp nơi, và $\mathbf{1}_{[0, \pi]}$ là một bản tịnh tiến của xung với $a = \pi/2$. Dùng @prop:fser-symmetries để tìm lại các hệ số của sóng vuông.
:::

::: exercise exr:fser-exponential {level=1}
Cho $a \ne 0$ là số thực và $f(\theta) = e^{a \theta}$ trên $(-\pi, \pi)$, được thác triển với chu kỳ $2\pi$.

1. Chứng minh rằng $\hat f(n) = (-1)^n \sinh(a\pi) / \big( \pi (a - i n) \big)$.
2. Suy ra cùng công thức đó từ @eq:fser-jumps, dùng $f' = a f$ và bước nhảy của $f$ tại $\pi$.
3. Từ phần 2, giải thích vì sao $|\hat f(n)|$ có cấp $1/|n|$ mà không nhỏ hơn.
:::

::: exercise exr:fser-trig-poly {level=1}
Cho $P(\theta) = \sum_{|n| \le N} c_n e^{i n \theta}$.

1. Chứng minh rằng $\hat P(n) = c_n$ với $|n| \le N$ và $\hat P(n) = 0$ với $|n| > N$, và rằng $S_M P = P$ với $M \ge N$.
2. Chứng minh rằng $P$ nhận giá trị thực khi và chỉ khi $c_{-n} = \overline{c_n}$ với mọi $n$.
:::

::: exercise exr:fser-lean {level=1 lean=true}
Trong Lean với Mathlib, đường tròn độ dài $T$ là `AddCircle T`, hàm $e_n$ là `fourier n`, và `fourierCoeff f n` là hệ số của @def:fser-fourier-coefficient ứng với độ đo có khối lượng $1$. Với $T = 2\pi$, chứng minh rằng các hệ số của `fourier n` là `Pi.single n 1`, dãy bằng $1$ tại $n$ và bằng $0$ ở mọi chỗ khác. Sau đó chứng minh rằng hệ số của nó tại $m \ne n$ bằng $0$. Đây là @eq:fser-orthogonality.
:::

::: exercise exr:fser-translate-modulate {level=2}
Cho $f \in L^1(\mathbb{T})$.

1. Tìm các hệ số của $f(\theta + a)$.
2. Chứng minh rằng $f(\theta + \pi) = -f(\theta)$ với hầu hết $\theta$ khi và chỉ khi $\hat f(n) = 0$ với mọi $n$ chẵn. Kiểm tra điều này trên sóng vuông.
3. Tìm các hệ số của $f(\theta) \cos k\theta$ và của $f(\theta) \sin k\theta$ với $k \in \mathbb{Z}$.
:::

::: exercise exr:fser-real-even {level=2}
Cho $f \in L^1(\mathbb{T})$. Chứng minh rằng $f$ thực hầu khắp nơi khi và chỉ khi $\hat f(-n) = \overline{\hat f(n)}$ với mọi $n$. Chứng minh rằng $f$ chẵn, theo nghĩa $f(-\theta) = f(\theta)$ với hầu hết $\theta$, khi và chỉ khi $\hat f(-n) = \hat f(n)$ với mọi $n$. Chiều nào của mỗi khẳng định cần đến @thm:fser-uniqueness?
:::

::: exercise exr:fser-abs-sine {level=2}
1. Chứng minh rằng $|\sin \theta|$ có $\hat f(0) = 2/\pi$, $\hat f(n) = -2/\big( \pi (n^2 - 1) \big)$ với $n \ne 0$ chẵn, và $\hat f(n) = 0$ với $n$ lẻ.
2. Chứng minh rằng $|\sin \theta| = \frac{2}{\pi} - \frac{4}{\pi} \sum_{m \ge 1} \frac{\cos 2m\theta}{4m^2 - 1}$ với mọi $\theta$, và chuỗi hội tụ đều.
3. Suy ra $\sum_{m \ge 1} 1/(4m^2 - 1) = \frac12$, và kiểm tra điều này bằng cách cho các số hạng triệt tiêu dần.
:::

::: exercise exr:fser-sawtooth-leibniz {level=2}
Chương 2 chứng minh rằng chuỗi của sóng răng cưa hội tụ tới $\theta$ tại mỗi $\theta \in (-\pi, \pi)$. Hãy thừa nhận điều này.

1. Vì sao @thm:fser-absolute-convergence không cho ra điều đó?
2. Đặt $\theta = \pi/2$, và suy ra chuỗi Leibniz $1 - \frac13 + \frac15 - \frac17 + \dots = \frac{\pi}{4}$.
:::

::: exercise exr:fser-sine-cubes {level=2}
1. Lấy tích phân @eq:fser-cosine-series từ $0$ đến $x$, và biện minh cho việc lấy tích phân từng số hạng, để chứng minh rằng với $0 \le x \le 2\pi$
$$ \sum_{k = 1}^{\infty} \frac{\sin k x}{k^3} = \frac{\pi^2 x}{6} - \frac{\pi x^2}{4} + \frac{x^3}{12} . $$
2. Kiểm tra công thức tại $x = \pi$.
3. Đặt $x = \pi/2$, và chứng minh rằng $1 - \frac{1}{3^3} + \frac{1}{5^3} - \frac{1}{7^3} + \dots = \frac{\pi^3}{32} \approx 0.9689$.
:::

::: exercise exr:fser-poisson-convolution {level=2}
Cho $0 \le r, s < 1$. Chứng minh rằng $P_r * P_s = P_{rs}$ tại mọi điểm. Suy ra $P_s * (P_r * g) = P_{rs} * g$ với $g \in L^1(\mathbb{T})$.
:::

::: exercise exr:fser-dft-square {level=2 compute=true}
Áp dụng @alg:fser-coefficients cho sóng vuông, với $M$ chẵn và giá trị $0$ tại các bước nhảy.

1. Chứng minh rằng $c_n = 0$ với $n$ chẵn và $c_n = -\frac{2i}{M} \cot \frac{\pi n}{M}$ với $n$ lẻ, trong khi $\hat f(n) = -\frac{2i}{\pi n}$. Hãy tính tổng một cấp số nhân.
2. Với $\cot x = \frac1x - \frac{x}{3} + O(x^3)$, chứng minh rằng sai số xấp xỉ $2\pi n / (3 M^2)$.
3. Chạy phép kiểm thử của gói Go với $M = 1024$ và $|n| \le 50$. Tìm sai số lớn nhất và giá trị $n$ nơi nó xảy ra, và so sánh với phần 2.
:::

::: exercise exr:fser-riemann-lebesgue-translation {level=3}
Bài tập này cho một chứng minh thứ hai của @thm:fser-riemann-lebesgue. Cho $f \in L^1(\mathbb{T})$ và $n \ne 0$.

1. Dùng @prop:fser-symmetries để chứng minh rằng $2 \hat f(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} \big( f(\theta) - f(\theta - \pi/n) \big) e^{-i n \theta} \, d\theta$.
2. Suy ra $|\hat f(n)| \le \frac12 \lVert f - f(\cdot - \pi/n) \rVert_1$, và hoàn tất chứng minh bằng @lem:fser-translation.
3. Với $f$ thỏa mãn $|f(\theta) - f(\varphi)| \le C |\theta - \varphi|^\alpha$, trong đó $0 < \alpha \le 1$, suy ra $|\hat f(n)| \le \frac{C}{2} (\pi / |n|)^\alpha$.
:::

::: exercise exr:fser-convolution-proof {level=3}
Chứng minh các phần 3 và 4 của @thm:fser-convolution.

1. Thế $\varphi \mapsto \theta - \varphi$ để chứng minh $f * g = g * f$.
2. Dùng định lý Fubini và phần 1 của định lý để chứng minh $(f * g) * k = f * (g * k)$ hầu khắp nơi.
3. Cho $g \in L^\infty(\mathbb{T})$. Chứng minh rằng tích phân @eq:fser-convolution hội tụ tại mọi $\theta$, rằng $|(f * g)(\theta) - (f * g)(\theta')| \le \lVert f(\cdot + (\theta - \theta')) - f \rVert_1 \lVert g \rVert_\infty$, và rằng $\lVert f * g \rVert_\infty \le \lVert f \rVert_1 \lVert g \rVert_\infty$. Dùng @lem:fser-translation để suy ra $f * g$ liên tục.
4. Với $g \in L^p(\mathbb{T})$, chứng minh $\lVert f * g \rVert_p \le \lVert f \rVert_1 \lVert g \rVert_p$. Làm theo chứng minh của @prop:lsp-young-convolution, với bất đẳng thức Hölder cho độ đo $|f(\varphi)| \, d\varphi / 2\pi$.
:::

::: exercise exr:fser-bv-proof {level=3}
Cho $f$ có biến phân bị chặn $W$ trên $[-\pi, \pi]$ và $f(-\pi) = f(\pi)$, để thác triển tuần hoàn của nó là một hàm trên đường tròn không có bước nhảy thêm.

1. Làm lại chứng minh của @prop:fser-bounded-variation với phép lấy tổng từng phần theo vòng $\sum_{k = 1}^{K} f_k (E_k - E_{k-1}) = \sum_{k = 1}^{K} (f_k - f_{k+1}) E_k$, trong đó $f_{K+1} = f_1$. Suy ra $|\hat f(n)| \le W / (2\pi |n|)$.
2. Chứng minh rằng với sóng vuông có $f(0) = f(\pm\pi) = 0$, đẳng thức xảy ra tại mọi $n$ lẻ.
3. Cho $g$ có biến phân bị chặn $V$ trên $[-\pi, \pi]$, không có điều kiện nào ở hai đầu. Đổi $g(\pi)$ thành $g(-\pi)$, và suy ra @eq:fser-bv từ phần 1.
:::

::: exercise exr:fser-odd-fourth {level=3}
1. Gọi $g$ là hàm của @prop:fser-cosine-series. Tính $\lVert g \rVert_2^2$, và dùng đẳng thức Parseval để chứng minh $\sum_{n \ge 1} 1/n^4 = \pi^4/90$. So sánh với @exr:hilb-basel-four.
2. Suy ra $\sum_{k \text{ odd}} 1/k^4 = \pi^4/96$.
3. Kiểm tra phần 2 bằng đẳng thức Parseval cho sóng tam giác.
:::

::: exercise exr:fser-heat-ring {level=4 source=fourier1822}
Cho $f \in L^1(\mathbb{T})$, và với $t > 0$ đặt $u(\theta, t) = \sum_{n \in \mathbb{Z}} \hat f(n) e^{-n^2 t} e^{i n \theta}$.

1. Chứng minh rằng với mỗi $t_0 > 0$, chuỗi này và các chuỗi đạo hàm mọi cấp của nó theo $\theta$ và theo $t$ hội tụ đều trên $\mathbb{T} \times [t_0, \infty)$. Suy ra $u$ là nghiệm của @eq:fser-heat.
2. Chứng minh rằng $|u(\theta, t) - \hat f(0)| \le 2 \lVert f \rVert_1 e^{-t} / (1 - e^{-t})$, nên nhiệt độ dần tới giá trị trung bình của nó.
3. Chuỗi đầu tiên của Fourier là $\cos y - \frac13 \cos 3y + \frac15 \cos 5y - \dots = \frac{\pi}{4}$ với $|y| < \frac{\pi}{2}$. Chứng minh rằng vế trái bằng $\frac{\pi}{4}$ nhân với chuỗi của sóng vuông tịnh tiến đi $\frac{\pi}{2}$, và tìm hàm mà nó biểu diễn trên $[-\pi, \pi]$.
:::

::: exercise exr:fser-riemann-lemma {level=4 source=riemann1867}
Dạng bổ đề của Riemann làm việc với các phân hoạch thay vì xấp xỉ trong $L^1$. Cho $f$ khả tích Riemann trên $[-\pi, \pi]$ và $n \ge 1$.

1. Chia $[-\pi, \pi]$ thành $n$ khoảng $I_j$ có độ dài $2\pi/n$, và gọi $m_j$ và $M_j$ là cận dưới đúng và cận trên đúng của $f$ trên $I_j$. Chứng minh rằng $\int_{I_j} \cos n \theta \, d\theta = 0$, và suy ra
$$ \Big| \int_{-\pi}^{\pi} f(\theta) \cos n\theta \, d\theta \Big| \le \sum_{j = 1}^{n} (M_j - m_j) \frac{2\pi}{n} . $$
2. Suy ra $\int f(\theta) \cos n\theta \, d\theta \to 0$, và điều tương tự cho $\sin n\theta$.
3. Vì sao lập luận này thất bại với $f(\theta) = |\theta|^{-1/2}$, và chứng minh của @thm:fser-riemann-lebesgue bao quát trường hợp đó như thế nào?
:::
