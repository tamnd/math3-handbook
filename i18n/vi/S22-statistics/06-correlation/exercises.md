---
title: Bài tập
source: content/S22-statistics/06-correlation/exercises.md
source_hash: "ddd50f3f"
translator: agent
reviewed_by: ""
---

::: exercise exr:crr-direction {level=1}
Hãy cho biết bạn chờ đợi một liên hệ thuận, một liên hệ nghịch hay không có liên hệ, và đường thẳng có phải là một dạng tốt không. (a) Tuổi của một cái cây và độ rộng thân cây. (b) Giá vé xe buýt và số hành khách. (c) Tuổi của một người lớn và số nhà của người đó. (d) Tuổi của một người từ 1 đến 80 tuổi và quãng đường người đó có thể chạy trong 10 phút.
:::

::: exercise exr:crr-four {level=1}
Tìm hệ số tương quan của bốn cặp $(1, 2)$, $(2, 1)$, $(3, 4)$, $(4, 3)$ bằng các điểm z.
:::

::: exercise exr:crr-five {level=1}
Năm cặp giả định là $(2, 9)$, $(4, 7)$, $(6, 8)$, $(8, 4)$, $(10, 2)$. Hãy tìm $r$ hai lần: bằng các độ lệch, và bằng công thức thứ hai của @prop:crr-formula.
:::

::: exercise exr:crr-match {level=1}
Bốn biểu đồ phân tán có các tương quan $-0.9$, 0, 0.3 và 0.99. Hãy ghép mỗi giá trị với một lời mô tả. (a) Một đám mây tròn không có hướng. (b) Các điểm gần như nằm trên một đường thẳng đi lên. (c) Một dải hẹp đi xuống từ trái sang phải. (d) Một dải rộng đi lên một chút.
:::

::: exercise exr:crr-units {level=1}
Với những người lớn của một thị trấn, chiều cao tính bằng centimét và sải tay tính bằng centimét có $r = 0.8$ (một số giả định). Tìm $r$ trong mỗi trường hợp. (a) Chiều cao tính bằng mét và sải tay tính bằng milimét. (b) Mỗi sải tay được thay bằng 200 cm trừ đi sải tay đó. (c) Sải tay nằm theo chiều ngang và chiều cao theo chiều dọc.
:::

::: exercise exr:crr-true {level=1}
Đúng hay sai? Hãy nêu lý do. (a) Nếu $r = 0$ thì không có quan hệ nào giữa $x$ và $y$. (b) Nếu mỗi giá trị $y$ được nhân đôi thì $r$ được nhân đôi. (c) Một tương quan $-0.8$ mạnh hơn một tương quan 0.6. (d) Nếu $r = 1$ thì $y_i = x_i$ với mọi $i$.
:::

::: exercise exr:crr-two-points {level=2}
Chứng minh: hai cặp $(x_1, y_1)$ và $(x_2, y_2)$ với $x_1 \ne x_2$ và $y_1 \ne y_2$ có $r = 1$ hoặc $r = -1$. Khi nào thì nó bằng 1?
:::

::: exercise exr:crr-differences {level=2}
Trong @ex:crr-study, hãy liệt kê các hiệu $z_{y,i} - z_{x,i}$ của các điểm z. Kiểm tra rằng trung bình các bình phương của chúng là $2(1 - r)$, như chứng minh của @thm:crr-range đã nói.
:::

::: exercise exr:crr-spoil {level=2}
Bốn điểm $(1, 1)$, $(2, 2)$, $(3, 3)$, $(4, 4)$ nằm trên một đường thẳng, nên $r = 1$. Thêm điểm $(5, 0)$. Tìm $r$ mới. Điều này nói gì về một điểm đơn lẻ?
:::

::: exercise exr:crr-deviations {level=2}
Chứng minh rằng $\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y}) = \sum_{i=1}^{n} (x_i - \bar{x}) \, y_i$. Dùng đẳng thức đó để đưa ra công thức thứ ba cho $r$.
:::

::: exercise exr:crr-symmetric {level=2}
Giả sử các điểm của một biểu đồ phân tán đối xứng qua đường thẳng đứng $x = \bar{x}$: với mỗi điểm $(\bar{x} + d, y)$ có một điểm $(\bar{x} - d, y)$ với cùng $y$. Chứng minh rằng $r = 0$. Ví dụ nào của @sec:crr-limits có tính chất này?
:::

::: exercise exr:crr-classes {level=2}
Ba lớp có số giờ đọc trung bình là 2, 4 và 6 và điểm trung bình là 55, 60 và 68 (các số giả định). Tìm tương quan của ba cặp trung bình. Từ đó, bạn có thể nói tương quan của từng học sinh mạnh đến mức nào không?
:::

