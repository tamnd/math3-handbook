---
title: Ước lượng bằng một đường xu hướng
source: content/S14-linear-functions/09-trend-lines/04-trd-predict.md
source_hash: "a179209a"
translator: agent
reviewed_by: ""
---

Mai đo cây đậu của mình cứ hai ngày một lần. Bảng dưới đây cho chiều cao của cây theo xăng-ti-mét.

| ngày | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| chiều cao (cm) | 5 | 6 | 10 | 14 | 15 | 19 |

Vào ngày 7, khi Mai không đo, cây cao bao nhiêu? Vào ngày 14, cây sẽ cao bao nhiêu? Một đường xu hướng cho ước lượng cho cả hai câu hỏi. Trong mục này, ta dùng nó, và ta xem những ước lượng nào là đáng tin.

## Đường xu hướng của cây đậu

Nhóm bên trái, gồm các ngày 2, 4 và 6, có điểm trung bình $(4, 7)$, vì $5 + 6 + 10 = 21$. Nhóm bên phải, gồm các ngày 8, 10 và 12, có điểm trung bình $(10, 16)$, vì $14 + 15 + 19 = 48$. Hệ số góc là $\frac{16 - 7}{10 - 4} = \frac{9}{6} = \frac{3}{2}$, và đường xu hướng là $y = 7 + \frac{3}{2}(x - 4)$, tức là $y = \frac{3}{2}x + 1$. @fig:trd-plant cho thấy dữ liệu và đường thẳng.

::: figure fig:trd-plant {fig=s14-trd-plant width=0.65}
Các chiều cao của cây đậu và đường xu hướng $y = \frac{3}{2}x + 1$. Ước lượng cho ngày 7 nằm giữa các dữ liệu, còn ước lượng cho ngày 14 nằm bên phải các dữ liệu.
:::

Hệ số góc của một đường xu hướng là một [[rate|tỉ suất]], như trong Chương 2. Ở đây nó nói rằng cây lớn thêm khoảng $\frac{3}{2}$ cm mỗi ngày.

::: proposition prop:trd-rate (Hệ số góc như một tỉ suất)
Trên đường thẳng $y = mx + b$, nếu $x$ tăng thêm $h$ thì $y$ tăng thêm $mh$.
:::

::: proof
Tại $x$, đường thẳng cho $mx + b$, và tại $x + h$, nó cho $m(x + h) + b = mx + b + mh$. Hiệu là $mh$.
:::

Vậy theo đường xu hướng, cây lớn thêm khoảng $\frac{3}{2} \times 4 = 6$ cm trong 4 ngày. Mệnh đề đúng với đường thẳng, không đúng với dữ liệu: từ ngày 4 đến ngày 8, cây đã lớn thêm 8 cm.

## Bên trong và bên ngoài dữ liệu

::: example ex:trd-day7 (Một ước lượng bên trong dữ liệu)
Ước lượng chiều cao của cây vào ngày 7.

Bước 1. Đường xu hướng là $y = \frac{3}{2}x + 1$.

Bước 2. Tại $x = 7$, nó cho $\frac{3}{2} \times 7 + 1 = \frac{21}{2} + 1 = 11.5$.

Vậy vào ngày 7, cây cao khoảng 11.5 cm. Ngày 7 nằm giữa các ngày đã đo là ngày 6 và ngày 8, khi cây cao 10 cm và 14 cm. Ước lượng nằm giữa hai chiều cao này, nên nó đáng tin. Đây là [[linear-interpolation|nội suy tuyến tính]] dọc theo đường xu hướng.
:::

::: example ex:trd-day14 (Một ước lượng hơi ra ngoài dữ liệu)
Tại $x = 14$, đường xu hướng cho $\frac{3}{2} \times 14 + 1 = 22$. Vậy vào ngày 14, cây có thể cao khoảng 22 cm. Ngày 14 nằm ngoài các ngày đã đo, nên ước lượng này là một phỏng đoán: nó giả sử rằng cây giữ nguyên tốc độ lớn thêm hai ngày nữa. Trong một thời gian ngắn sau dữ liệu, điều này thường hợp lý.
:::

::: example ex:trd-day365 (Một phản ví dụ: xa bên ngoài dữ liệu)
Tại $x = 365$, đường xu hướng cho $\frac{3}{2} \times 365 + 1 = 548.5$. Một cây đậu cao hơn 5 m sau một năm là điều không thể tin được. Cây ngừng lớn, và đường thẳng không biết gì về điều đó. Một đường xu hướng mô tả dữ liệu, và nó có thể gây hiểu nhầm khi ở xa bên ngoài dữ liệu.
:::

::: pitfall pit:trd-cause (Một xu hướng không phải là một nguyên nhân)
Vào mùa hè, một thị trấn bán được nhiều kem hơn, và có nhiều người đi bơi hơn. Biểu đồ phân tán của số kem bán được và số người đi bơi mỗi ngày đi lên. Lan nói rằng kem làm cho người ta đi bơi. Nhưng cả hai đại lượng đều tăng theo độ nóng trong ngày. Một xu hướng giữa hai đại lượng cho thấy chúng đi cùng nhau, chứ không cho thấy đại lượng này là nguyên nhân của đại lượng kia.
:::

::: check chk:trd-predict
1. Dùng đường xu hướng $y = \frac{3}{2}x + 1$ để ước lượng chiều cao của cây vào ngày 9.
2. Theo đường xu hướng, cây lớn thêm bao nhiêu trong 10 ngày?
3. Một đường xu hướng cho khối lượng của một chú chó con là $w = 2t + 3$, với $w$ tính bằng ki-lô-gam và $t$ tính bằng tháng, lập từ dữ liệu của các tháng 2 đến 8. Ước lượng khối lượng lúc 5 tháng tuổi. Bạn có nên tin ước lượng cho lúc 120 tháng tuổi không? Giải thích.
4. Những thị trấn có nhiều cửa hàng hơn cũng có nhiều trường học hơn. Các cửa hàng có phải là nguyên nhân của các trường học không? Giải thích.
:::
