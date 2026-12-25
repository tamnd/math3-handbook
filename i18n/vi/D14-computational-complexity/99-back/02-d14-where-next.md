---
title: "Đi tiếp từ đây"
source: content/D14-computational-complexity/99-back/02-d14-where-next.md
source_hash: "b5a108a4"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể so sánh thời gian, bộ nhớ, đồng xu, mạch, số đếm và chứng minh, và bạn có thể nói những so sánh nào là định lý và những so sánh nào chỉ mới được tin là đúng. Bạn cũng có một chứng minh của định lý PCP. Các kỹ năng này mở ra nhiều con đường.

## D16 Giả ngẫu nhiên

Mục 6.3 đã chứng minh rằng một bộ sinh tốt loại bỏ được các đồng xu khỏi mọi thuật toán trong BPP. Mục ấy phát biểu rằng một bộ sinh như vậy tồn tại nếu có một hàm tính được trong thời gian hàm mũ mà khó đối với các mạch. D16 dựng bộ sinh Nisan-Wigderson và chứng minh rằng nó dùng được nếu hàm đó khó trên phần lớn các đầu vào. D16 cũng trở lại với các đồ thị giãn nở. Cuốn sách ấy có tích zig-zag, có bước ngẫu nhiên trên đồ thị giãn nở để lặp lại một phép thử với ít đồng xu, và có các bộ trích ngẫu nhiên, vốn biến một nguồn ngẫu nhiên yếu thành một nguồn tốt. Cột mốc của nó là định lý Reingold (2008): bài toán đường đi trong đồ thị vô hướng của Mục 5.6 thuộc L. D16 cũng cần D5 Lý thuyết mã.

## D25 Chứng minh kiểm tra được theo xác suất

D25 bắt đầu từ chỗ Chương 11 và 12 kết thúc. Cuốn sách ấy chứng minh những kết quả mà cuốn này chỉ phát biểu: định lý lặp song song của Raz, định lý của Håstad về các chứng minh mà bộ kiểm chứng chỉ đọc ba bit, và định lý về các trò chơi 2-đối-2 (2-to-2 games). Định lý cuối cùng là cột mốc của D25. Cho đến nay, đó là kết quả mạnh nhất đã qua phản biện theo hướng của giả thuyết trò chơi duy nhất. D25 cần D9 và D16.

## D24 Độ phức tạp mạch và chứng minh

Chương 6 đã đếm các mạch, và Chương 9 đã nói vì sao khó đi xa hơn. D24 đi xa hơn với các mạch chịu một hạn chế. Cuốn sách ấy chứng minh rằng hàm chẵn lẻ cần các mạch lớn nếu độ sâu là hằng số, và bài toán clique cần các mạch lớn nếu không cổng nào là phép phủ định. D24 cũng xét độ dài của các chứng minh trong logic mệnh đề. Cột mốc của nó là định lý Williams (2011) mà Mục 9.8 đã phát biểu: NEXP không có các mạch kích thước đa thức thuộc lớp $\mathrm{ACC}^0$. D24 cũng cần D9.

## D26 Độ phức tạp chi tiết

Trong cuốn sách này, mọi đa thức đều tốt như nhau. D26 hỏi về số mũ. Cuốn sách ấy có những phép quy dẫn cho thấy rằng một thuật toán nhanh hơn cho một bài toán trong P sẽ cho thuật toán nhanh hơn cho nhiều bài toán khác. Cột mốc của nó là một định lý của Vassilevska Williams và Williams. Định lý này nối bài toán đường đi ngắn nhất giữa mọi cặp đỉnh, bài toán tìm một tam giác âm và một số bài toán khác. Hoặc mọi bài toán trong số đó đều có thuật toán với số mũ nhỏ hơn 3, hoặc không bài toán nào có. D26 cũng cần D15.

## C38 Tính toán lượng tử

Chương 8 có một loại mạch và một vài thuật toán. C38 có toàn bộ lý thuyết. Cuốn sách ấy có biến đổi Fourier lượng tử, thuật toán Shor để phân tích các số ra thừa số, và thuật toán Grover cho một danh sách có độ dài bất kỳ. C38 cũng có lớp QMA, dạng lượng tử của NP. Một máy tính lượng tử thật thì mắc lỗi. Cột mốc của C38 là một họ mã sửa được nhiều lỗi và tốn ít qubit. C38 cũng cần C14 Cơ học lượng tử và D5.

