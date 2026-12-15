---
title: Ghi chú
source: content/A1-linear-algebra/11-least-squares/notes.md
source_hash: "627869e9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Adrien-Marie Legendre công bố phương pháp này vào năm 1805, trong phụ lục của một cuốn sách về quỹ đạo của sao chổi, và đặt cho nó cái tên “méthode des moindres quarrés” [@legendre1805]. Ông trình bày nó như một quy tắc để xử lý một hệ có nhiều phương trình hơn ẩn, viết ra hệ phương trình chuẩn, và nhận xét rằng với một ẩn, quy tắc này cho giá trị trung bình. Carl Friedrich Gauss công bố phương pháp vào năm 1809 trong cuốn sách của ông về chuyển động của các hành tinh [@gauss1809]. Trong đó ông viết rằng ông đã dùng nó từ năm 1795. Ông cũng đưa ra một lý giải xác suất cho nó: nếu sai số đo tuân theo quy luật mà ngày nay ta gọi là phân phối chuẩn, thì bình phương tối thiểu cho các giá trị có khả năng xảy ra cao nhất của các ẩn. Legendre phản đối việc Gauss nhận quyền ưu tiên. Stephen Stigler [@stigler1981] xem xét các bằng chứng và kết luận rằng nhiều khả năng Gauss đã dùng phương pháp này trước năm 1805, nhưng Legendre là người đầu tiên công bố nó và cho thấy nó hữu ích đến mức nào.

Ứng dụng nổi tiếng nhất đến rất sớm. Giuseppe Piazzi phát hiện hành tinh lùn Ceres vào ngày 1 tháng 1 năm 1801 và theo dõi nó trong khoảng sáu tuần, trên một cung nhỏ của quỹ đạo, cho đến khi nó khuất vào ánh sáng Mặt Trời. Gauss tính một quỹ đạo từ số ít quan sát này, và cuối năm 1801 các nhà thiên văn tìm lại được Ceres ở gần chỗ ông dự đoán. Phương pháp tính quỹ đạo của ông không chỉ là bình phương tối thiểu, nhưng việc khớp một mô hình với số quan sát nhiều hơn số ẩn nằm ở trung tâm của nó. @fig:orbit-fit dùng các quan sát mô phỏng, không phải các quan sát của Piazzi.

Chuỗi Fourier bắt nguồn từ công trình của Joseph Fourier về sự truyền nhiệt trong những thập niên đầu của thế kỷ 19. Dạng rời rạc của @sec:approximation, với các tổng trên các mẫu thay cho tích phân, là dạng mà máy tính dùng. Biến đổi Fourier nhanh tính mọi hệ số của $N$ mẫu với khoảng $N\log_2 N$ phép tính thay cho $N^2$.

Mặt tính toán số xuất hiện muộn hơn nhiều. Peter Läuchli đưa ra ma trận của ông vào năm 1961 để cho thấy sự mất độ chính xác của hệ phương trình chuẩn. Năm 1965, Gene Golub chỉ ra cách giải bài toán bình phương tối thiểu bằng các phép phản xạ Householder, và phương pháp đó, cùng với phân tích sai số của nó, trở thành phương pháp chuẩn [@bjorck1996]. Cận của @prop:lsq-sensitivity, chỉ với thay đổi của $\mathbf{b}$, là phần đơn giản của lý thuyết. Lý thuyết đầy đủ, với các thay đổi của $A$ và số hạng $\kappa(A)^2\tan\theta$, nằm trong [@higham2002, Chapter 20].

## Đi tiếp từ đây

Chương 12 chứng minh rằng $A^{\mathsf T}A$ đối xứng và nửa xác định dương, và xác định dương khi và chỉ khi các cột của $A$ độc lập tuyến tính. Chương đó cũng đưa ra phân tích Cholesky, cách nhanh để giải hệ phương trình chuẩn khi $\kappa(A)$ nhỏ. Chương 13 đưa ra phân tích giá trị kỳ dị. Nhờ nó, số điều kiện của @sec:conditioning có định nghĩa của mình, đẳng thức $\kappa(A^{\mathsf T}A) = \kappa(A)^2$ có chứng minh, và giả nghịch đảo cho nghiệm bình phương tối thiểu có độ dài nhỏ nhất khi các cột của $A$ phụ thuộc tuyến tính, như trong @ex:lsq-normal-dependent.

Trong thống kê, đường hồi quy và phép khớp đa thức là hồi quy tuyến tính. Tập về thống kê thêm vào một mô hình của sai số, và chứng minh rằng dưới những giả thiết đơn giản, bình phương tối thiểu cho các ước lượng tuyến tính không chệch có phương sai nhỏ nhất. Các tập về giải tích số và đại số tuyến tính số nghiên cứu các thuật toán của @sec:least-squares-qr cho các ma trận lớn và thưa. Tập về tối ưu hóa xét các bài toán bình phương tối thiểu có ràng buộc và các mô hình không tuyến tính theo các ẩn, chẳng hạn khoảng cách thật tới một đường tròn trong @sec:fitting. Giải tích tiếp nối @sec:approximation với chuỗi Fourier của hàm số và sự hội tụ của chúng.

## Sách khác

[@strang2023, Chapter 4] trình bày bình phương tối thiểu như một phép chiếu, với đường hồi quy và nhiều hình vẽ. [@trefethenbau1997, Lectures 11 and 18] giải bài toán bình phương tối thiểu bằng QR và bằng phân tích giá trị kỳ dị, và phân tích tính điều kiện của chúng bằng góc $\theta$ của @sec:conditioning. [@bjorck1996] là tài liệu tham khảo chuẩn về các phương pháp số cho bình phương tối thiểu, gồm cả bài toán có trọng số, có ràng buộc và thưa. [@huber1981] nghiên cứu các ước lượng ít nhạy với giá trị ngoại lai hơn bình phương tối thiểu, chẳng hạn phương pháp độ lệch tuyệt đối nhỏ nhất của @ex:lsq-other-measures.
