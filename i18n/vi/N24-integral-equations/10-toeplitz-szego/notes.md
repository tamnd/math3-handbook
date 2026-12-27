---
title: "Ghi chú"
source: content/N24-integral-equations/10-toeplitz-szego/notes.md
source_hash: "fade739e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Otto Toeplitz bắt đầu nghiên cứu các dạng $\sum_{j, k} a_{j-k} x_j y_k$ ở Göttingen trong công trình năm 1907 của ông. Ông muốn có các ví dụ cụ thể cho lý thuyết của David Hilbert về các dạng có vô hạn biến. Ông gọi chúng là các dạng L, vì các hệ số của chúng đến từ một chuỗi Laurent [@deiftitskrasovsky2013]. Một bài báo dài hơn ra đời năm 1911 [@toeplitz1911a].

Szegő chứng minh định lý giới hạn thứ nhất cho các ký hiệu dương liên tục năm 1915 [@szego1915]. Trước đó, George Pólya đã nêu kết quả này thành một giả thuyết. Năm 1920, Szegő tìm ra phân bố của các trị riêng. Cuốn [@grenanderszego1958] tập hợp lý thuyết này cùng với các ứng dụng của nó trong thống kê.

Định lý mạnh bắt nguồn từ lý thuyết về nam châm (@sec:tplz-link-magnet). Lars Onsager và Bruria Kaufman cần giới hạn của một định thức Toeplitz để tính độ từ hóa. Qua Shizuo Kakutani, câu hỏi đến với Szegő, và ông trả lời câu hỏi đó cho các ký hiệu dương có đạo hàm thỏa mãn một điều kiện Hölder [@szego1952]. Năm 1954, Mark Kac đưa ra một chứng minh dùng được cả cho các ký hiệu phức [@kac1954]. Sau đó nhiều tác giả đã làm yếu bớt điều kiện về ký hiệu. Bài tổng quan [@deiftitskrasovsky2013] kể lại chi tiết lịch sử này.

Các toán tử đến với chủ đề này muộn hơn. Philip Hartman và Aurel Wintner nghiên cứu phổ của các ma trận Toeplitz với tư cách là các toán tử năm 1950, và tìm được toàn bộ phổ cho các ký hiệu thực năm 1954 [@hartmanwintner1950; @hartmanwintner1954]. Bài báo thứ hai của họ cũng có một chứng minh rằng chỉ các ký hiệu bị chặn mới cho các toán tử bị chặn [@axler2010]. Arlen Brown và Paul Halmos viết bài báo mở đầu việc nghiên cứu đại số của các toán tử này [@brownhalmos1964]. Phương trình $S^* A S = A$ và định lý về các tích được lấy từ bài báo đó. Các định lý về toán tử Hankel có từ năm 1957 và năm 1958 [@nehari1957; @hartman1958].

Harold Widom chứng minh định lý giới hạn mạnh bằng các toán tử năm 1976, kể cả cho các ký hiệu có giá trị là ma trận [@widom1976]. Vết của một hoán tử và định thức của bốn hàm mũ thuộc về công trình của Helton và Howe [@heltonhowe1973]. Borodin và Okounkov tìm ra công thức của họ năm 2000, khi trả lời một câu hỏi của Alexander Its và Percy Deift [@borodinokounkov2000]. Về sau người ta nhận ra rằng Geronimo và Case đã có công thức này năm 1979 [@geronimocase1979].

## Đi tiếp từ đây

Chương 9 phân tích một ký hiệu trên đường thẳng thành nhân tử theo cùng cách mà @eq:tplz-factors làm trên đường tròn, và dùng phân tích này để giải các phương trình tích phân trên nửa đường thẳng. Chương 11 hỏi: với những ký hiệu liên tục nào thì $T(a)$ khả nghịch, nếu không kể một phần hữu hạn chiều? Câu trả lời là: khi và chỉ khi $a$ không có không điểm trên đường tròn. Khi đó chỉ số là số vòng mà đường cong $a(\mathbb{T})$ quay quanh 0, lấy dấu ngược lại. Toán tử compact $H(a) H(\tilde b)$ của @cor:tplz-product-error là lý do khiến một định lý như vậy có thể có được.

Các thương $D_{n+1}/D_n$ và các đa thức tốt nhất của chúng là điểm khởi đầu của lý thuyết các đa thức trực giao trên đường tròn. Cuốn [@simon2005b] bắt đầu từ đó và có sáu chứng minh của định lý giới hạn mạnh. Các định thức Toeplitz cũng mô tả các trị riêng của các ma trận unita ngẫu nhiên: $D_n(a)$ là giá trị trung bình của $\prod_j a(z_j)$ trên các trị riêng $z_1, \dots, z_n$ của một ma trận như vậy.

## Sách khác

Cuốn [@bottchersilbermann2006] là cuốn sách chuẩn về các toán tử Toeplitz và các định thức Toeplitz. Cuốn sách có mọi định lý của chương này, kể cả những định lý mà ta chỉ phát biểu, và nhiều định lý khác cho các ký hiệu không trơn. Cuốn [@douglas1998] là một giáo trình về các toán tử trong không gian Hilbert, với hai chương cuối nói về không gian Hardy và toán tử Toeplitz. Cuốn [@grenanderszego1958] cũ hơn và chỉ dùng giải tích cổ điển. Cuốn [@mccoywu1973] suy ra các định thức cho nam châm phẳng.

Trong Mathlib [@mathlib2026], các hệ số Fourier trên đường tròn là `fourierCoeff`. Đẳng thức Parseval là `tsum_sq_fourierCoeff`, cùng với `hasSum_sq_fourierCoeff` cho sự hội tụ. Toán tử liên hợp của một toán tử là `ContinuousLinearMap.adjoint`. Với ma trận, quy tắc $\det(I + UV) = \det(I + VU)$ là `Matrix.det_one_add_mul_comm`. Mathlib không có không gian Hardy trên đường tròn, không có toán tử Toeplitz và toán tử Hankel, và không có định thức của toán tử đồng nhất cộng một toán tử lớp vết.
