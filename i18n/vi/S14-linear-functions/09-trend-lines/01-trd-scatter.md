---
title: Biểu đồ phân tán
source: content/S14-linear-functions/09-trend-lines/01-trd-scatter.md
source_hash: "94b7e5c1"
translator: agent
reviewed_by: ""
---

Một bác sĩ đo tuổi và chiều cao của nhiều trẻ em. Một cửa hàng ghi lại nhiệt độ và số đồ uống lạnh bán được mỗi ngày. Trong mỗi trường hợp, dữ liệu là các cặp số. Để thấy hai số trong một cặp đi cùng nhau như thế nào, ta vẽ mỗi cặp thành một điểm.

## Điểm cho các cặp số

::: definition def:trd-scatter (Biểu đồ phân tán) {lean="none: a drawing of a data set, with one point in a coordinate plane for each pair of values"}
Một **biểu đồ phân tán** của một tập dữ liệu gồm các cặp $(x, y)$ là một mặt phẳng tọa độ với một điểm cho mỗi cặp. Các điểm không được nối với nhau.
:::

Ở S6, một biểu đồ đoạn thẳng nối các điểm của nó theo thứ tự thời gian, như nhiệt độ ở mỗi giờ. Trong một biểu đồ phân tán, các điểm không có thứ tự, nên ta không nối chúng. Các trục của một biểu đồ phân tán thường bắt đầu từ một số khác 0, để các điểm lấp đầy hình vẽ.

Các điểm của một biểu đồ phân tán có thể cho thấy một quy luật. @fig:trd-patterns cho thấy ba quy luật. Các điểm có thể đi lên từ trái sang phải: $x$ lớn hơn đi cùng $y$ lớn hơn. Chúng có thể đi xuống: $x$ lớn hơn đi cùng $y$ nhỏ hơn. Hoặc chúng có thể không có xu hướng nào.

::: figure fig:trd-patterns {fig=s14-trd-patterns width=0.95}
Ba biểu đồ phân tán. Bên trái: các điểm đi lên, như chiều cao theo sải tay. Ở giữa: các điểm đi xuống, như giá của một chiếc xe đạp cũ theo tuổi của nó. Bên phải: các điểm không có xu hướng, như chiều cao của một học sinh theo ngày trong tháng của sinh nhật bạn ấy.
:::

::: example ex:trd-arm (Sải tay và chiều cao)
Tám học sinh ở đầu chương cho một biểu đồ phân tán đi lên: sải tay dài hơn đi cùng chiều cao lớn hơn. Quy luật này mạnh, vì các điểm nằm gần một đường thẳng. Nhưng nó không phải là một quy tắc. Học sinh có sải tay 162 cm thấp hơn học sinh có sải tay 158 cm.
:::

::: example ex:trd-line-graph (Một phản ví dụ: nối các điểm)
Bao nối tám điểm của @fig:trd-opening từ trái sang phải, và được một đường gấp khúc. Hình vẽ này gợi ý rằng chiều cao giảm đi giữa các sải tay 158 và 162. Nhưng không có học sinh nào có sải tay nằm giữa hai giá trị này, và đường gấp khúc không nói thêm điều gì mới. Một biểu đồ phân tán giữ các điểm tách rời nhau, và ta nhìn cả đám điểm.
:::

## Điểm trung bình

Trung bình cộng của một dãy số là tổng của chúng chia cho số các số, như ở S13. Với một tập dữ liệu gồm các cặp, ta lấy trung bình cộng của các số thứ nhất và trung bình cộng của các số thứ hai.

Với tám học sinh, các sải tay có tổng là 1296 và các chiều cao cũng có tổng là 1296. Cả hai trung bình cộng đều là $1296 \div 8 = 162$. Vậy điểm trung bình, tức là điểm có hai tọa độ là hai trung bình cộng, là $(162, 162)$. Nó nằm ở giữa đám điểm. Mệnh đề tiếp theo nói rằng nó luôn nằm trong phạm vi của dữ liệu.

::: proposition prop:trd-middle (Trung bình cộng nằm ở giữa)
Cho $x_1, x_2, \dots, x_n$ là các số, với giá trị nhỏ nhất $s$ và giá trị lớn nhất $t$, và gọi $p$ là trung bình cộng của chúng. Khi đó $s \le p \le t$.
:::

::: proof
Mỗi số đều ít nhất bằng $s$, nên tổng của chúng ít nhất bằng $n \times s$. Chia cho $n$: $p \ge s$. Mỗi số đều nhiều nhất bằng $t$, nên tổng của chúng nhiều nhất bằng $n \times t$, và $p \le t$.
:::

Vậy điểm trung bình $(p, q)$ nằm bên trong hình chữ nhật chứa tất cả các điểm của biểu đồ phân tán. Nó vẫn có thể là một điểm không có trong dữ liệu, như $(162, 162)$.

::: pitfall pit:trd-mean-point (Trung bình cộng của các cặp)
Lan muốn tìm điểm trung bình của $(1, 5)$, $(2, 3)$ và $(6, 4)$. Bạn ấy cộng cả sáu số, $1 + 5 + 2 + 3 + 6 + 4 = 21$, rồi chia cho 6. Nhưng các số thứ nhất và các số thứ hai có ý nghĩa khác nhau. Hãy tính riêng hai trung bình cộng: $(1 + 2 + 6) \div 3 = 3$ và $(5 + 3 + 4) \div 3 = 4$. Điểm trung bình là $(3, 4)$.
:::

::: check chk:trd-scatter
1. Các điểm $(1, 3)$, $(2, 5)$, $(4, 6)$ và $(5, 10)$ đi lên hay đi xuống? Tìm điểm trung bình của chúng.
2. Năm học sinh cho biết số giờ xem ti vi vào một ngày đi học và điểm của mình trong một bài kiểm tra theo thang điểm 10: $(0, 9)$, $(1, 9)$, $(2, 7)$, $(3, 6)$, $(4, 4)$. Mô tả quy luật, và tìm điểm trung bình.
3. Các số thứ nhất của một tập dữ liệu là 3, 5, 6 và 10. Trung bình cộng của chúng có thể bằng 11 không? Giải thích.
4. Vì sao ta không nối các điểm của một biểu đồ phân tán?
:::
