---
title: "Một bảng về chim cánh cụt"
source: content/C5-data-analysis/01-data-as-matrices/01-dmx-opening.md
source_hash: "5d52cd20"
translator: agent
reviewed_by: ""
---

K. B. Gorman và các đồng nghiệp đã đo các con chim cánh cụt thuộc ba loài trên ba hòn đảo gần Trạm Palmer ở châu Nam Cực, từ năm 2007 đến năm 2009 [@gorman2014]. Tệp có 344 con chim. Với mỗi con, tệp cho loài, đảo, chiều dài và độ sâu của mỏ và chiều dài của vây tính bằng milimét, khối lượng cơ thể tính bằng gam, giới tính và năm. Hai con thiếu cả bốn số đo, nên còn lại 342 con, mỗi con có bốn con số.

## Ma trận dữ liệu

Đặt bốn con số của con chim $i$ vào hàng $i$. Kết quả là một ma trận $342 \times 4$, và @fig:dmx-table cho thấy các hàng đầu tiên của nó. Một hàng là một con chim, và một cột là một biến.

::: figure fig:dmx-table {fig=c5-dmx-table width=0.85}
Năm hàng đầu tiên của ma trận chim cánh cụt $342 \times 4$. Hàng tô bóng $x_2^{\mathsf T}$ chứa bốn số đo của một con chim. Cột tô bóng chứa một biến, chiều dài vây, cho mọi con chim. Con chim thứ tư của tệp thiếu các số đo, nên các hàng này là các con chim 1, 2, 3, 5 và 6 của tệp.
:::

Trong C5, một [[data-matrix|ma trận dữ liệu]] có $n$ hàng và $p$ cột, nên $X \in \mathbb{R}^{n \times p}$ và $x_{ij}$ là biến $j$ của đối tượng $i$. Hàng $i$ là $x_i^{\mathsf T}$, với $x_i \in \mathbb{R}^{p}$. A1 viết $N$ và $d$; thống kê viết $n$ và $p$, và ta cũng vậy. Với chim cánh cụt, $n = 342$ và $p = 4$.

