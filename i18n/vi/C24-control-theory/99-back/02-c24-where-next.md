---
title: Đi tiếp từ đây
source: content/C24-control-theory/99-back/02-c24-where-next.md
source_hash: "1fe05550"
translator: agent
reviewed_by: ""
---

Giờ bạn có thể quyết định một hệ tuyến tính có điều khiển được hay không, đặt các cực điểm của nó bằng một phản hồi, và chứng minh tính ổn định bằng một hàm Lyapunov. Bạn có thể giải một phương trình Riccati, lọc một tín hiệu mà bạn quan sát có nhiễu đo, và tìm một điều khiển tối ưu bằng nguyên lý cực đại Pontryagin hoặc bằng phương trình Bellman. Các kỹ năng này mở ra nhiều con đường. Phần dưới đây nêu tên một cuốn sách cho mỗi con đường và nói cuốn sách đó cần gì. Không chứng minh nào trong cuốn sách này dùng đến các cuốn sách đó.

## Học từ phần thưởng

Chương 10 tìm một điều khiển tối ưu từ một mô hình đã biết bằng phương trình Bellman. Một cuốn sách dự kiến, Học tăng cường, hỏi phải làm gì khi mô hình chưa biết và mỗi bước chỉ cho một phần thưởng. Khi đó bộ điều khiển phải học trong lúc hành động, và nó trả một cái giá, độ hối tiếc, cho mỗi bước mà nó không đi theo cách tốt nhất. Cột mốc của cuốn sách đó là một cặp cận trên và cận dưới khớp nhau cho độ hối tiếc của các quá trình quyết định Markov với thời hạn hữu hạn, theo Azar, Osband và Munos (2017). Nó cần cuốn sách này và một cuốn sách dự kiến về toán học của học máy.

## Nhiễu đo trong thời gian liên tục

Chương 7 lọc một tín hiệu từ các quan sát có nhiễu đo trong thời gian rời rạc, và Mục 7.7 chỉ phát biểu bộ lọc Kalman-Bucy trong thời gian liên tục. Trong thời gian liên tục, nhiễu đo là đạo hàm của một chuyển động Brown, đạo hàm này không tồn tại như một hàm, và các phương trình cần tích phân ngẫu nhiên. P6 Giải tích ngẫu nhiên dựng tích phân này, công thức Itô và các phương trình vi phân ngẫu nhiên. Sau đó cuốn sách điều khiển các quá trình khuếch tán, dừng chúng vào thời điểm tốt nhất và lọc chúng trong thời gian liên tục. Cột mốc của nó là công thức Feynman-Kac, công thức viết nghiệm của một phương trình parabolic như một giá trị kỳ vọng dọc theo các quỹ đạo của một quá trình khuếch tán. P6 cần P4 Quá trình ngẫu nhiên và N7 Giải tích hàm.

## Trò chơi

Trong cuốn sách này, một bộ điều khiển tác động lên một hệ không tự lựa chọn. Khi hai hay nhiều người chơi mỗi người chọn một điều khiển, mỗi người chơi còn phải dự đoán lựa chọn của những người khác. Một cuốn sách dự kiến, Lý thuyết trò chơi, xử lý câu hỏi này cho các trò chơi hữu hạn và các trò chơi lồi. Cột mốc của nó là định lý Arrow-Debreu về sự tồn tại của một trạng thái cân bằng trong một nền kinh tế, với chứng minh bằng định lý điểm bất động Kakutani. Nó cần C4 Tối ưu hóa và P3 Lý thuyết xác suất.

## Móc trên đa tạp

Chương 11 dùng các móc của các trường vectơ trên một tập mở của $\mathbb{R}^n$. Nhiều hệ chuyển động trên một không gian cong, ví dụ hướng của một vật rắn. G4 Đa tạp đặt các trường vectơ, các dòng của chúng và các móc của chúng lên một đa tạp. Cột mốc của nó là định lý Stokes cùng đối đồng điều de Rham. Nó cần G1 Tôpô, A2 Đại số tuyến tính nâng cao và N2 Giải tích nhiều biến. G12 Nhóm Lie nghiên cứu các nhóm mà trên đó nhiều hệ như vậy chuyển động, và cột mốc của nó là phép phân loại các nhóm Lie compact cùng công thức đặc trưng Weyl. G12 cần G4, G5 Tôpô đại số, A9 Đại số Lie và N7. Trong Chương 9, nguyên lý cực đại Pontryagin cho một hệ Hamilton của trạng thái và nhân tử. G16 Hình học symplectic nghiên cứu hình học của các hệ này, và cột mốc của nó là định lý không nén được của Gromov. G16 cần G5 và C8 Cơ học cổ điển.

