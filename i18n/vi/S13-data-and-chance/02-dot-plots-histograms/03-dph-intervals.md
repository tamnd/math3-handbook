---
title: Ghép nhóm dữ liệu
source: content/S13-data-and-chance/02-dot-plots-histograms/03-dph-intervals.md
source_hash: "f0a49801"
translator: agent
reviewed_by: ""
---

30 chiều cao của lớp Leo đi từ 136 cm đến 171 cm, và hầu như mỗi chiều cao một khác. Một biểu đồ chấm của chúng dài và dẹt, với các cột một hoặc hai chấm. Để thấy được hình dạng, Leo cắt trục số thành các đoạn dài bằng nhau, mỗi đoạn 5 cm, và đếm các chiều cao trong mỗi đoạn. @fig:dph-intervals cho thấy các chấm và các vết cắt.

::: figure fig:dph-intervals {fig=s13-dph-intervals width=1}
30 chiều cao dưới dạng biểu đồ chấm, được cắt thành các khoảng 5 cm. Số phía trên mỗi khoảng là số đếm của khoảng đó. Một chiều cao nằm ngay trên vết cắt, như 150 cm, được xếp vào khoảng bên phải của nó.
:::

## Khoảng nhóm

::: definition def:dph-interval (Khoảng nhóm và bảng tần số ghép nhóm) {lean="none: the school names for a half-open interval of values used to group numerical data and for the table of the counts in such intervals"}
Một **khoảng nhóm** là một phần của trục số đi từ một giá trị $a$ đến một giá trị $b$, chứa $a$ và không chứa $b$. Ta viết nó là “từ $a$ đến dưới $b$”. Độ rộng của khoảng là $b - a$. Một **bảng tần số ghép nhóm** liệt kê các khoảng nhóm nối tiếp nhau, và với mỗi khoảng, số giá trị dữ liệu nằm trong nó.
:::

Vì sao lại là “dưới $b$”? Chiều cao 150 cm phải được xếp vào một khoảng, không phải hai khoảng. Với quy tắc “đầu mút trái thuộc khoảng, đầu mút phải không thuộc khoảng”, 150 được xếp vào khoảng từ 150 đến dưới 155, và không vào khoảng từ 145 đến dưới 150.

::: proposition prop:dph-one (Mỗi giá trị rơi vào đúng một khoảng)
Lấy các khoảng nhóm độ rộng $w$ bắt đầu từ $a$: từ $a$ đến dưới $a + w$, từ $a + w$ đến dưới $a + 2w$, và cứ thế, đến khoảng kết thúc tại $a + K \times w$. Mỗi giá trị $v$ với $a \leq v < a + K \times w$ nằm trong đúng một khoảng trong các khoảng này.
:::

::: proof
Khoảng số $k$, đếm từ 0, đi từ $a + k \times w$ đến dưới $a + (k + 1) \times w$. Giá trị $v$ nằm trong khoảng đó khi và chỉ khi $k \times w \leq v - a < (k + 1) \times w$, tức là khi $k \leq \dfrac{v - a}{w} < k + 1$. Với một số nằm giữa 0 và $K$, có đúng một số tự nhiên $k$ có tính chất này: phần nguyên của $\dfrac{v - a}{w}$. Vậy $v$ nằm trong đúng một khoảng.
:::

Vậy, như ở Chương 1, các tần số của một bảng tần số ghép nhóm cộng lại bằng số giá trị dữ liệu, khi các khoảng phủ hết dữ liệu.

Chứng minh trên cũng cho một cách nhanh để tìm khoảng của một giá trị. Với $v = 157$, $a = 135$ và $w = 5$: $\dfrac{157 - 135}{5} = 4.4$, nên $k = 4$, và 157 nằm trong khoảng từ $135 + 20 = 155$ đến dưới 160.

