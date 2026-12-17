---
title: Khoảng biến thiên
source: content/S13-data-and-chance/04-range-quartiles/01-spr-range.md
source_hash: "fdad330b"
translator: agent
reviewed_by: ""
---

Cách đơn giản nhất để nói thời gian muộn của Minh phân tán đến đâu là đưa ra thời gian muộn ngắn nhất và dài nhất. Tuyến A đi từ 5 đến 7 phút, và tuyến B từ 1 đến 10 phút. Hiệu của hai đầu là một con số đo độ phân tán.

## Lớn nhất trừ nhỏ nhất

::: definition def:spr-range (Khoảng biến thiên) {lean="none: the school name for the greatest value of data minus the least value"}
**Khoảng biến thiên** của dữ liệu định lượng là giá trị lớn nhất trừ giá trị nhỏ nhất.
:::

Khoảng biến thiên của tuyến A là $7 - 5 = 2$ phút, và khoảng biến thiên của tuyến B là $10 - 1 = 9$ phút. Khoảng biến thiên lớn hơn cho biết tuyến B phân tán hơn. Khoảng biến thiên không bao giờ âm, và nó bằng 0 chỉ khi tất cả các giá trị bằng nhau.

::: example ex:spr-temps (Hai thành phố)
Trong một tuần, nhiệt độ cao nhất ở một thành phố ven biển là 21, 22, 22, 23, 23, 24 và 26 độ. Ở một thành phố trên núi, chúng là 14, 18, 22, 25, 27, 28 và 27 độ.

Bước 1. Khoảng biến thiên ở thành phố ven biển là $26 - 21 = 5$ độ.

Bước 2. Giá trị nhỏ nhất ở thành phố trên núi là 14 và giá trị lớn nhất là 28, nên khoảng biến thiên là $28 - 14 = 14$ độ.

Bước 3. Thời tiết trên núi thay đổi từ ngày này sang ngày khác nhiều hơn hẳn.
:::

Khoảng biến thiên giữ nguyên đơn vị của dữ liệu. Thời gian muộn tính bằng phút cho khoảng biến thiên tính bằng phút, và nhiệt độ tính bằng độ cho khoảng biến thiên tính bằng độ.

::: proposition prop:spr-range-shift (Dịch chuyển và co giãn dữ liệu)
Khi cùng một số $k$ được cộng vào mỗi giá trị dữ liệu, khoảng biến thiên không thay đổi. Khi mỗi giá trị được nhân với cùng một số dương $k$, khoảng biến thiên được nhân với $k$.
:::

::: proof
Gọi $a$ là giá trị nhỏ nhất và $b$ là giá trị lớn nhất, nên khoảng biến thiên là $b - a$. Cộng $k$ giữ nguyên thứ tự của các giá trị, nên giá trị mới nhỏ nhất là $a + k$ và giá trị mới lớn nhất là $b + k$. Khoảng biến thiên mới là $(b + k) - (a + k) = b - a$. Nhân với một số dương $k$ cũng giữ nguyên thứ tự, vì $x \leq y$ đúng khi và chỉ khi $k \times x \leq k \times y$. Khoảng biến thiên mới là $k \times b - k \times a = k \times (b - a)$.
:::

Vậy cộng thêm 3 điểm cho mỗi học sinh làm dịch chuyển các điểm số, nhưng không làm chúng phân tán hơn. Nhân đôi mọi mức giá thì nhân đôi khoảng biến thiên của các mức giá.

::: example ex:spr-not-range (Một phản ví dụ: “từ 1 đến 10”)
Leo viết: “Khoảng biến thiên của tuyến B là từ 1 đến 10.” Câu này cho biết hai đầu, nhưng đó không phải khoảng biến thiên. Khoảng biến thiên là một con số, hiệu $10 - 1 = 9$. Hai cặp đầu mút khác nhau có thể cho cùng một khoảng biến thiên: thời gian muộn từ 1 đến 10 và thời gian muộn từ 21 đến 30 đều có khoảng biến thiên 9.
:::

::: pitfall pit:spr-two-values (Khoảng biến thiên chỉ nhìn thấy hai giá trị)
Khoảng biến thiên chỉ dùng giá trị nhỏ nhất và giá trị lớn nhất. Nếu tuyến A có một ngày tồi tệ với thời gian muộn 25 phút, khoảng biến thiên của nó sẽ nhảy từ 2 lên 20. Thế nhưng trong 8 trên 9 ngày, không có gì thay đổi. Một giá trị ngoại lai có thể làm khoảng biến thiên lớn. Mục 3 đưa ra một số đo chống lại được điều này.
:::

::: check chk:spr-range
1. Tìm khoảng biến thiên của 12, 7, 19, 3, 15.
2. Khoảng biến thiên của một bộ dữ liệu là 0. Bạn có thể nói gì về các giá trị?
3. Khối lượng của một số bưu kiện có khoảng biến thiên 4 kg. Mỗi bưu kiện được thêm 1 kg vật liệu đóng gói. Khoảng biến thiên mới là bao nhiêu?
4. Hãy cho hai bộ dữ liệu có khoảng biến thiên 6, một bộ có 3 giá trị và một bộ có 6 giá trị.
:::
