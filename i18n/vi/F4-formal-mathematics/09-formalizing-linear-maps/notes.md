---
title: Ghi chú
source: content/F4-formal-mathematics/09-formalizing-linear-maps/notes.md
source_hash: "fe1edd04"
translator: agent
reviewed_by: ""
---

## Lịch sử

Halmos viết cuốn sách của ông về không gian vectơ hữu hạn chiều bằng ngôn ngữ của không gian vectơ và phép biến đổi tuyến tính, với ma trận là một công cụ đến sau các ánh xạ [@halmos1958]. A1, Chương 6 theo thứ tự này, và tệp của chương này cũng vậy: ánh xạ đến trước, và ma trận của nó là một định lý về nó. Axler đi xa hơn. Ông giữ định thức ngoài mạch chính, và ông gọi định lý hạng và số khuyết là định lý cơ bản của ánh xạ tuyến tính [@axler2024]. Bài báo về Mathlib mô tả thiết kế phần đại số tuyến tính của nó, với môđun trên vành và ánh xạ tuyến tính là các cấu trúc đóng gói [@mathlib2020]. Số chiều của nó là một bản số, để các không gian vô hạn chiều nằm trong cùng một lý thuyết. Giá trị rác `0` của `Module.finrank` đến từ lựa chọn này. Các chứng minh của Mục 9.6 theo hai chứng minh mà các sách giáo khoa đưa ra, bằng một phần bù và bằng một thương.

## Đi tiếp từ đây

Chương 10 đưa kế hoạch của Mục 9.1 tới các dự án lớn. Ở đó, đồ thị của @fig:fla-opening trở thành một bản thiết kế, một tài liệu liên kết mỗi phát biểu của một cuốn sách với khai báo Lean của nó và cho thấy phần nào đã xong. Chương 11 cho thấy cách math3-lean gắn các định lý của nó với các nhãn của cuốn sách này và kiểm tra chúng. A2 tiếp tục đại số tuyến tính của A1 với không gian thương, đối ngẫu và không gian con bất biến, và Mathlib có tất cả chúng ở các dạng mà Mục 9.5 và 9.6 đã dùng.

## Sách khác

*Mathematics in Lean* [@avigad2020mil] có một chương về đại số tuyến tính, với không gian vectơ, ánh xạ tuyến tính, không gian con, cơ sở và số chiều trong Mathlib, ở các dạng của thư viện mà chương này so sánh với các dạng riêng của nó. *Theorem Proving in Lean 4* [@avigad2024tpil] giải thích các cấu trúc và các thể hiện mà Mục 9.2 dùng cho `LinMap`.
