---
title: "Bài tập"
source: content/N8-fourier-analysis/02-convergence-summability/exercises.md
source_hash: "3717d1c0"
translator: agent
reviewed_by: ""
---

::: exercise exr:fejr-kernels-at-zero {level=1}
Chứng minh rằng $D_N(0) = 2N + 1$ và $F_N(0) = N + 1$ theo hai cách: từ các tổng hàm mũ, và như giới hạn của các dạng đóng của @prop:fejr-dirichlet-formula và @prop:fejr-fejer-formula khi $t \to 0$.
:::

::: exercise exr:fejr-grandi {level=1}
Tính các tổng riêng $s_N$ và các trung bình Cesàro $\sigma_0, \sigma_1, \sigma_2, \sigma_3$ của chuỗi Grandi $1 - 1 + 1 - 1 + \dots$. Tìm dạng đóng của $\sigma_N$ với $N$ chẵn và $N$ lẻ, và chứng minh rằng $\sigma_N \to \frac12$.
:::

::: exercise exr:fejr-abel-sum {level=1}
Lấy đạo hàm $\sum_{n \ge 0} (-1)^n r^n = \frac{1}{1 + r}$ để chứng minh rằng $\sum_{n \ge 0} (-1)^n n r^n = -\frac{r}{(1 + r)^2}$ với $0 \le r < 1$. Kết luận rằng chuỗi $\sum (-1)^n n = 0 - 1 + 2 - 3 + \dots$ khả tổng Abel tới $-\frac14$.
:::

::: exercise exr:fejr-square-quarter {level=1}
Dùng @ex:fejr-pointwise-waves tại $\theta = \frac{\pi}{4}$ để chứng minh rằng $1 + \frac13 - \frac15 - \frac17 + \frac19 + \frac{1}{11} - \dots = \frac{\pi}{2\sqrt2}$, trong đó các dấu lặp lại theo mẫu $+ + - -$.
:::

::: exercise exr:fejr-cesaro-trig {level=1}
Cho $P(\theta) = \cos \theta + \cos 2\theta$. Tính $\sigma_N P$ với mọi $N \ge 0$ từ @eq:fejr-fejer-mean, và tìm $\lVert \sigma_N P - P \rVert_\infty$ với $N \ge 2$. Vì sao $S_N P = P$ với $N \ge 2$, trong khi $\sigma_N P \ne P$ với mọi $N$?
:::

::: exercise exr:fejr-fejer-square {level=2}
Chứng minh rằng $\big| \sum_{k=0}^{N} e^{ikt} \big|^2 = \sum_{n=-N}^{N} (N + 1 - |n|) e^{int}$, và kết luận rằng $F_N(t) = \frac{1}{N + 1} \big| \sum_{k=0}^{N} e^{ikt} \big|^2$. Suy ra lại rằng $F_N \ge 0$ và $F_N$ có trung bình $1$, và tìm lại dạng đóng của phần 3 của @prop:fejr-fejer-formula từ tổng cấp số nhân.
:::

::: exercise exr:fejr-poisson-lebesgue {level=2}
1. Chứng minh rằng $1 - \cos t \ge \frac{2t^2}{\pi^2}$ với $|t| \le \pi$, và suy ra $P_r(t) \le \min \big( \frac{2}{1 - r}, \frac{\pi^2 (1 - r)}{t^2} \big)$ với $\frac12 \le r < 1$ và $0 < |t| \le \pi$.
2. Chứng minh như trong @cor:fejr-lebesgue-points, với $a = 1 - r$, rằng $A_r f(\theta) \to f(\theta)$ tại mọi điểm Lebesgue $\theta$ của $f \in L^1(\mathbb{T})$.
:::

::: exercise exr:fejr-holder {level=2}
Cho $f$ khả tích trên đường tròn, và giả sử $|f(\theta + t) - f(\theta)| \le K |t|^\alpha$ với $|t| \le \eta$, với các hằng số $K$, $\eta > 0$ và $0 < \alpha \le 1$. Chứng minh rằng tiêu chuẩn Dini (@thm:fejr-dini) áp dụng được tại $\theta$ với $c = f(\theta)$, nên $S_N f(\theta) \to f(\theta)$. Áp dụng điều này cho $f(\theta) = \sqrt{|\theta|}$ trên $[-\pi, \pi]$ tại $\theta = 0$.
:::

::: exercise exr:fejr-abel-not-cesaro {level=2}
Với chuỗi $\sum_{n \ge 0} (-1)^n n$, chứng minh rằng $s_{2k} = k$ và $s_{2k+1} = -(k + 1)$, và rằng $\sigma_{2k} = 0$ và $\sigma_{2k+1} = -\frac12$. Vậy chuỗi không có tổng Cesàro, mặc dù tổng Abel của nó là $-\frac14$ (@exr:fejr-abel-sum). Giả thiết nào của @prop:fejr-cesaro-abel không thỏa mãn cho chiều ngược lại?
:::

::: exercise exr:fejr-vallee-poussin {level=2}
Đặt $T_N = 2 F_{2N+1} - F_N$, nhân de la Vallée Poussin.

