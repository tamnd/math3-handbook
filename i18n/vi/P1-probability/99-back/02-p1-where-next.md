---
title: Đi tiếp từ đây
source: content/P1-probability/99-back/02-p1-where-next.md
source_hash: "d280d347"
translator: agent
reviewed_by: ""
---

Giờ bạn có thể mô tả một phép thử ngẫu nhiên bằng một không gian xác suất và tính toán với các biến ngẫu nhiên, phân phối, kỳ vọng và kỳ vọng có điều kiện của chúng. Bạn có thể chặn phần đuôi bằng các bất đẳng thức Markov, Chebyshev, Chernoff và Hoeffding. Bạn có thể chứng minh luật yếu số lớn và định lý giới hạn trung tâm cho các biến có hàm sinh mômen. Bạn có thể tìm phân phối dừng của một xích Markov, và bạn có thể viết một mô phỏng và cho sai số của ước lượng của nó. Các kỹ năng này mở ra nhiều con đường. P2, P3 và D12 đã được viết, còn P5, C9 và T20 sẽ được viết sau.

## P2 Thống kê

Cuốn sách này bắt đầu từ một mô hình và tính xem dữ liệu sẽ trông như thế nào. P2 đi theo chiều ngược lại: nó bắt đầu từ dữ liệu và hỏi mô hình nào đã sinh ra chúng. Nó dùng các phân phối của các Chương 5 và 6, với phân phối khi bình phương của Mục 6.5, kỳ vọng và các bất đẳng thức của Chương 4, và kỳ vọng có điều kiện của Chương 8. Các khoảng tin cậy của nó đến từ định lý giới hạn trung tâm của Chương 11, và phương pháp bootstrap của nó dùng luật mạnh của Mục 10.4 và cận của Berry và Esseen của Mục 11.8. Các kiểm định hoán vị của nó dùng các ước lượng Monte Carlo của Mục 13.6. Cột mốc của nó là mô hình tuyến tính chuẩn, với các định lý của Gauss và Markov và của Cochran, cho phân phối chính xác của thống kê F. Nó cũng cần N2 Giải tích nhiều biến và A2 Đại số tuyến tính nâng cao.

## P3 Lý thuyết xác suất

Cuốn sách này chứng minh các định lý tổng quát của nó trong các trường hợp riêng, chẳng hạn các phân phối rời rạc, các phân phối có mật độ hoặc các biến có mômen bậc bốn. Nó nói chứng minh tổng quát nằm ở đâu. P3 đưa ra các chứng minh đó trên nền của lý thuyết độ đo. Nó chứng minh luật mạnh cho mọi phân phối có trung bình, và định lý giới hạn trung tâm dưới điều kiện Lindeberg bằng các hàm đặc trưng. Nó chứng minh rằng kỳ vọng có điều kiện theo một σ-đại số của Mục 8.6 tồn tại, và nó dựng các martingale từ đó. Cột mốc của nó là định lý hội tụ martingale của Doob. P3 trích dẫn các mục của cả bốn phần của cuốn sách này, từ tập Vitali của Mục 1.8 đến sự hội tụ của xích Markov của Mục 12.7. Nó cũng cần N6 Độ đo.

## D12 Thuật toán

D12 hỏi một bài toán có thể giải nhanh đến mức nào, và nó chứng minh các câu trả lời của mình. Cuốn sách này là kiến thức cần có duy nhất của nó. Thời gian chạy kỳ vọng của một thuật toán ngẫu nhiên, chẳng hạn sắp xếp nhanh với chốt ngẫu nhiên hoặc một bảng băm, là một kỳ vọng, và D12 tính nó bằng các biến chỉ thị và tính tuyến tính của Mục 4.4. Cột mốc của nó là định lý của Cook và Levin: bài toán thỏa được của các công thức Boole là NP-đầy đủ. Nó cũng dùng D1, nhiều nhất là các Chương 9 đến 13, 15 và 16, và cuốn sách này cũng giả định D1.

## P5 Lý thuyết thông tin