## A22 Bài toán thỏa mãn ràng buộc

Chương 11 và 12 đã dùng các ràng buộc để đo xem có thể thỏa mãn bao nhiêu phần của một bài toán. A22 hỏi khi nào có thể thỏa mãn mọi ràng buộc cùng một lúc. Cột mốc của nó là định lý lưỡng phân của Bulatov và của Zhuk (2017): với một danh sách hữu hạn các ràng buộc được phép dùng trên hữu hạn giá trị, bài toán thuộc P hoặc là NP-đầy đủ. Vậy với các bài toán này, không có gì nằm giữa P và các bài toán NP-đầy đủ, trái với định lý Ladner ở Mục 2.4. A22 cũng cần A14.

## A28 Hạng tensor

Mục 7.4 đã hỏi một định thức phải lớn đến đâu nếu nó bằng một vĩnh thức. A28 nghiên cứu câu hỏi này bằng hình học đại số, và hỏi cùng loại câu hỏi ấy cho tích của hai ma trận. Cuốn sách ấy có những phương pháp tốt nhất đã biết để nhân nhanh các ma trận, và chứng minh vì sao một số phương pháp trong đó không thể đạt tới số mũ 2. A28 cũng cần A9 và G7.

## D9 Hàm Boole

Chương 11 đã dùng các đặc trưng để kiểm tra một hàm có tuyến tính hay không. D9 xây dựng một lý thuyết đầy đủ từ ý tưởng này. Cuốn sách ấy tìm xem những hàm nào chỉ phụ thuộc vào ít biến, và một hàm phản ứng thế nào với nhiễu. D9 cũng giải thích vì sao hàm đa số là hàm ổn định nhất trong các hàm mà không biến nào có ảnh hưởng lớn. Định lý về giả thuyết trò chơi duy nhất ở Mục 12.9 cần sự kiện này. D9 cần D4, và không cần cuốn sách này.

## D15 Thuật toán ngẫu nhiên hóa

Mục 7.9 đã phát biểu rằng vĩnh thức của một ma trận không có phần tử âm có một sơ đồ xấp xỉ. D15 chứng minh điều này bằng một xích Markov trên các cặp ghép. Cuốn sách ấy cũng có những thuật toán cho các dữ liệu quá lớn, không lưu trữ hết được. D15 cần D4, D12 và P4 Quá trình ngẫu nhiên, và không cần cuốn sách này.

## C9 Mật mã học và C7 Tối ưu tổ hợp

Mật mã học cần một bài toán khó trên phần lớn các đầu vào, chứ không chỉ trên một số đầu vào. C9 có các hàm một chiều và các hàm giả ngẫu nhiên mà Chương 9 đã dùng, và có các chứng minh cho thấy một sự kiện mà không để lộ gì khác. C7 có các thuật toán với tỉ số được bảo đảm, như thuật toán Goemans-Williamson, cùng các bài toán quy hoạch tuyến tính và quy hoạch nửa xác định đứng sau chúng. Cả hai cuốn đều không cần cuốn sách này.

## Các sách khác

Năm cuốn sách bao quát phần lớn nội dung của cuốn này, mỗi cuốn có thứ tự và phong cách riêng.

- S. Arora và B. Barak, *Computational Complexity: A Modern Approach*, gần với cuốn sách này nhất, và đi xa hơn về mạch, máy tính lượng tử và PCP.
- M. Sipser, *Introduction to the Theory of Computation*, là một giáo trình nhập môn dễ gần, hợp để đọc về các máy của Chương 1 và về không gian.
- C. Papadimitriou, *Computational Complexity*, trình bày chi tiết các lớp của những năm 1980 và 1990, với nhiều bài toán đầy đủ.
- O. Goldreich, *Computational Complexity: A Conceptual Perspective*, giải thích mỗi định nghĩa dùng để làm gì, và mạnh về đồng xu và về chứng minh tương tác.
- M. Nielsen và I. Chuang, *Quantum Computation and Quantum Information*, là cuốn sách chuẩn cho chủ đề của Chương 8.

Hãy đọc lại ghi chép của bạn với một câu hỏi trong đầu. Với mỗi định lý, chứng minh có nhìn vào bên trong máy không, hay chỉ chạy máy đó? Ai trả lời được câu hỏi này thì biết những định lý nào đúng với mọi lời sấm, và những định lý nào mang một ý tưởng mà một chứng minh của P ≠ NP có thể dùng.
