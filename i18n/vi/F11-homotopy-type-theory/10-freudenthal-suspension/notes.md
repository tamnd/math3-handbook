---
title: "Ghi chú"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/notes.md
source_hash: "36550eef"
translator: agent
reviewed_by: ""
---

## Lịch sử

Freudenthal chứng minh định lý cho các ánh xạ giữa các mặt cầu vào năm 1938 [@freudenthal1938]. Theo phần ghi chú của [@hottbook2013, Chapter 8], Lumsdaine chứng minh định lý trong lý thuyết kiểu, và Licata cùng Lumsdaine hình thức hóa chứng minh đó. Chứng minh trong @sec:freu-codes và @sec:freu-proof đi theo dàn ý của chứng minh đó, với các mã trên các đường xuất phát từ cực bắc và với bổ đề liên thông của tổng nêm. Cũng phần ghi chú đó ghi lại một phép tính $\pi_n(S^n)$ của Licata bằng định lý này, và một phép tính $\pi_4(S^3)$ của Brunerie. Licata và Finster dùng định lý để dựng các không gian Eilenberg-MacLane trong lý thuyết kiểu [@licatafinster2014].

## Đi tiếp từ đây

Hou (Favonia), Finster, Licata và Lumsdaine chứng minh định lý Blakers và Massey trong lý thuyết kiểu, và định lý đó chứa @thm:freu-freudenthal như trường hợp của một phép treo [@favoniaetal2016]. Luận án của Brunerie tính $\pi_4(S^3) \cong \mathbb{Z}/2$, nhóm đầu tiên của thân $s = 1$ trong miền ổn định [@brunerie2016]. Ljungström và Mörtberg hình thức hóa một chứng minh ngắn hơn trong Cubical Agda [@ljungstrommortberg2023]. Các thân ổn định cổ điển được biết tới xa hơn bảng này nhiều. Wang và Xu chỉ ra rằng phần $2$-nguyên sơ của thân $61$ bằng không [@wangxu2017]. Isaksen, Wang và Xu cho các thân tới $90$, với những điểm chưa chắc chắn mà họ liệt kê [@isaksenwangxu2023].

Chương 11 rời các nhóm đồng luân và dùng tính đơn trị cho các cấu trúc: các nhóm đẳng cấu thì bằng nhau như các phần tử của kiểu các nhóm, và điều tương tự đúng với các thứ tự và các cấu trúc khác.

## Sách khác

[@hottbook2013, Section 8.6] chứng minh định lý bằng bổ đề liên thông của tổng nêm, và Bảng 8.1 của cuốn đó liệt kê các nhóm của @fig:freu-table. [@hatcher2002, Section 4.2] chứng minh định lý cổ điển cho các phức CW bằng phép cắt bỏ cho các nhóm đồng luân. Toda tính các nhóm của các mặt cầu trong một miền lớn bằng các phương pháp hợp thành [@toda1962].
