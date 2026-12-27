---
title: "Đi tiếp từ đây"
source: content/P7-mathematical-statistics/99-back/02-p7-where-next.md
source_hash: "d82bdcde"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể nói theo nghĩa nào thì một phương pháp là tốt nhất, chứng minh điều đó, và chứng minh điều gì không phương pháp nào làm được. Bạn đã thấy một mô hình trơn trở thành một mô hình chuẩn ở gần một điểm, và bạn có chứng minh của định lý tích chập và của định lý minimax tiệm cận địa phương. Các kỹ năng này mở ra nhiều con đường.

## P15 Thống kê nhiều chiều

Trong cuốn sách này, số tham số giữ cố định khi mẫu lớn dần. Trong P15, số tham số có thể nhiều hơn số dữ liệu, và khi đó ước lượng hợp lý cực đại có thể hỏng hoàn toàn. Lối ra là cấu trúc, chẳng hạn một vectơ chỉ có ít phần tử khác 0. Trong ba chiều, Mục 2.6 cho thấy dấu hiệu rắc rối đầu tiên: ở đó ước lượng hợp lý cực đại không chấp nhận được. Các phương pháp của Chương 8 cho các cận dưới. Cột mốc của P15 là một định lý của Berthet và Rigollet (2013) về các thành phần chính thưa. Định lý này nói rằng một tín hiệu có thể đủ mạnh với một phép tìm kiếm chậm, nhưng quá yếu với mỗi thuật toán nhanh, nếu một bài toán nào đó về đồ thị là khó.

## P16 Suy luận nhân quả

Một mô hình của cuốn sách này mô tả dữ liệu như chúng vốn có. P16 hỏi điều gì sẽ xảy ra nếu ai đó thay đổi một trong các nguyên nhân. Phần đầu của cuốn đó cho biết những giả định nào biến câu hỏi này thành một câu hỏi về phân phối của dữ liệu. Khi đó câu hỏi lại là câu hỏi về ước lượng hiệu quả, bây giờ có thêm một hàm chưa biết bên cạnh con số mà bạn cần. Mục 12.10 cho thấy trường hợp đơn giản nhất. Cột mốc là ước lượng hiệu quả cho tác động trung bình của một cách điều trị, khi các phần khác được học bằng một phương pháp tốt bất kỳ (Chernozhukov và các tác giả khác, 2018).

## P17 Bayes phi tham số

Chương 11 chứng minh, với các mô hình trơn có hữu hạn tham số, rằng tiên nghiệm mất ảnh hưởng khi mẫu lớn dần. Nếu tham số là một hàm hoặc cả một phân phối, điều này có thể không còn đúng, và Mục 11.8 có những ví dụ đầu tiên. P17 xây dựng các tiên nghiệm trên các hàm và trên các phân phối. Cuốn đó hỏi phân phối hậu nghiệm đến gần giá trị đúng nhanh đến mức nào, và khi nào một tập tin cậy Bayes cũng là một tập tin cậy. Các cột mốc của nó là định lý về tốc độ của Ghosal, Ghosh và van der Vaart (2000), và định lý về các tập tin cậy Bayes của Szabó, van der Vaart và van Zanten (2015). P17 cũng cần P4.

## P18 Suy luận không giả định phân phối

Chương 9 chỉ cần giả thiết rằng một giá trị p không nhỏ quá thường xuyên dưới giả thuyết của nó. Với tỉ lệ phát hiện sai kỳ vọng, thủ tục Benjamini-Hochberg còn cần các giá trị p độc lập, hoặc phụ thuộc vào nhau theo chiều dương. P18 đi xa hơn với những giả định yếu thuộc loại này. Cuốn đó có các tập dự báo hợp lệ với mỗi phân phối của dữ liệu, và một cách kiểm soát các phát hiện sai bằng những biến nhân tạo. Cuốn đó cũng có các kiểm định vẫn hợp lệ nếu bạn xem dữ liệu sau mỗi quan sát mới. Cột mốc dựa trên một bất đẳng thức của Ville, và cho một kiểm định hợp lệ trong mỗi mô hình có hàm hợp lý (Wasserman, Ramdas và Balakrishnan, 2020).

## P4 Quá trình ngẫu nhiên

Cầu Brown của Mục 7.4 là một hàm ngẫu nhiên, và P4 có lý thuyết về những hàm như vậy. Cuốn đó chứng minh rằng một bước đi ngẫu nhiên, nhìn từ rất xa, trông giống chuyển động Brown. Cuốn đó cũng có xích Markov và quá trình Poisson, là các mô hình cho dữ liệu không độc lập. P4 không cần cuốn sách này.

## P5 Lý thuyết thông tin

Ở đây, entropy tương đối đo xem một kiểm định có thể phân biệt hai phân phối rõ đến mức nào. Trong P5, nó đo xem một thông điệp có thể ngắn đến mức nào và một đường truyền có nhiễu chở được bao nhiêu. Bất đẳng thức Fano, mà Mục 8.5 chứng minh một dạng, vốn thuộc về cuốn đó. P5 không cần cuốn sách này.

## C5 Phân tích dữ liệu và C4 Tối ưu hóa

C5 khớp các mô hình với các bộ dữ liệu thật, và kiểm tra chúng trên những dữ liệu mà phép khớp chưa thấy. Cuốn đó có nhiều phương pháp mà phân phối giới hạn của chúng được chứng minh trong các Chương 5 và 6. C4 có các thuật toán tìm cực đại của một hàm hợp lý hoặc cực tiểu của một tổng có phạt, cùng với chứng minh về tốc độ của chúng. Cả hai đều không cần cuốn sách này.

## Các sách khác

Năm cuốn sách bao quát phần lớn nội dung của cuốn này, mỗi cuốn có thứ tự và phong cách riêng.

- A. van der Vaart, *Asymptotic Statistics*, gần nhất với các Phần II và IV của cuốn sách này. Cuốn đó đi xa hơn về tính hiệu quả trong các mô hình có một hàm chưa biết.
- E. Lehmann và G. Casella, *Theory of Point Estimation*, trình bày chi tiết các ước lượng không chệch, đẳng biến, Bayes và minimax, với nhiều bài tập.
- E. Lehmann và J. Romano, *Testing Statistical Hypotheses*, là cuốn sách chuẩn mực cho các Chương 4 và 9.
- A. Tsybakov, *Introduction to Nonparametric Estimation*, có các tốc độ và các cận dưới của Chương 8 dưới một dạng ngắn gọn và rõ ràng.
- A. van der Vaart và J. Wellner, *Weak Convergence and Empirical Processes*, có lý thuyết đầy đủ làm cơ sở cho Chương 7.

Hãy đọc lại ghi chép của bạn với một câu hỏi trong đầu. Mỗi định lý đúng với từng tham số, hay đúng đều trên một tập tham số? Ước lượng Hodges ở trang đầu tiên tốt theo nghĩa thứ nhất và xấu theo nghĩa thứ hai. Người đọc nào đặt câu hỏi này cho mỗi định lý giới hạn thì sẽ không bị một ví dụ như vậy đánh lừa.
