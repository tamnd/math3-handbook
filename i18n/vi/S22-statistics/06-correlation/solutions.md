---
title: Lời giải
source: content/S22-statistics/06-correlation/solutions.md
source_hash: "839867ed"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:crr-association
(a) Thuận: bưu kiện nặng hơn thì gửi đắt hơn. (b) Không có: cỡ giày không liên quan gì đến tên. (c) Nghịch: tốc độ cao hơn cho thời gian ngắn hơn. Dạng là một đường cong, vì thời gian bằng quãng đường chia cho tốc độ.
:::

::: answer chk:crr-coefficient
Các trung bình là $\bar{x} = 4$ và $\bar{y} = 2.5$. Các độ lệch là $-3, -1, 1, 3$ và $1.5, -0.5, 0.5, -1.5$. Các tích của chúng là $-4.5, 0.5, 0.5, -4.5$, với tổng $-8$ và trung bình $-2$. Ngoài ra $\sigma_x = \sqrt{20 / 4} = \sqrt{5}$ và $\sigma_y = \sqrt{5 / 4} = \frac{\sqrt{5}}{2}$, nên $\sigma_x \sigma_y = 2.5$. Theo @prop:crr-formula, $r = \frac{-2}{2.5} = -0.8$.
:::

::: answer chk:crr-properties
(a) Cả hai phép đổi đều nhân với một số dương, nên $r = 0.6$ theo @prop:crr-units. (b) Phép đổi $y' = 100 - y$ có thừa số $-1$, nên $r = -0.6$. (c) Theo @prop:crr-swap, $r = 0.6$.
:::

::: answer chk:crr-limits
(a) Không. Con người lớn nhanh khi còn nhỏ và ngừng cao vào khoảng 18 tuổi, nên đám mây đi theo một đường cong, không phải một đường thẳng. (b) Không phải với số liệu nguyên như vậy. Ngày đóng cửa là một điểm có ảnh hưởng nằm thấp hơn hẳn đám mây. Nó thuộc về một tình huống khác, nên ta bỏ nó đi và nói rõ trong báo cáo. (c) Không. Các trung bình của các quốc gia cho một tương quan sinh thái, và nó không cho biết điều gì xảy ra với một người. Nó cũng không chứng minh được quan hệ nhân quả.
:::

::: answer chk:crr-cause
(a) Những thị trấn có nhiều vụ cháy mua nhiều xe cứu hỏa hơn. (b) Quy mô của thị trấn: thị trấn lớn có nhiều vụ cháy hơn và nhiều xe cứu hỏa hơn. (c) Không. Khảo sát là một nghiên cứu quan sát, và cả hai cách giải thích đều phù hợp với số liệu mà không cần xe cứu hỏa gây ra các vụ cháy.
:::

## Bài tập

::: solution exr:crr-direction
(a) Thuận. Đường thẳng là chấp nhận được với cây non, nhưng cây già lớn chậm, nên đám mây cong đi. (b) Nghịch, nếu mọi thứ khác giữ nguyên. (c) Không có. (d) Quãng đường tăng khi còn nhỏ và giảm khi về già, nên đám mây đi theo một đường cong có đỉnh, và đường thẳng là một dạng không tốt.
:::

::: solution exr:crr-four
Các trung bình là $\bar{x} = \bar{y} = 2.5$, và cả hai độ lệch chuẩn đều bằng $\sqrt{5 / 4} = \sqrt{1.25}$. Các độ lệch của $x$ là $-1.5, -0.5, 0.5, 1.5$, và các độ lệch của $y$ là $-0.5, -1.5, 1.5, 0.5$. Mỗi tích độ lệch bằng 0.75, nên mỗi tích điểm z bằng $\frac{0.75}{1.25} = 0.6$. Trung bình là $r = 0.6$.
:::

::: solution exr:crr-five
Các trung bình là $\bar{x} = \bar{y} = 6$. Các độ lệch là $-4, -2, 0, 2, 4$ và $3, 1, 2, -2, -4$. Tổng các tích là $-12 - 2 + 0 - 4 - 16 = -34$, với trung bình $-6.8$. Các bình phương cho $\sigma_x^2 = \frac{40}{5} = 8$ và $\sigma_y^2 = \frac{34}{5} = 6.8$. Vậy $r = \frac{-6.8}{\sqrt{8 \cdot 6.8}} = \frac{-6.8}{7.376} = -0.922$.

