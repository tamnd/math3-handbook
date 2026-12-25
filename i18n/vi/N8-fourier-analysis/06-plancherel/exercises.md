---
title: "Bài tập"
source: content/N8-fourier-analysis/06-plancherel/exercises.md
source_hash: "e475604f"
translator: agent
reviewed_by: ""
---

::: exercise exr:plch-exp-norms {level=1}
Cho $a > 0$ và $f(x) = e^{-a|x|}$ trên $\mathbb{R}$. Chứng tỏ rằng $\lVert f \rVert_2^2 = \frac1a$ và $\hat f(\xi) = \frac{2a}{a^2 + 4\pi^2 \xi^2}$. Suy ra rằng $\int_{-\infty}^{\infty} \frac{d\xi}{(a^2 + 4\pi^2 \xi^2)^2} = \frac{1}{4a^3}$.
:::

::: exercise exr:plch-sinc-square {level=1}
Cho $a > 0$. Tìm biến đổi của $\mathbf{1}_{[-a, a]}$, và suy ra rằng $\int_{-\infty}^{\infty} \big( \frac{\sin 2\pi a \xi}{\pi \xi} \big)^2 \, d\xi = 2a$.
:::

::: exercise exr:plch-h3 {level=1}
Chứng tỏ rằng $h_3(x) = 4\sqrt{2\pi} \, (4\pi x^3 - 3x) e^{-\pi x^2}$, và dùng các quy tắc đạo hàm của @prop:ftr-derivative để kiểm tra rằng $\mathcal{F} h_3 = i h_3$.
:::

::: exercise exr:plch-double {level=2}
Chứng tỏ rằng $\mathcal{F}(\mathcal{F} f)(x) = f(-x)$ với hầu hết mọi $x$, cho mọi $f \in L^2(\mathbb{R}^n)$. Không dùng các hàm Hermite.
:::

::: exercise exr:plch-oscillator {level=2}
Chứng tỏ rằng $-h_n'' + 4\pi^2 x^2 h_n = 2\pi (2n + 1) h_n$. Cho $C$ là toán tử của Mục 6.4 và $D g = x g + \frac{1}{2\pi} g'$. Kiểm tra rằng $D h_n = \frac{2n}{\sqrt{2\pi}} h_{n-1}$, trong đó vế phải là $0$ với $n = 0$, và tính $C D + D C$ theo hai cách.
:::

::: exercise exr:plch-sinc-cube {level=2}
Cho $B = \pi \mathbf{1}_{[-1/(2\pi), 1/(2\pi)]}$. Chứng tỏ rằng $\hat B(x) = \frac{\sin x}{x}$, tính $B * B$, và dùng định lý Plancherel để chứng tỏ rằng $\int_{-\infty}^{\infty} \big( \frac{\sin x}{x} \big)^3 \, dx = \frac{3\pi}{4}$.
:::

::: exercise exr:plch-hilbert-cos {level=2}
Cho $H_\varepsilon$ như trong @prop:plch-principal-value. Chứng tỏ rằng $H_\varepsilon \cos(x) \to \sin x$ với mọi $x$ khi $\varepsilon \to 0$, mặc dù $\cos \notin L^2(\mathbb{R})$.
:::

::: exercise exr:plch-hilbert-interval {level=2}
Cho $a < b$. Chứng tỏ rằng $H \mathbf{1}_{[a, b]}(x) = \frac{1}{\pi} \ln \big| \frac{x - a}{x - b} \big|$ với $x \ne a, b$, và $\int_{-\infty}^{\infty} \frac{1}{\pi^2} \ln^2 \big| \frac{x - a}{x - b} \big| \, dx = b - a$.
:::

::: exercise exr:plch-chirp {level=2}
Chứng minh @eq:plch-chirp, và tìm $c_p$. Chứng tỏ rằng $c_4 = 1.0676$, và $\lVert \hat f_t \rVert_{4/3} / \lVert f_t \rVert_4 \to \infty$ như $t^{1/4}$.
:::

::: exercise exr:plch-schwartz-second {level=3}
Đưa ra một chứng minh thứ hai của @thm:plch-schwartz. Với $f \in \mathcal{S}(\mathbb{R}^n)$, chứng tỏ rằng hàm tự tương quan $A_f$ của @eq:plch-autocorrelation nằm trong $\mathcal{S}(\mathbb{R}^n)$ và $\hat A_f = |\hat f|^2$, không dùng @prop:plch-autocorrelation. Rồi tính công thức nghịch đảo cho $A_f$ tại $0$.
:::

::: exercise exr:plch-gauss-proof {level=3}
Cho $f \in L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$ và $g = A_f$. Chứng minh rằng $\lVert \hat f \rVert_2 = \lVert f \rVert_2$ không dùng @thm:plch-schwartz và @prop:plch-autocorrelation.

1. Chứng tỏ rằng $g$ liên tục và khả tích, và $\hat g = |\hat f|^2$.
2. Cho $G_\delta(x) = \delta^{-n/2} e^{-\pi |x|^2 / \delta}$ là nhân Gauss của Chương 5, với $\hat G_\delta(\xi) = e^{-\pi \delta |\xi|^2}$ (@eq:ftr-gauss-kernel). Chứng tỏ rằng $\int |\hat f|^2 \hat G_\delta = \int g \, G_\delta$.
3. Cho $\delta \to 0$ và kết luận rằng $\lVert \hat f \rVert_2 = \lVert f \rVert_2$.
:::

