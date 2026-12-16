---
title: "Tương quan và nguyên nhân"
source: content/S22-statistics/06-correlation/05-crr-cause.md
source_hash: "dfe87ca7"
translator: agent
reviewed_by: ""
---

Một tương quan mạnh gợi ra một câu chuyện: “$x$ nhiều hơn làm cho $y$ nhiều hơn”. Chương 1 đã cho thấy một mối liên hệ trong một [[observational-study|nghiên cứu quan sát]] không chứng minh được quan hệ nhân quả (@pit:sty-association). Hệ số tương quan là một con số cho một mối liên hệ như vậy, và lời cảnh báo đó cũng đúng với nó. Trong mục này, ta liệt kê các cách mà một tương quan có thể xuất hiện và cho biết những thiết kế nào có thể phân biệt chúng.

## Bốn cách tạo ra một tương quan

Giả sử hai biến $x$ và $y$ có tương quan mạnh trong một bộ số liệu nào đó. Có bốn cách giải thích thường gặp, và nhiều hơn một cách có thể đúng cùng lúc.

1. $x$ tác động đến $y$. Trời nóng làm người ta khát, nên cửa hàng bán được nhiều đồ uống hơn.
2. $y$ tác động đến $x$. Nguyên nhân đi theo chiều ngược lại. Những thị trấn có nhiều cảnh sát hơn có nhiều tội phạm hơn, một phần vì những thị trấn có nhiều tội phạm thuê thêm cảnh sát.
3. Một biến thứ ba tác động đến cả hai. Một [[confounding-variable|biến gây nhiễu]] $w$ tác động đến $x$ và $y$, và $x$ và $y$ thay đổi cùng nhau dù không biến nào tác động đến biến kia.
4. Ngẫu nhiên. Trong một dãy nhỏ, một tương quan có thể xuất hiện do may rủi. Chương 10 chỉ ra cách đánh giá xem một kết quả có lớn hơn mức mà sự ngẫu nhiên có thể tạo ra hay không.

::: example ex:crr-shoes (Cỡ giày và khả năng đọc)
Ở một trường tiểu học giả định, cỡ giày và điểm đọc của 300 học sinh từ 6 đến 11 tuổi có $r = 0.7$. Bàn chân to không giúp ai đọc giỏi. Tuổi tác động đến cả hai: học sinh lớn hơn có bàn chân to hơn, và các em đã có nhiều năm đọc hơn. Trong số các học sinh cùng tuổi, tương quan gần 0.
:::

::: example ex:crr-sunburn (Đồ uống lạnh và cháy nắng)
Ở một thị trấn giả định, số đồ uống lạnh bán được và số người phải chữa cháy nắng trong các ngày hè có tương quan dương mạnh. Đồ uống lạnh không làm cháy da. Những ngày nắng nóng mang đến cả hai: nhiều người uống hơn, và nhiều người ở ngoài nắng hơn.
:::

Trong cả hai ví dụ, biến gây nhiễu dễ thấy khi ta gọi tên nó. Trong các nghiên cứu thật, nó thường bị che khuất. Những người chọn làm một việc gì đó thường khác những người không làm ở các mặt khác, như những người uống cà phê trong @ex:sty-coffee.

## Các biến tăng theo thời gian

Nhiều đại lượng tăng từ năm này sang năm khác: dân số của một thành phố, giá cả trong các cửa hàng của nó, số điện thoại của nó, số bác sĩ của nó. Hai chuỗi bất kỳ như vậy có tương quan dương mạnh theo các năm, vì thời gian là biến gây nhiễu. Tương quan của hai chuỗi theo thời gian cho biết cả hai đều đã thay đổi. Nó nói rất ít về mối liên hệ giữa chúng.

::: pitfall pit:crr-time (Hai chuỗi cùng tăng)
Biểu đồ 20 năm của hai đại lượng cùng tăng cho các điểm gần một đường thẳng đi lên, và $r$ có thể lớn hơn 0.9. Trước khi đọc một giá trị $r$ như vậy, ta hỏi xem mỗi đại lượng có tự tăng hay không. Một phép so sánh công bằng hơn dùng mức thay đổi từ năm này sang năm khác, hoặc các giá trị tính theo đầu người.
:::

