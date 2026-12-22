---
title: "Đi tiếp từ đây"
source: content/C6-signal-processing/99-back/02-c6-where-next.md
source_hash: "fa0ddafa"
translator: agent
reviewed_by: ""
---

Giờ bạn mô tả được một hệ tuyến tính bằng đáp ứng xung và bằng đáp ứng tần số của nó, và quyết định được nó có ổn định không. Bạn lấy mẫu được một tín hiệu và chặn được phần bị mất, đọc được một phổ tính bằng máy, và thiết kế được một bộ lọc cho một mục đích cho trước. Bạn cắt được một âm thanh thành từng đoạn, dựng được một cơ sở sóng con từ một bộ lọc, và phục hồi hoặc nén được một bức ảnh. Bạn đã chứng minh rằng phép cực tiểu hóa $\ell^1$ tìm ra một vectơ thưa từ ít phép đo khi ma trận có tính đẳng cự hạn chế, và rằng các ma trận ngẫu nhiên có đủ nhiều hàng có tính chất này với xác suất cao. Các kỹ năng này mở ra nhiều con đường.

## C5 Phân tích dữ liệu

Mục 10.9 đã nêu tên hai láng giềng của cột mốc. Bổ đề Johnson-Lindenstrauss đưa nhiều điểm vào một không gian ít chiều mà gần như giữ nguyên khoảng cách giữa chúng, với cùng loại chặn đuôi như ở Mục 10.6. Hoàn thiện ma trận điền vào các chỗ trống của một bảng có hạng thấp, với chuẩn hạt nhân thay cho chuẩn 1. C5 Phân tích dữ liệu chứng minh bổ đề này trong Chương 10 và nghiên cứu bài toán hoàn thiện ma trận trong Chương 12, cùng nhiều phương pháp khác để tìm cấu trúc trong dữ liệu. Cuốn đó cần P2 Thống kê và D3 Lý thuyết đồ thị, cùng với C3 và C4.

## D5 Lý thuyết mã

Một mã cũng khôi phục một thông điệp từ các phép đo tuyến tính khi có ít phần tử bị sai. Hội chứng của một từ nhận được chỉ phụ thuộc vào các lỗi, và phép giải mã tìm lỗi thưa nhất có hội chứng đó. D5 Lý thuyết mã nghiên cứu cùng câu hỏi ấy trên các trường hữu hạn, nơi không chuẩn nào giúp được và đại số làm công việc đó. Cuốn đó cần D2 Tổ hợp và A5 Lý thuyết Galois.

## N13 Giải tích điều hòa

Chương 7 đã chỉ ra rằng các sóng con lập thành một cơ sở của $L^2(\mathbb{R})$, và Chương 6 đã dùng biến đổi Hilbert trên cùng không gian đó. N13 là cuốn sách của bộ sách về các toán tử như biến đổi Hilbert trên các không gian $L^p$. Cuốn đó chỉ cần N8 và bao đóng của nó. Cuốn này chưa được viết.

## N24 Phương trình tích phân

Mục 3.6 đã giải các hệ Toeplitz hữu hạn. N24 là cuốn sách về các phương trình tích phân, và kế hoạch của nó có các ma trận Toeplitz vô hạn như những toán tử. Cuốn đó chỉ cần N8 và bao đóng của nó. Cuốn này chưa được viết.

## C24 Lý thuyết điều khiển

Các Chương 1, 4 và 5 coi một hệ là đã cho và định hình đầu ra của nó bằng một bộ lọc. Lý thuyết điều khiển đưa đầu ra trở lại đầu vào để lái hệ. C24 là cuốn sách của bộ sách về chủ đề này. Cuốn đó cần N10, C4 và P4. Cuốn này chưa được viết, và cuốn sách bạn đang đọc không khẳng định gì về nội dung của nó.

## Chọn một con đường

Nếu bạn thích các bộ lọc và các sai số làm tròn, hãy trở lại C3 và đọc lại các chương về phương pháp lặp với các ma trận Toeplitz trong đầu. Nếu bạn thích các ma trận ngẫu nhiên của Chương 10, hãy đọc C5. Nếu bạn thích tính duy nhất của cách biểu diễn thưa nhất, hãy đọc D5. Nếu bạn thích các chứng minh của các Chương 6 và 7, hãy đọc tiếp N7 Giải tích hàm, ngoài các chương mà cuốn sách này đã dùng, và sau này đọc N13 khi cuốn đó được viết.

## Sách

Oppenheim và Schafer [@oppenheimschafer2010] là cuốn sách chuẩn cho kỹ sư về các hệ, các bộ lọc và phép biến đổi rời rạc, với nhiều bài tập. Mallat [@mallat2009] bao quát phần lớn các Phần III và IV, từ giải tích thời gian-tần số đến sóng con và các biểu diễn thưa. Daubechies [@daubechies1992] viết mười bài giảng về khung và sóng con, với cách dựng các cơ sở của bà. Gröchenig [@grochenig2001] trình bày giải tích thời gian-tần số với đầy đủ chứng minh, và đi xa hơn Chương 6 rất nhiều. Foucart và Rauhut [@foucartrauhut2013] chứng minh cẩn thận các định lý của lấy mẫu nén, từ tính chất không gian null đến các hàng ngẫu nhiên của ma trận Fourier.
