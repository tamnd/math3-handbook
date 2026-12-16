---
title: Bài tập
source: content/S22-statistics/07-least-squares-line/exercises.md
source_hash: "3964338f"
translator: agent
reviewed_by: ""
---

::: exercise exr:lsl-from-summary {level=1}
Một số cặp có $\bar{x} = 20$, $\sigma_x = 4$, $\bar{y} = 50$, $\sigma_y = 6$ và $r = -0.6$. Hãy tìm đường thẳng bình phương tối thiểu và giá trị $y$ dự đoán với $x = 25$.
:::

::: exercise exr:lsl-residuals-small {level=1}
Với bốn điểm $(1, 3)$, $(2, 5)$, $(3, 4)$, $(4, 8)$ và đường thẳng $y = 1 + 1.5x$, hãy tìm các giá trị dự đoán, các phần dư và tổng bình phương phần dư.
:::

::: exercise exr:lsl-z {level=1}
Hai biến có $r = 0.7$. Hãy dự đoán điểm z của $y$ cho một điểm có điểm z của $x$ bằng (a) $-1.5$, (b) 2, (c) 0.
:::

::: exercise exr:lsl-share {level=1}
Với mỗi tương quan, hãy tìm phần phương sai của $y$ mà đường thẳng bình phương tối thiểu giải thích được, và độ lệch chuẩn của các phần dư tính theo phần của $\sigma_y$: (a) $r = 0.3$, (b) $r = -0.9$, (c) $r = 0.7$.
:::

::: exercise exr:lsl-extrapolate {level=1}
Một đường thẳng được khớp với cân nặng của trẻ sơ sinh từ lúc mới sinh đến 12 tháng tuổi. Những dự đoán nào là ngoại suy? (a) Cân nặng lúc 6 tháng. (b) Cân nặng lúc 3 tuổi. (c) Cân nặng lúc 2 tuần. (d) Cân nặng lúc 20 tuổi.
:::

::: exercise exr:lsl-pattern {level=1}
Hãy mô tả mỗi biểu đồ phần dư nói gì về đường thẳng. (a) Một dải quanh 0 không có hình mẫu nào. (b) Một hình chữ U: phần dư dương ở cả hai đầu, âm ở giữa. (c) Một dải rộng dần từ trái sang phải.
:::

::: exercise exr:lsl-four-points {level=2}
Hãy tìm đường thẳng bình phương tối thiểu của bốn điểm trong @exr:lsl-residuals-small và tổng bình phương phần dư của nó. Kiểm tra rằng nó nhỏ hơn tổng bình phương của đường thẳng $y = 1 + 1.5x$.
:::

::: exercise exr:lsl-five {level=2}
Với năm cặp $(2, 9)$, $(4, 7)$, $(6, 8)$, $(8, 4)$, $(10, 2)$ của @exr:crr-five, hãy tìm đường thẳng bình phương tối thiểu, các phần dư, tổng bình phương phần dư và $r^2$. Kiểm tra ba phần của @thm:lsl-residuals.
:::

::: exercise exr:lsl-check-data {level=2}
Hãy tìm đường thẳng bình phương tối thiểu của bốn cặp $(1, 4)$, $(3, 2)$, $(5, 3)$, $(7, 1)$ của @chk:crr-coefficient, với $r = -0.8$.
:::

::: exercise exr:lsl-fahrenheit {level=2}
Đường thẳng của đồ uống là $y = a + bx$ với $x$ tính bằng độ C. Hãy viết đường thẳng theo nhiệt độ $t$ tính bằng độ F, với $t = 1.8x + 32$. Tìm hệ số góc và tung độ gốc của nó với $a = -67.16$ và $b = 7.2455$.
:::

::: exercise exr:lsl-study-back {level=2}
Với năm học sinh của @ex:crr-study, hãy tìm đường thẳng bình phương tối thiểu để dự đoán số giờ từ điểm số. Dự đoán số giờ học của một học sinh được 70 điểm, và so sánh với giá trị nhận được khi giải $y = 46.5 + 4.5x$ theo $x$.
:::

::: exercise exr:lsl-slope-sums {level=2}
Chứng minh rằng hệ số góc của đường thẳng bình phương tối thiểu là $b = \frac{\frac{1}{n} \sum x_i y_i - \bar{x}\bar{y}}{\sigma_x^2}$. Dùng nó cho bốn điểm của @exr:lsl-residuals-small.
:::

::: exercise exr:lsl-add-trend {level=2}
Cho đường thẳng bình phương tối thiểu của các cặp $(x_i, y_i)$ có hệ số góc $b$. Chứng minh rằng các cặp $(x_i, y_i + k x_i)$ có đường thẳng bình phương tối thiểu với hệ số góc $b + k$.
:::