Với công thức thứ hai: $\sum x_i y_i = 18 + 28 + 48 + 32 + 20 = 146$, nên $\frac{1}{5} \sum x_i y_i - \bar{x}\bar{y} = 29.2 - 36 = -6.8$, và lại có $r = -0.922$.
:::

::: solution exr:crr-match
(a) 0. (b) 0.99. (c) $-0.9$. (d) 0.3.
:::

::: solution exr:crr-units
(a) 0.8, vì cả hai thừa số đều dương (@prop:crr-units). (b) $-0.8$, vì thừa số của sải tay là $-1$. (c) 0.8, theo @prop:crr-swap.
:::

::: solution exr:crr-true
(a) Sai: các điểm của @ex:crr-parabola có $r = 0$, nhưng $y$ được xác định bởi $x$. (b) Sai: theo @prop:crr-units, $r$ không thay đổi. (c) Đúng: độ mạnh là mức gần của $|r|$ với 1, và $0.8 > 0.6$. (d) Sai: theo @thm:crr-line, các điểm nằm trên một đường thẳng đi lên, chẳng hạn $y = 2x + 5$, chứ không nhất thiết trên $y = x$.
:::

::: solution exr:crr-two-points
Hai điểm với $x_1 \ne x_2$ nằm trên đường thẳng đi qua chúng, với hệ số góc $\frac{y_2 - y_1}{x_2 - x_1} \ne 0$. Ngoài ra $\sigma_x > 0$ và $\sigma_y > 0$, vì các giá trị của mỗi dãy khác nhau. Theo @thm:crr-line, $r = 1$ khi hệ số góc dương, tức là khi $x$ lớn hơn đi cùng $y$ lớn hơn, và $r = -1$ trong trường hợp còn lại.
:::

::: solution exr:crr-differences
Các điểm z là $\frac{1}{\sqrt{2}}(-2, -1, 0, 1, 2)$ và $\frac{1}{\sqrt{2}}(-2, -1, 1, 0, 2)$. Các hiệu là $0, 0, \frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}, 0$. Tổng các bình phương của chúng là $\frac{1}{2} + \frac{1}{2} = 1$, với trung bình $\frac{1}{5} = 0.2$. Ngoài ra $2(1 - r) = 2(1 - 0.9) = 0.2$.
:::

::: solution exr:crr-spoil
Bây giờ $\bar{x} = 3$ và $\bar{y} = \frac{10}{5} = 2$. Các độ lệch là $-2, -1, 0, 1, 2$ và $-1, 0, 1, 2, -2$. Các tích là $2, 0, 0, 2, -4$, với tổng 0. Vậy $r = 0$. Một điểm nằm xa đường thẳng có thể làm $r$ đổi từ 1 thành 0.
:::

::: solution exr:crr-deviations
Theo @prop:sig-add và @prop:sig-factor,
$$ \sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y}) = \sum_{i=1}^{n} (x_i - \bar{x}) \, y_i - \bar{y} \sum_{i=1}^{n} (x_i - \bar{x}) . $$
Tổng các độ lệch bằng 0, như trong chứng minh của @prop:zsc-mean-sd. Vậy tổng cuối cùng bằng 0. Theo @prop:crr-formula, $r = \frac{\frac{1}{n} \sum (x_i - \bar{x}) \, y_i}{\sigma_x \sigma_y}$.
:::

::: solution exr:crr-symmetric
Ghép các điểm thành từng cặp $(\bar{x} + d, y)$ và $(\bar{x} - d, y)$. Các tích độ lệch của một cặp là $d(y - \bar{y})$ và $-d(y - \bar{y})$, với tổng 0. Một điểm trên đường $x = \bar{x}$ có tích bằng 0. Vậy tổng của mọi tích bằng 0, và $r = 0$ theo @prop:crr-formula. Parabol của @ex:crr-parabola có tính chất này.
:::

::: solution exr:crr-classes
Các độ lệch là $-2, 0, 2$ và $-6, -1, 7$, với tổng các tích là $12 + 0 + 14 = 26$ và trung bình $\frac{26}{3}$. Ngoài ra $\sigma_x^2 = \frac{8}{3}$ và $\sigma_y^2 = \frac{86}{3}$. Vậy $r = \frac{26 / 3}{\sqrt{8 \cdot 86} / 3} = \frac{26}{26.23} = 0.991$. Đây là một tương quan sinh thái. Nó không cho tương quan của từng học sinh, mà tương quan đó có lẽ yếu hơn nhiều, như trong @ex:crr-schools.
:::