1. Chứng minh rằng $\hat T_N(n) = 1$ với $|n| \le N + 1$, nên $T_N * P = P$ với mọi đa thức lượng giác $P$ bậc không quá $N + 1$.
2. Chứng minh rằng $(T_N)$ là một dãy nhân tốt với cận $A = 3$, mặc dù $T_N$ nhận giá trị âm.
3. Cho $f$ liên tục và $P$ bậc không quá $N$. Chứng minh rằng $\lVert T_N * f - f \rVert_\infty \le 4 \lVert f - P \rVert_\infty$.
:::

::: exercise exr:fejr-rate {level=3}
Cho $f$ Lipschitz trên đường tròn: $|f(x) - f(y)| \le K |x - y|$ với $|x - y| \le \pi$, với khoảng cách lấy trên đường tròn.

1. Chứng minh rằng $\lVert \sigma_N f - f \rVert_\infty \le \frac{K}{\pi} \int_0^\pi t F_N(t) \, dt$.
2. Tách tại $a = \frac{1}{N + 1}$ và dùng phần 4 của @prop:fejr-fejer-formula để được
$$ \lVert \sigma_N f - f \rVert_\infty \le \frac{K}{\pi} \Big( \frac{1}{2(N + 1)} + \frac{\pi^2 \log (\pi (N + 1))}{N + 1} \Big) . $$
3. Với $f = \cos \theta$, chứng minh rằng $\lVert \sigma_N f - f \rVert_\infty = \frac{1}{N + 1}$ với $N \ge 1$. Vậy cấp $\frac{1}{N}$ không thể cải thiện, dù $f$ trơn đến đâu.
:::

::: exercise exr:fejr-jordan-tauber {level=3}
Bài tập này cho một chứng minh thứ hai của @thm:fejr-jordan cho một hàm $f$ có biến phân bị chặn trên $[-\pi, \pi]$, với biến phân toàn phần $V$.

1. Viết $f = f(-\pi) + p - q$ với $p$, $q$ tăng và $p(-\pi) = q(-\pi) = 0$ (@thm:bv-jordan). Dùng công thức chia lớp trong chứng minh của @thm:fejr-jordan để chứng minh rằng $|\hat f(n)| \le \frac{V}{\pi |n|}$ với $n \ne 0$.
2. Định lý Tauber của Hardy: cho $\sum a_n$ khả tổng Cesàro tới $s$ với $n |a_n| \le C$ với mọi $n \ge 1$. Với $M > N$, chứng minh
$$ s_N - \sigma_M = \frac{N + 1}{M - N} (\sigma_M - \sigma_N) - \frac{1}{M - N} \sum_{k=N+1}^{M} (s_k - s_N) , $$
và với $M = \lfloor (1 + \varepsilon) N \rfloor$, suy ra $\limsup_N |s_N - s| \le C \varepsilon$. Vậy $s_N \to s$.
3. Kết hợp phần 1 và 2 với phần 3 của @thm:fejr-fejer để chứng minh @thm:fejr-jordan cho những hàm $f$ như vậy.
:::

::: exercise exr:fejr-gibbs-sawtooth {level=3}
Đặt $Q_N(x) = \sum_{k=1}^{N} \frac{\sin kx}{k}$, các tổng riêng của sóng răng cưa $\frac{\pi - x}{2}$ của @ex:cip-sawtooth.

1. Chứng minh rằng $Q_N(x) = \frac12 \int_0^x D_N(t) \, dt - \frac{x}{2}$.
2. Với $h$ như trong chứng minh của @lem:fejr-dirichlet-integrals, chứng minh rằng $Q_N(x) = \operatorname{Si} \big( (N + \frac12) x \big) - \frac{x}{2} + R_N(x)$, trong đó $R_N(x) = \frac12 \int_0^x h(t) \sin \big( (N + \frac12) t \big) \, dt$. Lấy tích phân từng phần để chứng minh $|R_N(x)| \le \frac{C}{N}$ với $0 \le x \le \pi$, với $C$ không phụ thuộc vào $x$ và $N$.
3. Suy ra rằng $\max_{[0, \pi]} Q_N \to \operatorname{Si}(\pi)$, rằng $Q_N \to \frac{\pi - x}{2}$ đều trên $[\delta, \pi]$ với mỗi $\delta > 0$, và rằng độ vượt quá bằng $(\operatorname{Si}(\pi) - \frac{\pi}{2})/\pi = 0.0895$ của bước nhảy $\pi$.
:::

::: exercise exr:fejr-tauber {level=3 source=tauber1897}
Năm 1897, Tauber chứng minh rằng một chuỗi khả tổng Abel có các số hạng nhỏ thì hội tụ. Cho $\sum a_n$ khả tổng Abel tới $s$, với $n a_n \to 0$. Chứng minh rằng
$$ \Big| s_N - \sum_n a_n r^n \Big| \le (1 - r) \sum_{n \le N} n |a_n| + \frac{1}{N (1 - r)} \sup_{n > N} n |a_n| , $$
lấy $r = 1 - \frac1N$, và kết luận rằng $s_N \to s$. Sau đó dùng @exr:fejr-abel-not-cesaro để chỉ ra rằng không thể bỏ giả thiết $n a_n \to 0$.
:::

