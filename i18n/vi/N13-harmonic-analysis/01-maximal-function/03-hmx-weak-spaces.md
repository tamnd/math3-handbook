---
title: "Một hàm lớn đến đâu?"
source: content/N13-harmonic-analysis/01-maximal-function/03-hmx-weak-spaces.md
source_hash: "0e939a34"
translator: agent
reviewed_by: ""
---

Bây giờ ta xem độ đo của tập mà trên đó $Mf$ lớn hơn một độ cao như một hàm của độ cao đó.

::: definition def:hmx-distribution (Hàm phân phối)
Cho $\mu$ là một độ đo trên $X$, và cho $f$ là một hàm đo được trên $X$ với giá trị thực, vô hạn hoặc phức. **Hàm phân phối của một hàm đo được** $f$ là
$$ d_f(\alpha) = \mu\{x \in X : |f(x)| > \alpha\} , \qquad \alpha > 0 . $$ {#eq:hmx-distribution}
:::

::: lean def:hmx-distribution
:::

Hàm $d_f$ có giá trị trong $[0, \infty]$. Nó giảm, và nó liên tục phải, vì các tập $\{|f| > \alpha + \frac1i\}$ tăng tới $\{|f| > \alpha\}$. Viết theo $d_f$, công thức @eq:hmx-layer-cake cho một độ đo σ-hữu hạn là
$$ \int |f|^p \, d\mu = p \int_0^\infty \alpha^{p-1} d_f(\alpha) \, d\alpha \qquad (0 < p < \infty) . $$ {#eq:hmx-power}
Vậy $d_f$ xác định mọi chuẩn $\lVert f \rVert_p$. Với $p = 1$ nó nói rằng diện tích dưới đồ thị của $|f|$ là diện tích dưới đồ thị của $d_f$. @fig:hmx-distribution cho thấy điều này với một hàm bậc thang.

::: figure fig:hmx-distribution {fig=n13-hmx-distribution width=0.95}
Trái: một hàm bậc thang $f$ trên đường thẳng với các giá trị $1$, $3$, $2$ và các bậc có độ dài $2$, $1$, $1.5$. Phải: hàm phân phối của nó, với các giá trị $4.5$, $2.5$ và $1$. Cả hai diện tích là $8$. Phần đậm thuộc các độ cao từ $1$ đến $2$, và diện tích của nó là $2.5$ trong cả hai hình.
:::

Nếu $|f| \le |g|$, thì $d_f \le d_g$. Với tổng, $|f + g| > \alpha + \beta$ chỉ có thể xảy ra ở chỗ $|f| > \alpha$ hoặc $|g| > \beta$, nên
$$ d_{f + g}(\alpha + \beta) \le d_f(\alpha) + d_g(\beta) . $$ {#eq:hmx-distribution-sum}
Theo [[markov-inequality-measure|bất đẳng thức Markov]], $d_f(\alpha) \le \alpha^{-p} \lVert f \rVert_p^p$. Các hàm thỏa mãn một bất đẳng thức như vậy, với một hằng số bất kỳ ở vế phải, tạo thành một không gian.

::: definition def:hmx-weak-lp ($L^p$ yếu)
Cho $0 < p < \infty$. **Không gian $L^p$ yếu** $L^{p,\infty}(\mu)$ là tập các hàm đo được $f$, đồng nhất các hàm bằng nhau hầu khắp nơi, với
$$ \lVert f \rVert_{p,\infty} = \sup_{\alpha > 0} \alpha \, d_f(\alpha)^{1/p} < \infty . $$ {#eq:hmx-weak-norm}
Ta đặt $L^{\infty,\infty} = L^\infty$.
:::

::: lean def:hmx-weak-lp
:::

Vậy $\lVert f \rVert_{p,\infty} \le \lVert f \rVert_p$, và $L^p$ là một không gian con của $L^p$ yếu. Bất đẳng thức của Hardy và Littlewood nói rằng $\lVert Mf \rVert_{1,\infty} \le 3^n \lVert f \rVert_1$.

Cho $f(x) = |x|^{-n}$ trên $\mathbb{R}^n$. Khi đó $|f| > \alpha$ đúng trên hình cầu bán kính $\alpha^{-1/n}$ bỏ đi tâm, nên $d_f(\alpha) = \omega_n / \alpha$ và $\lVert f \rVert_{1,\infty} = \omega_n$. Nhưng $f$ không thuộc $L^p$ nào: tích phân của $|x|^{-np}$ vô hạn ở gần $0$ với $p \ge 1$ và ở xa $0$ với $p \le 1$ (@prop:cvar-power-integrable). Tương tự, $|x|^{-n/p}$ thuộc $L^p$ yếu với $\lVert \, |x|^{-n/p} \rVert_{p,\infty} = \omega_n^{1/p}$, và nó không thuộc $L^q$ nào.

::: pitfall
Số $\lVert f \rVert_{p,\infty}$ không phải là một chuẩn, dù ta viết nó như một chuẩn. Trên $(0, 1)$ cho $f(x) = \frac1x$ và $g(x) = \frac{1}{1 - x}$. Cả hai có số $L^1$ yếu là $1$. Nhưng $f + g = \frac{1}{x(1 - x)} \ge 4$ trên cả khoảng, nên $\lVert f + g \rVert_{1,\infty} \ge 4 > 1 + 1$.
:::

Với $p \ge 1$ có một bất đẳng thức tam giác với thừa số $2$, theo @eq:hmx-distribution-sum với $\beta = \alpha$. Với $p > 1$ còn có một chuẩn có độ lớn tương đương, theo @exr:hmx-weak-complete.

## Một cận yếu cho các cận mạnh ở dưới

::: proposition prop:hmx-kolmogorov (Bất đẳng thức Kolmogorov) {lean="none: thư viện này có các không gian Lp yếu, nhưng không có bất đẳng thức này"}
Cho $0 < q < p < \infty$, cho $f \in L^{p,\infty}(\mu)$, và cho $E$ là một tập đo được với $\mu(E) < \infty$. Khi đó
$$ \int_E |f|^q \, d\mu \le \frac{p}{p - q} \, \mu(E)^{1 - q/p} \, \lVert f \rVert_{p,\infty}^q . $$ {#eq:hmx-kolmogorov}
:::

Chứng minh là @exr:hmx-kolmogorov. Trong @eq:hmx-power, chứng minh này dùng hai cận cho độ đo của $E \cap \{|f| > \alpha\}$, là $\mu(E)$ và $\lVert f \rVert_{p,\infty}^p \alpha^{-p}$, và đổi từ cận này sang cận kia ở chỗ chúng bằng nhau. Hằng số là tốt nhất có thể: với $f = |x|^{-n/p}$ và $E = B_1(0)$ cả hai vế là $\frac{p}{p - q} \omega_n$.

Với $f \in L^1(\mathbb{R}^n)$ và $0 < q < 1$, suy ra $\int_E (Mf)^q \, dx \le \frac{1}{1 - q} |E|^{1-q} (3^n \lVert f \rVert_1)^q$. Vậy nói chung $Mf$ không khả tích, nhưng theo cận này mỗi lũy thừa $(Mf)^q$ với $q < 1$ khả tích trên mỗi tập bị chặn. Chương 9 tạo ra các hàm trọng từ những lũy thừa này.

## Các toán tử

Cho $T$ là một toán tử đưa các hàm của $L^p(\mu)$ vào các hàm đo được trên một không gian độ đo với độ đo $\nu$. Nó có **kiểu mạnh** $(p, q)$ nếu có một hằng số $C$ sao cho $\lVert Tf \rVert_{L^q(\nu)} \le C \lVert f \rVert_{L^p(\mu)}$ với mọi $f \in L^p(\mu)$, và kiểu yếu $(p, q)$ nếu điều này đúng với $\lVert Tf \rVert_{q,\infty}$ ở vế trái. Kiểu mạnh $(p, q)$ kéo theo kiểu yếu $(p, q)$ với cùng hằng số. Theo cách nói này, $M$ và mỗi $M_d^\mu$ có kiểu mạnh $(p, p)$ với $1 < p \le \infty$ và kiểu yếu $(1, 1)$, còn $M$ không có kiểu mạnh $(1, 1)$.

Phần 2 của @thm:hmx-dyadic đến từ dạng chặt của cận yếu, với tích phân trên $\{M_d^\mu f > \alpha\}$. N6 chỉ dùng cận yếu tại $p = 1$ và cận tầm thường tại $p = \infty$, và cắt $f$ ở một độ cao. Chương 2 làm điều này với hai số mũ bất kỳ.

::: check chk:hmx-weak-spaces
1. Tìm $d_f$ với $f(x) = e^{-x}$ trên $(0, \infty)$, và kiểm tra @eq:hmx-power với $p = 1$.
2. Cho $f = c \, 1_E$ với $c > 0$ và $0 < \mu(E) < \infty$. So sánh $\lVert f \rVert_{p,\infty}$ với $\lVert f \rVert_p$.
3. Hàm $\frac{1}{x \, |\log x|}$ trên $(0, \frac12)$ có thuộc $L^1$ yếu không? Nó có thuộc $L^1$ không?
:::