::: exercise exr:lsl-product {level=2}
Gọi $b_1$ là hệ số góc của đường thẳng để dự đoán $y$ từ $x$, và $b_2$ là hệ số góc của đường thẳng để dự đoán $x$ từ $y$, viết dưới dạng $\hat{x} = \bar{x} + b_2 (y - \bar{y})$. Chứng minh rằng $b_1 b_2 = r^2$.
:::

::: exercise exr:lsl-tests-80 {level=2}
Trong @ex:lsl-tests, đường thẳng cho bài thứ hai là $\hat{y} = 23.3 + 0.614x$, với $\bar{x} = 59.7$, $\sigma_x = 9.76$, $\bar{y} = 59.95$, $\sigma_y = 9.91$ và $r = 0.605$. Hãy dự đoán điểm bài thứ hai của một học sinh được 80 điểm ở bài thứ nhất theo hai cách: bằng đường thẳng, và bằng điểm z.
:::

::: exercise exr:lsl-median {level=3}
Với dãy 1, 2, 10, đặt $T(c) = |1 - c| + |2 - c| + |10 - c|$. Chứng minh rằng $T$ nhỏ nhất tại $c = 2$, là trung vị, và so sánh $T(2)$ với giá trị của $T$ tại trung bình.
:::

::: exercise exr:lsl-origin {level=3}
Một số đường thẳng phải đi qua gốc tọa độ, chẳng hạn đường thẳng giữa khối lượng và giá tiền khi giá mỗi kilôgam cố định. Chứng minh rằng trong các đường thẳng $y = bx$, tổng bình phương phần dư nhỏ nhất với $b = \frac{\sum x_i y_i}{\sum x_i^2}$, khi không phải mọi $x_i$ đều bằng 0.
:::

::: exercise exr:lsl-orthogonal {level=3}
Chứng minh rằng các giá trị dự đoán và các phần dư của đường thẳng bình phương tối thiểu thỏa mãn $\sum_{i=1}^{n} \hat{y}_i e_i = 0$.
:::

::: exercise exr:lsl-galton {level=4 source=galton1886}
Galton thấy rằng độ lệch của một người con đã trưởng thành so với chiều cao trung bình, tính trung bình, bằng khoảng hai phần ba độ lệch của trung bình của hai cha mẹ [@galton1886]. Giả sử trung bình của hai cha mẹ có độ lệch chuẩn $\frac{\sigma}{\sqrt{2}}$, trong đó $\sigma$ là độ lệch chuẩn của những người con (một giả thiết cho bài tập này). Hãy tìm $r$. Sau đó giải thích vì sao hiệu ứng hồi quy không làm cho những người con ít phân tán hơn cha mẹ.
:::

::: exercise exr:lsl-mean-point {level=3}
Một đường thẳng đi qua điểm trung bình và có hệ số góc $b$ khác với hệ số góc bình phương tối thiểu $b^*$. Tổng bình phương phần dư của nó lớn hơn của đường thẳng bình phương tối thiểu bao nhiêu? Hãy dùng công thức của $Q(b)$ trong chứng minh của @thm:lsl-line, và kiểm tra với đường thẳng có hệ số góc 2 trong @fig:lsl-slope.
:::

## Cùng trao đổi

1. Hãy giải thích cho một người bạn vì sao đường thẳng tốt nhất dùng bình phương của các phần dư chứ không dùng chính các phần dư. Hãy dùng hai đường thẳng có tổng các phần dư bằng 0.
2. Một trường học dạy thêm cho những học sinh có điểm thấp nhất trong một bài kiểm tra. Ở bài kiểm tra sau, tính trung bình, các em này làm tốt hơn. Điều đó có chứng minh rằng các buổi học thêm có tác dụng không? Bạn sẽ so sánh với cái gì?
3. Một nghiên cứu tìm thấy $r = 0.4$ giữa số giờ ngủ và điểm số của học sinh. Một tờ báo viết rằng “giấc ngủ giải thích 40% điểm số”. Hãy sửa câu này.
4. Dự án. Hãy lấy số liệu thật theo cặp, chẳng hạn sải tay và chiều cao của lớp bạn, hoặc một bộ số liệu trong cuốn sách miễn phí OpenIntro [@diez2019]. Hãy tìm đường thẳng bình phương tối thiểu, $r^2$ và độ lệch chuẩn của các phần dư. Vẽ biểu đồ phần dư và cho biết đường thẳng có phải là dạng đúng không.
