---
title: "Đi tiếp từ đây"
source: content/C13-monte-carlo-methods/99-back/02-c13-where-next.md
source_hash: "9bd5e244"
translator: agent
reviewed_by: ""
---

Giờ đây bạn có thể ước lượng một tích phân với một khoảng có độ phủ đã biết, và nói một sai số cho trước cần bao nhiêu mẫu. Bạn có thể tạo ra các giá trị ngẫu nhiên có một phân phối cho trước, làm phương sai của chúng nhỏ đi, và đánh giá một bộ lấy mẫu quan trọng qua các trọng số của nó. Bạn có thể tách một xích trên một không gian tổng quát tại một tập nhỏ, chứng minh rằng một xích Metropolis-Hastings hội tụ với tốc độ hình học, và cho một khoảng cho các trung bình của nó. Bạn có thể chạy một bộ lọc hạt và định giá một quyền chọn bằng một ước lượng đa mức. Các kỹ năng này mở ra nhiều con đường. Các cuốn sách dưới đây không nằm trong bao đóng của cuốn sách này, và một số cuốn chưa được viết.

## Định lượng độ bất định

C27 Định lượng độ bất định, một cuốn sách về sau, sẽ lấy C13 làm kiến thức cần có. Chủ đề của nó là các phương trình có hệ số ngẫu nhiên, các mô hình thay thế dùng thay cho một bộ giải đắt tiền, và các bài toán ngược Bayes, trong đó ẩn là một hàm. Với các bài toán này, các ước lượng đa mức của Chương 11 và các quy tắc lưới ngẫu nhiên hóa của Chương 5 cho ta các kỳ vọng. Các xích của các Chương 7 và 8 lấy mẫu phân phối của các ẩn, và các bộ lọc hạt của Chương 10 theo dõi chúng theo thời gian. Các Mục 5.8 và 11.7 phát biểu các kết quả về phương trình có hệ số ngẫu nhiên, và C27 là chỗ của chúng.

## Khuếch tán

P6 Giải tích ngẫu nhiên dựng tích phân ngẫu nhiên, chứng minh công thức Itô và giải các phương trình vi phân ngẫu nhiên. Chương 9 của cuốn sách này mô tả khuếch tán Langevin bằng lời, như giới hạn của chính thuật toán của nó. Với các công cụ của P6, có thể nghiên cứu chính khuếch tán đó: toán tử sinh của nó, và phương trình Fokker và Planck cho phân phối của nó. Chương 11 của cuốn sách này chỉ xét các phương trình có nhiễu cộng. P6 đưa ra lược đồ Euler và Maruyama cho nhiễu tổng quát, và công thức Feynman và Kac trong thời gian liên tục. Các Chương 9 và 11 là sự chuẩn bị tốt nhất.

## Lấy mẫu chính xác và đếm

D15 Thuật toán ngẫu nhiên nghiên cứu các xích trên tập hữu hạn theo cách nhìn của nhà khoa học máy tính. Nó có xích Metropolis và động lực Glauber trên đồ thị, phép ghép cặp đường đi, và các bộ lấy mẫu bằng ghép cặp từ quá khứ, cho ra một giá trị có đúng phân phối. Nó dùng các bộ lấy mẫu nhanh để đếm xấp xỉ, chẳng hạn số cách tô màu một đồ thị. D15 dùng mẹo trung vị của Mục 1.4, và các phép ghép cặp của nó đi xa hơn các phép ghép cặp của Mục 8.9. Các Chương 1, 7 và 8 giúp ích nhiều nhất.

## Sự tập trung và các bất đẳng thức hàm

P8 Xác suất nhiều chiều chứng minh các bất đẳng thức tập trung cho hàm của nhiều biến độc lập. Nó có các chuẩn dưới Gauss, bất đẳng thức Bernstein, các độ đo thực nghiệm và các bất đẳng thức log-Sobolev. Mục 9.4 của cuốn sách này phát biểu các tốc độ của thuật toán Langevin dưới một bất đẳng thức log-Sobolev, và P8 cho các công cụ để chứng minh chúng. Các chặn Hoeffding và chặn của trung vị của các trung bình trong Mục 1.4 là những ví dụ đầu tiên của nó. Các Chương 1 và 9 giúp ích nhiều nhất.

