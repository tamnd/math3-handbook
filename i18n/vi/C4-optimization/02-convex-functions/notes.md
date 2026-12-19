---
title: "Ghi chú"
source: content/C4-optimization/02-convex-functions/notes.md
source_hash: "bbf33334"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. Jensen biến hàm lồi thành một chủ đề riêng năm 1906, với dạng trung điểm của định nghĩa và bất đẳng thức mang tên ông [@jensen1906]. W. Fenchel định nghĩa liên hợp của một hàm lồi như một cận trên đúng của các hàm afin, và chứng minh rằng liên hợp của liên hợp trả lại chính hàm đó [@fenchel1949]. Phép biến đổi Legendre của cơ học là trường hợp riêng cho các hàm trơn, lồi ngặt. J. Moreau và R. Rockafellar xây dựng phép tính dưới vi phân trong những năm 1960; bài tổng quan của Moreau [@moreau1965] cũng cho ánh xạ gần kề của Chương 10. Cuốn sách của Rockafellar [@rockafellar1970] là tài liệu tham khảo chuẩn cho chương này. Cuốn sách của J. Hiriart-Urruty và C. Lemaréchal [@hiriarturruty1993] trình bày cùng lý thuyết đó với sự chú ý đến các thuật toán. Y. Lucet đưa ra phép biến đổi Legendre rời rạc trong thời gian tuyến tính [@lucet1997].

## Đi tiếp từ đây

Các hằng số $\mu$ và $L$ của @sec:cvxf-strong-smooth cho tốc độ của phương pháp gradient ở Chương 6, và bổ đề giảm là bước đầu tiên của mỗi chứng minh của nó. Chương 3 viết điều kiện cực tiểu trên một tập lồi $C$ thành $-\nabla f(x) \in N_C(x)$, với một hàm lồi khả vi $f$ điều này là $0 \in \partial f(x) + N_C(x)$. Chương 4 xây dựng bài toán đối ngẫu từ các hàm liên hợp, và việc phép lấy liên hợp đổi chỗ $\mu$ và $\frac1L$ làm cho bài toán đối ngẫu của một bài toán lồi mạnh trở nên trơn. Chương 10 dùng dưới gradient trong phương pháp dưới gradient và trong các phương pháp gần kề.

## Sách khác

R. Rockafellar [@rockafellar1970, Parts I, III and V] trình bày đầy đủ hàm lồi, liên hợp và dưới vi phân. S. Boyd và L. Vandenberghe [@boyd2004, Chapter 3] cho nhiều ví dụ về hàm lồi, hàm tựa lồi và hàm lõm loga, cùng các quy tắc xây dựng chúng.
