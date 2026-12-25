---
title: Bài tập
source: content/P4-stochastic-processes/04-mixing-first-look/exercises.md
source_hash: "0c540cff"
translator: agent
reviewed_by: ""
---

::: exercise exr:mixt-three-values {level=1}
Cho $\mu = (\frac12, \frac13, \frac16)$ trên $\{1, 2, 3\}$, và cho $\nu$ là phân phối đều. Tìm $d_{TV}(\mu, \nu)$, một biến cố tại đó giá trị lớn nhất trong @eq:mixt-tv đạt được, và một phép ghép cặp $(X, Y)$ của $\mu$ và $\nu$ với $\mathbb{P}(X \ne Y) = d_{TV}(\mu, \nu)$.
:::

::: exercise exr:mixt-lazy-weight {level=1}
Cho $P$ tối giản, $0 < \delta < 1$ và $P_\delta = \delta I + (1 - \delta) P$.

1. Chứng minh rằng $P_\delta$ tối giản và không tuần hoàn, với phân phối dừng của $P$.
2. Cho $P$ là xích trên $\{0, 1\}$ đổi trạng thái ở mỗi bước. Tìm $d(t)$ cho $P_\delta$. Giá trị $\delta$ nào là tốt nhất?
:::

::: exercise exr:mixt-two-states {level=1}
Cho $S = \{0, 1\}$, $P(0, 1) = a$ và $P(1, 0) = b$ với $a, b \in (0, 1]$. Tìm $d(t)$ và $\bar d(t)$. Với những $a, b$ nào thì $d$ giảm ngặt, và với những giá trị nào thì nó là hằng?
:::

::: exercise exr:mixt-not-submultiplicative {level=2}

1. Chứng minh rằng $d(2t) \le 2 d(t)^2$ với mọi xích.
2. Dùng @exr:mixt-two-states để tìm các xích mà với chúng đây là một đẳng thức với mọi $t$. Vậy nói chung, bất đẳng thức $d(s + t) \le d(s) \, d(t)$ là sai.
:::

::: exercise exr:mixt-biased-cube {level=2}
Cho $0 < p < 1$. Ở mỗi bước, chọn đều một trong $n$ tọa độ của một trạng thái thuộc $\{0, 1\}^n$, và thay giá trị của nó bằng $1$ với xác suất $p$ và bằng $0$ với xác suất $1 - p$. Tìm phân phối dừng, và chứng minh rằng $d(t) \le s(t) \le n (1 - \frac1n)^t$. Xích này có lười không?
:::

::: exercise exr:mixt-odd-cycle {level=2}
Xét bước ngẫu nhiên trên $\mathbb{Z}_n$ luôn di chuyển, với $n \ge 3$ lẻ. Tìm các trị riêng, $\gamma$ và $\gamma_*$ của nó. So sánh thời gian hồi phục của nó với thời gian hồi phục của bước đi lười khi $n = 21$. Cái nào nhỏ hơn, và vì sao?
:::

::: exercise exr:mixt-tree {level=2}
Lấy một cây nhị phân trong đó gốc có hai con, mỗi đỉnh ở trên mức cuối cùng có hai con, và có tất cả $n \ge 7$ đỉnh. Chứng minh rằng bước đi lười trên cây này có $t_{\mathrm{mix}}(\frac14) \ge \frac{n - 2}{2}$. So sánh điều này với khoảng cách lớn nhất giữa hai đỉnh.
:::

::: exercise exr:mixt-cliques {level=2}
Nối hai đồ thị đầy đủ, mỗi đồ thị $n \ge 2$ đỉnh, bằng một cạnh. Chứng minh rằng bước đi lười có $\Phi_* = \frac{1}{2(n^2 - n + 1)}$. Hãy xét riêng các tập chia cắt một clique.
:::

::: exercise exr:mixt-depth {level=2}
Trong @ex:mixt-two-modes, thay hằng số $6$ trong phân phối mục tiêu bằng $\beta > 0$. Chứng minh rằng $t_{\mathrm{mix}}(\frac14) \ge \frac12 e^\beta$.
:::

