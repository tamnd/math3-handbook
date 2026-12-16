---
title: "Liên hệ trong một biểu đồ phân tán"
source: content/S22-statistics/06-correlation/01-crr-association.md
source_hash: "8f955224"
translator: agent
reviewed_by: ""
---

Trong S14, ta đã vẽ [[scatter-plot|biểu đồ phân tán]] của các cặp giá trị và kẻ một [[trend-line|đường xu hướng]] qua chúng bằng mắt. Ở đây ta mô tả bằng lời những gì một biểu đồ như vậy cho thấy. Mục sau biến lời mô tả thành một con số.

## Các cặp giá trị

Trong chương này, số liệu là $n$ cặp $(x_1, y_1), (x_2, y_2), \dots, (x_n, y_n)$. Mỗi cặp thuộc về một người, một ngày hoặc một vật. Trong @fig:crr-opening, $x_i$ là nhiệt độ cao nhất của ngày $i$ tính bằng độ C, và $y_i$ là số đồ uống lạnh bán được trong ngày đó. Dãy $x_1, \dots, x_n$ có số trung bình $\bar{x}$ và độ lệch chuẩn $\sigma_x$. Dãy $y_1, \dots, y_n$ có số trung bình $\bar{y}$ và độ lệch chuẩn $\sigma_y$.

Thứ tự của các cặp không quan trọng, nhưng cách ghép cặp thì quan trọng. Nếu ta trộn lẫn số đồ uống của các ngày, hai dãy vẫn giữ nguyên số trung bình và độ lệch chuẩn, nhưng biểu đồ thay đổi hoàn toàn. Tương quan là một tính chất của các cặp, không phải của hai dãy.

## Hướng

::: definition def:crr-direction (Liên hệ thuận và liên hệ nghịch)
Hai biến có **liên hệ thuận** khi các giá trị lớn của biến này đi cùng các giá trị lớn của biến kia, và các giá trị nhỏ đi cùng các giá trị nhỏ. Hai biến có **liên hệ nghịch** khi các giá trị lớn của biến này đi cùng các giá trị nhỏ của biến kia.
:::

Trên một biểu đồ phân tán, liên hệ thuận hiện ra thành một đám mây điểm đi lên từ trái sang phải, còn liên hệ nghịch là một đám mây đi xuống. Nhiệt độ và số đồ uống trong @fig:crr-opening có liên hệ thuận. Nhiệt độ ngoài trời và lượng khí đốt mà một ngôi nhà dùng để sưởi trong mùa đông có liên hệ nghịch: vào những ngày lạnh, ngôi nhà đốt nhiều hơn.

Định nghĩa nói về một xu hướng, không phải một quy tắc cho từng cặp. Trong @fig:crr-opening, ngày 27 độ ấm hơn ngày 26 độ, nhưng cửa hàng lại bán được ít đồ uống hơn: 120 so với 130. Liên hệ vẫn là thuận, vì phần lớn những ngày ấm hơn có doanh số cao hơn.

## Dạng và độ mạnh

Dạng của một biểu đồ là hình dạng của đám mây điểm. Nhiều đám mây đi theo một đường thẳng. Những đám mây khác đi theo một đường cong, hoặc tách thành hai nhóm, hoặc không có hình dạng nào cả. Trong chương này, ta xét những đám mây đi theo một đường thẳng, và ta hỏi chúng bám sát đường thẳng đó đến mức nào.

Độ mạnh của một liên hệ tuyến tính là mức gần của các điểm với một đường thẳng. @fig:crr-strength cho thấy bốn đám mây giả định, mỗi đám có 30 điểm. Ở hình (d), các điểm nằm trong một dải hẹp quanh một đường thẳng đi lên, và liên hệ là mạnh. Ở hình (c), dải rộng, và liên hệ yếu hơn. Hình (a) khá mạnh và là liên hệ nghịch. Hình (b) không có hướng nào cả.

::: figure fig:crr-strength {fig=s22-crr-strength width=1}
Bốn đám mây giả định gồm 30 điểm. Số dưới mỗi hình là hệ số tương quan của Mục 2. Số này càng gần 1 hoặc $-1$ thì các điểm càng nằm gần một đường thẳng.
:::

Một liên hệ mạnh cho phép ta dự đoán. Vào một ngày 30 độ, cửa hàng của @fig:crr-opening có thể chờ đợi khoảng 150 đồ uống, và con số thật sẽ không xa con số đó. Ở hình (c) của @fig:crr-strength, một dự đoán từ $x$ kém chắc chắn hơn nhiều.

::: example ex:crr-describe (Ba lời mô tả)
Hãy mô tả hướng, dạng và độ mạnh của mỗi biểu đồ.

1. Tuổi của một chiếc ô tô cũ và giá của nó. Xe càng cũ càng rẻ, và các điểm đi xuống từ trái sang phải theo một đường cong thoai thoải. Liên hệ là nghịch và khá mạnh.
2. Chiều cao và cân nặng của 30 học sinh một lớp. Học sinh cao hơn thường nặng hơn, nhưng hai học sinh cao bằng nhau có thể chênh nhau 10 kg. Liên hệ là thuận và tuyến tính, độ mạnh trung bình.
3. Ngày trong tháng mà một học sinh sinh ra và điểm một bài kiểm tra toán. Đám mây điểm không có hướng. Không có liên hệ nào.
:::

::: pitfall pit:crr-scales (Hình dáng phụ thuộc vào thang đo)
Cùng các điểm đó trông gần một đường thẳng hơn khi ta nén thang đo của $y$ hoặc kéo giãn khoảng của các trục. Hai biểu đồ của cùng một số liệu có thể cho hai ấn tượng khác nhau về độ mạnh. Đây là một lý do để đo độ mạnh bằng một con số không phụ thuộc vào cách vẽ.
:::

::: remark rem:crr-two-roles
Trong nhiều biểu đồ, một biến có thể giúp giải thích biến kia: nhiệt độ có thể giúp giải thích doanh số, nhưng không theo chiều ngược lại. Khi đó ta đặt biến giải thích theo chiều ngang. Với bản thân mối liên hệ, vai trò không quan trọng: ngày nóng đi cùng doanh số cao, và doanh số cao đi cùng ngày nóng. Hệ số tương quan của mục sau sẽ không thay đổi khi ta đổi chỗ $x$ và $y$.
:::

::: check chk:crr-association
Hãy cho biết bạn chờ đợi một liên hệ thuận, một liên hệ nghịch hay không có liên hệ. (a) Khối lượng của một bưu kiện và giá gửi nó. (b) Cỡ giày của một người lớn và số chữ cái trong tên của người đó. (c) Tốc độ của một ô tô trên một quãng đường cố định và thời gian đi hết quãng đường đó.
:::
