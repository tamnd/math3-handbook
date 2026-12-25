---
title: "Bài tập"
source: content/C6-signal-processing/01-lti-systems/exercises.md
source_hash: "206384f9"
translator: agent
reviewed_by: ""
---

::: exercise exr:ltis-convolve {level=1}
Cho $x = (1, 2, 3)$ và $h = (1, -1)$, cả hai bắt đầu từ thời điểm $0$. Tính $x * h$ như một tổng các bản sao đã dời của $h$ và bằng đáp ứng đảo ngược. Vì sao tổng các mẫu của đầu ra bằng $0$?
:::

::: exercise exr:ltis-six-systems {level=1}
Trong các hệ sau, hệ nào tuyến tính, và hệ nào bất biến theo thời gian? Năm hệ đầu tác động lên mọi tín hiệu, và hệ cuối tác động lên các tín hiệu trong $\ell^1$.

1. $y[n] = x[n-2] - 3x[n]$
2. $y[n] = x[-n]$
3. $y[n] = x[n] + 1$
4. $y[n] = \lvert x[n] \rvert$
5. $y[n] = \cos\big(\frac{\pi n}{4}\big)\, x[n]$
6. $y[n] = \sum_{k \le n} x[k]$
:::

::: exercise exr:ltis-average-response {level=1}
Tính đáp ứng tần số của trung bình cộng nhân quả $y[n] = \frac13(x[n] + x[n-1] + x[n-2])$. Tìm các không điểm của nó trong $[-\pi, \pi]$. Bộ lọc này loại bỏ những chu kỳ nào khỏi một bản ghi? Trung bình cộng của mười hai giá trị hằng tháng loại bỏ những chu kỳ nào?
:::

::: exercise exr:ltis-chain {level=1}
Cho $h = \frac{1}{16}(1, 4, 6, 4, 1)$ bắt đầu từ thời điểm $0$. Viết đa thức của nó thành một tích. Tìm độ lợi của bộ lọc, và tính cả giá trị theo đêxiben tại $\omega = \frac{\pi}{2}$.
:::

::: exercise exr:ltis-eigenvectors {level=2}
Chứng minh các phần (b) và (c) của @prop:ltis-eigenvectors.
:::

::: exercise exr:ltis-step-response {level=2}
Tìm đầu ra $y$ của $y[n] = a\, y[n-1] + (1-a)\, x[n]$, xuất phát từ trạng thái nghỉ, với bước nhảy đơn vị $x = u$ và $0 < a < 1$. Với $a = 0.9$, sau bao nhiêu mẫu thì $y$ lần đầu đạt $0.95$? Chứng tỏ rằng đáp ứng của một bộ lọc nhân quả ổn định bất kỳ với bước nhảy đơn vị dần tới $\hat h(0)$.
:::

::: exercise exr:ltis-autocorrelation {level=2}
Chứng minh @prop:ltis-autocorrelation. Dùng $r_x[k] = \langle S^k x, x \rangle$ và @prop:ltwo-polarized cho (b). Với bất đẳng thức ngặt trong (c), hãy xét trường hợp đẳng thức của bất đẳng thức Cauchy-Schwarz.
:::

::: exercise exr:ltis-remove-constant {level=2}
(a) Tìm bộ lọc có hai hệ số $h[0], h[1]$ biến mọi hằng số thành $0$ và cho âm $(-1)^n$ đi qua nguyên vẹn. Độ lợi của nó là gì?

(b) Cho $0 < a < 1$. Chứng tỏ rằng bộ lọc đệ quy $y[n] = a\, y[n-1] + \frac{1+a}{2}\,(x[n] - x[n-1])$ có cùng hai tính chất đó. So sánh độ lợi của hai bộ lọc tại $\omega = 0.5$ với $a = 0.9$.
:::

::: exercise exr:ltis-delay-at-zero {level=2}
Cho $-1 < a < 1$. Chứng tỏ rằng bộ lọc với đáp ứng tần số $\frac{1}{1 - a e^{-i\omega}}$ có trễ nhóm $\frac{a}{1-a}$ tại $\omega = 0$. Tìm độ trễ tại $\omega = \pi$.
:::

::: exercise exr:ltis-noise-gain {level=2}
Một bộ làm trơn cần giữ nguyên các hằng số, nên $\sum_n h[n] = 1$. Cho đầu vào của nó là một hằng số cộng nhiễu trắng với phương sai $\sigma^2$.

(a) Chứng tỏ rằng một bộ lọc có $L$ hệ số không thể làm phương sai của nhiễu nhỏ hơn $\sigma^2/L$, và chỉ trung bình cộng thông thường mới đạt giá trị này.