::: exercise exr:crr-range {level=2}
Hãy dùng máy tính bỏ túi. Chỉ lấy sáu ngày của @fig:crr-opening có nhiệt độ từ 29 độ trở lên: $(29, 135)$, $(30, 160)$, $(31, 150)$, $(32, 172)$, $(33, 165)$, $(35, 190)$. Tìm $r$ và so sánh với $r = 0.966$ của cả 12 ngày. Vì sao nó nhỏ hơn?
:::

::: exercise exr:crr-confound {level=2}
Với mỗi tương quan giả định, hãy nêu tên một biến gây nhiễu và giải thích nó có thể gây ra tương quan đó như thế nào. (a) Giữa các thị trấn của một nước, số nhà thờ và số vụ phạm tội. (b) Ở trẻ em, cỡ bàn tay và điểm một bài kiểm tra chính tả. (c) Giữa các ngày trong một năm, số ô bán được và số vụ tai nạn giao thông.
:::

::: exercise exr:crr-mean-point {level=3}
Thêm một cặp mới tại điểm trung bình $(\bar{x}, \bar{y})$ vào một dãy gồm $n$ cặp. Chứng minh rằng $r$ không thay đổi. Kiểm tra điều đó với @ex:crr-study.
:::

::: exercise exr:crr-sum-list {level=3}
Cho hai dãy $x$ và $y$ có cùng độ lệch chuẩn $\sigma > 0$ và có tương quan $r > -1$. Đặt $s_i = x_i + y_i$. Chứng minh rằng tương quan của các cặp $(x_i, s_i)$ là $\sqrt{\frac{1 + r}{2}}$.
:::

::: exercise exr:crr-cauchy {level=3}
Cho $a_1, \dots, a_n$ và $b_1, \dots, b_n$ là các dãy có trung bình 0, và không phải mọi số hạng đều bằng 0. Dùng @thm:crr-range để chứng minh rằng
$$ \left( \sum_{i=1}^{n} a_i b_i \right)^2 \le \sum_{i=1}^{n} a_i^2 \cdot \sum_{i=1}^{n} b_i^2 . $$
:::

::: exercise exr:crr-zero-cases {level=3}
Hãy tìm năm cặp có $r = 0$ sao cho các điểm của chúng đều nằm trên một đường cong không phải là đường nằm ngang, và không đối xứng qua một đường thẳng đứng nào.
:::

::: exercise exr:crr-robinson {level=4 source=robinson1950}
Trong số liệu điều tra dân số của @ex:crr-robinson, Robinson cũng tìm tương quan giữa việc là người da đen và việc không biết đọc. Nó bằng 0.203 với từng người, 0.773 với 48 bang và 0.946 với 9 khu vực điều tra dân số [@robinson1950]. Hãy giải thích vì sao tương quan tăng khi các nhóm lớn hơn. Hãy dùng ý rằng một trung bình che đi độ phân tán bên trong nhóm của nó.
:::

::: exercise exr:crr-quartet {level=4 source=anscombe1973}
Theo tinh thần của Anscombe [@anscombe1973], hãy lập hai dãy gồm năm cặp có cùng các trung bình, cùng các độ lệch chuẩn và cùng $r$. Biểu đồ của chúng phải trông khác nhau: một cái là đám mây quanh một đường thẳng, cái kia là một đường cong hoặc có một điểm nằm xa. Hãy kiểm tra mọi con số.
:::

## Cùng trao đổi

1. Hãy giải thích cho một người bạn vì sao tương quan giữa ngày nóng và đồ uống lạnh không thay đổi khi cửa hàng đếm đồ uống theo trăm. Hãy dùng các điểm z, không dùng công thức.
2. Một tờ báo viết: “Trẻ em ăn sáng học tốt hơn ở trường, vì vậy các trường nên phục vụ bữa sáng.” Những cách giải thích nào của @sec:crr-cause có thể giải thích số liệu này? Nghiên cứu nào sẽ trả lời dứt khoát câu hỏi?
3. Vì sao Anscombe đặt tên bài báo của ông là “Graphs in statistical analysis” mà không phải “Correlation”? Hãy thảo luận những gì một biểu đồ cho thấy mà một con số không thể cho thấy.
4. Dự án. Hãy tìm số liệu thật theo cặp, chẳng hạn chiều cao và sải tay của lớp bạn, hoặc hai biến của một bộ số liệu trong cuốn sách miễn phí OpenIntro [@diez2019]. Vẽ biểu đồ phân tán, tính $r$ và tìm các điểm có ảnh hưởng. Viết ra những gì $r$ cho biết và những gì nó không cho biết.
