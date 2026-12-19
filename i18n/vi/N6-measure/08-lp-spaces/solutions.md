---
title: Lời giải
source: content/N6-measure/08-lp-spaces/solutions.md
source_hash: "06c5cd32"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lsp-norms
1. $\lVert f \rVert_1 = \frac12$, $\lVert f \rVert_2 = (\frac13)^{1/2} \approx 0.577$ và $\lVert f \rVert_\infty = 1$.
2. $7$, $5$ và $4$.
3. Tập $\{|f| > 1\}$ bây giờ là điểm $\frac12$, một tập không. Vậy $1$ vẫn là $M$ nhỏ nhất với $|f| \le M$ hầu khắp nơi.
:::

::: answer chk:lsp-holder
1. $\frac43$ và $5$.
2. $ab = 3$ và $\frac{a^2}{2} + \frac{b^2}{2} = 5$, nên $3 \le 5$. Dấu bằng cần $b = a^{p - 1} = 3$.
3. $\int_0^1 x^{-p/3} \, dx < \infty$ đúng khi $p < 3$. Hàm không bị chặn, nên nó không thuộc $L^\infty$.
:::

::: answer chk:lsp-complete
1. $h_{k+1} - h_k = 2^{-k} \mathbf{1}_{[0, 2^{-k}]}$, nên chuẩn của nó là $4^{-k}$. Hàm bao là $G = \sum_{j \ge 1} 2^{-j} \mathbf{1}_{[0, 2^{-j}]}$, bằng $1 - 2^{-m}$ trên $(2^{-m-1}, 2^{-m}]$, với $\int G = \sum_j 4^{-j} = \frac13$.
2. Theo bất đẳng thức Minkowski, $\lVert G_K \rVert_p \le \lVert h_1 \rVert_p + \sum_{j < K} \lVert h_{j+1} - h_j \rVert_p$, và mỗi số hạng của tổng không quá $2^{-j}$.
3. Có, vì $\lVert f_m - f_n \rVert_\infty \le \sup |f_m - f_n|$.
:::

::: answer chk:lsp-dense
1. $\frac{1}{2n} \le 0.01$ cần $n \ge 50$.
2. Các khoảng $[0, 2]$ và $[-h, 2 - h]$ khác nhau ở hai mảnh có độ dài $|h|$, nên chuẩn là $2|h|$.
3. Vì $a^+ - a^- = a$, hiệu là $t_1 + \sum_{j < k} (t_{j+1} - t_j) = t_k$.
:::

::: answer chk:lsp-modes
1. Hầu khắp nơi: có, vì $f_n(x) = 0$ khi $n > 1/x$, nên chỉ $x = 0$ không thỏa. Theo độ đo và trong $L^1$: có, vì $\lVert f_n \rVert_1 = \frac1n$. Trong $L^\infty$: không, vì $\lVert f_n \rVert_\infty = 1$.
2. Tập đó là $(0, \frac1n)$, có độ đo $\frac1n$.
3. Độ đo hữu hạn, vì $m(\mathbb{R}) = \infty$. Các bướu dần về $0$ khắp nơi, nhưng $m\{\mathbf{1}_{[n, n + 1]} > \frac12\} = 1$.
:::

::: answer chk:lsp-convolution
1. $f * g(x) = m([0, 1] \cap [x - 2, x])$ tăng từ $0$ lên $1$ trên $[0, 1]$, bằng $1$ trên $[1, 2]$ và giảm về $0$ trên $[2, 3]$. Với $p = \infty$: $1 \le 1 \cdot 1$. Với $p = 1$: $\int f * g = 2 = 1 \cdot 2$, một đẳng thức.
2. Giá trị là $\int_{x - 1}^{x} \varphi_\varepsilon$, bằng $1$ khi $[-\varepsilon, \varepsilon] \subseteq [x - 1, x]$, nghĩa là với $\varepsilon \le x \le 1 - \varepsilon$.
3. Bất đẳng thức Hölder chặn $\int |g(x - y)| \varphi_\varepsilon(y) \, dy$ bởi $\lVert g \rVert_p \lVert \varphi_\varepsilon \rVert_q$ tại mọi $x$, nên không mất điểm nào.
:::