::: example ex:dph-table (Bảng tần số ghép nhóm của Leo)
Hãy lập một bảng tần số ghép nhóm của 30 chiều cao với các khoảng 5 cm.

Bước 1. Chiều cao nhỏ nhất là 136 và lớn nhất là 171. Bắt đầu từ 135 và kết thúc tại 175, để các khoảng bắt đầu tại các bội của 5 và phủ hết dữ liệu.

Bước 2. Đếm các chiều cao trong mỗi khoảng, từ @fig:dph-intervals. Từ 135 đến dưới 140: 2. Từ 140 đến dưới 145: 3. Sau đó là 7, 8, 4, 3, 2 và 1.

Bước 3. Kiểm tra: $2 + 3 + 7 + 8 + 4 + 3 + 2 + 1 = 30$.
:::

Một bảng ghép nhóm làm mất một số thông tin. Từ bảng, ta biết rằng 8 học sinh cao từ 150 đến dưới 155 cm, nhưng ta không còn biết chiều cao chính xác của các bạn ấy. Đổi lại, ta thấy được hình dạng.

::: example ex:dph-bad-intervals (Một phản ví dụ: các khoảng chồng lên nhau)
Sam dùng các khoảng 135 đến 140, 140 đến 145, 145 đến 150, và cứ thế, và bạn ấy xếp mỗi chiều cao nằm trên vết cắt vào cả hai khoảng. Sáu chiều cao nằm trên vết cắt: 145, 150, 150, 155, 160 và 165. Bảng của bạn ấy đếm mỗi chiều cao đó hai lần và có tổng là 36, chứ không phải 30. Đây không phải là các khoảng nhóm theo nghĩa của ta, vì 150 thuộc hai khoảng. Quy tắc “từ $a$ đến dưới $b$” ngăn điều này.
:::

## Chọn các khoảng

Với dữ liệu ở trường, từ 5 đến 10 khoảng thường cho kết quả tốt. Ít khoảng hơn sẽ che mất hình dạng, còn nhiều khoảng hơn sẽ để lại nhiều khoảng chỉ có 0 hoặc 1 giá trị. Hãy chọn một độ rộng dễ đọc, như 2, 5, 10 hoặc 20, và bắt đầu khoảng đầu tiên tại một bội của độ rộng. Mục 4 cho thấy điều gì xảy ra với một độ rộng không tốt.

Khi dữ liệu đã được làm tròn, các khoảng cần được xử lý cẩn thận. Leo đo làm tròn đến xăng-ti-mét, nên một chiều cao ghi là 150 cm nằm giữa 149.5 cm và 150.5 cm. Với dữ liệu ở trường, ta bỏ qua nửa xăng-ti-mét này và làm việc với các giá trị đã ghi.

::: pitfall pit:dph-gaps-in-table (Các khoảng có lỗ hổng)
Kim lập các khoảng 135 đến 139, 140 đến 144, 145 đến 149, và cứ thế, cho các chiều cao tính bằng số tự nhiên xăng-ti-mét. Cách này dùng được với các số tự nhiên của bạn ấy. Nhưng khi đó một chiều cao 139.5 cm không thuộc khoảng nào. Các khoảng “từ $a$ đến dưới $b$” nối tiếp nhau không để lại lỗ hổng nào, với mọi dữ liệu.
:::

::: check chk:dph-intervals
1. Chiều cao 165 cm nằm trong khoảng nào của các khoảng độ rộng 5 bắt đầu từ 135? Còn 164 cm thì sao?
2. Hãy lập một bảng tần số ghép nhóm với các khoảng độ rộng 10, bắt đầu từ 0, cho dữ liệu 3, 17, 25, 8, 12, 14, 31, 19, 22, 10, 6, 28.
3. Dữ liệu đi từ 47 đến 93. Hãy chọn một độ rộng và một khoảng đầu tiên.
4. Vì sao một bảng tần số ghép nhóm làm mất một số thông tin về dữ liệu?
:::
