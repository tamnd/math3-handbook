---
title: "Đi tiếp đến đâu"
source: content/C21-game-theory/99-back/02-c21-where-next.md
source_hash: "0cf2c2e6"
translator: agent
reviewed_by: ""
---

Giờ đây bạn tìm được các cân bằng của một trò chơi nhỏ, giải được một trò chơi tổng bằng không bằng quy hoạch tuyến tính, và chứng minh được rằng mọi trò chơi hữu hạn đều có một cân bằng. Bạn theo dõi được một cây trò chơi, một trò chơi lặp và một trò chơi có các kiểu riêng. Bạn chia được giá trị của một liên minh, kiểm tra được một quy tắc bầu cử theo các điều kiện của Arrow, và chứng minh được rằng có các giá làm cân bằng mọi thị trường. Các kỹ năng này mở ra nhiều con đường. Một trong các cuốn dưới đây bắt đầu từ cuốn sách này. Các cuốn khác bắt đầu từ chỗ khác, và cuốn sách này làm cho một phần của chúng dễ hơn. Không cuốn nào trong số đó nằm trong danh sách các cuốn mà cuốn này dùng, nên văn bản nêu tên chúng bằng lời.

## Thiết kế cơ chế

Cuốn sách này coi luật của một trò chơi là đã cho. Thiết kế cơ chế chọn luật, sao cho các người chơi đi theo lợi ích riêng của mình đạt tới một kết cục mà người thiết kế muốn. C34 bắt đầu từ các Chương 6, 9 và 10 của cuốn sách này. Mục 6.4 chứng minh rằng đặt giá bằng giá trị là một chiến lược trội yếu trong một cuộc đấu giá giá thứ hai. Mục 9.7 chứng minh rằng các cặp ghép ổn định của một thị trường hôn nhân tạo thành lõi của nó, và Chương 10 chứng minh các định lý của Arrow và của Gibbard và Satterthwaite. C34 nhắc lại các kết quả này. Sau đó nó đi tiếp đến cơ chế Vickrey-Clarke-Groves, nguyên lý hiển lộ, cuộc đấu giá tối ưu của Myerson và các cuộc đấu giá nhiều món hàng. Nó cũng nghiên cứu các thị trường ghép cặp, cái giá của tình trạng vô chính phủ mà ví dụ của Braess ở Mục 1.6 giới thiệu, và việc thiết kế thông tin. Mục 4.6 giúp cho chương của nó về các giới hạn của tính toán. C34 cần cuốn sách này và C7 Tối ưu tổ hợp. Cuốn đó đã được lên kế hoạch nhưng chưa được viết.

## Giải tích lồi

Chương 2 chứng minh định lý minimax cho ma trận bằng sự tách, và định lý Sion cho các tập lồi compact trong $\mathbb{R}^d$ theo con đường của Komiya. C17 chứng minh các định lý minimax trong các không gian vô hạn chiều, với các hàm nửa liên tục và các tôpô yếu, như một trường hợp của đối ngẫu Fenchel-Rockafellar ở Chương 4 của nó. Mục 2.6 của cuốn sách này, về các trò chơi trên hình vuông với các chiến lược hỗn hợp là các độ đo, là một bước đầu theo hướng này. C17 cần C4 và N7 Giải tích hàm, và không cần cuốn sách này.

## Độ phức tạp tính toán

Mục 4.6 định nghĩa lớp PPAD bằng bài toán tìm điểm cuối của một đường, với một đoạn về các bài toán tìm kiếm cho bởi mạch. Mục đó phát biểu các định lý về độ phức tạp của cân bằng Nash cùng các nguồn của chúng. D14 đặt các bài toán này vào lý thuyết các bài toán tìm kiếm toàn phần, nơi một nghiệm luôn tồn tại và câu hỏi là tìm ra nó nhanh đến mức nào. Mục 2.8 của D14 định nghĩa lớp TFNP, và cho thấy vì sao các bài toán trong lớp đó có lẽ không NP-khó. Mục 3.8 của cuốn sách này, mục đi qua các ô của bổ đề Sperner, là một ví dụ của kiểu lập luận này.

## Trò chơi tổ hợp

Chương 5 chứng minh định lý Zermelo cho các trò chơi hữu hạn thông tin hoàn hảo bằng quy nạp lùi, và Mục 3.8 phát biểu định lý Gale rằng trò chơi Hex không có kết quả hòa và nối nó với định lý Brouwer. D11 Tổ hợp Olympic nghiên cứu ở Chương 12 các trò chơi như trò chơi Nim, trong đó hai người chơi lần lượt đi và người cuối cùng còn đi được là người thắng. Nó dùng các chiến lược ghép đôi, đánh cắp chiến lược và các giá trị Sprague-Grundy, mà cuốn sách này không dùng.

## Trò chơi vô hạn

