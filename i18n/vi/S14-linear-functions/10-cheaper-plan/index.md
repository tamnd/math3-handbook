---
title: "Phương án nào rẻ hơn? Mô hình bằng đường thẳng"
source: content/S14-linear-functions/10-cheaper-plan/index.md
source_hash: "2b20b4fd"
translator: agent
reviewed_by: ""
---

Một công ty điện thoại có hai gói cước. Gói A tốn 50 mỗi tháng và 4 cho mỗi gigabyte dữ liệu. Gói B tốn 110 mỗi tháng và 1 cho mỗi gigabyte. Gói nào rẻ hơn? Với $x$ gigabyte, gói A tốn $4x + 50$ và gói B tốn $x + 110$. @fig:mdl-opening cho thấy hai chi phí này dưới dạng các đường thẳng.

::: figure fig:mdl-opening {fig=s14-mdl-opening width=0.6}
Chi phí hằng tháng của gói A, $y = 4x + 50$, và của gói B, $y = x + 110$, với $x$ gigabyte. Hai đường thẳng cắt nhau tại $(20, 130)$. Bên trái điểm này gói A thấp hơn, và bên phải điểm này gói B thấp hơn.
:::

Câu trả lời không phải là một gói duy nhất. Với ít dữ liệu thì gói A rẻ hơn, và với nhiều dữ liệu thì gói B rẻ hơn. Hai gói có chi phí bằng nhau tại 20 gigabyte, nơi hai đường thẳng cắt nhau. Trong chương này, ta viết những câu chuyện như vậy thành các hàm số bậc nhất, so sánh chúng, và tìm giao điểm của chúng bằng các phương pháp của Chương 6 đến Chương 8.

::: note {for=teachers}
Chương này định nghĩa một mô hình tuyến tính là một hàm số bậc nhất cùng với ý nghĩa của các số của nó và các đầu vào có nghĩa. Chương chứng minh rằng tổng và hiệu của các mô hình tuyến tính là các mô hình tuyến tính. Chương cũng chứng minh rằng trong hai mô hình có tỉ suất khác nhau, mô hình có tỉ suất nhỏ hơn thấp hơn khi và chỉ khi đầu vào nằm bên phải giao điểm. Mục thứ ba định nghĩa điểm hòa vốn của một chi phí và một doanh thu, và tìm nó như nghiệm của một hệ. Mục cuối xây dựng một hóa đơn có hai tỉ suất từ hai khúc của các đường thẳng, và cho thấy các giới hạn của một mô hình. Các lỗi thường gặp là tỉ suất và giá trị ban đầu bị đổi chỗ cho nhau, một câu trả lời chỉ cho giao điểm mà không cho các khoảng, một số hòa vốn bị làm tròn xuống, và các đầu vào theo sai đơn vị.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- viết một câu chuyện có tỉ suất không đổi thành một mô hình tuyến tính, và nói hệ số góc và giá trị ban đầu của nó có nghĩa gì;
- cho biết các đầu vào mà với chúng một mô hình có nghĩa;
- quyết định phương án nào trong hai hoặc ba phương án rẻ hơn với mỗi đầu vào;
- tìm điểm hòa vốn của một chi phí và một doanh thu, và lợi nhuận với một số lượng sản phẩm nào đó;
- xây dựng một mô hình có hai tỉ suất, và giải các bài toán với nó;
- giải thích khi nào một mô hình không khớp với một câu chuyện.

## Trước khi bắt đầu

Từ Chương 1, bạn cần [[linear-function|hàm số bậc nhất]] và giá trị ban đầu của nó. Từ Chương 3, bạn cần [[slope-intercept-form|dạng hệ số góc và tung độ gốc]] $y = mx + b$, với hệ số góc là một [[rate|tỉ suất]] và [[y-intercept|tung độ gốc]]. Từ Chương 6 đến Chương 8, bạn cần giải một [[system-of-equations|hệ hai phương trình]] bằng đồ thị, bằng [[substitution-method|phương pháp thế]] hoặc bằng [[elimination-method|phương pháp cộng đại số]]. Từ S11, bạn cần một [[model|mô hình]] của một bài toán có lời văn, và cần giải một [[linear-inequality|bất phương trình bậc nhất]].