::: solution exr:crr-range
Với sáu ngày, $\bar{x} = 31.67$, $\sigma_x = 1.97$, $\bar{y} = 162$, $\sigma_y = 17.18$ và $r = 0.905$. Khoảng của nhiệt độ nhỏ hơn, nên đám mây ngắn hơn theo chiều của đường thẳng. Độ phân tán quanh đường thẳng gần như giữ nguyên, nên đám mây trông tròn hơn, và $r$ nhỏ hơn.
:::

::: solution exr:crr-confound
(a) Quy mô của thị trấn: thị trấn lớn có nhiều nhà thờ hơn và nhiều vụ phạm tội hơn. (b) Tuổi: trẻ lớn hơn có bàn tay to hơn và viết chính tả tốt hơn. (c) Mưa: vào những ngày mưa, người ta mua ô, và đường sá ướt và nguy hiểm.
:::

::: hint exr:crr-mean-point
Cặp mới có các độ lệch 0 và 0, nên tổng các tích độ lệch không thay đổi, và các trung bình cũng vậy. Tổng các bình phương cũng không thay đổi, nên $\sigma_x^2$ trở thành $\frac{n}{n + 1} \sigma_x^2$, và tương tự với $\sigma_y^2$. Hãy thay điều này vào @prop:crr-formula. Với số liệu giờ học, $r$ mới là $\frac{45 / 6}{(5/6) \cdot 10} = 0.9$.
:::

::: hint exr:crr-sum-list
Trung bình của các $s_i$ là $\bar{x} + \bar{y}$, và $s_i - \bar{s} = (x_i - \bar{x}) + (y_i - \bar{y})$. Hãy chỉ ra rằng trung bình của các tích $(x_i - \bar{x})(s_i - \bar{s})$ là $\sigma^2 (1 + r)$ và $\sigma_s^2 = 2\sigma^2 (1 + r)$. Sau đó dùng @prop:crr-formula.
:::

::: hint exr:crr-cauchy
Với trung bình 0, các độ lệch chuẩn là $\sigma_a = \sqrt{\frac{1}{n} \sum a_i^2}$ và $\sigma_b = \sqrt{\frac{1}{n} \sum b_i^2}$. Hãy chỉ ra rằng $r = \frac{\sum a_i b_i}{\sqrt{\sum a_i^2 \sum b_i^2}}$ và bình phương bất đẳng thức $|r| \le 1$.
:::

::: hint exr:crr-zero-cases
Lấy $x = -2, -1, 0, 1, 2$ và $y = x^3 - cx$. Với $\bar{x} = 0$, điều kiện để $r = 0$ là $\sum x_i y_i = 0$. Hãy tìm $c$. Một đáp số là $c = 3.4$, với các điểm $(-2, -1.2)$, $(-1, 2.4)$, $(0, 0)$, $(1, -2.4)$, $(2, 1.2)$.
:::

::: hint exr:crr-robinson
Bên trong một bang hoặc một khu vực, có nhiều yếu tố ngoài màu da ảnh hưởng đến việc một người có biết đọc hay không. Trong trung bình của một nhóm lớn, các yếu tố khác này bù trừ nhau, và các trung bình chủ yếu giữ lại sự khác biệt giữa các vùng. Hãy nghĩ xem các vùng còn khác nhau ở điểm nào vào năm 1930, chẳng hạn trường học. Trung bình của các nhóm lớn hơn giữ lại ít độ phân tán của từng người hơn, nên chúng nằm gần một đường thẳng hơn.
:::

::: hint exr:crr-quartet
Hãy dùng cùng năm giá trị $x$ trong cả hai dãy. Khi đó các trung bình và độ lệch chuẩn của $x$ bằng nhau. Theo @prop:crr-formula, chỉ còn phải làm cho $\sum y_i$, $\sum y_i^2$ và $\sum x_i y_i$ bằng nhau: ba phương trình cho năm ẩn. Hãy cố định hai giá trị của dãy thứ hai ở chỗ bạn muốn, rồi giải tìm các giá trị còn lại.
:::