Các cây của Chương 5 là hữu hạn. Khi các người chơi đi vô hạn lần, mỗi lần chọn một số tự nhiên, câu hỏi là liệu một trong hai người có một chiến lược thắng hay không. Chương 11 của F9 Phương pháp forcing chứng minh định lý Gale-Stewart cho các trò chơi như vậy, và nghiên cứu những tập dãy vô hạn nào cho các trò chơi xác định. Quy nạp lùi ở Chương 5 là trường hợp hữu hạn của các lập luận này.

## Độ hối tiếc trong mã hóa và trong thống kê

Chương 8 đo một người học trực tuyến bằng độ hối tiếc của nó so với lựa chọn cố định tốt nhất, và chứng minh rằng thuật toán Hedge có độ hối tiếc cỡ $\sqrt{T \log m}$. P5 Lý thuyết thông tin dùng một độ hối tiếc khác ở Chương 6 của nó: độ dài dôi ra của một mã phổ dụng so với mã tốt nhất cho một nguồn đã biết. P7 Thống kê toán học coi một bài toán thống kê là một trò chơi tổng bằng không với tự nhiên ở Chương 2 của nó, và quy tắc minimax của nó là một chiến lược tối ưu của nhà thống kê. Định lý minimax ở Chương 2 của cuốn sách này giúp ích cho cả hai.

## Hàm Boole và bầu cử

Chương 10 chứng minh định lý Arrow cho mọi tập hữu hạn có ít nhất ba phương án, thông qua một cử tri mà lá phiếu của người đó đưa được một phương án từ đáy của bảng xếp hạng xã hội lên đỉnh. D9 Hàm Boole cho một chứng minh khác với ba phương án ở Mục 4.5 của nó, bằng giải tích Fourier trên khối lập phương $\{-1, 1\}^n$. Chứng minh bắt đầu từ công thức của Kalai cho xác suất của một chu trình Condorcet ở Mục 4.4 của D9. Khi có nhiều cử tri, xác suất này dần tới số Guilbaud, mà Mục 10.8 của cuốn sách này phát biểu.

## Tôpô của điểm bất động

Chương 3 chứng minh bổ đề Sperner trên một lưới các ô và định lý Brouwer cho các tập lồi compact, mà không dùng đồng điều. G4 Đa tạp chứng minh định lý Brouwer bằng bậc modulo 2 của một ánh xạ trơn, ở Mục 4.7 của nó. G27 Số chiều và continua dự định trình bày bổ đề Sperner và bổ đề Knaster-Kuratowski-Mazurkiewicz ở chương đầu tiên của nó, cùng với một chứng minh thứ hai của định lý bất biến miền suy ra từ chúng. G5 Tôpô đại số cho chứng minh bằng đồng điều. Đọc Chương 3 trước làm cho các chứng minh này dễ theo dõi hơn.

## Phương trình vi phân

Chương 11 chứng minh tính ổn định của một chiến lược ổn định tiến hóa đối với phương trình nhân bản bằng một hàm tường minh giảm dọc theo các nghiệm. N4 Phương trình vi phân thường nghiên cứu tính ổn định một cách tổng quát, với các hàm Lyapunov ở Chương 10 của nó, nguyên lý bất biến LaSalle, và tính ổn định của các hệ tuyến tính. Phương trình nhân bản của trò kéo, búa, bao ở Mục 11.6 là một ví dụ tốt để kiểm tra các định lý của N4.

## Các sách khác

Mỗi cuốn sách sau bao quát một phần nội dung của cuốn này, hoặc đi xa hơn.

- M. J. Osborne và A. Rubinstein, *A Course in Game Theory*, là một giáo trình ngắn và chính xác về các trò chơi dạng chiến lược, dạng mở rộng và liên minh, với các định nghĩa cẩn thận và các ghi chú về nguồn.
- M. Maschler, E. Solan và S. Zamir, *Game Theory*, là một giáo trình dài bao quát phần lớn các chương của cuốn sách này, với nhiều bài tập.
- B. von Stengel, *Game Theory Basics*, trình bày chi tiết hình học của các trò chơi hai ma trận và thuật toán Lemke-Howson của Chương 4.
- A. Mas-Colell, M. D. Whinston và J. R. Green, *Microeconomic Theory*, là một giáo trình kinh tế học chuẩn, với cân bằng tổng quát của Chương 12.
- N. Nisan, T. Roughgarden, É. Tardos và V. V. Vazirani (chủ biên), *Algorithmic Game Theory*, tập hợp các bài tổng quan về tính toán trong trò chơi và về các cơ chế.
- N. Cesa-Bianchi và G. Lugosi, *Prediction, Learning, and Games*, nói về dự đoán với các chuyên gia và độ hối tiếc của Chương 8.
- J. Hofbauer và K. Sigmund, *Evolutionary Games and Population Dynamics*, nói về phương trình nhân bản của Chương 11.
- J.-F. Mertens, S. Sorin và S. Zamir, *Repeated Games*, nói về trò chơi lặp và thông tin không đầy đủ, chủ đề của Chương 7.

Hãy xem lại các ghi chép của bạn về mỗi định lý tồn tại trong cuốn sách này. Chứng minh của nó dùng định lý điểm bất động nào, hay phép tách các tập lồi nào?
