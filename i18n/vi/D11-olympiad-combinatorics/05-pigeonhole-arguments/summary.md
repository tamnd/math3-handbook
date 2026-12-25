---
title: Tóm tắt
source: content/D11-olympiad-combinatorics/05-pigeonhole-arguments/summary.md
source_hash: "13692a62"
translator: agent
reviewed_by: ""
---

- Một lập luận chuồng bồ câu cần ba lựa chọn: các đối tượng, các hộp, và một phép đếm cho thấy có nhiều đối tượng hơn hộp. Mười số có hai chữ số có $1023$ tập con khác rỗng, nhưng tổng của chúng nhận nhiều nhất 936 giá trị, nên có hai tập con có cùng tổng, và bỏ đi phần chung của chúng làm chúng rời nhau (@prop:php-equal-sums).
- Có một số ít nhất bằng giá trị trung bình. Viết đại lượng mà bạn muốn lớn thành một trong nhiều số, và tính tổng của chúng, thường bằng cách đếm tổng đó theo hai cách. Trên một bàn cờ đánh số từ 1 đến 64, có hai ô láng giềng khác nhau ít nhất 5 (@ex:php-board). Trong IMO 2001, Bài 3, một bảng với một bài chung cho mỗi bạn nữ và bạn nam có 441 ô, và số đếm theo các hàng và các cột của nó sẽ cần 462 (@prop:php-common-problem).
- Các số nguyên quanh một vòng tròn có tổng bằng 1 có đúng một điểm xuất phát mà từ đó mọi tổng riêng đều dương: điểm xuất phát ngay sau tổng riêng nhỏ nhất cuối cùng (@lem:php-cycle).
- Diện tích là một chiếc hộp chứa một tập liên tục các điểm. Một miền bị chặn có diện tích lớn hơn 1 chứa hai điểm khác nhau một điểm lưới (@thm:php-blichfeldt). Một miền lồi bị chặn, đối xứng qua gốc tọa độ, có diện tích lớn hơn 4 chứa một điểm lưới khác gốc tọa độ (@thm:php-minkowski).
- Trong $2n - 1$ số nguyên bất kỳ, có $n$ số có tổng chia hết cho $n$, và $2n - 2$ số nguyên là không đủ (@thm:php-egz). Định lý cho $m$ và $n$ cho ra định lý cho $mn$, nên các số nguyên tố là trường hợp khó.
- Các vectơ số mũ theo môđun 2 là những chiếc hộp cho các số chính phương. Hai vòng chuồng bồ câu với 512 hộp tìm ra bốn số có tích là một lũy thừa bậc bốn (@prop:php-fourth-power).
- Tô cạnh $\{i, j\}$ của một đồ thị đầy đủ bằng màu của $\lvert i - j \rvert$. Một tam giác cùng một màu cho $x + y = z$ cùng một màu. Mỗi bước của cận cho $R_r(3)$ là một bước chuồng bồ câu, và sáu nước với 1978 hội viên không thể tránh một hội viên như vậy (@prop:php-society).
- Mọi tập gồm $\binom{k + l - 4}{k - 2} + 1$ điểm ở vị trí tổng quát đều chứa một chén $k$ điểm hoặc một nắp $l$ điểm (@thm:php-cups-caps). Vậy đủ nhiều điểm, không có ba điểm nào thẳng hàng, chứa các đỉnh của một $n$-giác lồi (@cor:php-convex-polygon), và năm điểm chứa một tứ giác lồi (@prop:php-klein).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R_r(3)$ | số $n$ nhỏ nhất sao cho mọi cách tô màu các cạnh của $K_n$ bằng $r$ màu đều có một tam giác với ba cạnh cùng một màu | @sec:php-schur |