::: exercise exr:mixt-eulerian {level=2}
Chứng minh hệ thức truy hồi @eq:mixt-eulerian. Đặt một lá bài mới mang số $c \in \{1, \ldots, n\}$ xuống dưới đáy một bộ $n - 1$ lá, trong đó các số cũ từ $c$ trở lên được tăng thêm một. Với bao nhiêu giá trị $c$ thì số dãy đi lên không đổi?
:::

::: exercise exr:mixt-torus {level=3}
Cho $n \ge 3$ và $m \ge 1$. Ở mỗi bước của một bước ngẫu nhiên trên $\mathbb{Z}_n^m$, chọn đều một trong $m$ tọa độ, và cho tọa độ đó đi một bước của bước đi lười trên $\mathbb{Z}_n$. Chứng minh rằng
$$ t_{\mathrm{mix}}(\tfrac14) \le \Big\lceil \frac{m n^2}{2} \Big\rceil \lceil \log_2 (4m) \rceil . $$
Hãy xét các khối gồm $\lceil m n^2/2 \rceil$ bước.
:::

::: exercise exr:mixt-separation {level=3}

1. Cho $P(x, y) \ge c \, \pi(y)$ với mọi $x, y$, trong đó $0 < c < 1$. Hãy xây dựng một thời điểm đạt phân phối dừng mạnh với $\mathbb{P}_x(\tau > t) = (1 - c)^t$ cho mỗi điểm xuất phát.
2. Cho xích khả nghịch. Chứng minh rằng $s(2t) \le 1 - (1 - \bar d(t))^2$. Hãy viết $P^{2t}(x, y)/\pi(y)$ thành một tổng theo trạng thái tại thời điểm $t$.
:::

::: exercise exr:mixt-random-to-top {level=3}
Nghịch đảo của phép xáo từ trên xuống ngẫu nhiên lấy một lá bài được chọn đều và đặt nó lên trên cùng. Bắt đầu với thứ tự $1, \ldots, n$, và cho $M$ là số lá bài khác nhau được chọn trong $t$ bước.

1. Với một thứ tự $\sigma$, cho $\ell(\sigma)$ là số $\ell$ lớn nhất sao cho $\ell$ lá cuối của $\sigma$ có số tăng dần. Chứng minh rằng sau $t$ bước, $\sigma$ có xác suất $\frac{1}{n!} q_{\ell(\sigma)}$, với $q_\ell = \sum_{m \ge n - \ell} \mathbb{P}(M = m) \, (n - m)!$.
2. Suy ra rằng phép xáo từ trên xuống ngẫu nhiên có
$$ d(t) = \frac12 \sum_{\ell = 1}^{n - 1} \Big( \frac{1}{\ell!} - \frac{1}{(\ell + 1)!} \Big) |q_\ell - 1| + \frac{1}{2 \, n!} |q_n - 1| . $$
Với $n = 52$, một chương trình tìm được $d(178) \approx 0.251$ và $d(179) \approx 0.246$.
:::

::: exercise exr:mixt-l2 {level=3}
Cho $P$ tối giản và khả nghịch.

1. Chứng minh rằng $4 \, d_{TV}(P^t(x, \cdot), \pi)^2 \le \sum_{j = 2}^N \lambda_j^{2t} f_j(x)^2$.
2. Suy ra rằng với bước đi lười trên $\{0, 1\}^n$, ta có $d(t) \le \frac12 \sqrt{\exp(n e^{-2t/n}) - 1}$. Tính giá trị này tại $t = \frac12 n \log n + \frac34 n$, và so sánh với cận theo ghép cặp và với các giá trị chính xác $39$ khi $n = 20$ và $275$ khi $n = 100$.
:::

::: exercise exr:mixt-test-function {level=3}
Cho $P$ tối giản và khả nghịch.