::: answer chk:lsp-hilbert
1. Hằng số là $\int_0^1 x^2 \, dx = \frac13$. Bình phương khoảng cách là $\frac15 - \frac19 = \frac{4}{45}$, nên khoảng cách là $\frac{2}{3 \sqrt 5} \approx 0.298$.
2. $\lVert x + y \rVert_\infty = \lVert x - y \rVert_\infty = 1$, nên vế trái là $2$. Vế phải là $4$.
3. $g(x) = x$. Hằng số $A$ tốt nhất là $\lVert g \rVert_2 = \frac{1}{\sqrt 3}$, đạt tại $f = g$.
:::

::: answer chk:lsp-compact
1. Chúng bị chặn, và $\lVert \tau_h f - f \rVert_1 = 2|h|$ với $|h| \le 1$ và mỗi hàm trong số chúng. Điều kiện về đuôi không thỏa: với $k > R$ toàn bộ khối lượng $1$ nằm trong $|x| > R$.
2. Trên $[0, 1 - h]$, $\sin(2 \pi k (x + h)) = -\sin(2 \pi k x)$, nên hiệu ở đó là $-2 w_k$. Bình phương chuẩn của nó xấp xỉ $4 \cdot \frac12 = 2$, nên chuẩn xấp xỉ $\sqrt 2$.
3. Có. Ánh xạ $t \mapsto \mathbf{1}_{[0, t]}$ liên tục vào $L^1$, vì $\lVert \mathbf{1}_{[0, s]} - \mathbf{1}_{[0, t]} \rVert_1 = |s - t|$. Vậy tập này là ảnh của tập compact $[0, 1]$, và nó compact.
:::

::: answer chk:lsp-link-p1
1. $\frac12$, $\frac{1}{\sqrt 3} \approx 0.577$ và $1$.
2. Theo xác suất, vì $\mathbb{P}(X_n > \varepsilon) \le \frac1n$, và trong $L^p$ với $p < \infty$, vì $\lVert X_n \rVert_p = n^{-1/p}$. Không trong $L^\infty$, và không phải lúc nào cũng hầu chắc chắn: đặt các khoảng độ dài $\frac1n$ nối đuôi nhau vòng quanh $[0, 1)$. Vì $\sum \frac1n = \infty$, chúng phủ mỗi điểm vô hạn lần.
3. $\sigma = \frac12$, nên $\lVert \overline{X}_n - \frac12 \rVert_2 = \frac{1}{2 \sqrt n}$.
:::

## Bài tập

::: solution exr:lsp-indicator
Với $p < \infty$, $\int |c \mathbf{1}_A|^p = |c|^p \mu(A)$, nên $\lVert c \mathbf{1}_A \rVert_p = |c| \mu(A)^{1/p}$. Vì $\mu(A) > 0$, $\lVert c \mathbf{1}_A \rVert_\infty = |c|$. Nếu $\mu(A) = \infty$, thì $\mathbf{1}_A$ chỉ thuộc $L^\infty$.
:::

::: solution exr:lsp-conjugate
Các số mũ liên hợp là $3$, $2$ và $\frac32$. Từ $\frac1p + \frac1q = 1$ ta được $p + q = pq$, nên $(p - 1)(q - 1) = pq - p - q + 1 = 1$, và $q = 1 + \frac{1}{p - 1} = \frac{p}{p - 1}$.
:::

::: solution exr:lsp-inverse-sqrt
Trên $(0, 1)$, $\int_0^1 x^{-ap} \, dx < \infty$ đúng khi $ap < 1$. Hàm không bị chặn gần $0$, nên nó không thuộc $L^\infty(0, 1)$. Trên $(1, \infty)$, $\int_1^\infty x^{-ap} \, dx < \infty$ đúng khi $ap > 1$, và $x^{-a} \le 1$ cho $L^\infty$. Trên $(0, \infty)$ một $p$ hữu hạn sẽ cần $ap < 1$ và $ap > 1$, còn $p = \infty$ không thỏa gần $0$.
:::

::: solution exr:lsp-decay
Với $1 < s < \infty$, $\int_{\mathbb{R}} (1 + |x|)^{-s} \, dx = \frac{2}{s - 1}$, và với $s = 1$ tích phân bằng $\infty$. Hàm không vượt quá $1$. Điều này chứng minh khẳng định thứ nhất. Bây giờ $(1 + |x|)^{-1/p}$ thuộc $L^r$, vì $\frac rp > 1$, nhưng không thuộc $L^p$. Và $x^{-1/r} \mathbf{1}_{(0, 1)}$ thuộc $L^p$, vì $\frac pr < 1$, nhưng không thuộc $L^r$.
:::

