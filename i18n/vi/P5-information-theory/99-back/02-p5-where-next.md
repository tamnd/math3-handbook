---
title: "Đi tiếp từ đây"
source: content/P5-information-theory/99-back/02-p5-where-next.md
source_hash: "fa63a1fe"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể đo thông tin, nén một nguồn xuống tới entropy của nó, và chứng minh một kênh có thể chở thông tin nhanh đến mức nào. Bạn cũng biết một vài mã đạt tới cận. Các kỹ năng này mở ra nhiều con đường.

## Lý thuyết mã hiện đại

Mục 9.7 dựng các mã của Arıkan cho kênh xóa. P19 Lý thuyết mã hiện đại chứng minh định lý đầy đủ, cho mỗi kênh đối xứng có bảng chữ cái đầu vào gồm hai chữ cái, và đây là cột mốc của cuốn sách ấy. P19 cũng có các mã trên đồ thị thưa, những mã nằm trong điện thoại và đĩa, và các mã Reed-Muller. Cuốn sách ấy trở lại với câu hỏi của Mục 9.4: một mã với 1000 chữ cái có thể gần dung lượng đến mức nào? P19 cũng cần D5.

## Tổ hợp cộng tính

Mục 3.8 có bất đẳng thức Ruzsa cho entropy. D8 Tổ hợp cộng tính nghiên cứu các tập $A$ trong một nhóm sao cho tập tổng $A + A$ nhỏ. Cột mốc của cuốn sách ấy là định lý của Gowers, Green, Manners và Tao mà Mục 3.8 phát biểu: trên trường có hai phần tử, một tập như vậy được phủ bởi ít lớp kề của một nhóm con nhỏ. Chứng minh thay tập hợp bằng một biến ngẫu nhiên và làm việc với entropy từ đầu đến cuối. D8 cũng cần D7, N8, N16 và A3.

## D5 Lý thuyết mã

Cuốn sách này chứng minh rằng có các mã tốt, nhưng một mã ngẫu nhiên không có bộ giải mã nhanh. D5 có các mã mang cấu trúc đại số, như mã Reed-Solomon, và giải mã chúng nhanh. Cuốn sách ấy hỏi một mã luôn luôn sửa được bao nhiêu lỗi, chứ không phải hầu như luôn sửa được bao nhiêu lỗi. Cột mốc của nó là thuật toán Guruswami-Sudan. D5 cần D2 Tổ hợp và A5 Lý thuyết Galois, và không cần cuốn sách này.

## P3 Lý thuyết xác suất

Trong cuốn sách này, một biến ngẫu nhiên có hữu hạn giá trị, hoặc có một mật độ. P3 có lý thuyết tổng quát với các độ đo, và cùng với nó là luật mạnh số lớn, martingale và độ lệch lớn. Định lý Sanov trong P3 là dạng tổng quát của phép đếm các kiểu ở Mục 4.5. P3 cần N6 Độ đo.

## P8 Xác suất nhiều chiều

Entropy của một biến ngẫu nhiên dương là một công cụ để chặn xác suất của các độ lệch lớn. P8 dùng entropy này để chỉ ra rằng một hàm của nhiều biến độc lập gần như là hằng số, nếu không biến riêng lẻ nào có nhiều ảnh hưởng. Trong P8, bất đẳng thức Pinsker của Mục 2.7 được chứng minh theo một cách khác. Cột mốc của P8 là định lý độ đo trội của Talagrand. P8 cần P3 và N7 Giải tích hàm.

## N16 Lý thuyết ergodic

Mục 4.8 phát biểu định lý Shannon-McMillan-Breiman. N16 chứng minh định lý này cho mỗi hệ ergodic. Trong N16, entropy là entropy của một ánh xạ, và đại lượng này cho thấy rằng hai phép dịch làm từ hai đồng xu có entropy khác nhau thì không đẳng cấu. Cột mốc của N16 là định lý hồi quy bội Furstenberg. Định lý này cho những cấp số cộng dài trong các tập hợp lớn gồm các số nguyên. N16 cần N10, N7 và P3.

## Thống kê toán học

Mục 8.7 chứng minh rằng không hàm ước lượng nào có thể tốt hơn một cận, và chứng minh dựa vào bất đẳng thức Fano. P7 Thống kê toán học có những cận chặt hơn thuộc loại này. Cột mốc của cuốn sách ấy là định lý Hájek-Le Cam cho các mô hình trông giống một mô hình chuẩn khi mẫu lớn. P7 cần P2 Thống kê và P3.

## C9 Mật mã học

Một hệ mã phải giấu một thông điệp, nên bản mã không được nói lên điều gì về thông điệp ấy. Theo ngôn ngữ của cuốn sách này, thông tin tương hỗ giữa thông điệp và bản mã phải bằng 0. Shannon chứng minh rằng một hệ mã hoàn hảo cần một khóa dài bằng thông điệp. C9 bắt đầu từ đó, rồi tìm những hệ mã có khóa ngắn mà chỉ kẻ địch có quá nhiều thời gian mới phá được. C9 cần T4 và P1.

## Tính toán lượng tử

Một hệ lượng tử cũng có entropy. Entropy này đến từ một ma trận chứ không phải từ một danh sách xác suất, và entropy của một phần có thể lớn hơn entropy của toàn thể. C38 Tính toán lượng tử xét các ma trận như vậy, các kênh của chúng và các mã cho bit lượng tử. Cuốn sách ấy cần C14, D5 và D14.

## F5 Tính toán được

Chương 6 nén một văn bản mà không biết phân phối của nó. Ta cũng có thể hỏi chương trình ngắn nhất in ra văn bản ấy là gì. F5 chứng minh rằng không thuật toán nào tìm được độ dài của chương trình này, và phần lớn các từ không có chương trình ngắn. F5 cần F2 Logic.

## Các sách khác

Bốn cuốn sách bao quát phần lớn nội dung của cuốn này, mỗi cuốn có thứ tự và phong cách riêng.

- T. Cover và J. Thomas, *Elements of Information Theory*, là cuốn sách chuẩn dễ gần, với hàng trăm bài tập và các chương về cá cược và về thị trường chứng khoán.
- Y. Polyanskiy và Y. Wu, *Information Theory: From Coding to Learning*, hiện đại và tổng quát hơn, và mạnh về các mã ngắn và về thống kê.
- I. Csiszár và J. Körner, *Information Theory: Coding Theorems for Discrete Memoryless Systems*, làm hầu như mọi thứ bằng các kiểu, và các cận của nó đúng với mỗi độ dài.
- A. El Gamal và Y.-H. Kim, *Network Information Theory*, bắt đầu từ chỗ Chương 12 kết thúc, và là nơi để tra xem người ta biết gì về một mạng.

Hãy đọc lại ghi chép của bạn với một câu hỏi trong đầu. Với mỗi định lý mã hóa, những từ nào là điển hình, và có bao nhiêu từ như vậy? Ai trả lời được câu hỏi này thì tìm lại được phần lớn các tốc độ của cuốn sách này mà không cần công thức.
