---
title: "Ghi chú"
source: content/P5-information-theory/01-entropy-chain-rule/notes.md
source_hash: "c8375181"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1928, Ralph Hartley đo thông tin bằng lôgarit của số thông điệp có thể có [@hartley1928]. Claude Shannon nhắc đến ông ở trang đầu của bài báo năm 1948 [@shannon1948]. Bài báo này có công thức cho các xác suất không bằng nhau, tên gọi entropy, quy tắc dây chuyền, định lý nói rằng việc lấy điều kiện không thể làm tăng entropy, và đặc trưng của @thm:entr-uniqueness trong phụ lục thứ hai. Trong bài báo này Shannon viết rằng John W. Tukey đã đề xuất từ “bit”. Ông cũng nêu việc công thức này đã được dùng trước đó trong cơ học thống kê.

Dmitry Faddeev công bố một bài báo về khái niệm entropy của các phân phối hữu hạn vào năm 1956 [@faddeev1956]. Đặc trưng của @exr:entr-two-letters, chỉ đòi hỏi tính liên tục với hai chữ cái, thường mang tên ông. Bài báo của John von Neumann với mẹo dùng cho đồng xu lệch ra đời năm 1951 [@vonneumann1951], và bài báo của Peter Elias về các dãy ngẫu nhiên không lệch ra đời năm 1972 [@elias1972]. Donald Knuth và Andrew Yao trình bày lý thuyết về cây của họ tại một hội nghị chuyên đề năm 1976 [@knuthyao1976].

## Đi tiếp từ đây

Chương 2 đo khoảng cách giữa hai phân phối bằng hiệu của hai vế trong bất đẳng thức Gibbs, và đặt tên cho phần mà hai biến có chung. Chương 4 chỉ ra rằng một từ dài có khoảng $2^{nH}$ giá trị dễ xảy ra. Chương 5 biến các câu hỏi của @sec:entr-opening thành các mã. Hàm entropy nhị phân cũng dùng để đếm các từ gần một từ cho trước trong D5. Entropy của một phân hoạch trong N16 là cùng công thức này cho các tập của một phân hoạch, và khi đó một phép biến đổi cũng có entropy. Phiếm hàm entropy của P8 có họ hàng với công thức này, nhưng không phải là một.

## Sách khác

Thomas Cover và Joy Thomas trình bày nội dung này trong Chương 2 của sách, với nhiều bài tập, và trình bày các cây tung đồng xu trong Chương 5 [@coverthomas2006]. Yury Polyanskiy và Yihong Wu bắt đầu với entropy trong Chương 1 của sách và đi nhanh hơn [@polyanskiywu2025].

## Lean

Mathlib có hàm $-x \ln x$ dưới tên `Real.negMulLog`, cùng với `Real.negMulLog_nonneg` và tính lõm của hàm trong `Real.concaveOn_negMulLog` [@mathlib2026]. Hàm entropy nhị phân là `Real.binEntropy`, với cận `Real.binEntropy_le_log_two`. Những kết quả này dùng lôgarit tự nhiên. Entropy của một phân phối, quy tắc dây chuyền và định lý đặc trưng được dự kiến là các liên kết mới với Lean.
