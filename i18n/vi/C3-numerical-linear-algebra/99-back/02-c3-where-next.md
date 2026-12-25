---
title: Đi tiếp từ đây
source: content/C3-numerical-linear-algebra/99-back/02-c3-where-next.md
source_hash: "21b8c25f"
translator: agent
reviewed_by: ""
---

Giờ bạn đã đo được độ lớn của một vectơ, một ma trận và một sai số, tìm được số điều kiện của một bài toán, và phân biệt được một thuật toán ổn định ngược với một thuật toán không ổn định. Bạn giải được một hệ tuyến tính bằng LU hoặc Cholesky, một bài toán bình phương tối thiểu bằng QR, và một bài toán đặt không chỉnh bằng SVD và chỉnh hóa Tikhonov. Bạn chặn được một trị riêng dịch chuyển bao xa khi ma trận thay đổi, và bạn biết thuật toán QR tìm tất cả các trị riêng của một ma trận đầy ra sao. Bạn lưu được một ma trận thưa, sắp thứ tự nó để các nhân tử của nó vẫn thưa, và giải được một hệ thưa lớn bằng một phép lặp: một phép lặp cổ điển, GMRES, hoặc phương pháp gradient liên hợp với một bộ tiền điều kiện. Bạn chứng minh được cận của phương pháp gradient liên hợp bằng đa thức Chebyshev và dùng nó để dự đoán số bước. Những kỹ năng này mở ra nhiều con đường.

## C10 Phương trình đạo hàm riêng số

Bài toán mẫu của các Chương 8, 9, 12 và 13 là toán tử Laplace rời rạc trên một lưới vuông. C10 dựng những hệ như vậy từ nhiều phương trình đạo hàm riêng, bằng sai phân hữu hạn, phần tử hữu hạn và phương pháp phổ, và chứng minh rằng nghiệm của chúng hội tụ về nghiệm của phương trình. Chương của nó về hệ rời rạc giải các hệ này bằng phương pháp gradient liên hợp và phương pháp đa lưới. Phương pháp đa lưới được nhắc tên trong các Chương 9 và 13 của cuốn sách này, và nó cho một số bước không tăng theo kích thước của lưới. Các hệ điểm yên ngựa của Chương 13 trở lại trong C10 dưới dạng các phương pháp phần tử hữu hạn hỗn hợp. C10 cần N11 Phương trình eliptic cùng với cuốn sách này.

## C5 Phân tích dữ liệu

Một bảng dữ liệu là một ma trận, và các phương pháp của C5 là các phép phân tích của cuốn sách này áp dụng cho nó. Hồi quy bình phương tối thiểu là Chương 4, và phân tích thành phần chính là SVD cắt cụt của Chương 5, với định lý của Eckart và Young làm nền tảng. Hồi quy ridge là chỉnh hóa Tikhonov của Chương 5, và phân cụm phổ dùng các vectơ riêng của ma trận Laplace của một đồ thị, mà phương pháp Lanczos của Chương 10 tìm ra. C5 cần P2 Thống kê, C4 Tối ưu hóa và D3 Lý thuyết đồ thị cùng với cuốn sách này.

## C6 Xử lý tín hiệu

Một bộ lọc là một ma trận có cấu trúc: một ma trận Toeplitz, hoặc một ma trận tuần hoàn mà biến đổi Fourier nhanh chéo hóa được. C6 dùng các cấu trúc này để áp dụng một bộ lọc trong $O(n \log n)$ phép tính, và nó dùng bình phương tối thiểu và SVD của các Chương 4 và 5 để thiết kế bộ lọc và khử nhiễu. Cột mốc của nó, việc khôi phục chính xác một vectơ thưa bằng phép cực tiểu hóa $\ell_1$, cần các giá trị kỳ dị của một ma trận có số cột nhiều hơn số hàng rất nhiều, và các cận của Chương 5. C6 là một cuốn sách của năm thứ tư, và nó cần N8 Giải tích Fourier, P1 Xác suất và C4 Tối ưu hóa cùng với cuốn sách này.

## C26 Đại số tuyến tính số ngẫu nhiên

Chương 5 phát biểu SVD ngẫu nhiên của A2, Mục 14.5, và Chương 10 dựng các không gian con Krylov mà một phương pháp khối dùng đến. C26 chứng minh vì sao một bản phác thảo ngẫu nhiên của một ma trận lớn giữ lại thông tin mà ta cần. Nó chứng minh cận của Halko, Martinsson và Tropp cho thuật toán tìm miền ảnh ngẫu nhiên, dùng các phép nhúng không gian con để giải bài toán bình phương tối thiểu nhanh hơn QR, và đưa ra các bộ giải nhanh cho hệ Laplace. Đây là một tập nghiên cứu, và nó cần P8 Xác suất nhiều chiều cùng với cuốn sách này.

## Bên cạnh cuốn sách này

C4 Tối ưu hóa là một cuốn sách của cùng năm học. Phương pháp Newton và các phương pháp điểm trong của C4 giải một hệ tuyến tính ở mỗi bước, thường là một hệ xác định dương hoặc một hệ điểm yên ngựa. Chúng dùng các phương pháp của các Chương 3, 12 và 13. Cận của phương pháp gradient liên hợp và tốc độ của phương pháp Nesterov trong C4 phụ thuộc vào số điều kiện $\kappa$ theo cùng một cách. Trong cả hai, số bước tăng như $\sqrt{\kappa}$, chứ không như $\kappa$. D3 Lý thuyết đồ thị nghiên cứu các đồ thị như những đồ thị mà Chương 8 vẽ ra từ mẫu phần tử khác không của một ma trận thưa. Chương của nó về đồ thị và ma trận chặn các trị riêng của ma trận Laplace của một đồ thị, một họ hàng gần của ma trận của bài toán mẫu.
