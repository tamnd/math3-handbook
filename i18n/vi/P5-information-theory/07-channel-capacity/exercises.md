---
title: "Bài tập"
source: content/P5-information-theory/07-channel-capacity/exercises.md
source_hash: "3c9c8197"
translator: agent
reviewed_by: ""
---

::: exercise exr:cpty-random-bit {level=1}
Một kênh cộng thêm một bit ngẫu nhiên cân đối. Đầu vào là $x \in \{0, 1, 2\}$, và đầu ra là $x + Z$ với $Z = 0$ hoặc $Z = 1$, mỗi trường hợp với xác suất $\frac12$.

1. Viết ma trận của kênh.
2. Chỉ ra rằng $C = 1$, và tìm mọi phân phối đầu vào tốt nhất.
:::

::: exercise exr:cpty-row-distance {level=1}
Chỉ ra rằng $C \le \max_{x, x'} D(W_x \,\Vert\, W_{x'})$ với mỗi kênh. Điều này nói gì nếu mọi hàng bằng nhau? Đưa ra một kênh mà vế phải là $\infty$ còn $C$ thì không.
:::

::: exercise exr:cpty-erasure {level=1}
Một kênh xóa với $m \ge 2$ chữ cái đầu vào gửi nguyên mỗi chữ cái với xác suất $1 - \alpha$ và biến nó thành ? với xác suất $\alpha$, trong đó $0 \le \alpha < 1$. Kiểm tra điều kiện @eq:cpty-kkt cho phân phối đều, và tìm $C$. Có phân phối tốt nhất nào khác không?
:::

::: exercise exr:cpty-27-keys {level=1}
Bây giờ máy chữ có 27 phím. Mỗi phím in ra chữ cái của chính nó hoặc chữ cái tiếp theo trên vòng tròn với xác suất bằng nhau.

1. Tìm $C$.
2. Bạn có thể chọn bao nhiêu phím sao cho không có hai phím nào có thể nhầm lẫn với nhau?
3. Phân phối đều trên các phím được chọn theo cách cứ hai phím lấy một phím có còn là một phân phối tốt nhất không?
:::

::: exercise exr:cpty-z-channel {level=2}
Cho kênh Z có sai số $\alpha$ với $0 < \alpha < 1$.

1. Chỉ ra rằng $C = \log \big( 1 + 2^{-h(\alpha)/(1 - \alpha)} \big) = \log \big( 1 + (1 - \alpha) \alpha^{\alpha/(1 - \alpha)} \big)$, và tìm xác suất tốt nhất $s$ của chữ cái có nhiễu.
2. Giới hạn của $s$ khi $\alpha \to 1$ là bao nhiêu?
:::

::: exercise exr:cpty-in-a-row {level=2}
Một bit đi qua $k$ kênh nhị phân đối xứng với nhiễu $\varepsilon$, lần lượt hết kênh này đến kênh khác. Tìm dung lượng của cả đường truyền. Chỉ ra rằng dung lượng này không vượt quá $(1 - 2 \varepsilon)^{2k}$.
:::

::: exercise exr:cpty-processing {level=2}
Cho $W$ là một kênh từ $\mathcal{X}$ đến $\mathcal{Y}$ và $V$ là một kênh từ $\mathcal{Y}$ đến $\mathcal{Z}$. Gọi $WV$ là kênh với $(WV)(z \mid x) = \sum_y W(y \mid x) V(z \mid y)$.

1. Chỉ ra rằng $C(WV) \le \min(C(W), C(V))$.
2. Tìm $W$ và $V$ với $C(W) = C(V) = 1$ và $C(WV) = 0$.
:::

::: exercise exr:cpty-mean-row {level=2}
Cho $z$ là một chữ cái đầu vào của kênh $W$ mà hàng của nó là một trung bình của các hàng khác: $W_z = \sum_x a(x) W_x$ với một phân phối $a$ trên $\mathcal{X}$ có $a(z) = 0$.