1. Chứng minh rằng $\gamma = \min \frac{\mathcal{E}(f)}{\pi(f^2) - \pi(f)^2}$, lấy trên mọi hàm $f$ không phải hằng.
2. Với bước đi lười trên $\mathbb{Z}_n$ với $n$ chẵn, cho $f(x)$ là khoảng cách từ $x$ đến $0$. Chứng minh rằng $\gamma \le \frac{12}{n^2 + 8}$. Với $n = 20$, so sánh cận này với khe thật và với cận $2 \Phi_*$.
:::

::: exercise exr:mixt-bayer-diaconis {level=4 source=bayerdiaconis1992}
Chứng minh công thức của @prop:mixt-bayer-diaconis cho xác suất của một thứ tự. Đặt $a = 2^k$.

1. Chứng minh rằng $k$ lần xáo ngược kiểu riffle có cùng phân phối với một bước sau: gán cho mỗi lá bài một số có phân phối đều trong $\{0, \ldots, a - 1\}$, một cách độc lập, rồi sắp xếp các lá bài theo số của chúng. Các lá có số bằng nhau giữ thứ tự của chúng.
2. Cho $\sigma$ là một thứ tự có $e$ vị trí $i < n$ mà tại đó lá bài ở vị trí $i$ lớn hơn lá bài ở vị trí $i + 1$. Hãy đếm các danh sách số cho ra $\sigma$.
3. Số $e$ thể hiện thế nào trong số dãy đi lên của hoán vị nghịch đảo? Hoàn tất chứng minh.
:::

::: exercise exr:mixt-cheeger-sharp {level=4 source=levin2017}
Cho $P$ tối giản và khả nghịch.

1. Đọc lại chứng minh của @thm:mixt-cheeger và thu được cận sắc hơn $\gamma \ge 1 - \sqrt{1 - \Phi_*^2}$.
2. Chứng minh rằng không có cận $\gamma \ge c \, \Phi_*^\alpha$ nào với $c > 0$ và $\alpha < 2$ đúng cho mọi xích.
3. Lấy bước đi lười trên một đồ thị liên thông có $m$ cạnh và không có khuyên. Chứng minh rằng $\Phi_* \ge \frac{1}{2m}$ và $t_{\mathrm{mix}}(\frac14) \le \lceil 8 m^2 \log(8m) \rceil$. Vậy không có đồ thị nào chậm hơn một đa thức theo cỡ của nó.
:::

::: exercise exr:mixt-compute {level=2 compute=true}
Tính @eq:mixt-bd-distance bằng phân số chính xác.

1. Tìm $d(k)$ với $n = 52$ và $k = 1, \ldots, 12$. Ở các bước cuối, nó giảm theo thừa số nào?
2. Cần bao nhiêu lần xáo kiểu riffle để đưa $d$ xuống $\frac14$ hoặc thấp hơn với một bộ 32 lá, và bao nhiêu lần với hai bộ bài gồm $104$ lá khác nhau?
:::

::: exercise exr:mixt-lean-tv {level=2 lean=true}
Mathlib có khoảng cách biến phân toàn phần dưới tên `MeasureTheory.tvDist`. Hãy chứng minh trong Lean rằng nó đối xứng, và hai phân phối cách một phân phối thứ ba không quá $\varepsilon$ thì cách nhau không quá $2 \varepsilon$. Mệnh đề thứ hai là bất đẳng thức $\bar d(t) \le 2 d(t)$.

```lean
import Mathlib.MeasureTheory.Measure.TotalVariation.Defs
open MeasureTheory

example {S : Type*} [MeasurableSpace S] (μ ν : Measure S) :
    tvDist μ ν = tvDist ν μ := by
  sorry

example {S : Type*} [MeasurableSpace S] (μ ν π : Measure S) [IsProbabilityMeasure π]
    (ε : ℝ) (hμ : tvDist μ π ≤ ε) (hν : tvDist ν π ≤ ε) : tvDist μ ν ≤ 2 * ε := by
  sorry
```
:::