::: solution exr:lsp-ell-p
$\sum_k k^{-r/p} < \infty$ với $r < \infty$, vì $\frac rp > 1$, và $k^{-1/p} \le 1$ với $r = \infty$. Nhưng $\sum_k (k^{-1/p})^p = \sum_k \frac1k = \infty$.
:::

::: solution exr:lsp-typewriter
Hàm $f_n$ là hàm chỉ thị của một mảnh có độ dài $2^{-k}$, với $2^k \le n + 1 < 2^{k+1}$. Vậy $\lVert f_n \rVert_p = 2^{-k/p} \to 0$, và $m\{f_n > \varepsilon\} \le 2^{-k} \to 0$. Nhưng $\lVert f_n \rVert_\infty = 1$. Mảnh đầu tiên của lượt quét với các mảnh độ dài $2^{-k}$ là $[0, 2^{-k}]$, và các hàm chỉ thị này dần về $0$ tại mọi $x > 0$.
:::

::: solution exr:lsp-three-holder
Cho $\frac1s = \frac1q + \frac1r$, nên $s > 1$ và $s$ là số mũ liên hợp của $p$. Bất đẳng thức Hölder cho $\int |f g h| \le \lVert f \rVert_p \lVert g h \rVert_s$. Các số mũ $\frac qs$ và $\frac rs$ liên hợp, nên bất đẳng thức Hölder một lần nữa cho
$$ \int |g|^s |h|^s \le \Big( \int |g|^q \Big)^{s/q} \Big( \int |h|^r \Big)^{s/r} , $$
nghĩa là $\lVert g h \rVert_s \le \lVert g \rVert_q \lVert h \rVert_r$.
:::

::: solution exr:lsp-limit-infinity
Cho $M = \lVert f \rVert_\infty$, và cho $0 < t < M$. Tập $A = \{|f| > t\}$ có $\mu(A) > 0$, và $\mu(A) \le t^{-r} \lVert f \rVert_r^r < \infty$ theo bất đẳng thức Markov. Khi đó $\lVert f \rVert_p \ge t \mu(A)^{1/p} \to t$, nên $\liminf_p \lVert f \rVert_p \ge M$. Nếu $M < \infty$ và $p > r$, thì $|f|^p \le M^{p - r} |f|^r$ hầu khắp nơi, nên $\lVert f \rVert_p \le M^{1 - r/p} \lVert f \rVert_r^{r/p} \to M$.
:::

::: solution exr:lsp-interpolation
Viết $|f|^p = |f|^{p \theta} |f|^{p (1 - \theta)}$, và dùng bất đẳng thức Hölder với các số mũ $\frac{p_0}{p \theta}$ và $\frac{p_1}{p (1 - \theta)}$. Chúng liên hợp, vì $\frac{p \theta}{p_0} + \frac{p (1 - \theta)}{p_1} = 1$. Vậy
$$ \int |f|^p \le \Big( \int |f|^{p_0} \Big)^{p \theta / p_0} \Big( \int |f|^{p_1} \Big)^{p (1 - \theta) / p_1} = \lVert f \rVert_{p_0}^{p \theta} \lVert f \rVert_{p_1}^{p (1 - \theta)} . $$
Lấy căn bậc $p$.
:::

::: solution exr:lsp-escape
Với mỗi $x$, $f_k(x) = 0$ khi $k > x$. Nhưng $m\{f_k > \frac12\} = 1$ và $\lVert f_k \rVert_p = 1$ với mỗi $k$ và $p$. Điều kiện $\mu(X) < \infty$ không thỏa.
:::

