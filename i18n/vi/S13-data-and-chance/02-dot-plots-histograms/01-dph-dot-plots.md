---
title: Biểu đồ chấm
source: content/S13-data-and-chance/02-dot-plots-histograms/01-dph-dot-plots.md
source_hash: "2e387412"
translator: agent
reviewed_by: ""
---

Mai hỏi 24 học sinh của lớp mình: “Tháng trước bạn đã đọc bao nhiêu cuốn sách?”. Các câu trả lời là các số tự nhiên từ 0 đến 6. Bạn ấy vẽ một trục số từ 0 đến 6, và với mỗi học sinh, bạn ấy đặt một chấm phía trên câu trả lời. Khi hai học sinh đưa ra cùng một câu trả lời, chấm thứ hai được đặt lên trên chấm thứ nhất. Các chấm chồng lên nhau thành các cột, ở @fig:dph-dot.

::: figure fig:dph-dot {fig=s13-dph-dot width=0.85}
Số sách mà 24 học sinh đã đọc trong tháng trước. Bên trái: một biểu đồ chấm, mỗi học sinh một chấm. Bên phải: bảng tần số của cùng dữ liệu đó. Chiều cao của mỗi cột chấm là tần số trong bảng.
:::

## Vẽ biểu đồ chấm

::: definition def:dph-dot-plot (Biểu đồ chấm) {lean="none: the school name for a picture of numerical data with one dot for each data value above its place on a number line"}
Một **biểu đồ chấm** của dữ liệu định lượng vẽ một trục số và đặt một chấm phía trên trục cho mỗi giá trị dữ liệu, tại vị trí của giá trị đó. Các chấm của các giá trị bằng nhau xếp thành một cột, chấm này trên chấm kia, cách đều nhau.
:::

Biểu đồ chấm giữ lại mọi giá trị dữ liệu. Trong @fig:dph-dot, bạn có thể đếm 24 chấm, và bạn có thể đọc được rằng 7 học sinh đã đọc 2 cuốn sách và một học sinh đã đọc 6 cuốn sách.

::: proposition prop:dph-same (Biểu đồ chấm và bảng tần số mang cùng các thông tin)
Từ một biểu đồ chấm, ta có thể viết bảng tần số của dữ liệu, và từ bảng tần số, ta có thể vẽ biểu đồ chấm. Số chấm bằng số giá trị dữ liệu.
:::

::: proof
Trong một biểu đồ chấm, cột phía trên một giá trị có một chấm cho mỗi giá trị dữ liệu bằng giá trị đó. Vậy số chấm trong cột là tần số của giá trị đó, và ta có thể viết bảng. Theo chiều ngược lại, bảng cho tần số $f$ của mỗi giá trị, và ta vẽ một cột $f$ chấm phía trên giá trị đó. Mỗi giá trị dữ liệu cho đúng một chấm, nên số chấm bằng số giá trị dữ liệu.
:::

Vậy biểu đồ chấm và bảng tần số là hai dạng của cùng một dữ liệu. Biểu đồ chấm cho thấy dữ liệu chỉ trong một cái nhìn. Bảng thì dễ tính toán hơn.

::: example ex:dph-draw (Số bàn thắng trong các trận bóng đá)
Số bàn thắng trong 15 trận đấu là 2, 0, 3, 1, 1, 4, 2, 2, 0, 1, 2, 3, 1, 2, 7. Hãy vẽ một biểu đồ chấm.

Bước 1. Tìm giá trị nhỏ nhất và giá trị lớn nhất: 0 và 7. Vẽ một trục số từ 0 đến 7 với các bước bằng nhau.

Bước 2. Đếm mỗi giá trị: 0 bàn thắng hai lần, 1 bàn thắng bốn lần, 2 bàn thắng năm lần, 3 bàn thắng hai lần, 4 bàn thắng một lần và 7 bàn thắng một lần. Không có trận nào có 5 hoặc 6 bàn thắng.

Bước 3. Vẽ một cột chấm cho mỗi giá trị: 2, 4, 5, 2, 1, 0, 0 và 1 chấm phía trên các giá trị từ 0 đến 7.

Bước 4. Kiểm tra: $2 + 4 + 5 + 2 + 1 + 1 = 15$, bằng số trận đấu.
:::

Các chỗ trống phía trên 5 và 6 là quan trọng. Biểu đồ chấm giữ đúng tỉ lệ của trục số, nên nó cho thấy trận đấu có 7 bàn thắng nằm xa các trận khác.

::: example ex:dph-not-dot (Một phản ví dụ: biểu đồ chấm của các tên gọi)
Kim vẽ một biểu đồ chấm về màu yêu thích của lớp mình, với các màu nằm dọc theo một đường thẳng theo thứ tự đỏ, xanh lam, xanh lục, vàng. Đây là một hình vẽ các số đếm, giống như một biểu đồ cột. Nhưng nó không phải là biểu đồ chấm theo nghĩa của ta, vì thứ tự và khoảng cách trên đường thẳng không có ý nghĩa gì. Bạn ấy có thể đặt màu xanh lục lên đầu, và không có gì thay đổi. Biểu đồ chấm dành cho dữ liệu định lượng, ở đó đường thẳng là một trục số.
:::

::: pitfall pit:dph-uneven (Các cột có bước không đều)
Ben vẽ các chấm của một số cột sát nhau và của các cột khác cách xa nhau. Khi đó, một cột 4 chấm có thể trông cao hơn một cột 5 chấm. Mỗi chấm của một biểu đồ chấm phải lên cao cùng một bước, để chiều cao của các cột so sánh được như các tần số. Giấy kẻ ô sẽ giúp bạn: mỗi ô một chấm.
:::

::: check chk:dph-dot-plots
1. Hãy vẽ một biểu đồ chấm của các số 3, 5, 4, 3, 6, 3, 4, 8, 5, 3.
2. Trong @fig:dph-dot, có bao nhiêu học sinh đã đọc ít nhất 4 cuốn sách?
3. Một biểu đồ chấm có các cột 1, 3, 6, 2 và 3 chấm. Nó cho thấy bao nhiêu giá trị dữ liệu?
4. Vì sao biểu đồ chấm là một lựa chọn kém cho chiều cao của 30 học sinh được đo và làm tròn đến xăng-ti-mét?
:::
