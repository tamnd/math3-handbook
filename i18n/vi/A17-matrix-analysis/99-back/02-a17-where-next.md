---
title: "Đi tiếp từ đây"
source: content/A17-matrix-analysis/99-back/02-a17-where-next.md
source_hash: "963a8787"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể hỏi còn lại gì của hai ma trận khi chỉ biết các trị riêng của chúng. Bạn đã thấy câu trả lời cho một tổng, cho một phép nén, cho một sai số nhỏ và cho một lựa chọn ngẫu nhiên. Các câu hỏi này dẫn tới nhiều cuốn sách khác.

## C3 Đại số tuyến tính số

Chương 6 đã nói một trị riêng có thể dịch chuyển bao xa khi ma trận có sai số. C3 hỏi máy tính tìm trị riêng như thế nào. Nó chứng minh rằng các thuật toán thông dụng cho câu trả lời đúng của một ma trận ở gần ma trận đã cho, và khi đó các cận của Chương 6 hoàn tất lập luận. Nó cũng xét các ma trận xa với chuẩn tắc, và với chúng các cận này yếu. Nó cần C1.

## C4 Tối ưu hóa và C17 Giải tích lồi

Các ma trận nửa xác định dương của Chương 7 tạo thành một nón. C4 tìm giá trị nhỏ nhất của một hàm tuyến tính trên một lát cắt của nón này, và đó là một quy hoạch nửa xác định. C17 đo một ma trận cách biên của nón bao xa. Nó có các đa thức hyperbolic, là họ hàng gần của các đa thức ổn định thực ở Chương 12. C4 cũng cần N2, và C17 cần C4 và N7. Cuốn sách dự kiến C32 đi tiếp tới các tổng bình phương của đa thức.

## P8 Xác suất nhiều chiều

Trong Chương 12 và 13, một ma trận ngẫu nhiên chỉ nhận ít giá trị, và ta hỏi có giá trị nào trong đó là tốt hay không. P8 hỏi một tổng của nhiều ma trận ngẫu nhiên thường lớn tới đâu. Nó dùng các bất đẳng thức vết ở cuối Chương 8, và áp dụng định lý Davis-Kahan của Chương 6 cho dữ liệu. Nó cần P3 và N7. Cuốn sách dự kiến P9 nghiên cứu cả danh sách các trị riêng của một ma trận ngẫu nhiên lớn.

## G16 Hình học symplectic và G26 Hình học lồi

Định lý Schur-Horn của Chương 4 nói rằng các đường chéo có thể có tạo thành một đa diện lồi. G16 chứng minh rằng điều này không phải là ngẫu nhiên. Các ma trận Hermite có các trị riêng cho trước tạo thành một đa tạp symplectic, và ánh xạ lấy đường chéo thuộc một lớp lớn các ánh xạ có ảnh là đa diện lồi. Cùng ý tưởng ấy chỉ ra rằng các trị riêng có thể có của một tổng hai ma trận tạo thành một đa diện lồi. G16 cần G5 và C8. G26 nghiên cứu chính các đa diện lồi, và thể tích của tổng các vật lồi. Nó cần N6.

## F14 Phạm trù monoidal và A11 Nhóm đại số

Số $c_{\lambda \mu}^{\nu}$ của Chương 11 đếm một thứ. Khi nhân hai biểu diễn bất khả quy của nhóm các ma trận khả nghịch, nó cho biết một biểu diễn thứ ba xuất hiện bao nhiêu lần trong tích. F14 nghiên cứu các tích như vậy như một cấu trúc riêng. Cuốn sách dự kiến A11 có các biểu diễn của nhóm này và của các nhóm họ hàng với nó. F14 cần F6 và A8.

## D14 Độ phức tạp tính toán

Các đồ thị của Chương 12 có ít cạnh, và một bước đi trong chúng sớm quên điểm xuất phát. D14 dùng các đồ thị như vậy, được gọi là đồ thị giãn nở, để tiết kiệm bit ngẫu nhiên và bộ nhớ. Nó cần F5, D4 và D12. Cuốn sách dự kiến D22 nói về các đồ thị này từ đầu đến cuối. D9 có chứng minh đầy đủ của định lý độ nhạy, và bước chính của nó là Mục 2.8.

## N7 Giải tích hàm và N12 Lý thuyết phổ

Một ma trận tác động trên một không gian hữu hạn chiều. N7 và N12 lấy một không gian Hilbert, nơi một toán tử có thể có phổ mà không có trị riêng. Nhiều định lý của cuốn sách này vẫn đúng ở đó với “sup” thay cho “max”. Bài toán Kadison-Singer được đặt ra trong khung cảnh này, về các đại số toán tử mà cuốn sách dự kiến N14 nghiên cứu. N7 cũng cần N6, và N12 cần N8.

## Các sách khác

Các cuốn sách sau bao quát phần lớn nội dung của cuốn này, mỗi cuốn có thứ tự và phong cách riêng.

- R. Bhatia, *Matrix Analysis*, gần với cuốn sách này nhất. Sách có tính trội, các chuẩn bất biến, lý thuyết nhiễu và các hàm đơn điệu toán tử, với nhiều biến thể hơn của mỗi định lý.
- R. A. Horn và C. R. Johnson, *Matrix Analysis* và *Topics in Matrix Analysis*, là các bộ tra cứu lớn. Hãy tìm ở đó trước tiên khi cần một sự kiện về một lớp ma trận đặc biệt.
- A. W. Marshall, I. Olkin và B. C. Arnold, *Inequalities: Theory of Majorization and Its Applications*, tập hợp những gì đã biết về tính trội và những nơi dùng nó.
- W. Fulton, *Young Tableaux*, có các bảng của Chương 11 và ý nghĩa của chúng đối với các biểu diễn và đối với hình học.

Hãy đọc lại ghi chép của bạn với một ma trận trong đầu. Hãy lấy ma trận có các hàng $(2, 1)$ và $(1, 2)$, và viết một dòng về nó cho mỗi chương. Hãy nói miền giá trị số của nó là gì, nó có thể có những đường chéo nào trong một cơ sở trực chuẩn khác, và các trị riêng của nó dịch chuyển thế nào. Sau đó hãy làm như vậy với một ma trận lũy linh có hai hàng, và tìm chương đầu tiên mà hai dòng trông khác nhau.
