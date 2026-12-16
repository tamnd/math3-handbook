---
title: "Bài tập"
source: content/C1-numerical-analysis/03-interpolation/exercises.md
source_hash: "84ea5f31"
translator: agent
reviewed_by: ""
---

::: exercise exr:itp-three-forms {level=1}
Lấy các nút $0, 1, 2, 3$ và các giá trị $1, 0, 3, 4$.

1. Giải hệ Vandermonde để tìm các hệ số của $p$ trong cơ sở đơn thức.
2. Viết $p$ ở dạng Lagrange @eq:itp-lagrange-form và ở dạng Newton @eq:itp-newton.
3. Tính giá trị cả ba dạng tại $x = 1.5$ và kiểm tra rằng chúng bằng nhau.
:::

::: exercise exr:itp-weights-three {level=1}
1. Tính các trọng số trọng tâm của các nút $-1, 0, 2$.
2. Dùng dạng thứ hai của @eq:itp-bary để tìm $p(1)$ với các giá trị $3, 1, 3$.
3. Tìm $p$ trong cơ sở đơn thức và kiểm tra giá trị của bạn.
:::

::: exercise exr:itp-table-power {level=1}
1. Lập bảng tỉ sai phân của $f(x) = 2^{x}$ tại $0, 1, 2, 3$.
2. Dùng dạng Newton để ước lượng $2^{1.5}$, và so sánh với $\sqrt{8}$.
3. Chứng minh rằng với hàm $f$ này và các nút $0, 1, \dots, k$, tỉ sai phân bằng $1/k!$.
:::

::: exercise exr:itp-lebesgue-small {level=1}
1. Chứng minh rằng $\Lambda_1 = 1$ với hai điểm bất kỳ $a < b$ trên $[a, b]$.
2. Tính hàm Lebesgue của các điểm $-1, 0, 1$ và chứng minh rằng $\Lambda_2 = \frac{5}{4}$.
:::

::: exercise exr:itp-vandermonde-columns {level=2}
Cho một chứng minh thứ hai của @prop:itp-vandermonde-det. Trừ cột $j$ đi $x_0$ lần cột $j - 1$, với $j = n, n - 1, \dots, 1$ theo đúng thứ tự này, rồi khai triển theo hàng đầu tiên.
:::

::: exercise exr:itp-sin-five {level=2}
Nội suy $\sin$ tại năm điểm cách đều của $[0, \frac{\pi}{2}]$.

1. Dùng @eq:itp-error-bound và @prop:itp-ell-equispaced để chặn sai số trên $[0, \frac{\pi}{2}]$.
2. Sai số lớn nhất là $2.2 \cdot 10^{-4}$. Giải thích vì sao cận lớn hơn khoảng 2 lần.
:::

::: exercise exr:itp-powers {level=2}
Cho $x_0, \dots, x_n$ phân biệt.

1. Chứng minh rằng $f[x_0, \dots, x_n] = 1$ với $f(x) = x^{n}$, và $f[x_0, \dots, x_n] = 0$ với $f(x) = x^{m}$, $m < n$.
2. Chứng minh rằng $f[x_0, \dots, x_n] = x_0 + x_1 + \dots + x_n$ với $f(x) = x^{n + 1}$. Dùng đa thức $x^{n + 1} - \ell(x)$.
:::

::: exercise exr:itp-cheb-first {level=2}
Các điểm Chebyshev loại một là $x_j = \cos \theta_j$, $\theta_j = (2j + 1)\pi/(2n + 2)$, $j = 0, \dots, n$, các không điểm của $T_{n + 1}$.

1. Chứng minh rằng đa thức nút của chúng là $\ell = 2^{-n} T_{n + 1}$, nên $\lvert \ell \rvert \le 2^{-n}$ trên $[-1, 1]$.
2. Chứng minh rằng các trọng số trọng tâm tỉ lệ với $(-1)^{j} \sin \theta_j$.
:::

::: exercise exr:itp-spline-three {level=2}
1. Tìm spline bậc ba tự nhiên $s$ qua $(0, 0)$, $(1, 1)$, $(2, 0)$.
2. Tính $\int_0^2 s''^2$ và so sánh với cùng tích phân đó của đa thức nội suy bậc hai qua ba điểm, như @thm:itp-holladay dự đoán.
:::

::: exercise exr:itp-hermite-recip {level=2}
Cho $f(x) = 1/(1 + x)$.

