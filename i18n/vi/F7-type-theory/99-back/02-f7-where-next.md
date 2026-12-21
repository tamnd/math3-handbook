---
title: Đi tiếp đến đâu
source: content/F7-type-theory/99-back/02-f7-where-next.md
source_hash: "ed4c1579"
translator: agent
reviewed_by: ""
---

Giờ bạn có thể viết các λ-hạng thức, gán kiểu cho chúng, và chứng minh rằng các hạng thức có kiểu không có phép rút gọn vô hạn nào, bằng phương pháp của Tait cho các kiểu đơn giản và bằng các ứng viên khả quy của Girard cho Hệ F. Bạn có thể biến một chứng minh thành một chương trình và ngược lại, khử các phép cắt khỏi một phép suy dẫn dãy, và đọc ra một định lý tự do từ một kiểu đa hình. Bạn đã dựng các bộ kiểm tra kiểu cho các kiểu phụ thuộc, viết các hàm đệ quy nguyên thủy của các kiểu quy nạp, và theo phép tính các cấu trúc quy nạp xuống tới nhân kiểm tra của Lean. Bạn biết Lean kiểm tra gì và tin vào gì, và lý thuyết kiểu của nó mạnh tới đâu. Các kỹ năng này mở ra nhiều con đường.

## F13 Lý thuyết chứng minh

Các Chương 4 và 6 đã chứng minh định lý khử phép cắt cho logic mệnh đề trực giác và tính chuẩn hóa của Hệ F, và Chương 13 đã so sánh sức mạnh của các lý thuyết. F13 đo sức mạnh của một lý thuyết bằng các số thứ tự mà nó chứng minh được là được sắp tốt và bằng các hàm mà nó chứng minh được là toàn phần. Nó chứng minh định lý Gentzen về tính phi mâu thuẫn của số học Peano bằng phép khử phép cắt tới số thứ tự $\varepsilon_0$. Nó cũng cần F3 và F5.

## F11 Lý thuyết kiểu đồng luân

Chương 11 đã đọc một chứng minh của một đẳng thức như một đường, và đã phát biểu tiên đề đơn trị. F11 xây dựng toán học trên cách đọc đó: các kiểu hành xử như các không gian, các kiểu quy nạp bậc cao như đường tròn là các kiểu có các đường làm hàm tạo, và các nhóm đồng luân của các mặt cầu được tính bằng các chương trình. Cột mốc của nó là định lý treo Freudenthal. Nó cũng cần G5.

## F24 Hình thức hóa quy mô lớn

Chương 12 đã đọc nhân kiểm tra của Lean và các tiên đề mà một định lý dùng. F24 nói về đầu bên kia: một dự án lớn về toán học hình thức được thiết kế, lập kế hoạch và kiểm tra thế nào, với Mathlib là ví dụ chính. Nó cũng cần A10 Đại số đồng điều.

## F3 Lý thuyết tập hợp

Các mục “Liên kết” của các Chương 10 và 13 đã nêu tên ZFC, phân cấp tích lũy và các bản số không đạt tới được, và Chương 13 đã đặt các lý thuyết kiểu của cuốn sách này giữa các lý thuyết tập hợp. F3 phát triển các khái niệm này từ các tiên đề: các số thứ tự và các bản số, tiên đề chọn, và phân cấp tích lũy, trong đó tầng tại một bản số không đạt tới được là một mô hình của ZFC. Chương cuối của nó đọc các tập hợp trong Lean.

## F6 Lý thuyết phạm trù

Các mục “Liên kết” của các Chương 3, 5 và 11 đã nêu tên các phạm trù đóng cartesian, các phép biến đổi tự nhiên và các phép tương đương phạm trù. F6 phát triển chúng một cách đầy đủ. Phép tính λ có kiểu đơn giản là ngôn ngữ trong của một phạm trù đóng cartesian, và các định lý tự do của Chương 5 là các phép biến đổi tự nhiên. F10 Lý thuyết topos, cuốn xây dựng trên F6, nghiên cứu các topos, các phạm trù có một logic trong mà trong đó bạn có thể suy luận như với các tập hợp.

## F5 Tính toán được

Mục “Liên kết” của Chương 1 đã nêu tên phép tính λ như một mô hình tính toán. F5 chứng minh rằng phép tính λ tính đúng các hàm đệ quy bộ phận, và rằng không có thuật toán nào quyết định một λ-hạng thức có dạng chuẩn tắc hay không. Chương 2 của cuốn sách này đã chỉ ra vì sao không phép tính có kiểu nào luôn dừng lại tính được mọi hàm tính được.

## Các sách khác

Các ghi chú ở cuối mỗi chương nêu tên các sách và bài báo đi xa hơn về chủ đề của chương. Cuốn sách của Girard, Lafont và Taylor là một cuốn đồng hành ngắn cho Phần II. Cuốn sách của Sørensen và Urzyczyn bao quát các Phần I và II và khối lập phương λ chi tiết hơn, và cuốn sách của Nederpelt và Geuvers là một góc nhìn thứ hai nhẹ nhàng về Phần III. Cuốn sách của Barendregt là tài liệu tham khảo về phép tính λ không định kiểu. Cuốn sách về lý thuyết kiểu đồng luân, do nhiều tác giả viết năm 2013, là nền tảng của F11.