1. Cho $p$ là một phân phối với $p(z) > 0$. Chuyển trọng số của $z$ sang các chữ cái khác: $p'(x) = p(x) + p(z) \, a(x)$ với $x \ne z$, và $p'(z) = 0$. Chỉ ra rằng $I(p', W) = I(p, W) + p(z) \, I(a, W)$. Vậy dung lượng không đổi nếu ta bỏ chữ cái $z$.
2. Giả sử $a$ đặt trọng số dương lên hai chữ cái có hai hàng khác nhau. Chỉ ra rằng không phân phối tốt nhất nào dùng $z$.
3. Trong kênh thứ hai của @ex:cpty-three-rows, thay hàng thứ ba bằng $(0.4, 0.49, 0.11)$. Chỉ ra rằng hàng này không phải là một trung bình của hai hàng kia, và rằng không phân phối tốt nhất nào dùng chữ cái của hàng này.
:::

::: exercise exr:cpty-modulo {level=2}
Cho $m \ge 3$, và cho kênh cộng nhiễu modulo $m$: đầu ra là $X + Z \bmod m$, trong đó $Z$ độc lập với $X$ và có một phân phối cố định trên $\{0, \ldots, m - 1\}$.

1. Chỉ ra rằng $C = \log m - H(Z)$.
2. Cho $Z$ bằng 0 hoặc 1 với xác suất bằng nhau. Tìm mọi phân phối đầu vào tốt nhất, với $m$ lẻ và với $m$ chẵn.
:::

::: exercise exr:cpty-errors-erasures {level=2}
Một kênh làm mất một bit với xác suất $\alpha$, đảo bit với xác suất $\varepsilon$, và gửi nguyên bit với xác suất $1 - \alpha - \varepsilon$. Bên đọc thấy một bit bị mất là ?. Cho $\alpha < 1$ và $\alpha + \varepsilon \le 1$. Chỉ ra rằng
$$ C = (1 - \alpha) \Big( 1 - h\Big( \frac{\varepsilon}{1 - \alpha} \Big) \Big) . $$
:::

::: exercise exr:cpty-all-best {level=2}
Cho $q^*$ là phân phối đầu ra của các phân phối tốt nhất của kênh $W$.

1. Chỉ ra rằng một phân phối $p$ là tốt nhất khi và chỉ khi $pW = q^*$ và $p(x) = 0$ với mỗi $x$ có $D(W_x \,\Vert\, q^*) < C$.
2. Tìm mọi phân phối tốt nhất của kênh có các hàng $(0.9, 0.1)$, $(0.9, 0.1)$ và $(0.1, 0.9)$.
:::

::: exercise exr:cpty-cost {level=2}
Mỗi lần dùng chữ cái $x$ tốn chi phí $b(x) \ge 0$. Chi phí trung bình của một phân phối $p$ là $\sum_x p(x) b(x)$.

1. Cho $p$ là một phân phối với phân phối đầu ra $q$, và cho $s \ge 0$ và $K$ là các số sao cho $D(W_x \,\Vert\, q) - s \, b(x) \le K$ với mỗi $x$, với đẳng thức nếu $p(x) > 0$. Chỉ ra rằng không phân phối nào có chi phí trung bình không vượt quá chi phí trung bình của $p$ lại có thông tin lớn hơn $p$.
2. Một máy điện báo không có nhiễu gửi một dấu chấm trong 1 giây và một dấu gạch trong 2 giây. Tìm giá trị lớn nhất của $I(p, W)$ chia cho thời gian trung bình.
:::

::: exercise exr:cpty-two-typewriters {level=2}
Trên một chiếc bàn có hai máy chữ giống như máy trong @sec:cpty-opening, một máy có 26 phím và một máy có 10 phím với các chữ cái khác. Mỗi giây, người viết gõ một phím trên một trong hai máy.

1. Tìm dung lượng, và xác suất dùng máy chữ lớn theo một phân phối tốt nhất.
2. Người viết cũng có thể không gõ gì, và bên đọc thấy điều này. Bây giờ hãy tìm dung lượng.
:::

::: exercise exr:cpty-fixed-factor {level=3}
Cho các hàng của $W$ độc lập tuyến tính, và cho một phân phối tốt nhất $p^*$ có $p^*(x) > 0$ với mỗi $x$. Chỉ ra rằng $p^*$ là phân phối tốt nhất duy nhất, và rằng các phân phối của thuật toán trong @sec:cpty-blahut thỏa mãn $C - I(p_t, W) \le c \, \varrho^t$ với mọi $t \ge 1$, với các hằng số $c$ và $\varrho < 1$ không phụ thuộc vào $t$. Bạn có thể dùng bất đẳng thức Pinsker (@thm:mutu-pinsker).
:::

::: exercise exr:cpty-convex {level=3}
Cho $W$ và $V$ là các kênh từ $\mathcal{X}$ đến $\mathcal{Y}$ và $0 \le \lambda \le 1$. Trong mỗi lần dùng, tự nhiên chọn $W$ với xác suất $\lambda$ và chọn $V$ với xác suất $1 - \lambda$, độc lập với mọi thứ khác. Gọi $C_1$ là dung lượng nếu không ai thấy lựa chọn này, và $C_2$ là dung lượng nếu bên đọc thấy lựa chọn cùng với đầu ra.

1. Chỉ ra rằng $C_1 \le C_2 \le \lambda C(W) + (1 - \lambda) C(V)$. Vậy dung lượng là một hàm lồi của kênh.
2. Cho $W$ là kênh Z với sai số $\frac12$, và cho $V$ là cùng kênh đó với vai trò của 0 và 1 được đổi chỗ, ở cả đầu vào và đầu ra. Tính ba số này với $\lambda = \frac12$.
:::

::: exercise exr:cpty-few-letters {level=3}
Chỉ ra rằng mỗi kênh từ $\mathcal{X}$ đến $\mathcal{Y}$ có một phân phối đầu vào tốt nhất đặt trọng số dương lên không quá $|\mathcal{Y}|$ chữ cái.
:::

::: exercise exr:cpty-most-sources {level=4 source=merhavfeder1998}
Trong @thm:cpty-redundancy, cái giá $R = R(\Theta)$ là chi phí cho nguồn xấu nhất. Một bộ mã hóa có thể hy vọng tìm được một phân phối $r$ rẻ hơn nhiều đối với hầu hết các nguồn. Cho $w$ là một phân phối tốt nhất trên các nguồn, cho $r$ là một phân phối bất kỳ trên $\mathcal{X}$, và cho $0 < \varepsilon \le 1$. Gọi $B$ là tập mọi $\theta$ có $D(p_\theta \,\Vert\, r) \le (1 - \varepsilon) R$. Chỉ ra rằng
$$ w(B) \le e \cdot 2^{-\varepsilon R} . $$
Điều này nói gì về một họ có cái giá $R$ lớn?
:::

::: exercise exr:cpty-random-channels {level=2 compute=true}
Tạo 100 kênh ngẫu nhiên có 4 đầu vào và 4 đầu ra. Mỗi phần tử là một số ngẫu nhiên có phân phối mũ, và mỗi hàng được chia cho tổng của nó.

1. Chạy thuật toán cho mỗi kênh cho đến khi hai cận của @eq:cpty-stop chênh nhau không quá $10^{-6}$. Bạn cần bao nhiêu bước? Báo cáo số bước nhỏ nhất, ở giữa và lớn nhất, và nói rõ bạn dùng bộ sinh số ngẫu nhiên nào và hạt giống nào.
2. Có bao nhiêu kênh trong số đó có một phân phối tốt nhất dùng cả bốn chữ cái? Những kênh nào cần nhiều bước nhất, và vì sao?
:::

::: exercise exr:cpty-lean-half {level=2 lean=true}
Mathlib có entropy nhị phân với lôgarit tự nhiên, với tên `Real.binEntropy`. Vậy dung lượng của kênh nhị phân đối xứng với nhiễu $p$ là `1 - Real.binEntropy p / Real.log 2`. Chứng minh trong Lean rằng dung lượng này chỉ bằng 0 với nhiễu $\frac12$, và rằng dung lượng này giảm ngặt khi $p$ tăng từ 0 đến $\frac12$.

```lean
import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Tactic

theorem bsc_capacity_eq_zero (p : ℝ) :
    1 - Real.binEntropy p / Real.log 2 = 0 ↔ p = 1 / 2 := by
  sorry

theorem bsc_capacity_lt {p q : ℝ} (hp : 0 ≤ p) (hpq : p < q)
    (hq : q ≤ 1 / 2) :
    1 - Real.binEntropy q / Real.log 2 <
      1 - Real.binEntropy p / Real.log 2 := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Dùng chiếc máy chữ tồi để giải thích vì sao gõ cả 26 phím không mang được nhiều hơn so với cách cứ hai phím chỉ gõ một phím. Sau đó để bạn cùng lớp tìm phân phối tốt nhất cho một máy chữ có 4 phím.
- **Thảo luận.** Một bit bị mất tốn ít hơn một bit bị đảo. Trong đời sống hằng ngày, những loại nhiễu nào là sự mất mát mà bạn nhận ra, và những loại nào là sai số mà bạn không nhận ra? Bạn sẽ làm gì để biến loại này thành loại kia?
- **Dự án.** Nhờ bạn bè đọc các chữ cái mà bạn viết nhanh, và đếm xem họ đọc chữ cái nào thành chữ cái nào. Lập một ma trận từ các số đếm và tính dung lượng của nó. Phân phối tốt nhất tránh những chữ cái nào?
