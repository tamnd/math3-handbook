---
title: "Mã trên đồ thị trong thực hành"
source: content/D5-coding-theory/12-expander-codes/07-expc-limits.md
source_hash: "f83d389a"
translator: agent
reviewed_by: ""
---

## Mã hóa trong thời gian tuyến tính

Các mã giãn nở của chương này có một bộ giải mã tuyến tính, nhưng ta mã hóa chúng bằng một ma trận, với chi phí bậc hai. D. A. Spielman đã xóa bỏ khoảng cách này. Ông ghép các đồ thị thành nhiều tầng, sao cho các chữ cái kiểm tra của một tầng bảo vệ các chữ cái kiểm tra của một tầng khác.

::: proposition prop:expc-spielman (Thời gian tuyến tính cho cả hai chiều, chỉ phát biểu) {lean="none: the codes of Spielman are not in Mathlib; the book gives no proof"}
Có một họ các mã tuyến tính nhị phân tốc độ $1/4$, với độ dài dần tới vô cùng, có các tính chất sau. Các mã có thể được dựng trong thời gian đa thức. Mã hóa và giải mã cần $O(n)$ phép toán, và bộ giải mã sửa được mọi mẫu gồm nhiều nhất $\varepsilon n$ lỗi, với một $\varepsilon > 0$ cố định nào đó.
:::

Đây là [@spielman1996, Theorem 19]. Bài báo cũng xét các tốc độ khác. Ta không chứng minh kết quả này.

## Quyết định mềm

Bộ giải mã của ta chỉ biết các bit. Một máy thu thực tế thường biết nhiều hơn: có những chữ cái gần như chắc chắn, và có những chữ cái gần như tung đồng xu. Lan truyền niềm tin là một bộ giải mã gửi những thông tin như vậy dọc theo các cạnh của đồ thị Tanner. Trong mỗi vòng, một phép kiểm tra báo cho một vị trí biết các chữ cái khác gợi ý điều gì. Một vị trí báo cho các phép kiểm tra của nó biết nó chắc chắn đến mức nào. P19 (Lý thuyết mã hiện đại) sẽ nghiên cứu những bộ giải mã như vậy và dung lượng của các kênh.

Các mã LDPC với loại bộ giải mã này đang được dùng trong thực tế. Chúng có mặt trong các chuẩn cho Wi-Fi (IEEE 802.11n) và cho truyền hình số, và trong chuẩn 5G cho điện thoại di động [@ren2023]. Trong các đồ thị của 5G, các phép kiểm tra có bậc khác nhau.

Về lý thuyết, ta có thể đi tới chính dung lượng. Trong một mã ghép nối không gian, nhiều bản sao của một đồ thị nhỏ đứng thành một hàng, và mỗi bản sao được nối với các bản sao lân cận. S. Kudekar, T. Richardson và R. Urbanke đã chứng minh rằng các mã như vậy đạt dung lượng dưới lan truyền niềm tin. Các kênh ở đây là các kênh nhị phân đối xứng không nhớ, và một cách chọn mã dùng được cho mọi kênh có cùng dung lượng [@kudekar2013].

Định lý về lật bit nói về mẫu lỗi xấu nhất, còn các kết quả về lan truyền niềm tin nói về các mẫu điển hình. Trong thí nghiệm của ta, lật bit cũng tỏ ra tốt hơn nhiều trên các mẫu điển hình so với điều mà định lý của nó đảm bảo.

## Những gì ta chưa đề cập

Ta chưa phân tích lan truyền niềm tin, và chưa chứng minh rằng tồn tại các đồ thị giãn nở tường minh. Đồ thị giãn nở cũng xuất hiện bên ngoài lý thuyết mã. D16 (Giả ngẫu nhiên) sẽ dùng chúng để tiết kiệm các bit ngẫu nhiên.

::: check chk:expc-limits
1. Phần nào trong công việc với các mã của Mục 12.4 không tuyến tính theo $n$, và phát biểu nào của mục này khắc phục điều đó?
2. Một bộ giải mã sửa được 99.9 phần trăm các mẫu ngẫu nhiên gồm $n/50$ lỗi. Nó có sửa được mọi mẫu gồm $n/50$ lỗi không?
3. Hãy nêu hai loại đầu vào mà một bộ giải mã với quyết định mềm dùng được còn thuật toán lật bit thì không.
:::
