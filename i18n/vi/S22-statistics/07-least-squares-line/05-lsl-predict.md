---
title: "Dự đoán"
source: content/S22-statistics/07-least-squares-line/05-lsl-predict.md
source_hash: "d0ac86a7"
translator: agent
reviewed_by: ""
---

Đường thẳng bình phương tối thiểu được xây dựng để dự đoán $y$ từ $x$. Trong mục này, ta nói cách dùng nó cho tốt: bên trong khoảng của số liệu, cho các trung bình hơn là cho từng trường hợp riêng, và theo đúng chiều.

## Dự đoán bên trong số liệu

Để dự đoán $y$ ứng với một giá trị mới của $x$, ta thay $x$ vào đường thẳng: $\hat{y} = a + bx$. Dự đoán là một trung bình, không phải một lời hứa. Với một ngày 30 độ, đường thẳng của đồ uống dự đoán 150 đồ uống. Vào những ngày có trong số liệu, doanh số thực tế lệch khỏi đường thẳng khoảng $\sigma_e = 7.2$ đồ uống trong một trường hợp điển hình. Vậy chủ cửa hàng có thể chờ đợi khoảng 150 đồ uống, xê dịch khoảng 7.

Đường thẳng mô tả số liệu mà nó được lập từ đó. Một đường thẳng lập từ một cửa hàng, một trường học hay một năm có thể không đúng với nơi khác hay năm khác. Chủ cửa hàng có thể dùng đường thẳng cho chính cửa hàng đó vào mùa hè năm sau. Nó nói rất ít về một cửa hàng ở thị trấn khác.

## Bên ngoài số liệu

::: definition def:lsl-extrapolation (Ngoại suy)
Một phép **ngoại suy** là một dự đoán bằng đường thẳng cho một giá trị $x$ nằm ngoài khoảng các giá trị $x$ của số liệu.
:::

Số liệu không nói gì về dạng của quan hệ bên ngoài khoảng của nó. Một đường thẳng khớp tốt từ 22 đến 35 độ có thể cong đi, dừng lại hoặc đổi chiều ở những nhiệt độ khác.

::: example ex:lsl-cold (Một ngày lạnh)
Đường thẳng của đồ uống là $y = -67.2 + 7.25x$. Với một ngày 0 độ, nó dự đoán $-67$ đồ uống, điều không thể có. Với 45 độ, nó dự đoán 259 đồ uống, nhưng vào một ngày như vậy cửa hàng có thể hết hàng hoặc đóng cửa. @fig:lsl-extrapolate cho thấy đường thẳng bên trong và bên ngoài số liệu.
:::

::: figure fig:lsl-extrapolate {fig=s22-lsl-extrapolate width=0.6}
Đường thẳng của đồ uống, vẽ liền từ 22 đến 35 độ, nơi có số liệu, và vẽ nét đứt ở bên ngoài. Tại 0 độ, nó dự đoán $-67$ đồ uống.
:::

::: pitfall pit:lsl-time (Đường thẳng theo thời gian)
Một đường thẳng đi qua chiều cao của một đứa trẻ từ 2 đến 10 tuổi tăng khoảng 6 cm mỗi năm. Nó dự đoán hơn 3 mét ở tuổi 40. Xu hướng theo thời gian là một nguồn thường gặp của các lỗi ngoại suy, vì sự tăng trưởng chậm lại, giá cả tăng vọt và thói quen thay đổi.
:::

## Đường thẳng thứ hai

Cho đến giờ, ta dự đoán $y$ từ $x$. Để dự đoán $x$ từ $y$, ta đổi vai trò. Tương quan không thay đổi (@prop:crr-swap), nên theo @thm:lsl-line, đường thẳng tốt nhất để dự đoán $x$ là
$$ \hat{x} = \bar{x} + r \frac{\sigma_x}{\sigma_y} (y - \bar{y}) . $$
Nó cũng đi qua điểm trung bình. Nhưng nó là một đường thẳng khác, vì nó làm cho các phần dư theo chiều ngang nhỏ, chứ không phải các phần dư theo chiều dọc.