## Cách tìm ra nguyên nhân

Cách chắc chắn nhất để chứng tỏ $x$ tác động đến $y$ là một [[randomized-controlled-experiment|thí nghiệm có đối chứng ngẫu nhiên hóa]] (@def:sty-rce). Sự ngẫu nhiên quyết định đơn vị nào nhận giá trị nào của $x$. Theo @prop:sty-balance, sự ngẫu nhiên cân bằng các biến gây nhiễu giữa các nhóm, cả những biến đã biết lẫn chưa biết. Vậy một khác biệt về $y$ giữa các nhóm là tác động của $x$, sai khác một phần do ngẫu nhiên.

Thường thì một thí nghiệm là không thể làm hoặc không được phép làm. Ta không thể phân công tuổi của học sinh, và ta không được phân công việc hút thuốc. Khi đó bằng chứng cho một nguyên nhân đến từ nhiều nghiên cứu quan sát gộp lại. Một nguyên nhân đáng tin hơn khi mối liên hệ mạnh và xuất hiện ở nhiều nhóm và trong nhiều nghiên cứu. Cũng có ích khi nguyên nhân xảy ra trước kết quả, khi nguyên nhân nhiều hơn cho kết quả nhiều hơn, và khi có một cơ chế giải thích nó.

::: remark rem:crr-smoking
Trong những năm 1950, các nghiên cứu về người hút thuốc và ung thư phổi tìm thấy những mối liên hệ mạnh ở nhiều nước và nhiều nhóm. Hút nhiều điếu thuốc hơn mỗi ngày đi cùng nguy cơ cao hơn, và các thí nghiệm trên động vật cho thấy một cơ chế. Chưa từng có thí nghiệm ngẫu nhiên hóa nào trên người, nhưng toàn bộ bằng chứng đã thuyết phục các nhà khoa học rằng hút thuốc gây ung thư phổi [@freedman2007].
:::

## Tương quan yếu, tác động mạnh

Chiều ngược lại cũng không đúng: một $r$ nhỏ không chứng minh rằng không có tác động.

::: pitfall pit:crr-zero (Một r nhỏ không có nghĩa là không có tác động)
Một tương quan gần 0 có thể che giấu một quan hệ mạnh đi theo một đường cong, như trong @ex:crr-parabola. Nó cũng có thể che giấu một tác động chỉ xuất hiện ở một số người. Một loại thuốc có thể giúp rất nhiều cho một bệnh nhân trong mười người và để những người khác như cũ. Khi đó tương quan giữa liều thuốc và sức khỏe của tất cả bệnh nhân là nhỏ, nhưng tác động là có thật với những người được thuốc giúp.
:::

::: example ex:crr-range (Một khoảng hẹp của x)
Một trường đại học chỉ nhận những sinh viên có điểm đầu vào cao. Trong số sinh viên của trường, điểm đầu vào và điểm năm thứ nhất có tương quan nhỏ, chẳng hạn $r = 0.2$. Điều này không cho thấy bài thi đầu vào không dự đoán được gì. Những sinh viên yếu không có trong số liệu, nên khoảng của điểm đầu vào hẹp, và một khoảng hẹp làm cho đám mây tròn lại. Trong số tất cả các thí sinh, tương quan có thể lớn hơn nhiều.
:::

::: check chk:crr-cause
Trong một khảo sát giả định về 50 thị trấn, số xe cứu hỏa và số vụ cháy trong một năm có $r = 0.85$. (a) Hãy đưa ra một cách giải thích thuộc loại thứ hai, trong đó $y$ tác động đến $x$. (b) Hãy nêu tên một biến gây nhiễu. (c) Khảo sát có cho thấy xe cứu hỏa gây ra các vụ cháy không?
:::
