---
title: "Những gì r không nhìn thấy"
source: content/S22-statistics/06-correlation/04-crr-limits.md
source_hash: "dee9f2b7"
translator: agent
reviewed_by: ""
---

Hệ số tương quan là một con số cho cả một đám mây điểm. Một con số không thể mô tả mọi đám mây. Trong mục này, ta xét bốn loại số liệu mà ở đó riêng $r$ gây hiểu lầm: đường cong, những đám mây có hình dạng khác nhau nhưng cùng $r$, những điểm nằm xa, và trung bình của các nhóm.

## Chỉ đường thẳng

Tương quan đo mức gần với một đường thẳng. Một quan hệ mạnh đi theo một đường cong có thể có $r$ nhỏ, thậm chí $r = 0$.

::: example ex:crr-parabola (Các điểm trên một parabol)
Lấy năm điểm $(x, x^2)$ với $x = -2, -1, 0, 1, 2$, như trong @fig:crr-parabola. Mỗi $y$ được xác định bởi $x$ của nó. Nhưng $\bar{x} = 0$ và $\bar{y} = \frac{4 + 1 + 0 + 1 + 4}{5} = 2$, và tổng các tích độ lệch là
$$ \sum_{i=1}^{5} (x_i - 0)(y_i - 2) = (-2)(2) + (-1)(-1) + 0 \cdot (-2) + 1 \cdot (-1) + 2 \cdot 2 = 0 . $$
Theo @prop:crr-formula, $r = 0$. Các điểm bên trái đi xuống và các điểm bên phải đi lên. Các tích của chúng triệt tiêu nhau.
:::

::: figure fig:crr-parabola {fig=s22-crr-parabola width=0.45}
Năm điểm trên parabol $y = x^2$. Giá trị của $y$ được xác định bởi $x$, nhưng $r = 0$.
:::

Vậy $r = 0$ có nghĩa là “không có liên hệ tuyến tính”. Nó không có nghĩa là “không có quan hệ”. Trước khi tính $r$, ta nhìn biểu đồ và kiểm tra rằng đám mây đi theo một đường thẳng.

## Cùng r, khác đám mây

Năm 1973, nhà thống kê Frank Anscombe đã tạo ra bốn bộ số liệu nhỏ để cho thấy vì sao phải vẽ biểu đồ trước [@anscombe1973]. Mỗi bộ có 11 cặp. Cả bốn bộ đều có $\bar{x} = 9$, $\bar{y} = 7.50$, $\sigma_x = 3.16$, $\sigma_y = 1.94$ và $r = 0.816$, chính xác đến ba chữ số. Ngay cả đường xu hướng của Chương 7, $y = 3 + 0.5x$, cũng giống nhau. @fig:crr-anscombe cho thấy bốn biểu đồ.

::: figure fig:crr-anscombe {fig=s22-crr-anscombe width=1}
Bốn bộ số liệu của Anscombe [@anscombe1973], mỗi bộ có $r = 0.816$ và cùng đường thẳng $y = 3 + 0.5x$. Chỉ bộ I trông giống một đám mây quanh một đường thẳng.
:::

Bộ I là một đám mây quanh một đường thẳng, và $r$ mô tả nó tốt. Bộ II nằm trên một đường cong trơn, và đường thẳng là dạng sai. Ở bộ III, mười điểm nằm trên một đường thẳng với tương quan gần 1, và một điểm nằm cao hơn hẳn đường đó. Ở bộ IV, mười điểm có cùng $x$, nên chúng không nói gì về mối liên hệ giữa $x$ và $y$. Giá trị $r = 0.816$ đến từ một điểm nằm xa. Bốn giá trị của $r$ bằng nhau, nhưng chỉ các biểu đồ mới cho thấy số liệu nói gì.

## Một điểm nằm xa

Trong S13, một [[outlier|giá trị ngoại lai]] là một giá trị nằm xa các giá trị khác của một dãy. Trong một biểu đồ phân tán, một điểm có thể nằm xa đám mây dù mỗi giá trị trong hai giá trị của nó đều bình thường.

::: example ex:crr-hot-day (Một ngày bán được ít)
Thêm ngày thứ 13 vào số liệu đồ uống: một ngày 34 độ mà cửa hàng chỉ bán được 60 đồ uống, có lẽ vì con đường bị chặn. Nhiệt độ 34 nằm trong khoảng của các ngày khác, nhưng 60 nhỏ hơn nhiều so với số nhỏ nhất của các ngày khác là 95. Điểm này nằm thấp hơn hẳn đám mây. Với 100 đồ uống, cả hai giá trị sẽ nằm trong khoảng của các ngày khác, mà điểm vẫn nằm thấp hơn hẳn đám mây. Tương quan giảm từ 0.966 xuống 0.469, như trong @fig:crr-outlier.
:::

::: figure fig:crr-outlier {fig=s22-crr-outlier width=1}
(a) 12 ngày của @fig:crr-opening. (b) Cũng các ngày đó và ngày thứ 13 với 34 độ và 60 đồ uống. Một điểm làm $r$ giảm từ 0.97 xuống 0.47.
:::

