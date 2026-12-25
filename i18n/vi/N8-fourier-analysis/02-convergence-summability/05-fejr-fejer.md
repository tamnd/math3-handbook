---
title: "Định lý Fejér"
source: content/N8-fourier-analysis/02-convergence-summability/05-fejr-fejer.md
source_hash: "5b7fc7bc"
translator: agent
reviewed_by: ""
---

::: definition def:fejr-cesaro-mean (Trung bình Cesàro)
Cho $\sum_{n \ge 0} a_n$ là một chuỗi số phức với các tổng riêng $s_N = a_0 + \dots + a_N$. Ta gọi **trung bình Cesàro** cấp $N$ của chuỗi là
$$ \sigma_N = \frac{s_0 + s_1 + \dots + s_N}{N + 1} . $$
Chuỗi khả tổng Cesàro tới $s$ nếu $\sigma_N \to s$. Với $f$ khả tích trên đường tròn, các trung bình Cesàro của chuỗi Fourier của nó là $\sigma_N f = \frac{1}{N + 1} \sum_{k=0}^{N} S_k f$, các trung bình Fejér của $f$.
:::

::: lean def:fejr-cesaro-mean
:::

Nếu $s_N \to s$ thì $\sigma_N \to s$. Cho $\varepsilon > 0$, chọn $K$ sao cho $|s_k - s| < \varepsilon$ với $k > K$. Khi đó
$$ |\sigma_N - s| \le \frac{1}{N + 1} \sum_{k=0}^{K} |s_k - s| + \varepsilon , $$
và số hạng thứ nhất dần tới $0$. Chiều ngược lại không đúng (@exr:fejr-grandi).

## Nhân Fejér

::: definition def:fejr-fejer-kernel (Nhân Fejér)
Với $N \ge 0$, **nhân Fejér** là
$$ F_N(t) = \frac{D_0(t) + D_1(t) + \dots + D_N(t)}{N + 1} . $$
:::

::: lean def:fejr-fejer-kernel
:::

::: proposition prop:fejr-fejer-formula (Nhân Fejér) {lean="none: Mathlib has no Fejér kernel"}
Cho $N \ge 0$.

1. $\sigma_N f = F_N * f$ với mọi $f$ khả tích trên đường tròn.
2. $F_N(t) = \sum_{n=-N}^{N} \big( 1 - \frac{|n|}{N + 1} \big) e^{int}$.
3. $F_N(t) = \dfrac{1}{N + 1} \, \dfrac{\sin^2 \big( (N + 1) t / 2 \big)}{\sin^2 (t / 2)}$ với $t \notin 2\pi\mathbb{Z}$, và $F_N(0) = N + 1$.
4. $F_N \ge 0$, $\frac{1}{2\pi} \int_{-\pi}^{\pi} F_N = 1$, và $F_N(t) \le \min \big( N + 1, \frac{\pi^2}{(N + 1) t^2} \big)$ với $0 < |t| \le \pi$.
:::

::: proof
Phần 1 suy ra từ $S_k f = D_k * f$ và tính tuyến tính của tích chập.

Phần 2. Số hạng $e^{int}$ xuất hiện trong $D_k$ khi và chỉ khi $k \ge |n|$, tức là với $N + 1 - |n|$ chỉ số trong các chỉ số $k = 0, \dots, N$. Chia cho $N + 1$.

Phần 3. Công thức tích của các hàm sin cho $2 \sin \frac{t}{2} \sin \big( (k + \frac12) t \big) = \cos kt - \cos (k + 1) t$. Lấy tổng theo $k = 0, \dots, N$, vế phải rút gọn liên tiếp thành $1 - \cos (N + 1) t = 2 \sin^2 \frac{(N + 1) t}{2}$. Chia cho $2 \sin^2 \frac{t}{2}$:
$$ \sum_{k=0}^{N} D_k(t) = \sum_{k=0}^{N} \frac{\sin \big( (k + \frac12) t \big)}{\sin \frac{t}{2}} = \frac{\sin^2 \big( (N + 1) t / 2 \big)}{\sin^2 (t/2)} . $$
Tại $t = 0$, phần 2 cho $\sum_n \big( 1 - \frac{|n|}{N + 1} \big) = (2N + 1) - \frac{N (N + 1)}{N + 1} = N + 1$.

Phần 4. Phần 3 cho thấy $F_N \ge 0$, và trung bình là hệ số của $e^{i0t}$ trong phần 2, bằng $1$. Theo phần 2 và bất đẳng thức tam giác, $F_N(t) \le F_N(0) = N + 1$. Theo phần 3, $\sin^2 \le 1$ ở tử số, và $|\sin \frac{t}{2}| \ge \frac{|t|}{\pi}$ với $|t| \le \pi$, điều này cho cận thứ hai.
:::

