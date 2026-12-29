---
title: "Đi tiếp từ đây"
source: content/C17-convex-analysis/99-back/02-c17-where-next.md
source_hash: "2da05dbd"
translator: agent
reviewed_by: ""
---

Giờ bạn tách được các tập lồi trong một không gian hàm, viết được bài toán đối ngẫu của một bài toán, và nói được giả thiết nào khép khe đối ngẫu. Bạn tách được một bài toán bằng các giải thức, tìm được mặt tối thiểu của một quy hoạch nửa xác định, và đếm được số bước của một phương pháp điểm trong. Những kỹ năng này mở ra nhiều con đường. Hai trong các cuốn sách dưới đây bắt đầu từ cuốn sách này. Các cuốn khác bắt đầu từ nơi khác, và cuốn sách này làm cho một phần của chúng dễ hơn. Trang này nói rõ mỗi cuốn cần gì.

## Phương pháp cấp một

Chương 5 chứng minh rằng các phương pháp tách hội tụ, và cho tốc độ của từng phương pháp, nhưng nó không hỏi phương pháp nào nhanh nhất. C31 hỏi câu đó. Nó quy định một phương pháp được biết gì trong một bước, chứng minh các cận dưới cho mọi phương pháp thuộc loại này, và tìm các phương pháp đạt được các cận đó. Cột mốc của nó là tốc độ tối ưu cho các hàm lồi trơn: một độ chính xác cỡ $L \lVert x_0 - x^* \rVert^2/k^2$ sau $k$ bước gradient, với hằng số chính xác từ phương pháp của Kim và Fessler. C31 cần cuốn sách này và P3 Lý thuyết xác suất.

## Quy hoạch nửa xác định và tổng bình phương

Chương 8 và 9 cho hình học và đối ngẫu của các quy hoạch nửa xác định. C32 dùng chúng cho các đa thức. Một đa thức là tổng của các bình phương thì không âm, và một quy hoạch nửa xác định có thể tìm các bình phương đó. Cột mốc của C32 là định lý Putinar về các đa thức dương, cùng sự hội tụ của hệ phân cấp Lasserre gồm các quy hoạch nửa xác định. Nó cũng có số theta của một đồ thị và phép làm tròn một nghiệm nửa xác định thành một lát cắt của một đồ thị. C32 cần cuốn sách này, C7 Tối ưu tổ hợp và G7 Đa tạp đại số.

## Tối ưu tổ hợp và quy hoạch nguyên

Chương 7 nói về độ lớn và hình dạng của một bài toán quy hoạch tuyến tính. C7 hỏi khi nào một bài toán quy hoạch tuyến tính giải được một bài toán trong số nguyên. Nó xử lý đường đi, luồng, cặp ghép và matroid qua các tập đa diện của chúng. Cột mốc của nó là một lộ trình dài không quá $3/2$ lần lộ trình ngắn nhất, với các khoảng cách thỏa mãn bất đẳng thức tam giác. C7 cần C4, D3 Lý thuyết đồ thị và D12 Thuật toán, và không cần cuốn sách này. C33 Quy hoạch nguyên cần C7. Nó bổ sung hình học của các dàn, và cột mốc của nó là định lý Lenstra với cải tiến của Reis và Rothvoss: với số chiều cố định, các bài toán quy hoạch nguyên có thuật toán đa thức.

## Hình học lồi

Chương 1 dùng hàm tựa và tập cực của một tập lồi, và Mục 11.7 dùng thể tích của một tập lồi để xây dựng một hàm chắn. G26 nghiên cứu chính thể tích. Thể tích của $sA + tB$ phụ thuộc vào $s, t \ge 0$ như thế nào? Câu trả lời là một đa thức, và các hệ số của nó là các thể tích hỗn hợp. Cột mốc của G26 là bất đẳng thức Alexandrov-Fenchel giữa chúng. G26 cần N6 Độ đo, và không cần cuốn sách này.

## Vận tải tối ưu

Mục 4.7 chứng minh đối ngẫu Kantorovich trên một không gian mêtric compact, như một ví dụ của định lý Fenchel-Rockafellar. N21 bắt đầu từ đó. Khi chi phí là bình phương khoảng cách và độ đo thứ nhất có mật độ, phương án tốt nhất là một ánh xạ, và ánh xạ này là gradient của một hàm lồi. Khi đó căn bậc hai của chi phí nhỏ nhất là một khoảng cách giữa các độ đo. N21 nghiên cứu khoảng cách này và đi theo các dòng gradient trong không gian các độ đo này. N21 cần N17 Phép tính biến phân, P3 Lý thuyết xác suất và G8 Hình học Riemann, và không cần cuốn sách này.

