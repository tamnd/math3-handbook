---
title: Đi tiếp từ đây
source: content/P3-probability-theory/99-back/02-p3-where-next.md
source_hash: "98adb40d"
translator: agent
reviewed_by: ""
---

Giờ bạn đặt được một mô hình xác suất trên nền tảng độ đo và tính toán được với các phân phối, các kỳ vọng và các kỳ vọng có điều kiện theo một σ-đại số. Bạn chứng minh được luật mạnh bằng định lý ba chuỗi và định lý giới hạn trung tâm dưới điều kiện Lindeberg. Bạn tính được hàm tốc độ của định lý Cramér. Bạn dùng được martingale, thời điểm dừng và các định lý hội tụ của Doob, và bạn đã gặp quá trình Poisson, xích thời gian liên tục và chuyển động Brown. Các kỹ năng này mở ra nhiều con đường.

## P4 Quá trình ngẫu nhiên

Các Chương 12 và 13 đã có cái nhìn đầu tiên về các quá trình theo thời gian, và P4 xây dựng tiếp trên đó. Nó chứng minh định lý ergodic cho xích Markov, đo tốc độ trộn của một xích bằng phép ghép cặp và bằng khe phổ, và trình bày lý thuyết đổi mới, quá trình phân nhánh và hàng đợi. Cột mốc của nó là nguyên lý bất biến Donsker, được phát biểu trong @sec:brown-next, nói rằng một bước ngẫu nhiên được co giãn hội tụ theo phân phối tới chuyển động Brown trong không gian các hàm liên tục. Các công cụ chính của nó là tính chặt của Chương 5, các quá trình Gauss của Chương 13 và các martingale của các Chương 10 và 11.

## D4 Phương pháp xác suất

Để chứng tỏ có tồn tại một đồ thị với một tính chất nào đó, hãy chọn một đồ thị ngẫu nhiên và chứng minh rằng tính chất đó đúng với xác suất dương. D4 dạy phương pháp này. Nó dùng các mômen bậc nhất và bậc hai của Chương 2, các bổ đề của Borel và Cantelli của Chương 3, và các cận cho biến cố hiếm của Chương 8. Các martingale phơi bày và bất đẳng thức hiệu bị chặn của nó đến từ Mục 10.8. Cột mốc của nó là định lý của Park và Pham (2022) về ngưỡng của các tính chất đơn điệu. Nó cũng cần D3 Lý thuyết đồ thị.

## P7 Thống kê toán học và P8 Xác suất nhiều chiều

P7 hỏi ước lượng nào là tốt nhất, và trả lời bằng lý thuyết quyết định và lý thuyết tiệm cận. Nó dùng hội tụ yếu, bổ đề Slutsky và phương pháp delta của Chương 5, định lý giới hạn trung tâm cho vectơ của các Chương 6 và 7, và các tỉ số hợp lý của Mục 11.8. Cột mốc của nó là định lý tích chập của Hájek và Le Cam. Nó cũng cần P2 Thống kê.

P8 chỉ ra rằng một hàm của nhiều biến độc lập gần như là hằng. Nó bắt đầu từ cận Chernoff và phép nghiêng của Chương 8 và từ bất đẳng thức hiệu bị chặn của Mục 10.8. Cột mốc của nó là định lý Talagrand về cận trên đúng của một quá trình Gauss. Nó cũng cần N7 Giải tích hàm.

## N16 Lý thuyết ergodic

Luật mạnh nói rằng trung bình của các bản sao độc lập ổn định tại kỳ vọng. N16 chứng minh điều tương tự cho quỹ đạo của một ánh xạ bảo toàn một độ đo, và đó là định lý ergodic từng điểm của Birkhoff. Các luật 0-1 của Chương 3 và các martingale ngược của Mục 11.7 trở lại ở đó, và các phân phối bất biến của Chương 12 nằm trong số các ví dụ đầu tiên của nó. Cột mốc của nó là định lý hồi quy bội của Furstenberg, cùng với định lý Szemerédi về các cấp số cộng. Nó cũng cần N10 Hệ động lực và N7.

## Xa hơn nữa

Các cuốn sách khác bắt đầu từ cuốn này. C19 Cơ học thống kê xây dựng các độ đo Gibbs và chứng minh rằng mô hình Ising trong mặt phẳng có một chuyển pha. C21 Lý thuyết trò chơi dùng các chiến lược hỗn hợp và các trò chơi trong đó người chơi không biết hết mọi thông tin. F21 Tính ngẫu nhiên thuật toán gọi một dãy các lần tung đồng xu là ngẫu nhiên khi không có chiến lược đặt cược tính được nào thắng tiền trên nó. Các chiến lược đặt cược của nó chính là các trò chơi công bằng của Chương 10.

## Sách

Cuốn Probability: Theory and Examples của Durrett bao quát toàn bộ cuốn sách này ở cùng trình độ, với nhiều ví dụ và bài tập hơn hẳn [@durrett2019]. Cuốn Probability with Martingales của Williams đi tới các martingale của Phần III trong một cuốn sách ngắn [@williams1991]. Cuốn Probability and Measure của Billingsley xây dựng lý thuyết độ đo và xác suất cùng nhau [@billingsley1995]. Cuốn Convergence of Probability Measures của ông đi tiếp từ Phần II tới các phân phối trên không gian mêtric [@billingsley1999]. Cuốn Markov Chains của Norris tiếp nối Chương 12 [@norris1997], và cuốn Brownian Motion của Mörters và Peres tiếp nối Chương 13 [@morters2010].