@fig:fejr-fejer so sánh hai nhân.

::: figure fig:fejr-fejer {fig=n8-fejr-fejer width=0.95}
Nhân Dirichlet $D_N$ (nét mảnh) và nhân Fejér $F_N$ (nét đậm) với (a) $N = 5$ và (b) $N = 10$. Các đỉnh là $2N + 1$ và $N + 1$. Nhân Fejér dương, và xa $0$ thì nó nhỏ.
:::

## Định lý

::: theorem thm:fejr-fejer (Định lý Fejér) {lean="none: Mathlib has no Fejér kernel and no Cesàro means of Fourier series"}
Cho $f$ khả tích trên đường tròn.

1. Nếu $f$ liên tục thì $\sigma_N f \to f$ đều trên đường tròn.
2. Nếu $f \in L^p(\mathbb{T})$ với $1 \le p < \infty$ thì $\lVert \sigma_N f - f \rVert_p \to 0$.
3. Nếu $f$ bị chặn và có các giới hạn một phía tại $\theta$ thì $\sigma_N f(\theta) \to \frac12 \big( f(\theta+) + f(\theta-) \big)$.
:::

::: proof
Các nhân Fejér là các nhân tốt. Các tính chất 1 và 2 của @def:fejr-good-kernel đúng với $A = 1$, theo phần 4 của @prop:fejr-fejer-formula. Với tính chất 3, cho $\delta \in (0, \pi)$. Trên $\delta \le |t| \le \pi$, phần 3 cho $F_N(t) \le \frac{1}{(N + 1) \sin^2 (\delta/2)}$, nên
$$ \int_{\delta \le |t| \le \pi} F_N(t) \, dt \le \frac{2\pi}{(N + 1) \sin^2 (\delta / 2)} \to 0 . $$
Mỗi $F_N$ là hàm chẵn. Các phần 2, 3 và 4 của @thm:fejr-good-kernel cho các phần 1, 2 và 3.
:::

Đây là **định lý Fejér** [@fejer1900]. Khác với các tiêu chuẩn của Mục 2.3, nó chỉ cần tính liên tục. Nó có ba hệ quả.

