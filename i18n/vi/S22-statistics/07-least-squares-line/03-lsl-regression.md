---
title: "Hiệu ứng hồi quy"
source: content/S22-statistics/07-least-squares-line/03-lsl-regression.md
source_hash: "7633d4e0"
translator: agent
reviewed_by: ""
---

Dạng điểm z của đường thẳng bình phương tối thiểu ẩn chứa một điều bất ngờ. Vì $-1 \le r \le 1$, điểm z dự đoán $r z_x$ không bao giờ xa 0 hơn $z_x$. Tính theo độ lệch chuẩn, giá trị dự đoán nằm gần trung bình hơn giá trị mà nó xuất phát.

## Gần trung bình hơn

::: proposition prop:lsl-regression (Dự đoán hồi quy về trung bình)
Cho các cặp có $\sigma_x > 0$, $\sigma_y > 0$ và $-1 < r < 1$. Nếu $x$ có điểm z $z_x \ne 0$, đường thẳng bình phương tối thiểu dự đoán cho $y$ điểm z $r z_x$, và $|r z_x| < |z_x|$.
:::

::: proof
Phần đầu là dạng điểm z của @sec:lsl-line. Với phần thứ hai, $|r z_x| = |r| \cdot |z_x|$, và $|r| < 1$ cùng với $|z_x| > 0$ cho $|r| \cdot |z_x| < |z_x|$.
:::

::: definition def:lsl-regression-effect (Hiệu ứng hồi quy)
**Hiệu ứng hồi quy** là sự kiện trong @prop:lsl-regression: những cặp có $x$ nằm xa trung bình của nó thì tính trung bình có $y$ gần trung bình của nó hơn, khi đo bằng độ lệch chuẩn.
:::

Hiệu ứng hồi quy cũng được gọi là hồi quy về trung bình. Nó không phải là một quy luật tự nhiên. Nó là một tính chất của mọi đám mây điểm có $|r| < 1$: các điểm phân tán quanh đường thẳng, nên một giá trị $x$ cực đoan chỉ đi cùng một giá trị $y$ cực đoan một phần.

::: example ex:lsl-tests (Hai bài kiểm tra)
Trong một lớp giả định gồm 40 học sinh, điểm của hai bài kiểm tra có các trung bình 59.7 và 60.0, các độ lệch chuẩn 9.8 và 9.9, và $r = 0.60$. @fig:lsl-regression cho thấy đám mây điểm.

8 học sinh được từ 70 điểm trở lên ở bài thứ nhất có trung bình 73.75 ở bài đó. Ở bài thứ hai, trung bình của các em là 70.25: vẫn cao hơn trung bình, nhưng ít hơn. 6 học sinh được từ 50 điểm trở xuống ở bài thứ nhất có trung bình 45.5 ở bài đó và 50.2 ở bài thứ hai. Tính trung bình, những học sinh giỏi nhất làm kém đi, còn những học sinh yếu nhất làm tốt lên.
:::

::: figure fig:lsl-regression {fig=s22-lsl-regression width=0.6}
Điểm giả định của 40 học sinh trong hai bài kiểm tra, với $r = 0.60$. Đường nét đứt tăng một độ lệch chuẩn của bài thứ hai cho mỗi độ lệch chuẩn của bài thứ nhất. Đường liền là đường thẳng bình phương tối thiểu, chỉ tăng $r = 0.60$ của mức đó. Các chấm rỗng là trung bình của những học sinh giỏi nhất và yếu nhất ở bài thứ nhất.
:::

Vì sao điều này xảy ra? Điểm một bài kiểm tra có phần do năng lực và có phần do may rủi trong ngày hôm đó. Những học sinh có điểm cao nhất ở bài thứ nhất phần lớn là học sinh giỏi, nhưng nhiều em trong số đó cũng gặp may trong ngày ấy. Ở bài thứ hai, vận may của các em là mới, và tính trung bình thì bình thường. Điều tương tự xảy ra ở đầu kia với những học sinh không may.