(b) Cho $0 < a < 1$. Chứng tỏ rằng bộ lọc đệ quy với $h[n] = (1-a)\, a^n$ khi $n \ge 0$ có phương sai đầu ra $\frac{1-a}{1+a} \sigma^2$. Với $L$ nào thì trung bình cộng của $L$ mẫu cho cùng phương sai? So sánh độ trễ của hai bộ lọc tại $\omega = 0$.
:::

::: exercise exr:ltis-banach-limit {level=3}
Chứng minh @prop:ltis-banach-limit. Để có cận với các tín hiệu phức, chọn $\alpha$ sao cho $e^{i\alpha} L(x)$ là số thực không âm.
:::

::: exercise exr:ltis-hilbert {level=3}
Chứng minh @prop:ltis-hilbert-filter. Bắt đầu từ hàm $m(\omega) = -i$ trên $(0, \pi)$ và $m(\omega) = i$ trên $(-\pi, 0)$, tính tín hiệu có biến đổi này, và dùng @thm:ltis-multiplier.
:::

::: exercise exr:ltis-unbounded {level=3}
Tìm một $h \in \ell^2$ mà $x \mapsto x * h$ không phải là một ánh xạ bị chặn từ $\ell^2$ vào $\ell^2$. Trước hết hãy chứng tỏ rằng $x * h$ tồn tại và bị chặn với mỗi $x \in \ell^2$. Những hàm $\hat h$ nào cho ví dụ?
:::

::: exercise exr:ltis-colored-noise {level=3}
Một bản ghi có $N$ mẫu, $y = A s + w \in \mathbb{C}^N$, trong đó $s \ne 0$ đã biết. Nhiễu $w$ có trung bình $0$. Ma trận $K$ gồm các hiệp phương sai của nó, $K_{jk} = \mathbb{E}\, w_j \overline{w_k}$, xác định dương. Với $g \in \mathbb{C}^N$, xét số $g^* y$, trong đó $g^*$ là chuyển vị liên hợp. Chứng tỏ rằng $\lvert g^* s \rvert^2 / \mathbb{E}\, \lvert g^* w \rvert^2 \le s^* K^{-1} s$, và tìm mọi $g \ne 0$ cho đẳng thức. Vectơ $g$ nào tốt nhất khi các phần tử của $w$ không tương quan với các phương sai $\sigma_1^2, \dots, \sigma_N^2$?
:::

::: exercise exr:ltis-barker-report {level=4 source=barker1953}
Những dãy gồm $N$ dấu nào có tự tương quan với giá trị tuyệt đối không quá $1$ tại mọi $k \ne 0$? Hãy viết một báo cáo. Tìm một dãy như vậy cho mỗi độ dài 2, 3, 4, 5, 7 và 11. Chứng tỏ rằng đảo ngược thứ tự, đổi mọi dấu, và cứ hai dấu đổi một dấu đều giữ tính chất này. Phát biểu điều đã được chứng minh về các độ dài lẻ [@turyn1961] và về các mã dài [@borwein2014].
:::

::: exercise exr:ltis-radar-report {level=4 source=turin1960}
Từ đầu ra của một bộ lọc phối hợp, một máy thu radar quyết định có sóng dội hay không, và nó đến khi nào. Hãy viết một báo cáo. Giải thích vì sao năng lượng của xung, chứ không phải hình dạng của nó, quyết định khả năng thấy được sóng dội, và vì sao hình dạng quyết định ta đọc được thời điểm chính xác đến đâu. Điều gì thay đổi khi mục tiêu chuyển động, khiến sóng dội có tần số khác?
:::

::: exercise exr:ltis-barker-search {level=2 compute=true}
Tính tự tương quan của tất cả $2^{13}$ dãy gồm 13 dấu, và đếm các dãy có $\lvert r[k] \rvert \le 1$ với $1 \le k \le 12$. Sau đó làm như vậy với mỗi độ dài từ 2 đến 16.
:::

::: exercise exr:ltis-lean-energy {level=2 lean=true}
Tín hiệu $h[n] = 2^{-n}$ với $n \ge 0$ có năng lượng $\frac43$. Chứng minh điều này trong Lean bằng `tsum_geometric_of_norm_lt_one`.

```lean
import Mathlib

theorem ltis_energy_half : ∑' n : ℕ, ((1 / 2 : ℝ) ^ n) ^ 2 = 4 / 3 := by
  sorry
```
:::

::: lean exr:ltis-lean-energy
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao đáp ứng với một cú gõ cho đáp ứng với mọi bản ghi. Bạn dùng việc hệ đối xử như nhau với mọi thời điểm ở chỗ nào?
- Giảng lại bộ lọc phối hợp bằng lời của bạn, lấy một tiếng vỗ tay và tiếng vọng của nó làm ví dụ.
- Dự án: làm trơn một bản ghi của chính bạn, chẳng hạn số bước chân mỗi ngày, bằng ba bộ làm trơn. Trình bày bốn đồ thị.