::: proposition prop:lsl-two-lines (Hai đường thẳng)
Cho $0 < |r| < 1$. Trong mặt phẳng với $x$ theo chiều ngang và $y$ theo chiều dọc, đường thẳng để dự đoán $y$ từ $x$ có hệ số góc $r \frac{\sigma_y}{\sigma_x}$, và đường thẳng để dự đoán $x$ từ $y$ có hệ số góc $\frac{1}{r} \frac{\sigma_y}{\sigma_x}$. Hai đường thẳng cắt nhau tại điểm trung bình và không có điểm chung nào khác.
:::

::: proof
Hệ số góc thứ nhất là @thm:lsl-line. Với đường thẳng thứ hai, giải $x = \bar{x} + r \frac{\sigma_x}{\sigma_y}(y - \bar{y})$ theo $y$: $y = \bar{y} + \frac{1}{r} \frac{\sigma_y}{\sigma_x} (x - \bar{x})$. Cả hai đường thẳng đều đi qua $(\bar{x}, \bar{y})$. Thương của hai hệ số góc là $r^2 \ne 1$, nên hai hệ số góc khác nhau, và hai đường thẳng có hệ số góc khác nhau chỉ cắt nhau tại một điểm.
:::

@fig:lsl-two-lines cho thấy hai đường thẳng cho các bài kiểm tra của @ex:lsl-tests.

::: figure fig:lsl-two-lines {fig=s22-lsl-two-lines width=0.6}
Hai bài kiểm tra của @ex:lsl-tests. Đường liền dự đoán bài thứ hai từ bài thứ nhất, với hệ số góc 0.61. Đường nét đứt dự đoán bài thứ nhất từ bài thứ hai; trong biểu đồ này, nó có hệ số góc 1.68. Chúng cắt nhau tại điểm trung bình.
:::

::: example ex:lsl-backwards (Dự đoán bài thứ nhất)
Với hai bài kiểm tra, đường thẳng cho bài thứ hai là $\hat{y} = 23.3 + 0.614x$, và đường thẳng cho bài thứ nhất là $\hat{x} = 24.0 + 0.596y$. Một học sinh được 70 điểm ở bài thứ hai. Đường thẳng thứ hai dự đoán $24.0 + 0.596 \cdot 70 = 65.7$ điểm ở bài thứ nhất. Nếu thay vào đó ta giải đường thẳng thứ nhất theo $x$, ta được $\frac{70 - 23.3}{0.614} = 76.1$, một kết quả bỏ qua hiệu ứng hồi quy.
:::

::: pitfall pit:lsl-invert (Đừng giải ngược đường thẳng)
Đường thẳng để dự đoán $y$ từ $x$ không dự đoán được $x$ từ $y$. Giải nó theo $x$ là dùng đường thẳng thoải theo sai chiều, và dự đoán rơi quá xa trung bình của $x$. Hãy dùng đường thẳng thứ hai.
:::

## Một điểm có thể làm dịch chuyển đường thẳng

Đường thẳng bình phương tối thiểu dùng cùng các tổng như $r$, nên những điểm nằm xa của @sec:crr-limits cũng làm dịch chuyển đường thẳng. Ở bộ IV của @fig:crr-anscombe, một điểm quyết định toàn bộ hệ số góc. Một điểm nằm xa $\bar{x}$ kéo đường thẳng mạnh nhất, vì nó có một cánh tay đòn dài: thay đổi $y$ của nó một lượng $d$ làm hệ số góc thay đổi $\frac{d (x_i - \bar{x})}{n\sigma_x^2}$. Hãy báo cáo đường thẳng khi có và khi không có một điểm như vậy.

::: remark rem:lsl-more
Các nghiên cứu thật thường dùng nhiều biến giải thích, chẳng hạn nhiệt độ và ngày trong tuần cho đồ uống. Ý tưởng bình phương tối thiểu vẫn như vậy, và A1 giải nó bằng ma trận. S22 chỉ dùng một biến giải thích.
:::

::: check chk:lsl-predict
Đường thẳng của đồ uống là $y = -67.2 + 7.25x$, lập từ những ngày có nhiệt độ từ 22 đến 35 độ. (a) Hãy dự đoán doanh số với 26 độ. (b) Một dự đoán cho 15 độ có an toàn không? Vì sao? (c) Chủ cửa hàng muốn biết nhiệt độ nào đi cùng 180 đồ uống. Chủ cửa hàng nên dùng đường thẳng nào?
:::