::: exercise exr:plch-generating {level=3}
Chứng minh @prop:plch-hermite-transform bằng hàm sinh $\sum_{n \ge 0} H_n(y) \frac{t^n}{n!} = e^{2yt - t^2}$. Chứng tỏ đẳng thức này từ @eq:plch-rodrigues và công thức Taylor. Suy ra một dạng đóng cho $\sum_n h_n(x) \frac{t^n}{n!}$, lấy biến đổi, và so sánh các hệ số của $t^n$.
:::

::: exercise exr:plch-conjugate {level=3}
Với $f \in L^2(\mathbb{T})$, cho $\tilde f \in L^2(\mathbb{T})$ có các hệ số $-i \operatorname{sgn}(n) \hat f(n)$.

1. Chứng tỏ rằng $\lVert \tilde f \rVert_2^2 = \lVert f \rVert_2^2 - |\hat f(0)|^2$ và $\tilde{\tilde f} = -f + \hat f(0)$.
2. Chứng tỏ rằng $\tilde f$ thực khi $f$ thực, và $f + i \tilde f$ không có tần số âm.
3. Tìm $\tilde f$ cho $f(\theta) = \frac{1 - r^2}{1 - 2r \cos \theta + r^2}$, $0 \le r < 1$.
:::

::: exercise exr:plch-projections {level=3}
Với $k = 0, 1, 2, 3$ cho $P_k = \frac14 \sum_{j=0}^{3} i^{jk} \mathcal{F}^j$ trên $L^2(\mathbb{R}^n)$. Chỉ dùng việc $\mathcal{F}$ unita với $\mathcal{F}^4 = I$. Chứng tỏ rằng các $P_k$ là các phép chiếu trực giao với $P_j P_k = 0$ cho $j \ne k$ và $P_0 + P_1 + P_2 + P_3 = I$, và $\mathcal{F} P_k = (-i)^k P_k$. Suy ra rằng ảnh của $P_k$ là không gian riêng của $(-i)^k$.
:::

::: exercise exr:plch-plancherel-1910 {level=4 source=plancherel1910}
Plancherel định nghĩa biến đổi của $f \in L^2(\mathbb{R})$ qua đạo hàm của một tích phân. Chứng tỏ rằng với hầu hết mọi $\xi$,
$$ \mathcal{F} f(\xi) = \frac{d}{d\xi} \int_{-\infty}^{\infty} f(x) \, \frac{e^{-2\pi i x \xi} - 1}{-2\pi i x} \, dx . $$
:::

::: exercise exr:plch-wiener {level=4 source=wiener1933}
Wiener dựng phép biến đổi trên $L^2(\mathbb{R})$ từ các hàm Hermite. Cho $e_n = h_n / \lVert h_n \rVert_2$, và định nghĩa $W f = \sum_n (-i)^n \langle e_n, f \rangle e_n$.

1. Dùng @thm:plch-hermite-basis và @thm:hilb-parseval để chứng tỏ rằng $W$ unita và $W^4 = I$.
2. Cho $a$ thực và $g(x) = e^{-\pi (x - a)^2}$. Khai triển $g$ bằng hàm sinh của @exr:plch-generating, và chứng tỏ rằng $W g = \hat g$.
3. Cho $f \in L^1(\mathbb{R}) \cap L^2(\mathbb{R})$. Chứng tỏ rằng $\int \hat f \, h_n = \int (W f) \, h_n$ với mọi $n$. Suy ra $W f = \hat f$, và do đó phần 2 của @thm:plch-plancherel với $n = 1$.
:::

::: exercise exr:plch-hermite-compute {level=2 compute=true}
Dùng `Hermite` của `examples/N8/plancherel` để tính $e_0, \dots, e_{19}$ trên $[-10, 10]$ với bước $0.001$.

1. Tính ma trận các tích trong $\langle e_j, e_k \rangle$ bằng công thức hình thang, và khoảng cách lớn nhất của nó đến ma trận đơn vị.
2. Tính $\mathcal{F} e_5$ bằng `Transform` với $\xi \in [-3, 3]$, và so sánh với $-i e_5$.
3. Giải thích vì sao các tổng của phần 1 chính xác hơn nhiều so với bậc $h^2$ của công thức hình thang.
:::

::: exercise exr:plch-lean {level=2 lean=true}
Trong Mathlib, `MeasureTheory.Lp.norm_fourier_eq` nói rằng biến đổi Fourier trên $L^2$ giữ nguyên chuẩn. Phát biểu trong Lean rằng $\lVert \mathcal{F} f \rVert = \lVert f \rVert$ với mọi `f : Lp (α := ℝ) ℂ 2`, và chứng minh nó bằng cách áp dụng bổ đề. Đây là phần nào của @thm:plch-plancherel?
:::

## Cùng trao đổi

- Tích phân $\int f(x) e^{-2\pi i x \xi} \, dx$ có thể phân kỳ với mọi $\xi$ khi $f \in L^2$, vậy mà $\mathcal{F} f$ được xác định. Hãy giải thích cho một bạn cùng lớp $\mathcal{F} f$ là biến đổi của $f$ theo nghĩa nào.
- Phép biến đổi có bốn trị riêng $1, -i, -1, i$. Thảo luận $\mathcal{F}^2$ làm gì với một hàm, và vì sao $\mathcal{F}^4 = I$ suy ra từ đó.
- Biến đổi Hilbert giữ nguyên chuẩn $L^2$ nhưng biến một hàm hộp bị chặn thành một hàm không bị chặn. Thảo luận nó kiểm soát được những chuẩn nào.
- Dự án: tính các biến đổi của các hàm cắt của $e^{-\pi (1 - i t) x^2}$ với vài giá trị $t$, và vẽ $|\hat f_t|$ bên cạnh $|f_t|$.