## Phép tính biến phân

Phương pháp trực tiếp lấy một dãy cực tiểu hóa, tìm một giới hạn yếu, và dùng tính nửa liên tục dưới. Chương 2 và 5 dùng nó cho các hàm lồi. N17 xử lý các hàm dưới dấu tích phân chỉ lồi theo gradient, hoặc thậm chí không lồi theo gradient, và hỏi các hàm cực tiểu hóa có trơn không. Cột mốc của nó là lời giải của De Giorgi và Nash cho bài toán thứ 19 của Hilbert. N17 cũng có điều khiển tối ưu và các phương trình Hamilton-Jacobi. Nó cần N11 Phương trình eliptic và C8 Cơ học cổ điển.

## Nửa nhóm và phương trình tiến hóa

Mục 5.9 giải phương trình $x' \in -Ax$ trong một không gian Hilbert với một toán tử đơn điệu cực đại $A$. Nếu $A$ tuyến tính và tự liên hợp, nghiệm là $e^{-tA}x_0$, và N12 Lý thuyết phổ định nghĩa hàm này của $A$ bằng định lý phổ cho các toán tử không bị chặn. N12 cần N8 Giải tích Fourier. N22 Phương trình tiến hóa bắt đầu từ định lý Hille-Yosida về các nửa nhóm trong một không gian Banach, và đi tiếp đến các phương trình truyền sóng, truyền nhiệt và phương trình của chất lưu. Chương cuối của nó nói về các dòng gradient. N22 cần N11 và N13.

## Lý thuyết điều khiển

Một bài toán điều khiển cực tiểu hóa một chi phí theo các đầu vào của một phương trình vi phân. Ẩn là một hàm, nên đối ngẫu của Chương 4 áp dụng được khi chi phí và các ràng buộc là lồi. C24 trình bày các hệ tuyến tính, phản hồi, bộ điều chỉnh bậc hai và phép lọc. Cột mốc của nó là nguyên lý cực đại Pontryagin. Nguyên lý này cho ta nhân tử của một bài toán điều khiển dưới dạng nghiệm của một phương trình vi phân thứ hai. C24 cần C4, N10 Hệ động lực và P4 Quá trình ngẫu nhiên, và không cần cuốn sách này.

## Các sách khác

Mỗi cuốn sách sau đây bao quát một phần nội dung của cuốn này, hoặc đi xa hơn.

- R. T. Rockafellar, *Convex Analysis*, trình bày lý thuyết trong $\mathbb{R}^n$, và rất kỹ về phần trong tương đối, tính lùi xa và các tập đa diện.
- R. T. Rockafellar và R. J.-B. Wets, *Variational Analysis*, đi tiếp Chương 6 trong $\mathbb{R}^n$: các nón pháp tuyến, hội tụ trên đồ thị và các ánh xạ đa trị, với các ghi chú dài về nguồn gốc.
- H. H. Bauschke và P. L. Combettes, *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*, đi tiếp Chương 5, với nhiều phương pháp tách và chứng minh của chúng.
- Yu. Nesterov, *Lectures on Convex Optimization*, trình bày cả hai mặt của chủ đề: các phương pháp cấp một với các cận dưới của chúng và các hàm chắn tự tương hợp của Chương 11.
- A. Ben-Tal và A. Nemirovski, *Lectures on Modern Convex Optimization*, dùng nhiều ví dụ từ kỹ thuật để cho thấy những bài toán nào là quy hoạch nón, và đi tiếp Chương 8 với các bài toán mà dữ liệu không được biết chính xác.
- J. Renegar, *A Mathematical View of Interior-Point Methods in Convex Optimization*, ngắn gọn và kể câu chuyện của Chương 11 và 12 với một tích trong thay đổi từ điểm này sang điểm khác.

Hãy đọc lại ghi chép của bạn với một câu hỏi trong đầu. Với mỗi định lý đối ngẫu, tập nào phải đóng, và giả thiết nào làm cho nó đóng?