::: definition def:crr-influential (Điểm có ảnh hưởng)
Một điểm của biểu đồ phân tán là một **điểm có ảnh hưởng** khi việc bỏ nó đi làm tương quan, hoặc đường xu hướng, thay đổi nhiều.
:::

Những điểm nằm xa cũng có thể làm tăng $r$. Nếu ngày thứ 13 là một ngày 45 độ với 260 đồ uống, nó nằm xa về bên phải, nhưng nằm trên đường thẳng của các ngày khác. Khi đó $r$ tăng từ 0.966 lên 0.986. Ở bộ IV của @fig:crr-anscombe, một điểm nằm xa duy nhất tạo ra toàn bộ tương quan.

Một điểm nằm xa $\bar{x}$ và xa $\bar{y}$ cho một tích điểm z lớn, nên nó có ảnh hưởng lớn đến $r$. Việc xử lý một điểm có ảnh hưởng tùy thuộc vào nguyên nhân của nó. Một số liệu ghi sai thì được sửa. Một ngày có thật nhưng khác thường thì ở lại trong số liệu, và ta báo cáo $r$ khi có nó và khi không có nó.

::: pitfall pit:crr-remove (Bỏ điểm để làm đẹp r)
Ta dễ muốn bỏ đi những điểm làm hỏng một tương quan mạnh. Làm vậy là không trung thực. Nếu một điểm bị bỏ đi, báo cáo phải nói ra và nêu lý do. Một tương quan phụ thuộc vào một hai điểm là bằng chứng yếu.
:::

## Trung bình của các nhóm

Số liệu thường có dạng trung bình: một trung bình cho mỗi trường, mỗi thành phố hoặc mỗi quốc gia. Tương quan của những trung bình như vậy có thể khác xa tương quan của từng người trong các nhóm.

::: definition def:crr-ecological (Tương quan sinh thái)
Một **tương quan sinh thái** là hệ số tương quan của các trung bình nhóm, chẳng hạn một cặp trung bình cho mỗi trường hoặc mỗi vùng, thay cho một cặp cho mỗi người.
:::

::: example ex:crr-schools (Đọc sách và vốn từ)
Trong một khảo sát giả định, 8 học sinh ở mỗi trường trong 4 trường cho biết số giờ các em đọc sách mỗi tuần và điểm của các em trong một bài kiểm tra vốn từ. @fig:crr-ecological (a) cho thấy 32 học sinh, với $r = 0.59$. Bốn trung bình của các trường là $(2.6, 43.8)$, $(5.4, 57.0)$, $(7.8, 60.0)$ và $(9.1, 63.0)$, làm tròn đến một chữ số thập phân. Chúng có $r = 0.96$, như trong hình (b).
:::

::: figure fig:crr-ecological {fig=s22-crr-ecological width=1}
Số giờ đọc sách và điểm vốn từ giả định. (a) 32 học sinh của bốn trường, với $r = 0.59$. (b) Bốn trung bình của các trường, với $r = 0.96$. Mỗi trường có ký hiệu riêng.
:::

Các trung bình che đi độ phân tán bên trong mỗi trường. Mỗi trung bình nằm gần giữa nhóm của nó, nên bốn điểm nằm gần một đường thẳng hơn so với 32 học sinh. Một tương quan sinh thái thường mạnh hơn tương quan của từng người. Nó thậm chí có thể có dấu ngược lại.

::: example ex:crr-robinson (Sinh ra ở nước ngoài và không biết đọc)
Năm 1950, nhà xã hội học William Robinson đã dùng cuộc điều tra dân số năm 1930 của Hoa Kỳ [@robinson1950]. Với mỗi người, ông biết người đó có sinh ra ở nước ngoài không và có biết đọc không. Với từng người, tương quan giữa “sinh ra ở nước ngoài” và “không biết đọc” là 0.118: những người sinh ra ở nước ngoài không biết đọc thường hơn một chút. Với 48 bang, tương quan giữa phần trăm người sinh ra ở nước ngoài và phần trăm người không biết đọc là $-0.526$. Những bang có nhiều người sinh ra ở nước ngoài có ít người không biết đọc hơn.
:::

Dấu đổi ngược vì những người sinh ra ở nước ngoài thường sống ở những bang có trường học tốt, nơi ít người sinh ra tại đó không biết đọc. Các trung bình của bang nói điều gì đó về các bang, không phải về từng người. Sai lầm khi đọc một tương quan của các nhóm như một tương quan của từng người được gọi là ngụy biện sinh thái.

::: remark rem:crr-ecological-use
Bản thân các tương quan sinh thái không sai. Một nhà quy hoạch đô thị có thể quan tâm đến các quận, không phải từng người. Cái sai chỉ nằm ở bước nhảy từ các nhóm sang từng người.
:::

::: check chk:crr-limits
Với mỗi bộ số liệu, hãy cho biết $r$ có phải là một bản tóm tắt tốt không, và vì sao. (a) Tuổi và chiều cao của 200 người từ 2 đến 60 tuổi. (b) Nhiệt độ và số đồ uống trong 30 ngày hè, với một ngày cửa hàng đóng cửa và không bán được gì. (c) Thu nhập trung bình và số năm đi học trung bình ở 20 quốc gia, được dùng để nói thêm một năm đi học làm tăng thu nhập của một người bao nhiêu.
:::
