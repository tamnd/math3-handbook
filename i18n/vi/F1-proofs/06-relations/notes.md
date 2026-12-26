---
title: Ghi chú
source: content/F1-proofs/06-relations/notes.md
source_hash: "26a3cf98"
translator: agent
reviewed_by: ""
---

## Lịch sử

Quan hệ đi vào logic ở thế kỷ mười chín. Logic cổ điển của Aristotle xử lý những mệnh đề như “mọi người đều phải chết”, với một chủ thể và một tính chất. Năm 1860, Augustus De Morgan lập luận rằng logic này không xử lý được những mệnh đề như “$a$ là anh em trai của $b$”, và ông khởi đầu một logic của các quan hệ. Charles Sanders Peirce và Ernst Schröder phát triển nó thêm. Họ xem một quan hệ là một đối tượng trọn vẹn, có quan hệ ngược và quan hệ hợp, giống như cách chương này làm.

Quan hệ tương đương đã được dùng từ lâu trước khi có tên gọi. Carl Friedrich Gauss đưa vào khái niệm đồng dư và ký hiệu $a \equiv b \pmod{n}$ trong cuốn sách về lý thuyết số năm 1801 của ông, và ông tính toán với các lớp như với các số. Về sau trong thế kỷ đó, Richard Dedekind dựng các hệ số mới dưới dạng các tập đối tượng, và Gottlob Frege định nghĩa số lượng của một tập hợp qua quan hệ tương đương “có thể đặt tương ứng một đối một”. Cách dựng các số nguyên từ các cặp số tự nhiên và các số hữu tỉ từ các cặp số nguyên trở thành chuẩn mực vào đầu thế kỷ hai mươi. Halmos trình bày quan hệ, quan hệ tương đương và phân hoạch như các tập hợp chỉ trong vài trang [@halmos1960, Section 7].

Các tập sắp thứ tự trở thành một chủ đề riêng với cuốn sách về lý thuyết tập hợp năm 1914 của Felix Hausdorff, cuốn sách nghiên cứu các thứ tự bộ phận và thứ tự toàn phần một cách tổng quát. Các biểu đồ ở @sec:orders-hasse mang tên Helmut Hasse, người đã dùng chúng trong đại số, dù những hình vẽ tương tự đã xuất hiện trước ông. Năm 1930, Edward Szpilrajn chứng minh rằng mọi thứ tự bộ phận đều mở rộng được thành một thứ tự toàn phần [@szpilrajn1930], đó là kết quả của @exr:rel-szpilrajn. Với các tập vô hạn, chứng minh của ông dùng tiên đề chọn. Cận trên nhỏ nhất có trước lý thuyết tổng quát: cách dựng các số thực của Dedekind năm 1872 dựa trên tính chất mọi tập số thực khác rỗng bị chặn trên đều có cận trên nhỏ nhất.

## Đi tiếp từ đây

Quan hệ tương đương và tập thương trở lại ở mỗi phần sau của bộ sách. Chương 9 nghiên cứu đồng dư và tính toán trong $\mathbb{Z}_n$. Chương 10 dùng quan hệ “có một song ánh” để so sánh cỡ của các tập, và Chương 11 hoàn tất cách dựng $\mathbb{Z}$ và $\mathbb{Q}$ từ @sec:quotient-sets. Trong đại số tuyến tính, thương của một không gian vectơ theo một không gian con và quan hệ tương đương hàng của các ma trận là những quan hệ tương đương. Trong đại số, nhóm thương và vành thương tổng quát hóa $\mathbb{Z}_n$. Tập sách về giải tích bắt đầu từ cận trên nhỏ nhất: nó mô tả $\mathbb{R}$ như một trường sắp thứ tự đầy đủ, trong đó mọi tập khác rỗng bị chặn trên đều có cận trên đúng.

## Sách khác

Cuốn “How to Prove It” của Velleman có một chương dài về quan hệ, với quan hệ thứ tự, bao đóng và quan hệ tương đương, cùng nhiều bài tập [@velleman2019]. Cuốn “Book of Proof” miễn phí của Hammack trình bày quan hệ, lớp tương đương và phân hoạch ở Chương 11, trong những mục ngắn có nhiều hình vẽ [@hammack2018]. Cuốn “Naive Set Theory” của Halmos định nghĩa quan hệ, phân hoạch và thứ tự từ các tiên đề của tập hợp [@halmos1960]. Trong Lean, Mathlib có `Equivalence`, `Setoid` và `Quotient` cho quan hệ tương đương và tập thương, `PartialOrder` và `LinearOrder` cho thứ tự, và `upperBounds`, `IsLUB` và `IsLUB.unique` cho các ý tưởng của @sec:upper-bounds [@mathlib2026].
