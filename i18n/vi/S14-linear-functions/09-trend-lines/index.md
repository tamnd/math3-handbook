---
title: "Đường thẳng qua dữ liệu: biểu đồ phân tán và đường xu hướng"
source: content/S14-linear-functions/09-trend-lines/index.md
source_hash: "98184dc4"
translator: agent
reviewed_by: ""
---

Tám học sinh đo sải tay và chiều cao của mình, theo xăng-ti-mét. Một người có sải tay dài hơn thì có cao hơn không? Bảng dưới đây cho dữ liệu.

| sải tay (cm) | 150 | 154 | 158 | 162 | 164 | 166 | 168 | 174 |
|---|---|---|---|---|---|---|---|---|
| chiều cao (cm) | 152 | 154 | 160 | 158 | 163 | 170 | 166 | 173 |

Mỗi học sinh cho một cặp số, nên mỗi học sinh là một điểm trong mặt phẳng tọa độ. @fig:trd-opening cho thấy tám điểm đó.

::: figure fig:trd-opening {fig=s14-trd-opening width=0.6}
Sải tay và chiều cao của tám học sinh, mỗi học sinh là một điểm. Các điểm không nằm trên một đường thẳng, nhưng chúng đi lên từ dưới bên trái tới trên bên phải, gần đường nét đứt $y = x$.
:::

Các điểm không nằm trên một đường thẳng. Dữ liệu thật hiếm khi như vậy. Nhưng chúng bám sát một đường thẳng: chiều cao xấp xỉ bằng sải tay. Trong chương này, ta vẽ một đường thẳng như vậy, tìm phương trình của nó, đo xem nó khớp tốt đến đâu, và dùng nó để ước lượng.

::: note {for=teachers}
Chương này định nghĩa biểu đồ phân tán và đường xu hướng, và chứng minh ba sự kiện về chúng. Điểm trung bình nằm giữa giá trị nhỏ nhất và giá trị lớn nhất. Đường thẳng qua các điểm trung bình của hai nhóm bằng nhau đi qua điểm trung bình của toàn bộ dữ liệu. Các sai số theo phương thẳng đứng của một đường thẳng có tổng bằng 0 khi và chỉ khi đường thẳng đi qua điểm trung bình. Mục cuối đọc hệ số góc như một tỉ suất, và phân biệt các ước lượng bên trong dữ liệu với những phỏng đoán ở xa bên ngoài dữ liệu. Các lỗi thường gặp là nối các điểm như một biểu đồ đoạn thẳng, vẽ một đường thẳng có hầu hết các điểm nằm về một phía, một sai số bị lấy nhầm dấu, và tin rằng một xu hướng cho thấy một nguyên nhân.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- vẽ một biểu đồ phân tán, và nói các điểm của nó đi lên, đi xuống hay không có xu hướng;
- tìm điểm trung bình của một tập dữ liệu;
- vẽ một đường xu hướng qua các điểm trung bình của hai nhóm, và tìm phương trình của nó;
- tính các sai số của một đường xu hướng, và đánh giá nó khớp tốt đến đâu;
- dùng một đường xu hướng để ước lượng, và nói khi nào một ước lượng không đáng tin;
- giải thích vì sao một xu hướng giữa hai đại lượng không cho thấy đại lượng này là nguyên nhân của đại lượng kia.

## Trước khi bắt đầu

Từ Chương 3 và Chương 4, bạn cần phương trình $y = mx + b$, đường thẳng qua hai điểm, và [[linear-interpolation|nội suy tuyến tính]]. Từ Chương 2, bạn cần [[slope-of-line|hệ số góc]] như một tỉ suất. Từ S13, bạn cần trung bình cộng của một dãy số: tổng của chúng chia cho số các số. Từ S9, bạn cần một [[rate|tỉ suất]] như xăng-ti-mét mỗi ngày.