::: solution exr:lsp-nearest-step
$V_n$ có số chiều hữu hạn, nên nó đóng. Cho $P f$ bằng $c_j = n \int_{I_j} f$ trên $I_j = (\frac{j - 1}{n}, \frac jn)$. Khi đó $\int (f - Pf) \mathbf{1}_{I_j} = 0$ với mỗi $j$, nên $f - Pf \in V_n^\perp$, và phần 3 của @thm:lsp-projection áp dụng được. Với $f(x) = x$, trên mỗi $I_j$ sai số $f - Pf$ là $x - c_j$ với $c_j$ là trung điểm, nên $\int_{I_j} (x - c_j)^2 \, dx = \frac{1}{12 n^3}$. Bình phương khoảng cách là $\frac{1}{12 n^2}$, và khoảng cách là $\frac{1}{2 \sqrt 3 \, n}$.
:::

::: solution exr:lsp-mollify-error
Cho $u = \mathbf{1}_{[0, 1]} * \varphi_\varepsilon$, nên $u(x) = \int_{x - 1}^x \varphi_\varepsilon$, và cho $\Phi(x) = \int_{-\infty}^x \varphi_\varepsilon$. Với $x \le 1 - \varepsilon$, $u(x) = \Phi(x)$, và $\Phi = 1$ trên $[\varepsilon, \infty)$. Vậy trên $(-\infty, 1 - \varepsilon]$ sai số là $\Phi$ khi $x < 0$ và $1 - \Phi$ khi $x \ge 0$. Theo định lý Tonelli,
$$ \int_{-\infty}^0 \Phi + \int_0^\infty (1 - \Phi) = \int y^- \varphi_\varepsilon(y) \, dy + \int y^+ \varphi_\varepsilon(y) \, dy = \int |y| \varphi_\varepsilon(y) \, dy = \varepsilon \int |y| \varphi(y) \, dy . $$
Vì $\varphi$ chẵn, $u(1 - x) = u(x)$, và sai số trên $[\varepsilon, \infty)$ cũng như vậy. Hai mảnh $(-\infty, 1 - \varepsilon]$ và $[\varepsilon, \infty)$ phủ $\mathbb{R}$ và chồng lên nhau trên $[\varepsilon, 1 - \varepsilon]$, nơi $u = 1$ và sai số bằng $0$. Vậy tổng sai số là $2 \varepsilon \int |y| \varphi(y) \, dy$.
:::

::: solution exr:lsp-compute
Gói `examples/N6/lp` tìm hai tỉ số như dưới đây. `Trials(p, 10, 10000, 1)` lấy ngẫu nhiên các vectơ với một hạt giống cố định và trả về các tỉ số lớn nhất.

```go file=examples/N6/lp/lp.go region=ratios
q := Conjugate(p)
prod := make([]float64, len(a))
sum := make([]float64, len(a))
for i := range a {
    prod[i] = a[i] * b[i]
    sum[i] = a[i] + b[i]
}
h = Norm(prod, 1) / (Norm(a, p) * Norm(b, q))
m = Norm(sum, p) / (Norm(a, p) + Norm(b, p))
```

Với $p = \frac32, 2, 3, 6$ các giá trị $H$ lớn nhất là $0.979$, $0.989$, $0.984$ và $0.960$, và các giá trị $M$ lớn nhất là $0.981$, $0.974$, $0.987$ và $0.998$. Tất cả đều dưới $1$, như Hölder và Minkowski nói. $H$ luôn dưới $0.99$, còn $M$ tiến gần $1$ khi $p$ lớn. Dấu bằng trong bất đẳng thức Hölder xảy ra với $b_i = |a_i|^{p - 1} \operatorname{sign} a_i$, vì khi đó $|b|^q = |a|^p$. Dấu bằng trong bất đẳng thức Minkowski xảy ra với $b = 2a$. Các bài kiểm thử của gói kiểm tra cả hai.
:::

::: solution exr:lsp-lean
`eLpNorm` của Mathlib nhận $p \in [0, \infty]$, và bất đẳng thức tam giác không cần tính đo được.