## Phương trình trên miền

Chương 12 điều khiển phương trình nhiệt và phương trình sóng trên một khoảng, bằng các khai triển theo các hàm sin. Trên một miền trong $\mathbb{R}^n$, các khai triển không tường minh, và lý thuyết cần các ước lượng cho phương trình eliptic. N11 Phương trình eliptic cho các ước lượng này. Cột mốc của nó là định lý De Giorgi-Nash-Moser về tính chính quy của nghiệm của các phương trình có hệ số thô. Nó cần N9 Phương trình đạo hàm riêng. Một cuốn sách dự kiến, Phương trình tiến hóa, viết phương trình nhiệt và phương trình sóng dưới dạng $x' = A x$ trong một không gian Hilbert, với một nửa nhóm thay cho $e^{A t}$. Cột mốc của nó là nghiệm yếu Leray của phương trình Navier-Stokes, cùng định lý Fujita-Kato. Nó cần N11 và N13 Giải tích điều hòa.

## Cơ học

Chiếc xe, cây chổi và con lắc trong cuốn sách này tuân theo các định luật của cơ học. C8 Cơ học cổ điển dẫn ra các định luật này từ một nguyên lý biến phân, và nghiên cứu dạng Hamilton của chúng. Cột mốc của nó là định lý Liouville-Arnold về các hệ khả tích. C8 cần N4 Phương trình vi phân thường và G4.

## Tín hiệu

Chương 8 mô tả một hệ ổn định bằng đáp ứng của nó với các hàm sin của mỗi tần số. C6 Xử lý tín hiệu nghiên cứu các tín hiệu và các bộ lọc tác động lên chúng, trong thời gian rời rạc và trong thời gian liên tục. Cột mốc của nó là phép khôi phục một tín hiệu thưa từ ít phép đo bằng cách cực tiểu hóa một chuẩn $\ell^1$, khi có tính chất đẳng cự hạn chế, theo Candès, Romberg và Tao và theo Donoho (2006). C6 cần N8 Giải tích Fourier, C3 Đại số tuyến tính số, P1 Xác suất và C4.

## Các cuốn sách khác

Mỗi cuốn sách sau đây bao quát một phần nội dung của cuốn sách này, hoặc đi xa hơn.

- E. D. Sontag, *Mathematical Control Theory: Deterministic Finite Dimensional Systems*, xử lý các hệ tuyến tính và phi tuyến trong thời gian liên tục và rời rạc, với chứng minh đầy đủ.
- K. J. Åström và R. M. Murray, *Feedback Systems: An Introduction for Scientists and Engineers*, chỉ ra các kỹ sư dùng phản hồi thế nào, với nhiều ví dụ và với các phương pháp tần số của Chương 8.
- J.-M. Coron, *Control and Nonlinearity*, tiếp nối Chương 11 và 12, với việc điều khiển các hệ phi tuyến và các phương trình đạo hàm riêng.
- D. Liberzon, *Calculus of Variations and Optimal Control Theory: A Concise Introduction*, đưa ra một chứng minh cẩn thận của nguyên lý cực đại Pontryagin của Chương 9 và xử lý phương trình Bellman của Chương 10.
- J. Bechhoefer, *Control Theory for Physicists*, chỉ ra phản hồi trong các thí nghiệm vật lý, với nhiễu đo và các độ trễ mà các phép đo thật có.
- H. L. Trentelman, A. A. Stoorvogel và M. Hautus, *Control Theory for Linear Systems*, xử lý các hệ tuyến tính bằng hình học của các không gian con bất biến.
- J. P. Hespanha, *Linear Systems Theory*, là một giáo trình về các hệ tuyến tính, bao quát Phần I và các bài toán tuyến tính bậc hai của Phần II.

Hãy quay lại cây chổi trên xe của Chương 1 với một câu hỏi trong đầu. Chương nào của cuốn sách này cho phản hồi mà bạn sẽ dùng cho nó, và mỗi chương thêm gì vào phản hồi đó?