::: exercise exr:fejr-lebesgue-fejer-1900 {level=4 source=fejer1900}
Fejér đã chứng minh rằng các trung bình hội tụ về $\frac12 (f(\theta+) + f(\theta-))$ tại mỗi điểm mà các giới hạn một phía tồn tại. Hãy chứng minh một dạng mạnh hơn cho các hàm không bị chặn. Cho $f \in L^1(\mathbb{T})$, $c$ là một số, và giả sử
$$ \int_0^h |f(\theta + t) + f(\theta - t) - 2c| \, dt = o(h) \qquad (h \to 0+) . $$

1. Chứng minh rằng $\sigma_N f(\theta) \to c$, bằng cách tách như trong chứng minh của @cor:fejr-lebesgue-points.
2. Suy ra kết quả của Fejér cho $f$ khả tích có các giới hạn một phía tại $\theta$, dù bị chặn hay không ở xa $\theta$.
3. Cho $f(\theta) = \log |\theta|$ trên $[-\pi, \pi]$ và $\theta_0 = \frac{\pi}{2}$. Trong tiêu chuẩn Dini, tiêu chuẩn Dirichlet-Jordan và phần 1, những kết quả nào áp dụng được tại $\theta_0$? Những kết quả nào áp dụng được tại $0$?
:::

::: exercise exr:fejr-dense-divergence {level=4 source=duboisreymond1876}
Du Bois-Reymond đã tìm ra một hàm liên tục có chuỗi Fourier phân kỳ tại một điểm. Bài tập này lan sự phân kỳ ra một tập trù mật. Cho $x_1, x_2, \dots$ là một dãy điểm của đường tròn trong đó mỗi bội hữu tỉ của $\pi$ xuất hiện vô số lần, và đặt $f(\theta) = \sum_q \frac{1}{q^2} B_{m_q, n_q}(\theta - x_q)$, với các khối của @thm:fejr-divergent.

1. Chứng minh rằng $f$ liên tục, và rằng $S_N$ của một bản tịnh tiến là bản tịnh tiến của $S_N$.
2. Chứng minh rằng $S_{m_q} f(x_q) \ge q \log 2 - 2 (1 + \pi) \sum_{p \ge 1} \frac{1}{p^2}$.
3. Kết luận rằng các tổng riêng của $f$ không bị chặn tại mọi bội hữu tỉ của $\pi$.
:::

::: exercise exr:fejr-gibbs-compute {level=2 compute=true}
Dùng @alg:fejr-gibbs để tính giá trị lớn nhất của $S_N w$ trên $(0, \pi)$ với $N = 9$, $99$ và $999$, và điểm đạt giá trị đó. Kiểm tra các giá trị $1.18233$, $1.17901$ và $1.17898$ và các điểm $\frac{\pi}{N + 1}$. Sau đó tính $\frac{2}{\pi} \operatorname{Si}(\pi)$ bằng công thức Simpson, và ước lượng các đỉnh tiến tới giá trị đó nhanh đến mức nào.
:::

::: exercise exr:fejr-lean-summable {level=2 lean=true}
Trong Lean với Mathlib, cho `f : C(AddCircle T, ℂ)` là một hàm liên tục trên đường tròn độ dài `T` có các hệ số Fourier `fourierCoeff f` khả tổng. Chứng minh rằng chuỗi Fourier của nó hội tụ về `f x` tại mọi điểm `x`, dưới dạng `HasSum (fun n : ℤ => fourierCoeff f n * fourier n x) (f x)`. Dùng `has_pointwise_sum_fourier_series_of_summable`, và so sánh với hệ quả thứ hai của định lý Fejér ở Mục 2.5.
:::

## Cùng trao đổi

- Fourier khẳng định rằng một hàm tùy ý là tổng của chuỗi Fourier của nó. Chương này cho thấy các hàm liên tục có thể không thỏa mãn điều đó, còn các trung bình thì thành công. Hãy thảo luận “tổng của một chuỗi” nên có nghĩa là gì, và tổng Cesàro và tổng Abel có xứng đáng với cái tên đó không.
- Độ vượt quá Gibbs không co lại khi $N$ tăng, vậy mà chuỗi hội tụ tại mọi điểm. Hãy giải thích cho một bạn cùng lớp vì sao cả hai đều có thể đúng, dùng @fig:fejr-gibbs và sự khác nhau giữa hội tụ từng điểm và hội tụ đều.
- Hãy dạy ý tưởng nhân tốt cho một người chỉ biết về trung bình: vì sao một trung bình có trọng số, với các trọng số tập trung gần $0$ và có tổng bằng $1$, lại khôi phục được giá trị của một hàm liên tục? Dùng @fig:fejr-good-kernel và một công thức.
- Đồ án: viết một chương trình ngắn vẽ $S_N f$ và $\sigma_N f$ cho một hàm tùy bạn chọn có một bước nhảy và một góc, với $N$ tới $200$. Đo sai số lớn nhất gần bước nhảy và xa bước nhảy, và trình bày hai tốc độ mà bạn tìm được.
