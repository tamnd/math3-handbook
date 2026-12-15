---
title: "Ghi chú"
source: content/S17-functions-and-graphs/07-dividing-polynomials/notes.md
source_hash: "c7719488"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thuật toán Euclid của Mục 5 còn lâu đời hơn cả đại số dùng chữ. Euclid dạy học ở Alexandria vào khoảng năm 300 trước Công nguyên, và Quyển VII của bộ Cơ sở của ông chứa phương pháp tìm ước chung lớn nhất của hai số [@oconnor1999c]. Mục 5 dùng cùng phương pháp đó, với bậc ở vị trí của độ lớn.

Mục 3 nối sơ đồ Horner với cách tính lồng nhau của Horner trong S15. William Horner công bố một bài báo về cách giải phương trình ở Anh vào năm 1819. Paolo Ruffini ở Ý đã có một phương pháp cùng loại trước ông, và Chu Thế Kiệt (Zhu Shijie) đã xét đến nó ở Trung Quốc vào thế kỷ mười ba [@oconnor2005h]. Cái tên “synthetic division” (phép chia tổng hợp) ra đời muộn hơn. Lần dùng đầu tiên được biết đến của nó là trong một chuyên luận về đại số của Horatio Nelson Robinson, năm 1850 [@miller2026s].

Từ “remainder” (số dư) trong tiếng Anh đến từ chữ Latin thời Trung cổ residuus, “phần còn lại”. Trong tiếng Anh, Robert Recorde đã viết “remayner” hay “remainer” vào thế kỷ mười sáu [@miller2026r].

## Kiến thức này dẫn tới đâu

Chương 8 bắt đầu từ sự kiện cuối cùng của Mục 3: dư của $p$ chia cho $x - a$ là giá trị $p(a)$. Điều này cho định lý Bézout và định lý về nghiệm và nhân tử, và từ chúng ta có sự kiện rằng một đa thức bậc $n$ có nhiều nhất $n$ nghiệm. Chương 9 dùng @prop:pdiv-integer để tìm các nghiệm hữu tỉ của những đa thức có hệ số nguyên. Trong Chương 11, phép chia theo cột viết một phân thức của các đa thức thành một đa thức cộng với một phân thức thực sự. Khi đó @prop:pdiv-proper-small cho thấy đồ thị tiến sát tới đồ thị của thương: một đường thẳng nằm ngang hay một đường thẳng xiên. Chương 12 phân tích các đa thức thành nhân tử bằng những công cụ này để tìm xem một phân thức dương hay âm ở đâu.

## Sách tham khảo

Gelfand và Shen [@gelfand1993] trình bày đa thức với nhiều bài toán ngắn, và các ông chia đa thức có dư như người ta chia các số. Rusczyk và Crawford [@rusczyk2008] có các chương về đa thức và về hàm phân thức, với nhiều bài toán từ các kỳ thi; @exr:pdiv-cube-trick thuộc loại bài của họ. Gelfand, Glagoleva và Shnol [@gelfand1990b] dựng đồ thị của các hàm số từ những đồ thị đơn giản hơn, và trong các ví dụ của họ có đồ thị của các phân thức.
