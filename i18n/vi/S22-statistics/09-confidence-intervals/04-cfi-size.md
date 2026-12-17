---
title: "Mẫu lớn bao nhiêu?"
source: content/S22-statistics/09-confidence-intervals/04-cfi-size.md
source_hash: "2699b247"
translator: agent
reviewed_by: ""
---

Trước khi một cuộc thăm dò bắt đầu, những người làm nó chọn biên sai số mà họ muốn, rồi chọn cỡ mẫu. Một mẫu lớn hơn tốn kém hơn, nên họ muốn mẫu nhỏ nhất mà vẫn đủ lớn. Vấn đề là: biên phụ thuộc vào $p$, mà lúc đó chưa ai biết.

## Biên lớn nhất

::: lemma lem:cfi-quarter (Tích của hai phần)
Với mọi số $p$, $p(1 - p) \le \frac14$, và dấu bằng chỉ xảy ra khi $p = \frac12$.
:::

::: proof
Hoàn thành bình phương: $\frac14 - p(1 - p) = p^2 - p + \frac14 = \left(p - \frac12\right)^2$. Một bình phương luôn lớn hơn hoặc bằng 0, và nó bằng 0 chỉ khi $p - \frac12 = 0$.
:::

Vậy với mọi $p$, $\sqrt{\frac{p(1 - p)}{n}} \le \sqrt{\frac{1}{4n}} = \frac{1}{2\sqrt{n}}$. Biên sai số lớn nhất khi $p = \frac12$, và một mẫu đủ lớn cho $p = \frac12$ thì đủ lớn cho mọi $p$.

::: theorem thm:cfi-size (Cỡ của một mẫu)
Cho $z^{*}$ là giá trị tới hạn ứng với mức $C$, và cho $m > 0$. Nếu
$$ n \ge \left(\frac{z^{*}}{2m}\right)^2 , $$
thì $z^{*}\sqrt{\frac{p(1 - p)}{n}} \le m$ với mọi $p$ từ 0 đến 1. Với $p = \frac12$, điều kiện này cũng là cần thiết.
:::

::: proof
Theo @lem:cfi-quarter, $z^{*}\sqrt{\frac{p(1 - p)}{n}} \le \frac{z^{*}}{2\sqrt{n}}$. Từ $n \ge \left(\frac{z^{*}}{2m}\right)^2$, ta được $\sqrt{n} \ge \frac{z^{*}}{2m}$, vì cả hai vế đều dương. Vậy $\frac{z^{*}}{2\sqrt{n}} \le m$. Với $p = \frac12$, biên đúng bằng $\frac{z^{*}}{2\sqrt{n}}$, và $\frac{z^{*}}{2\sqrt{n}} \le m$ cho lại $n \ge \left(\frac{z^{*}}{2m}\right)^2$.
:::

::: example ex:cfi-size-3 (Một biên 3 điểm)
Với mức 95% và $m = 0.03$, $\left(\frac{1.96}{0.06}\right)^2 \approx 1067.1$. Cỡ mẫu phải là một số tự nhiên ít nhất bằng 1067.1, nên một mẫu cỡ $n = 1068$ là đủ. Đó là lý do vì sao rất nhiều cuộc thăm dò hỏi khoảng 1000 người và báo cáo “$\pm$ 3 điểm”.
:::

@fig:cfi-size cho thấy cỡ mẫu cần thiết cho các biên từ 1% đến 10%. Theo luật căn bậc hai của Chương 8, biên bằng một nửa cần mẫu gấp bốn lần. Một biên 1% cần 9604 người, và một biên 5% chỉ cần 385 người.

::: figure fig:cfi-size {fig=s22-cfi-size width=1}
Cỡ mẫu mà một khoảng 95% cần để có biên sai số $m$, với mọi $p$. Nó là 9604 với $m = 1\%$, 1068 với $m = 3\%$ và 385 với $m = 5\%$.
:::

::: example ex:cfi-size-99 (Một mức cao hơn)
Với mức 99% và $m = 0.03$, $\left(\frac{2.576}{0.06}\right)^2 \approx 1843.3$, nên $n = 1844$. Mức cao hơn tốn thêm 776 người so với khoảng 95%.
:::

::: pitfall
Công thức của @thm:cfi-size không chứa kích thước của tổng thể. Một thị trấn 20000 người và một nước 80 triệu người cần cùng một mẫu ngẫu nhiên 1068 người để có biên 3 điểm. Nhiều người nghĩ rằng cả nước cần nhiều hơn rất nhiều.
:::

::: check chk:cfi-size
1. Một mẫu phải lớn bao nhiêu để có biên sai số 95% không quá 2 điểm?
2. Một cuộc thăm dò 2401 người báo cáo $\hat{p} = 0.5$. Tìm biên sai số 95% của nó.
3. Tìm $p(1 - p)$ với $p = 0.3$, và kiểm tra rằng nó nhỏ hơn $\frac14$.
:::