Thứ nhất, các đa thức lượng giác trù mật trong $C(\mathbb{T})$, vì theo phần 2 của @prop:fejr-fejer-formula,
$$ \sigma_N f(\theta) = \sum_{n=-N}^{N} \Big( 1 - \frac{|n|}{N + 1} \Big) \hat f(n) e^{in\theta} $$ {#eq:fejr-fejer-mean}
là một đa thức lượng giác bậc không quá $N$, và là đa thức thực khi $f$ thực. Đây là chứng minh kiến thiết cho @cor:sw-trigonometric đã được hứa trong N3, Mục 14.5 và 14.8, nơi kết quả đó được suy ra từ định lý Stone-Weierstrass.

Thứ hai, một hàm được xác định bởi các hệ số của nó. Nếu $f \in L^1(\mathbb{T})$ và $\hat f(n) = 0$ với mọi $n$, thì $\sigma_N f = 0$ với mọi $N$, và phần 2 với $p = 1$ cho $\lVert f \rVert_1 = 0$, nên $f = 0$ hầu khắp nơi.

Thứ ba, nếu $f$ bị chặn, liên tục tại $\theta$ và chuỗi hội tụ tại $\theta$, thì tổng của chuỗi là $f(\theta)$, vì các trung bình Cesàro dần tới $f(\theta)$ theo phần 1 của @thm:fejr-good-kernel.

::: remark rem:fejr-two-proofs (Hai chứng minh của định lý Fejér)
N7, Mục 5.2 đã chứng minh phần 1 bằng định lý Banach-Steinhaus. Các ánh xạ $\sigma_N$ trên $C(\mathbb{T})$ có chuẩn $1$, vì $F_N \ge 0$ có trung bình $1$, và $\sigma_N P \to P$ với các đa thức lượng giác $P$ theo @eq:fejr-fejer-mean. Vì các đa thức này trù mật, @thm:omap-banach-steinhaus cho $\sigma_N f \to f$. Chứng minh đó cần tính trù mật từ N3; chứng minh ở đây lại cho ta tính trù mật. Chứng minh trực tiếp cũng cho sự hội tụ tại từng điểm, trong $L^p$, và một tốc độ hội tụ (@exr:fejr-rate).
:::

## Các điểm Lebesgue

Theo phần 4 của @prop:fejr-fejer-formula, $F_N$ không vượt quá $N + 1$ và giảm như $t^{-2}$, đúng dáng của các nhân trong N6. Thác triển $f$ từ $[-\pi, \pi)$ thành một hàm tuần hoàn trên $\mathbb{R}$, hàm này khả tích địa phương; một điểm $\theta$ là một điểm Lebesgue của $f$ nếu nó là một điểm Lebesgue của thác triển này theo nghĩa của @def:ldiff-lebesgue-point.

::: corollary cor:fejr-lebesgue-points (Sự hội tụ tại các điểm Lebesgue) {lean="none: Mathlib has Lebesgue points but no Fejér means of Fourier series"}
Cho $f \in L^1(\mathbb{T})$. Tại mọi điểm Lebesgue $\theta$ của $f$, $\sigma_N f(\theta) \to f(\theta)$. Vậy $\sigma_N f \to f$ hầu khắp nơi.
:::

::: proof
Đặt $\Phi(r) = \int_{-r}^{r} |f(\theta - t) - f(\theta)| \, dt$ với $0 < r \le \pi$. Vì $\theta$ là một điểm Lebesgue, $\Phi(r)/(2r) \to 0$ khi $r \to 0$. Cho $\varepsilon > 0$, và chọn $\eta \in (0, \pi]$ sao cho $\Phi(r) \le 2 \varepsilon r$ với $0 < r \le \eta$. Cho $N + 1 \ge 1/\eta$ và $a = \frac{1}{N + 1}$, để $a \le \eta$, và gọi $J \ge 0$ là số nguyên với $2^J a \le \eta < 2^{J+1} a$. Theo phần 1 của @prop:fejr-fejer-formula và vì $F_N \ge 0$ có trung bình $1$,
$$ |\sigma_N f(\theta) - f(\theta)| \le \frac{1}{2\pi} \int_{-\pi}^{\pi} F_N(t) \, |f(\theta - t) - f(\theta)| \, dt . $$
Tách tích phân thành ba phần.

Trên $|t| \le a$, dùng $F_N \le N + 1 = \frac1a$. Phần này không vượt quá $\frac{1}{2\pi a} \Phi(a) \le \frac{\varepsilon}{\pi}$.

Trên vành $2^j a < |t| \le 2^{j+1} a$, với $0 \le j < J$, dùng $F_N(t) \le \frac{\pi^2}{(N + 1) t^2} \le \frac{\pi^2}{4^j a}$. Phần này không vượt quá $\frac{1}{2\pi} \frac{\pi^2}{4^j a} \Phi(2^{j+1} a) \le \frac{\pi}{2 \cdot 4^j a} \, 2 \varepsilon \, 2^{j+1} a = \frac{2\pi \varepsilon}{2^j}$. Tổng theo $j$ không vượt quá $4 \pi \varepsilon$.

Trên $2^J a < |t| \le \pi$, ta có $|t| > \frac{\eta}{2}$, nên $F_N(t) \le \frac{4 \pi^2}{(N + 1) \eta^2}$. Phần này không vượt quá $\frac{4 \pi^2}{(N + 1) \eta^2} \big( \lVert f \rVert_1 + |f(\theta)| \big)$, đại lượng dần tới $0$ khi $N \to \infty$.

Vậy $\limsup_N |\sigma_N f(\theta) - f(\theta)| \le (\frac{1}{\pi} + 4\pi) \varepsilon$ với mọi $\varepsilon > 0$. Thác triển tuần hoàn của $f$ khả tích địa phương, nên theo @thm:ldiff-lebesgue-differentiation, hầu hết mọi điểm là điểm Lebesgue.
:::

::: remark rem:fejr-maximal (Trung bình Fejér cực đại)
Cùng cách tách đó, áp dụng cho $|f|$, chặn $\sup_N |\sigma_N f|$ bởi một bội của hàm cực đại của N6, nên cùng với @thm:ldiff-maximal-inequality, sơ đồ của N6 chứng minh hệ quả mà không cần các điểm Lebesgue.
:::

::: check chk:fejr-fejer
1. Tính $F_1(t) = 1 + \cos t$ từ phần 2 của @prop:fejr-fejer-formula, và kiểm tra phần 3 với $N = 1$.
2. Các trung bình Fejér $\sigma_N f$ của $f(\theta) = \cos 3\theta$ với $N = 0, \dots, 4$ là gì, và chúng dần tới $f$ nhanh đến mức nào?
3. Nếu $f$ liên tục và $\hat f(n) = \hat g(n)$ với mọi $n$, với $g$ liên tục, vì sao $f = g$ khắp nơi chứ không chỉ hầu khắp nơi?
:::
