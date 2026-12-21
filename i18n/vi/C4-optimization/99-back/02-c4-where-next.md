---
title: Đi tiếp từ đây
source: content/C4-optimization/99-back/02-c4-where-next.md
source_hash: "f1a61a6b"
translator: agent
reviewed_by: ""
---

Giờ bạn chứng minh được một tập hay một hàm là lồi, viết được các điều kiện mà một điểm cực tiểu phải thỏa mãn, lập được bài toán đối ngẫu của một bài toán và đọc được các nhân tử của nó như các giá. Bạn giải được một bài toán quy hoạch tuyến tính bằng phương pháp đơn hình, chọn được một phương pháp theo các hằng số $L$ và $\mu$ của bài toán, và nói được một phương pháp bảo đảm điều gì khi hàm không lồi. Những kỹ năng này mở ra nhiều con đường. Trong các cuốn C5, C7, C12, C17, C21, C22, C24 và C3 dưới đây, chỉ C3 và một phần của C5 đã được viết, và trang này nói các cuốn còn lại sẽ bàn về điều gì.

## C5 Phân tích dữ liệu

Bình phương tối thiểu, hồi quy ridge, lasso và hồi quy logistic là các bài toán của cuốn sách này, được giải bằng các phương pháp của các Chương 6, 8, 10 và 11. C5 hỏi các nghiệm của chúng nói gì về dữ liệu: làm sao chọn trọng số của một số hạng phạt bằng kiểm định chéo, và làm sao so sánh hai mô hình. Các thành phần chính, bài toán không lồi lành tính của Chương 12, trở thành phương pháp tìm các hướng chính của một bảng dữ liệu. Cột mốc của C5, định lý Eckart, Young và Mirsky, nói vì sao phân tích giá trị kỳ dị cắt cụt là bản tóm tắt tốt nhất của bảng. C5 cần P2 Thống kê, C3 Đại số tuyến tính số và D3 Lý thuyết đồ thị cùng với cuốn sách này.

## C7 Tối ưu tổ hợp

Chương 5 giải các bài toán quy hoạch tuyến tính mà biến có thể nhận mọi giá trị thực. Nhiều bài toán lập kế hoạch cần số nguyên: một lộ trình đi qua một thành phố hoặc không, và một công nhân nhận một việc hoặc không. C7 sẽ nghiên cứu các bài toán này: đường đi, luồng, cặp ghép, matroid và chu trình. Nó sẽ bắt đầu từ các tập đa diện của Chương 1, đối ngẫu của Chương 5 và các cận bằng nới lỏng của Mục 12.5. Nó sẽ chỉ ra rằng một số tập đa diện chỉ có các đỉnh với tọa độ nguyên, nên một bài toán quy hoạch tuyến tính giải được bài toán trong số nguyên. Với các bài toán khó, như bài toán người du lịch, nó sẽ làm tròn nghiệm của một bài toán quy hoạch tuyến tính hay quy hoạch nửa xác định. Cột mốc của nó sẽ là chu trình Christofides và Serdyukov, dài không quá $3/2$ lần chu trình ngắn nhất. C7 sẽ cần D3 Lý thuyết đồ thị và D12 Thuật toán cùng với cuốn sách này.

## C12 Toán học của học máy

Việc huấn luyện một mô hình là tìm cực tiểu của một hàm mất mát trên một tập lớn các ví dụ, bằng các phương pháp gradient ngẫu nhiên của Chương 11. C12 sẽ hỏi vì sao một mô hình khớp với các ví dụ huấn luyện của nó cũng dự đoán được các ví dụ mới, một câu hỏi mà cuốn sách này không chạm đến. Nó sẽ chứng minh định lý cơ bản của học PAC, xem máy vectơ hỗ trợ của Chương 4 như một phương pháp có lề, và trở lại với tối ưu hóa trong một chương về tối ưu hóa cho học máy. C12 sẽ bắt đầu từ C5 Phân tích dữ liệu và từ P8 Xác suất nhiều chiều, cuốn sách cũng chưa được viết.

## C17 Giải tích lồi

Các Chương 1, 2, 4 và 10 làm việc trong $\mathbb{R}^n$. C17 sẽ đưa tính lồi lên các không gian vô hạn chiều, nơi các định lý tách của Chương 1 trở thành định lý Hahn và Banach. Liên hợp của Chương 2, đối ngẫu Fenchel của Chương 4 và các toán tử gần kề của Chương 10 sẽ trở lại ở đó với chứng minh đầy đủ ở dạng tổng quát, cùng các toán tử đơn điệu để thống nhất chúng. Cột mốc của nó sẽ hoàn tất Chương 9: một phương pháp đi theo đường với một hàm chắn tự hòa hợp có tham số $\vartheta$ đạt độ chính xác $\varepsilon$ sau $O(\sqrt{\vartheta} \log(\vartheta/\varepsilon))$ bước Newton. C17 sẽ cần N7 Giải tích hàm cùng với cuốn sách này.

## Trò chơi, tài chính và điều khiển

C21 Lý thuyết trò chơi sẽ bắt đầu từ định lý minimax của von Neumann, mà Chương 5 chứng minh bằng đối ngẫu của quy hoạch tuyến tính. Nó sẽ đi tiếp đến các cân bằng của các trò chơi nhiều người chơi và của cả các nền kinh tế. C22 Toán tài chính sẽ định giá các hợp đồng bằng sự vắng mặt của chênh lệch giá, một định lý luân phiên giống bổ đề Farkas ở Chương 1. Nó sẽ xây dựng các danh mục đầu tư bằng đối ngẫu, như các Chương 3 và 4 làm với danh mục Markowitz. C24 Lý thuyết điều khiển sẽ tối ưu hóa trên các đường cong thay vì các điểm. Ở đó bộ điều chỉnh tuyến tính bậc hai sẽ là một bài toán bậc hai, và nguyên lý cực đại Pontryagin sẽ đóng vai trò cho các đường cong như các điều kiện KKT cho các điểm. C21 sẽ cần P3 Lý thuyết xác suất, C22 sẽ cần P6 Giải tích ngẫu nhiên, và C24 sẽ cần N10 Hệ động lực và P4 Quá trình ngẫu nhiên, cùng với cuốn sách này. P4 và P6 cũng chưa được viết.

## Song song với cuốn sách này

C3 Đại số tuyến tính số là một cuốn sách cùng năm. Mỗi bước của phương pháp Newton và của một phương pháp điểm trong giải một hệ tuyến tính, thường là một hệ xác định dương hay một hệ điểm yên ngựa, bằng các phép phân tích của C3. Cận của phương pháp gradient liên hợp trong C3 và tốc độ của phương pháp Nesterov trong Chương 7 phụ thuộc vào số điều kiện $\kappa$ theo cùng một cách. Trong cả hai, số bước tăng như $\sqrt{\kappa}$, không như $\kappa$.

## Các sách khác

Các cuốn sách kinh điển đứng sau cuốn sách này là giáo trình của Boyd và Vandenberghe về tối ưu lồi, cuốn sách của Nocedal và Wright về tối ưu số, các bài giảng của Nesterov về tối ưu lồi, và cuốn Convex Analysis của Rockafellar. Cuốn sách của Dantzig về quy hoạch tuyến tính kể phương pháp đơn hình đã bắt đầu thế nào, và bài báo của Schrijver về lịch sử các bài toán vận tải và luồng cực đại đi ngược về những năm trước đó. Phần ghi chú của mỗi chương nêu tên các sách khác, như sách của Hiriart-Urruty và Lemaréchal, của Polyak và của Wright, và các bài báo nơi các phương pháp lần đầu xuất hiện.