Đường nét đứt trong @fig:lsl-regression đi qua điểm trung bình với hệ số góc $\frac{\sigma_y}{\sigma_x}$. Nó trông như đường xu hướng tự nhiên của đám mây. Nhưng trong mỗi dải đứng của biểu đồ, trung bình của các điểm nằm trên đường liền, là đường thoải hơn.

## Galton và chiều cao của các gia đình

Francis Galton đã tìm ra hiệu ứng hồi quy năm 1886 trong chiều cao của cha mẹ và những người con đã trưởng thành của họ [@galton1886]. Tính trung bình, cha mẹ cao có con cao, nhưng các con ít xa trung bình hơn cha mẹ. Cha mẹ thấp có con thấp, nhưng ít thấp hơn. Galton đo được rằng độ lệch so với trung bình của một người con, tính trung bình, bằng khoảng hai phần ba độ lệch của trung bình của cha mẹ [@galton1886; @stigler1986]. Ông gọi hiệu ứng này là “hồi quy về sự tầm thường”, và tên gọi hồi quy vẫn gắn với đường thẳng đến nay.

::: remark rem:lsl-no-shrink
Hiệu ứng hồi quy không làm cho chiều cao của một dân tộc ngày càng giống nhau từ thế hệ này sang thế hệ sau. Trong hai bài kiểm tra, độ phân tán của bài thứ hai, 9.9, gần bằng độ phân tán của bài thứ nhất, 9.8. Hiệu ứng tác động theo cả hai chiều: 6 học sinh được từ 70 điểm trở lên ở bài thứ hai có trung bình 75.8 ở bài đó, nhưng chỉ 69.2 ở bài thứ nhất. Những học sinh cực đoan ở bài này phần lớn là những học sinh khác với những em cực đoan ở bài kia.
:::

## Ngụy biện hồi quy

::: pitfall pit:lsl-fallacy (Ngụy biện hồi quy)
Sau một kết quả cực đoan, kết quả tiếp theo thường ít cực đoan hơn, dù ta làm gì ở giữa. Quy sự thay đổi này cho một hành động được thực hiện ở giữa là một sai lầm. Sai lầm này là ngụy biện hồi quy.
:::

::: example ex:lsl-coach (Khen và chê)
Một huấn luyện viên giả định khen các cầu thủ sau những trận hay nhất của họ và chê họ sau những trận tệ nhất. Huấn luyện viên nhận thấy rằng sau khi được khen, các cầu thủ thường chơi kém đi, còn sau khi bị chê, họ thường chơi tốt lên, và kết luận rằng chê có tác dụng. Nhưng những trận hay nhất có phần do may mắn, và những trận tệ nhất cũng vậy. Theo hiệu ứng hồi quy, trận tiếp theo gần trung bình hơn trong cả hai trường hợp, dù được khen, bị chê hay không có gì.
:::

Sai lầm tương tự xuất hiện với những bệnh nhân bắt đầu điều trị khi họ thấy mệt nhất, và với những trường học được hỗ trợ sau năm học tệ nhất của họ. Nó cũng xuất hiện với những con đường được lắp camera bắn tốc độ sau một năm có nhiều tai nạn. Để tìm tác động thật của một hành động, ta so sánh với một nhóm đối chứng có cùng điểm xuất phát cực đoan nhưng không nhận hành động nào, như trong Chương 1.

::: check chk:lsl-regression
Với các học sinh của một trường lớn, điểm của hai bài kiểm tra có trung bình 60, độ lệch chuẩn 10 và tương quan $r = 0.5$ (các số giả định). (a) Hãy dự đoán điểm bài thứ hai của một học sinh được 80 ở bài thứ nhất. (b) Hãy dự đoán điểm bài thứ hai của một học sinh được 45 ở bài thứ nhất. (c) Một học sinh được 80 ở bài thứ hai. Hãy dự đoán điểm bài thứ nhất.
:::
