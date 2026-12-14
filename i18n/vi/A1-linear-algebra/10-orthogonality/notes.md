---
title: Ghi chú
source: content/A1-linear-algebra/10-orthogonality/notes.md
source_hash: "1b7cb046"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phương pháp của @sec:gram-schmidt có trước tên gọi của nó. Pierre-Simon Laplace đã dùng một dạng của nó vào năm 1820, trong một chuyên luận về xác suất, để tách ảnh hưởng của nhiều ẩn trong một bài toán bình phương tối thiểu. Theo ngôn ngữ ngày nay, các bước của ông gần với các bước của quá trình cải biên [@leon2013]. Jørgen Pedersen Gram, một chuyên gia tính toán bảo hiểm người Đan Mạch, gặp bài toán này khi khớp chuỗi với dữ liệu. Trong một luận án năm 1879, được in bằng tiếng Đức năm 1883 [@gram1883], ông dựng lần lượt từng hàm số trực giao đối với một tổng hay một tích phân, rồi khai triển một hàm số theo các hàm đó. Erhard Schmidt đưa quá trình về dạng hiện đại vào năm 1907 [@schmidt1907], cho các hàm số với tích trong $\int f g$, như một bước trong công trình của ông về phương trình tích phân. Chính Schmidt đã viết rằng về bản chất, thủ tục này là của Gram. Tên gọi “Gram-Schmidt” xuất hiện muộn hơn, và dạng ma trận $A = QR$ ra đời cùng với máy tính.

Khái niệm không gian tích trong trừu tượng ra đời từ việc nghiên cứu hàm số. David Hilbert làm việc với các dãy vô hạn có tổng bình phương hữu hạn, và Schmidt cùng Frigyes Riesz mô tả không gian các dãy đó bằng ngôn ngữ hình học, với độ dài, góc và phép chiếu. Các tiên đề của @def:inner-product được phát biểu cho các không gian có số chiều bất kỳ trong những năm 1920 và 1930, bởi John von Neumann cùng những người khác.

Alston Householder đưa ra các phép phản xạ của ông để phân tích ma trận vào năm 1958 [@householder1958]. Ông chứng minh rằng một dãy phép phản xạ đưa một ma trận về dạng tam giác, và so sánh chi phí cùng độ chính xác với các phương pháp khác. Vài năm trước đó, Wallace Givens đã dùng các phép quay phẳng cho cùng mục đích. Phương pháp Householder trở thành cách chuẩn để tính $A = QR$, và qua đó để giải các bài toán bình phương tối thiểu, sau khi Gene Golub dùng nó cho mục đích này vào năm 1965. Việc quá trình Gram-Schmidt cải biên đủ chính xác cho bài toán bình phương tối thiểu, dù ma trận $Q$ của nó không trực giao tới các chữ số cuối, được Åke Björck chứng minh vào năm 1967 [@leon2013].

## Đi tiếp từ đây

Chương 11 chiếu một vectơ $\mathbf{b}$ không thuộc $C(A)$ lên $C(A)$, và nhờ đó tìm nghiệm tốt nhất của một hệ $A\mathbf{x} = \mathbf{b}$ vô nghiệm. Hệ phương trình chuẩn và phân tích $A = QR$ của chương này là hai cách tính nghiệm đó, và sự mất độ chính xác ở @fig:loss-of-orthogonality trở lại ở đó dưới dạng sự khác biệt giữa hai cách. Chương 11 cũng chiếu các hàm số lên các đa thức và các tổng lượng giác, với các hàm trực giao của @ex:orth-orthonormal-lists.

Chương 12 chứng minh rằng mọi ma trận đối xứng $S$ đều có một cơ sở trực chuẩn gồm các vectơ riêng, nên $S = Q\Lambda Q^{\mathsf T}$ với một ma trận trực giao $Q$. Chứng minh dùng phần bù trực giao. Với mỗi ma trận $A$, Chương 13 tìm các cơ sở trực chuẩn của không gian hàng và của không gian cột mà $A$ ghép cặp với nhau, đó là phân tích giá trị kỳ dị. Trong đại số tuyến tính số, thuật toán QR tìm trị riêng lặp lại nhiều lần phân tích $A = QR$ và tích $RQ$. Tập A2 nghiên cứu tích trong trên số phức, khi đó $\langle \mathbf{u}, \mathbf{v} \rangle$ và $\langle \mathbf{v}, \mathbf{u} \rangle$ là liên hợp phức của nhau. Trong các không gian vô hạn chiều, như không gian các hàm bình phương khả tích, phép chiếu lên một không gian con đóng là nền tảng của giải tích Fourier và của cơ học lượng tử.

## Sách khác

[@axler2024, Chapter 6] xây dựng không gian tích trong, cơ sở trực chuẩn, Gram-Schmidt, phần bù trực giao và bài toán cực tiểu hóa trong khung trừu tượng của chương này, với vô hướng phức ngay từ đầu. [@strang2023, Chapter 4] trình bày tính trực giao của bốn không gian con, phép chiếu, bình phương tối thiểu và Gram-Schmidt với nhiều hình vẽ và ví dụ trong $\mathbb{R}^n$. [@trefethenbau1997, Lectures 7 to 10] trình bày phân tích QR, Gram-Schmidt, dạng cải biên của nó và phép tam giác hóa Householder từ góc nhìn tính toán, kèm theo số phép tính. [@higham2002, Chapter 19] chứng minh các cận sai số cho phân tích QR bằng Householder và cho Gram-Schmidt cải biên. [@gallier2011, Chapter 8] chứng minh rằng mọi ánh xạ trực giao là tích của các phép đối xứng, định lý của @exr:orth-cartan-dieudonne.