Trung bình của dữ liệu là $\bar{x} = \frac1n \sum_{i} x_i$. [[centred-data|Dữ liệu đã quy tâm]] là $X_c = X - \mathbf{1} \bar{x}^{\mathsf T}$, và [[sample-covariance|ma trận hiệp phương sai mẫu]] là
$$ S = \frac{1}{n - 1} X_c^{\mathsf T} X_c , \qquad s_{jk} = \frac{1}{n - 1} \sum_{i = 1}^{n} (x_{ij} - \bar{x}_j)(x_{ik} - \bar{x}_k) . $$ {#eq:dmx-covariance}
A1 đã chứng minh rằng $S$ nửa xác định dương (@thm:covariance-psd), và các vectơ riêng của nó là các hướng có phương sai lớn nhất (@thm:pca-variance). Với chim cánh cụt,
$$ \bar{x} = (43.92,\ 17.15,\ 200.92,\ 4201.75), \qquad \operatorname{diag}(S) = (29.81,\ 3.90,\ 197.73,\ 643131) . $$
Phương sai của khối lượng cơ thể lớn hơn 3000 lần phương sai của bất kỳ cột nào khác, vì gam là đơn vị nhỏ. @sec:dmx-scaling quay lại điều này.

Cột thứ nhất của $X_c$ cho biết mỏ của mỗi con chim dài hơn trung bình bao nhiêu. Một phần tử dương $s_{34} = 9824$ nói rằng những con chim có vây dài thường nặng. Hai con số như thế có so sánh được với nhau hay không là tùy vào đơn vị, và phần lớn chương này xoay quanh câu hỏi đó.

## Chín tập dữ liệu

Chín tập dữ liệu công khai xuyên suốt C5, và bảng dưới đây liệt kê chúng. Mỗi tập là một tệp CSV trong `examples/C5/data/`, và tệp README ở đó ghi nguồn, giấy phép, ngày sao chép, các thay đổi đã thực hiện và một mã kiểm tra của mỗi tệp. Gói Go `examples/C5/dataset` nạp cả chín tập, và các phép kiểm thử của nó kiểm tra các kích thước trong bảng.

| dữ liệu | hàng | biến | nguồn | giấy phép |
| --- | --- | --- | --- | --- |
| hoa diên vĩ | 150 bông hoa | 4 số đo, loài | [@fisher1936; @anderson1935] | CC BY 4.0 |
| chim cánh cụt | 344 con chim | 4 số đo, loài, đảo, giới tính, năm | [@gorman2014] | CC0 |
| Old Faithful | 299 lần phun | thời gian chờ và thời lượng | [@azzalini1990] | GPL-2 hoặc GPL-3 |
| rượu vang đỏ | 1599 loại rượu | 11 số đo hóa học, chất lượng | [@cortez2009] | CC BY 4.0 |
| ung thư vú | 569 khối u | 30 số đo của các nhân tế bào, chẩn đoán | [@street1993] | CC BY 4.0 |
| chữ số | 1797 ảnh | 64 điểm ảnh, và 1024 điểm ảnh dưới dạng ảnh bitmap | [@alpaydin1998] | CC BY 4.0 |
| Auto MPG | 398 chiếc xe | 7 con số và một cái tên | [@quinlan1993] | CC BY 4.0 |
| câu lạc bộ karate | 34 thành viên | 78 mối quan hệ | [@zachary1977] | BSD |
| thành phố | 20 thành phố | vĩ độ, kinh độ | [@geonames] | CC BY 4.0 |

Một vài sự kiện về các hàng sẽ quan trọng về sau.

- Tệp hoa diên vĩ là bản sao đã sửa của bảng của Fisher trong kho UCI, chính là tệp của A1 Chương 14 [@bezdek1999].
- Trong 344 con chim cánh cụt, 342 con có đủ cả bốn số đo cơ thể và 333 con còn có cả giới tính.
- Old Faithful lấy từ gói R MASS. Vào ban đêm, những người quan sát chỉ ghi một số thời lượng là ngắn, vừa hoặc dài, và tệp mã hóa chúng thành 2, 3 và 4 phút. Mọi lần dùng các thời lượng đều giữ lại 221 lần phun có thời lượng được đo.
- Dữ liệu ung thư vú có 212 khối u ác tính và 357 khối u lành tính. 30 cột của nó là trung bình, sai số chuẩn và trung bình của ba giá trị lớn nhất của 10 đại lượng.
- Các chữ số là 1797 ảnh kiểm tra của Alpaydin và Kaynak, dưới dạng số đếm của các khối 8 nhân 8 và dưới dạng ảnh bitmap nhị phân 32 nhân 32 điểm ảnh.
- Sáu trong 398 chiếc xe của Auto MPG thiếu mã lực (@sec:dmx-missing).
- Câu lạc bộ karate là mạng 34 thành viên và 78 mối quan hệ của Zachary, như NetworkX phân phối. Nó không có trọng số.

Một tập dữ liệu là một mẫu lấy từ một tổng thể nào đó, và cùng một bảng có thể phục vụ nhiều câu hỏi. Các Chương 2 đến 12 đặt ra những câu hỏi đó: mức tiêu thụ nhiên liệu phụ thuộc vào khối lượng ra sao, những hướng nào mang phương sai, những khối u nào ác tính, các chữ số tạo cụm thế nào, và một vài phần tử xác định cả một ma trận ra sao.

::: check chk:dmx-opening
1. Với ma trận chim cánh cụt, $n$, $p$ là bao nhiêu và $x_{23}$ có nghĩa là gì?
2. Vì sao mỗi cột của $X_c$ có tổng bằng 0?
3. $s_{44} = 643131$ được đo bằng đơn vị nào?
:::