## Vận tải tối ưu

N21, một cuốn sách về sau về vận tải tối ưu, sẽ nghiên cứu các khoảng cách Wasserstein vì chính chúng. Chương 9 của cuốn sách này định nghĩa khoảng cách $W_2$ bằng các phép ghép cặp và chỉ dùng nó để đo sai số của thuật toán Langevin. Vận tải tối ưu cũng xem khuếch tán Langevin như một dòng gradient của entropy tương đối, và cách nhìn này dẫn tới các tốc độ thuộc loại mà Chương 9 phát biểu.

## Các phương pháp tích phân symplectic

C8 Cơ học cổ điển nghiên cứu các phương trình Hamilton, không gian pha và định lý thể tích Liouville. Nó dựng phương pháp Störmer và Verlet như một phương pháp tích phân symplectic. Mục 9.6 của cuốn sách này chứng minh trực tiếp hai sự kiện mà Hamiltonian Monte Carlo cần: ánh xạ leapfrog bảo toàn thể tích, và nó khả nghịch. C8 chứng minh nhiều hơn: ánh xạ đó là symplectic. Chương 9 là cầu nối.

## Thống kê cho kết quả mô phỏng

P2 Thống kê và P7 Thống kê toán học nghiên cứu các ước lượng, khoảng tin cậy và kiểm định nói chung. Các khoảng của Chương 1, các trung bình theo lô của Mục 8.9 và cỡ mẫu hiệu dụng của Mục 4.5 là các trường hợp riêng. P7 có trung vị của các trung bình như một ước lượng cho đuôi nặng. P2 có phương pháp delta, cho một chứng minh khác của phân phối giới hạn trong Mục 4.3. Các câu hỏi về kết quả MCMC ngoài việc ước lượng phương sai, chẳng hạn khi nào dừng một xích và cách kiểm định sự hội tụ của nó, thuộc về các cuốn đó. Các Chương 1, 4 và 8 giúp ích nhiều nhất.

## Sách

[@robert2004] trình bày lấy mẫu, tích phân Monte Carlo, giảm phương sai và Monte Carlo xích Markov cho người làm thống kê, với các chứng minh hội tụ. [@owen2013] là một cuốn sách miễn phí về các phương pháp Monte Carlo, từ các bộ sinh số đều đến giảm phương sai và lấy mẫu quan trọng. [@meyn2009] là tài liệu nghiên cứu về xích trên không gian tổng quát, với các điều kiện độ trôi, tính hồi quy Harris và định lý giới hạn trung tâm của Chương 8 ở dạng tổng quát đầy đủ.

Sáu công trình khác đi xa hơn, mỗi công trình theo một hướng. Cuốn sách của Asmussen và Glynn, Stochastic Simulation (2007), xét mô phỏng theo cách nhìn của xác suất ứng dụng, với biến cố hiếm và các ước lượng của đạo hàm. Cuốn Monte Carlo Methods in Financial Engineering (2003) của Glasserman là tài liệu tham khảo cho các Chương 3 và 4 trong tài chính, và nó xét phép rời rạc hóa các quỹ đạo, nơi Chương 11 bắt đầu. Cuốn sách của Chopin và Papaspiliopoulos, An Introduction to Sequential Monte Carlo (2020), mở rộng Chương 10. Cuốn sách của Douc, Moulines, Priouret và Soulier, Markov Chains (2018), chứng minh lý thuyết của các Chương 6 và 8 ở dạng tổng quát đầy đủ. Bài tổng quan của Dick, Kuo và Sloan, High-dimensional integration: the quasi-Monte Carlo way (Acta Numerica, 2013), mở rộng Chương 5. Bản thảo sách của Sinho Chewi về độ phức tạp của lấy mẫu lõm lôgarit mở rộng Chương 9, với các khoảng cách của vận tải tối ưu và các bất đẳng thức của P8.
