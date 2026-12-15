---
title: Ghi chú
source: content/N2-multivariable-calculus/07-extrema/notes.md
source_hash: "5af08839"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phương pháp bình phương tối thiểu ra đời trước giải tích nhiều biến ở dạng hiện đại. Legendre công bố phương pháp này năm 1805, trong một phụ lục của một công trình về quỹ đạo của sao chổi [@legendre1805]. Ông chọn các ẩn sao cho tổng bình phương các sai số nhỏ nhất, và cho các đạo hàm theo từng ẩn bằng không, điều này cho hệ phương trình chuẩn của @sec:ext-least-squares. Gauss đặt cơ sở xác suất cho phương pháp trong lý thuyết chuyển động của các hành tinh năm 1809, và viết ở đó rằng ông đã dùng nó từ năm 1795 [@gauss1809].

Dấu của một dạng toàn phương, thứ quyết định tiêu chuẩn đạo hàm cấp hai, được làm rõ trong thế kỷ mười chín. Năm 1852 Sylvester chứng minh rằng số các bình phương dương và số các bình phương âm trong một dạng không phụ thuộc vào cách chọn biến [@sylvester1852]. Luật quán tính này làm cho các loại trong @sec:ext-quadratic được xác định đúng đắn. Trong cuốn giải tích của Genocchi năm 1884, Peano thêm vào các ghi chú với những phản ví dụ cho các giáo trình thời đó [@genocchi1884]. Trong số đó có một phê phán đối với khẳng định rằng cực tiểu dọc theo mỗi đường thẳng qua một điểm cho cực tiểu tại điểm đó, khẳng định bị bác bỏ bởi @ex:ext-peano.

Cauchy đề xuất phương pháp hạ gradient trong một ghi chú năm 1847, như một phương pháp giải hệ phương trình: ông làm cho tổng bình phương của các phương trình nhỏ dần từng bước [@cauchy1847]. Phương pháp này trở lại cùng với máy tính của thế kỷ hai mươi. Rosenbrock đưa ra thung lũng cong của mình năm 1960 như một phép thử khó cho các phương pháp như vậy [@rosenbrock1960], và Armijo công bố quy tắc quay lui năm 1966 [@armijo1966].

Lập luận về đèo trong @exr:ext-mountain-pass bắt nguồn từ Courant, người đã dùng minimax trên các đường đi cho các mặt cực tiểu không ổn định trong cuốn sách năm 1950 của ông [@courant1950]. Ambrosetti và Rabinowitz chứng minh phiên bản vô hạn chiều năm 1973 [@ambrosetti1973]. Nó trở thành một công cụ chuẩn để tìm nghiệm của các phương trình vi phân phi tuyến như những điểm yên ngựa của một năng lượng.

## Đi tiếp từ đây

Chương 8 lại dùng ma trận Hesse trong phương pháp Newton trong $\mathbb{R}^n$, phương pháp giải $\nabla f = \mathbf{0}$ trong vài bước, trong khi phương pháp hạ gradient cần hàng nghìn bước. Chương 9 tìm các cực trị của một hàm trên một đường cong hay một mặt, chẳng hạn đường tròn biên của @ex:ext-disc, bằng nhân tử Lagrange. Các tập về tối ưu hóa trình bày đầy đủ các hàm lồi và phương pháp hạ gradient, với nhiều biến thể của nó. Tiêu chuẩn đạo hàm cấp hai trở lại trong việc nghiên cứu các trạng thái cân bằng của hệ cơ học, nơi một cực tiểu của năng lượng là một trạng thái ổn định.

## Sách khác

[@hubbard2015, Chapter 3] trình bày dạng toàn phương, việc phân loại điểm tới hạn và cực trị có điều kiện, với nhiều ví dụ giải chi tiết. [@spivak1965] và [@rudin1976] ngắn gọn hơn và để phần lớn nội dung này cho bài tập. [@nocedal2006] là giáo trình chuẩn về tối ưu hóa số: sách trình bày tìm kiếm theo đường với điều kiện Armijo, tốc độ hội tụ của phương pháp hạ gradient và phương pháp Newton. [@boyd2004] trình bày sâu về hàm lồi và các bài toán lồi, và văn bản của sách được cung cấp miễn phí trên mạng.