P5 sẽ đo thông tin bằng entropy. Entropy của một phân phối là một kỳ vọng theo nghĩa của Chương 4, và các tập điển hình của một thông điệp dài đến từ luật yếu của Mục 10.2. Cột mốc của nó sẽ là định lý mã hóa kênh của Shannon: mỗi tốc độ dưới dung lượng của một kênh có nhiễu đều đạt được với xác suất lỗi dần tới 0, và không tốc độ nào trên dung lượng đạt được. Nó cũng sẽ cần N3 Giải tích thực.

## C9 Mật mã học

C9 sẽ phát biểu độ an toàn của một hệ mã như một định lý: phá hệ mã khó như giải một bài toán khó đã biết. Xác suất đoán đúng và xác suất phân biệt hai phân phối là các xác suất có điều kiện của Chương 2, và nhiễu trong các hệ mã trên lưới của nó có phân phối gần với phân phối chuẩn của Chương 6. Cột mốc của nó sẽ là hệ mã hóa của Regev từ bài toán học với lỗi, với độ an toàn đến từ độ khó trong trường hợp xấu nhất của các bài toán trên lưới. Nó cũng sẽ cần T4 Đường cong eliptic.

## T20 Thống kê số học

T20 sẽ đặt các câu hỏi về trung bình trong số học, chẳng hạn hạng trung bình của một đường cong eliptic và một nhóm lớp chia hết cho 3 thường xuyên đến mức nào. Cột mốc của nó sẽ là định lý của Bhargava và Shankar: cỡ trung bình của nhóm 2-Selmer của một đường cong eliptic trên $\mathbb{Q}$ là 3, nên hạng trung bình nhỏ hơn 1.5. Đây là một cuốn sách ở mức nghiên cứu, và nó cũng sẽ cần T16 Số học của đường cong eliptic.

## Song song với cuốn sách này

N6 Độ đo dựng tích phân Lebesgue, và nó đã được viết. Mười một mục của nó là các liên kết tới cuốn sách này. Chúng viết các xác suất, biến ngẫu nhiên và kỳ vọng của cuốn sách này bằng ngôn ngữ độ đo. Một trong số đó, Mục 7.8 của N6, chứng minh luật mạnh cho mọi phân phối có trung bình. A1 Đại số tuyến tính tiếp tục các Mục 8.5 và 12.2: một kỳ vọng có điều kiện là một phép chiếu trực giao, và một phân phối dừng là một vectơ riêng của một ma trận.

## Xa hơn nữa

Một số cuốn sách cần cuốn sách này qua P2 hoặc P3. D4 Phương pháp xác suất đã được viết. Nó chứng minh một đối tượng tồn tại bằng cách chọn ngẫu nhiên một đối tượng. Nó dùng các mômen bậc nhất và bậc hai của Chương 4, các bổ đề của Borel và Cantelli của Mục 2.5 và các cận của Mục 10.3. Nó cần D3 Lý thuyết đồ thị và P3. C5 Phân tích dữ liệu đã được viết, và nó cần P2. P4 Quá trình ngẫu nhiên đã được viết. Nó tiếp tục Chương 12 sau P3, đến định lý Donsker, nói rằng một bước ngẫu nhiên được co giãn hội tụ theo phân phối tới chuyển động Brown.

## Sách

Grimmett và Stirzaker, Probability and Random Processes, bao quát cuốn sách này và đi tiếp tới martingale và các quá trình [@grimmett2020]. Blitzstein và Hwang, Introduction to Probability, có nhiều ví dụ giải sẵn và câu chuyện hơn [@blitzstein2019]. Tập đầu của Feller là giáo trình kinh điển về xác suất rời rạc [@feller1968]. Grinstead và Snell, Introduction to Probability, có nhiều mô phỏng [@grinstead1997]. Norris, Markov Chains, tiếp tục Chương 12 [@norris1997], và Levin, Peres và Wilmer, Markov Chains and Mixing Times, hỏi một xích hội tụ nhanh đến mức nào [@levin2017]. Billingsley, Probability and Measure, nối cuốn sách này với N6 [@billingsley1995].