1. Tìm đa thức nội suy Hermite bậc ba $p$ của $f$ tại $0$ và $1$ bằng một bảng với nút trùng nhau.
2. Tính $f(\frac{1}{2}) - p(\frac{1}{2})$ và so sánh với @eq:itp-hermite-error.
3. Tìm $\xi$ của @thm:itp-hermite với $x = \frac{1}{2}$.
:::

::: exercise exr:itp-abs-rate {level=2 compute=true}
Dùng gói Go `interp` để nội suy $f(x) = \lvert x \rvert$ trên các điểm Chebyshev bậc $n$ với $n$ chẵn đến $1000$, bằng `ChebyshevWeights` và `Barycentric`. Đo sai số lớn nhất trên một lưới mịn gần $0$.

1. Khớp $\lVert f - p_n \rVert_\infty \approx C n^{-\alpha}$, và cho biết $C$ và $\alpha$.
2. Sai số lớn nhất ở đâu trong $[-1, 1]$? Giải thích bằng độ trơn của $f$.
:::

::: exercise exr:itp-holladay-clamped {level=3}
Cho $s$ là spline bậc ba có ràng buộc đầu mút với $s(x_i) = y_i$, $s'(a) = \alpha$ và $s'(b) = \beta$. Chứng minh rằng $\int_a^b s''^2 \le \int_a^b g''^2$ với mọi $g \in C^2[a, b]$ thỏa mãn $g(x_i) = y_i$, $g'(a) = \alpha$, $g'(b) = \beta$, với dấu bằng chỉ khi $g = s$.
:::

::: exercise exr:itp-lebesgue-lower {level=3}
Cho $x_j = jh$, $j = 0, \dots, n$, với $n \ge 1$. Chứng minh rằng $\Lambda_n \ge 2^{n}/(8 n^2)$. Tính hàm Lebesgue tại $x = h/2$ và dùng $\binom{2n}{n} \ge 4^{n}/(2n + 1)$.
:::

::: exercise exr:itp-derivative-node {level=3}
Cho $f \in C^{n + 1}[a, b]$, cho $p_n$ nội suy $f$ tại các nút phân biệt $x_0, \dots, x_n$ của $[a, b]$, và cho $0 \le k \le n$. Chứng minh rằng có một $\xi \in [a, b]$ với
$$ f'(x_k) - p_n'(x_k) = \frac{f^{(n + 1)}(\xi)}{(n + 1)!} \, \ell'(x_k) . $$
:::

::: exercise exr:itp-clamped-system {level=3}
1. Chứng minh rằng hệ của spline có ràng buộc đầu mút, với các hàng đầu mút của @sec:itp-splines, là trội đường chéo chặt, nên spline có ràng buộc đầu mút tồn tại và duy nhất.
2. Chứng minh rằng spline có ràng buộc đầu mút của một đa thức bậc ba $f$ với $\alpha = f'(a)$ và $\beta = f'(b)$ chính là $f$.
:::

::: exercise exr:itp-runge-region {level=4 source=runge1901}
Làm theo bài báo của Runge. Với các nút cách đều trên $[-1, 1]$ và $n \to \infty$, mô tả đường cong trong mặt phẳng phức bao quanh miền hội tụ, và chứng minh rằng với $1/(1 + 25 x^2)$, các đa thức nội suy hội tụ khi và chỉ khi $\lvert x \rvert < 0.7267$.
:::

::: exercise exr:itp-bary-stability {level=4 source=higham2004}
Chứng minh kết quả của Higham rằng dạng trọng tâm thứ nhất ổn định ngược, với một nhiễu tương đối cỡ $O(nu)$ của mỗi $f_j$, và suy ra cận thuận cho dạng thứ hai theo $\Lambda_n$.
:::

## Cùng trao đổi

- Ma trận Vandermonde và công thức trọng tâm mô tả cùng một đa thức. Vì sao một cách mất mọi chữ số với 20 nút cách đều còn cách kia thì không?
- Phép nội suy trên các điểm Chebyshev hội tụ với mọi hàm trơn hơn hàm liên tục một chút. Vậy vì sao người ta vẫn khớp spline qua dữ liệu đo được?
- Hàm Runge giải tích trên cả đường thẳng thực. Tính chất nào của nó, không thấy được trên đường thẳng thực, quyết định sự hội tụ trên các điểm cách đều?
- Dự án nhỏ: viết một chương trình Go đọc một bảng giá trị đo được trên một lưới cách đều, khớp một spline tự nhiên và một spline không nút, và vẽ hiệu giữa chúng gần hai đầu.