```lean
import Mathlib.MeasureTheory.Function.LpSeminorm.TriangleInequality

open MeasureTheory
open scoped ENNReal

theorem minkowski_eLpNorm {α : Type*} [MeasurableSpace α] (μ : Measure α) {p : ℝ≥0∞}
    (hp : 1 ≤ p) (f g : α → ℝ) :
    eLpNorm (f + g) p μ ≤ eLpNorm f p μ + eLpNorm g p μ :=
  eLpNorm_add_le hp
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:lsp-dominated-measure
Nếu không, có $\delta > 0$ và một dãy con với $\lVert f_k - f \rVert_p \ge \delta$. Dãy con đó vẫn hội tụ theo độ đo, nên theo @prop:lsp-riesz-subsequence một dãy con tiếp theo hội tụ về $f$ hầu khắp nơi. Khi đó $|f| \le g$ hầu khắp nơi, và $|f_k - f|^p \le (2g)^p$, một hàm khả tích. Theo định lý hội tụ bị trội, $\lVert f_k - f \rVert_p \to 0$ dọc theo nó, mâu thuẫn với cách chọn $\delta$.
:::

::: solution exr:lsp-clarkson
1. Theo phần 2 của @prop:lsp-inclusions cho cặp $(a + b, a - b)$, $|a + b|^p + |a - b|^p \le \big( (a + b)^2 + (a - b)^2 \big)^{p/2} = 2^{p/2} (a^2 + b^2)^{p/2}$. Vì $t \mapsto t^{p/2}$ lồi, $\big( \frac{a^2 + b^2}{2} \big)^{p/2} \le \frac{|a|^p + |b|^p}{2}$. Kết hợp lại chúng cho cận $2^{p/2} \cdot 2^{p/2 - 1} = 2^{p - 1}$.
2. Đặt $a = f(x)$ và $b = g(x)$, chia cho $2^p$ và lấy tích phân.
3. Theo phần 2, $\lVert \frac{f + g}{2} \rVert_p^p \le 1 - \lVert \frac{f - g}{2} \rVert_p^p \le 1 - (\delta / 2)^p$.
:::

::: solution exr:lsp-riesz-dual
1. Theo @prop:lsp-inclusions với $\mu[0, 1] = 1$, $\lVert f \rVert_p \le \lVert f \rVert_2$. Vậy $\Lambda$ bị chặn trên $L^2$, và @prop:lsp-l2-functional cho $g \in L^2$ với $\Lambda f = \int f g$ với $f \in L^2$.
2. Cho $g_N = g \mathbf{1}_{\{|g| \le N\}}$. Hàm thử $f$ bị chặn, nên nó thuộc $L^2$, và $f g = |g_N|^q$. Vì $(q - 1) p = q$,
$$ \int |g_N|^q = \Lambda f \le C \lVert f \rVert_p = C \Big( \int |g_N|^q \Big)^{1/p} . $$
Vậy $\lVert g_N \rVert_q \le C$, và định lý hội tụ đơn điệu cho $\lVert g \rVert_q \le C$.
3. Với $f \in L^p$, các hàm cắt cụt $f \mathbf{1}_{\{|f| \le N\}}$ thuộc $L^2$ và dần về $f$ trong $L^p$ theo hội tụ bị trội. Cả $\Lambda f$ lẫn $\int f g$ thay đổi không quá $C \lVert f - f' \rVert_p$ khi $f$ đổi thành $f'$, với đại lượng thứ hai theo bất đẳng thức Hölder. Vậy công thức chuyển qua giới hạn được.
:::

::: solution exr:lsp-kr-converse
Cho $\delta > 0$, và cho các hình cầu bán kính $\delta$ tâm $f_1, \dots, f_N$ phủ $\mathcal{F}$. Mỗi $f \in \mathcal{F}$ có một $i$ với $\lVert f - f_i \rVert_p < \delta$.

1. $\lVert f \rVert_p < \max_i \lVert f_i \rVert_p + \delta$.
2. Theo @prop:lsp-translation có $\eta > 0$ với $\lVert \tau_h f_i - f_i \rVert_p < \delta$ với mọi $i$ và $|h| < \eta$. Vì $\tau_h$ giữ nguyên chuẩn, $\lVert \tau_h f - f \rVert_p \le \lVert \tau_h (f - f_i) \rVert_p + \lVert \tau_h f_i - f_i \rVert_p + \lVert f_i - f \rVert_p < 3 \delta$.
3. Với mỗi $i$, $|f_i|^p \mathbf{1}_{\{|x| > R\}} \to 0$ khi $R \to \infty$ dưới cận $|f_i|^p$. Vậy hội tụ bị trội cho $R$ với $\lVert f_i \mathbf{1}_{\{|x| > R\}} \rVert_p < \delta$ với mọi $i$. Khi đó $\lVert f \mathbf{1}_{\{|x| > R\}} \rVert_p < 2 \delta$.
:::
