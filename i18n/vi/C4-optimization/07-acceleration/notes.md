---
title: "Ghi chú"
source: content/C4-optimization/07-acceleration/notes.md
source_hash: "26ae9f41"
translator: agent
reviewed_by: ""
---

## Lịch sử

B. Polyak đưa ra phương pháp quả cầu nặng năm 1964 [@polyak1964]. Ông suy ra nó từ chuyển động của một vật có ma sát, chứng minh tốc độ của nó trên các hàm bậc hai, và chứng minh cùng tốc độ đó gần một cực tiểu của một hàm trơn có ma trận Hesse xác định dương. Trên các hệ tuyến tính, phép lặp Chebyshev của C3 đã đạt cùng hệ số này vài năm trước đó, với các hệ số thay đổi ở mỗi bước.

A. Nemirovski và D. Yudin xây dựng một lý thuyết về độ phức tạp của các bài toán lồi trong một cuốn sách xuất bản bằng tiếng Nga năm 1979 [@nemirovski1983]. Họ cố định một mô hình phương pháp chỉ biết về hàm qua các giá trị và gradient của nó, và chứng minh các cận dưới đúng với mọi phương pháp như vậy. Với các hàm lồi trơn, cận có bậc $1/k^2$, và không phương pháp gradient đơn giản nào thời đó đạt tới nó. Y. Nesterov tìm ra một phương pháp đạt tới cận này năm 1983 [@nesterov1983]. Phương pháp của ông dùng dãy $t_k$ của @sec:nest-method và tìm bước bằng cách chia đôi, nên không cần $L$. Cuốn sách của ông [@nesterov2018] đưa ra các hàm xấu nhất của @sec:nest-lower-bounds, phương pháp với động lượng hằng, và các dãy ước lượng đằng sau các chứng minh của ông.

A. Beck và M. Teboulle viết phương pháp với một bước gần kề năm 2009 và gọi nó là FISTA [@beck2009]. Dạng của họ, với dãy $t_k$ và một chứng minh ngắn, đã biến phương pháp thành một công cụ chuẩn trong xử lý tín hiệu và thống kê. B. O'Donoghue và E. Candès giải thích các gợn sóng của phương pháp trên các hàm lồi mạnh là dao động của một khối lượng có quá ít ma sát, và đề xuất khởi động lại khi giá trị tăng [@odonoghue2015]. W. Su, S. Boyd và E. Candès chỉ ra rằng phương pháp đi theo phương trình vi phân $\ddot x + (3/t) \dot x + \nabla f(x) = 0$ khi bước tiến về không [@su2016]. L. Lessard, B. Recht và A. Packard nghiên cứu các phương pháp như những hệ phản hồi của lý thuyết điều khiển, và tìm ra hàm một biến trên đó quả cầu nặng đi theo chu trình [@lessard2016]. Công cụ của họ, các ràng buộc bậc hai tích phân, tìm tốc độ của một phương pháp bằng nghiệm của một bài toán quy hoạch nửa xác định nhỏ. O. Devolder, F. Glineur và Y. Nesterov chỉ ra rằng các phương pháp nhanh tích lũy sai số của một gradient không chính xác, còn phương pháp hạ gradient thì không [@devolder2014]. Khi có sai số, phương pháp tốt nhất phải cân bằng giữa tốc độ và độ bền vững.

## Đi tiếp từ đây

Chương 8 dùng đạo hàm cấp hai. Phương pháp Newton loại bỏ sự phụ thuộc vào $\kappa$ ở gần một cực tiểu. Chương 10 thêm một bước gần kề vào phương pháp Nesterov và thu được FISTA cho lasso, với hàm Lyapunov của @prop:nest-lyapunov và với khởi động lại thích nghi. Chương 11 thay gradient bằng một ước lượng ngẫu nhiên. Các phương pháp thích nghi của nó giữ một số hạng động lượng, và nhiễu giới hạn những gì tăng tốc có thể đạt được, như @sec:nest-restart đã nói về sai số trong gradient. Các phương pháp có động lượng là các phương pháp chuẩn để huấn luyện mạng nơ-ron, một ứng dụng mà lý thuyết của chương này không bao quát, vì các bài toán đó không lồi.

## Sách khác

Y. Nesterov [@nesterov2018, Chapter 2] chứng minh các cận dưới và tốc độ của các phương pháp tăng tốc bằng các dãy ước lượng. B. Polyak [@polyak1987] trình bày quả cầu nặng và phân tích địa phương của nó. A. Beck [@beck2017] chứng minh tốc độ của FISTA và các biến thể của nó với đầy đủ chi tiết. J. Nocedal và S. Wright [@nocedal2006, Chapter 5] mô tả phương pháp gradient liên hợp và các biến thể phi tuyến của nó, những phương pháp mà @sec:nest-link-c1 so sánh với động lượng.
