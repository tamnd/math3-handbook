---
title: Bộ năm số tóm tắt
source: content/S13-data-and-chance/05-box-plots/01-box-five.md
source_hash: "916a5ccf"
translator: agent
reviewed_by: ""
---

Ở Chương 4, ta đã tìm năm con số cho thời gian làm bài tập về nhà: giá trị nhỏ nhất, tứ phân vị dưới, số trung vị, tứ phân vị trên và giá trị lớn nhất. Năm con số này mô tả dữ liệu ở dạng ngắn gọn. Chúng cho biết dữ liệu bắt đầu và kết thúc ở đâu, điểm giữa ở đâu, và nửa ở giữa nằm ở đâu.

## Năm con số cho mọi bộ dữ liệu

::: definition def:box-five (Bộ năm số tóm tắt) {lean="none: the school name for the list of the least value, the two quartiles, the median and the greatest value of data"}
**Bộ năm số tóm tắt** của dữ liệu định lượng là danh sách năm con số: giá trị nhỏ nhất, tứ phân vị dưới $Q_1$, [[data-median|số trung vị]], tứ phân vị trên $Q_3$ và giá trị lớn nhất.
:::

Theo Chương 4, năm con số luôn được sắp theo thứ tự, từ nhỏ nhất đến lớn nhất. Có thể đọc hai số đo độ phân tán từ chúng: [[data-range|khoảng biến thiên]] là số cuối trừ số đầu, và [[interquartile-range|khoảng tứ phân vị]] là số thứ tư trừ số thứ hai.

::: example ex:box-books (Số sách của 11 học sinh)
Mười một học sinh cho biết năm ngoái mình đã đọc bao nhiêu cuốn sách: 12, 5, 21, 8, 2, 10, 7, 12, 4, 15, 5. Tìm bộ năm số tóm tắt.

Bước 1. Sắp xếp các giá trị theo thứ tự: 2, 4, 5, 5, 7, 8, 10, 12, 12, 15, 21.

Bước 2. Có 11 giá trị, nên số trung vị là giá trị thứ sáu, 8.

Bước 3. Nửa dưới là năm giá trị đầu tiên, 2, 4, 5, 5, 7. Số trung vị của nó là 5, nên $Q_1 = 5$.

Bước 4. Nửa trên là năm giá trị cuối cùng, 10, 12, 12, 15, 21. Số trung vị của nó là 12, nên $Q_3 = 12$.

Bước 5. Giá trị nhỏ nhất là 2 và giá trị lớn nhất là 21. Bộ năm số tóm tắt là 2, 5, 8, 12, 21.

Khoảng biến thiên là $21 - 2 = 19$ cuốn sách, và khoảng tứ phân vị là $12 - 5 = 7$ cuốn sách.
:::

::: example ex:box-not-five (Một phản ví dụ: số trung bình cộng ở giữa)
Leo viết 2, 5, 9.2, 12, 21 cho số sách. Tổng các giá trị là 101, và $101 \div 11$ xấp xỉ 9.2, nên số ở giữa của bạn ấy là số trung bình cộng. Danh sách này không phải bộ năm số tóm tắt. Số ở giữa của nó phải là số trung vị, 8. Bộ năm số tóm tắt chỉ dùng các giá trị đã sắp xếp, nên số trung bình cộng không có chỗ trong đó.
:::

## Đổi đơn vị

Dữ liệu thường được đo bằng một đơn vị rồi được viết bằng một đơn vị khác: phút thành giây, hoặc mét thành xăng-ti-mét. Khi đó mỗi giá trị được nhân với cùng một số. Đôi khi cùng một số được cộng vào mỗi giá trị, như khi cộng thêm 3 điểm. Năm con số đi theo sự thay đổi đó.

::: proposition prop:box-scale (Năm con số đi theo việc đổi đơn vị)
Cho $k$ là một số và $c > 0$. Nếu ta cộng $k$ vào mỗi giá trị của dữ liệu, mỗi số của bộ năm số tóm tắt tăng thêm $k$. Nếu ta nhân mỗi giá trị với $c$, mỗi số của bộ năm số tóm tắt được nhân với $c$.
:::

::: proof
Cộng $k$ giữ các giá trị theo cùng thứ tự, và nhân với $c > 0$ cũng vậy. Vậy giá trị nhỏ nhất, giá trị lớn nhất và hai nửa gồm cùng các vị trí như trước. Mỗi số trong năm số là một giá trị ở một vị trí nào đó, hoặc là số trung bình cộng của các giá trị ở hai vị trí. Một giá trị $x$ trở thành $x + k$, và số trung bình cộng của hai giá trị $a$ và $b$ trở thành $\dfrac{(a + k) + (b + k)}{2} = \dfrac{a + b}{2} + k$. Tương tự, giá trị $x$ trở thành $c \times x$, và số trung bình cộng của $a$ và $b$ trở thành $\dfrac{c \times a + c \times b}{2} = c \times \dfrac{a + b}{2}$.
:::

Ví dụ, bảy vận động viên bơi cần 2, 3, 3, 4, 5, 6 và 8 phút cho một chặng bơi dài. Bộ năm số tóm tắt là 2, 3, 4, 6, 8 phút. Tính theo giây, mỗi giá trị được nhân với 60, nên bộ năm số tóm tắt là 120, 180, 240, 360, 480 giây. Ta không phải tìm lại các tứ phân vị.

::: pitfall pit:box-unsorted (Năm con số từ dữ liệu chưa sắp xếp)
Kim lấy các giá trị thứ ba, thứ sáu và thứ chín của số sách theo thứ tự như khi được viết ra: 21, 10 và 4. Đây không phải các tứ phân vị và số trung vị. Các vị trí chỉ có nghĩa trong dữ liệu đã sắp xếp. Hãy luôn sắp xếp các giá trị trước, và kiểm tra xem năm con số bạn tìm được cũng theo thứ tự.
:::

::: check chk:box-five
1. Tìm bộ năm số tóm tắt của 9, 3, 7, 1, 12, 5, 8.
2. Tìm bộ năm số tóm tắt của 4, 6, 6, 7, 9, 10, 11, 15.
3. Một số độ dài có bộ năm số tóm tắt 12, 15, 18, 22, 30 cm. Hãy cho bộ năm số tóm tắt theo mi-li-mét.
4. Dữ liệu có bộ năm số tóm tắt 3, 8, 11, 14, 20. Tìm khoảng biến thiên và khoảng tứ phân vị.
:::
