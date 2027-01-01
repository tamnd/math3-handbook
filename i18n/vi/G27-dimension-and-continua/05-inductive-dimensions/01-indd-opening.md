---
title: "Biên nhỏ"
source: content/G27-dimension-and-continua/05-inductive-dimensions/01-indd-opening.md
source_hash: "aa1cec50"
translator: agent
reviewed_by: ""
---

Một điểm trên một đường cong bị hai điểm cắt rời khỏi phần còn lại, còn một điểm của mặt phẳng bị một đường tròn cắt rời. Mục này biến nhận xét đó thành một phép thử về chiều.

## Ý tưởng của Poincaré

Năm 1912, Poincaré viết rằng một đường thẳng bị cắt bởi các điểm, một mặt bị cắt bởi các đường, và không gian bị cắt bởi các mặt, và thứ tự của các nhát cắt này cho ta số chiều [@hurewicz1941, Chapter I, §1]. Ông không đưa ra một định nghĩa chính xác. Brouwer đưa ra một định nghĩa như vậy vào năm 1913 [@brouwer1913]. Năm 1922, Menger và Urysohn tìm lại cùng ý tưởng đó, độc lập với nhau, và xây dựng một lý thuyết trên nó [@hurewicz1941, Chapter I, §1].

Định nghĩa của họ xét biên của các lân cận nhỏ (@fig:indd-opening).

1. Trên một đường cong, một cung mở nhỏ quanh một điểm $x$ có biên gồm hai điểm.
2. Trong mặt phẳng, một đĩa mở nhỏ quanh $x$ có biên là một đường tròn.
3. Trong không gian, một hình cầu mở nhỏ có biên là một mặt cầu.

Một tập hữu hạn điểm nên có chiều $0$, một đường tròn có chiều $1$, một mặt cầu có chiều $2$. Vậy chiều tại $x$ không quá $n$ khi $x$ có những lân cận nhỏ tùy ý mà biên của chúng có chiều không quá $n - 1$. Phép đệ quy bắt đầu với tập rỗng, tập này được gán chiều $-1$.

## Các điểm hữu tỉ của mặt phẳng

Phép thử này cho một điều bất ngờ ngay lập tức. Cho $\mathbb{Q}^2$ là tập các điểm của mặt phẳng có cả hai tọa độ hữu tỉ. Tập này trù mật trong mặt phẳng, nên ta có thể chờ đợi chiều $2$, hoặc chiều $1$ vì nó có nhiều lỗ hổng.

Lấy một điểm $(a, b) \in \mathbb{Q}^2$ và $\varepsilon > 0$. Chọn các số vô tỉ $s, s', t, t'$ với $a - \varepsilon < s < a < s' < a + \varepsilon$ và $b - \varepsilon < t < b < t' < b + \varepsilon$. Cho $U$ là tập các điểm của $\mathbb{Q}^2$ nằm trong hình vuông mở $(s, s') \times (t, t')$. Biên của nó trong $\mathbb{Q}^2$ nằm trên bốn cạnh của hình vuông. Mỗi điểm của một cạnh có một tọa độ vô tỉ, nên nó không thuộc $\mathbb{Q}^2$. Vậy $U$ có biên rỗng, và phép thử cho chiều $0$.

Cùng lập luận ấy áp dụng được cho tập các điểm có cả hai tọa độ vô tỉ, với các hình vuông có các đỉnh với tọa độ hữu tỉ. Vậy mặt phẳng là hợp của hai mảnh có chiều $0$ và tập các điểm có đúng một tọa độ hữu tỉ. Một bài tập ở cuối chương chỉ ra rằng mảnh thứ ba cũng có chiều $0$ (@exr:indd-exactly-one). Mặt phẳng không phải là hợp của hai mảnh như vậy, nhưng chứng minh điều này cần các công cụ của một chương sau.

::: check chk:indd-opening
1. Tìm biên của khoảng $(a, b)$ trong $\mathbb{R}$, và biên của $(a, b) \cap \mathbb{Q}$ trong $\mathbb{Q}$ khi $a$ và $b$ vô tỉ.
2. Tìm một tập con khác rỗng của $\mathbb{Q}$, khác $\mathbb{Q}$, vừa mở vừa đóng trong $\mathbb{Q}$.
3. Vì sao một cạnh của hình vuông $(s, s') \times (t, t')$ ở trên không chứa điểm nào của $\mathbb{Q}^2$?
:::
