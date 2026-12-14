---
title: Ghi chú
source: content/A1-linear-algebra/03-matrices/notes.md
source_hash: "27206b91"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong một thời gian dài, một bảng số hình vuông chỉ là một phương tiện để tính định thức. James Joseph Sylvester dùng từ matrix (ma trận) cho một bảng như thế vào năm 1850 [@oconnor1996]. Arthur Cayley biến bảng số thành một đối tượng có đại số riêng trong công trình năm 1858 của ông [@cayley1858]. Ông định nghĩa tổng và tích của các ma trận, ma trận đóng vai trò số 1, và nghịch đảo của một ma trận. Ông cũng nhận xét rằng tích phụ thuộc vào thứ tự. Ông đi đến tích từ phép hợp của hai phép đổi biến tuyến tính, tức là @thm:product-composition. Cayley làm việc chủ yếu với các ma trận cỡ $2 \times 2$ và $3 \times 3$, và ông viết rằng một số kết quả của mình ông chỉ mới kiểm tra cho các cỡ này.

Phép khử ra đời sớm hơn ma trận rất nhiều, và @sec:lu chỉ ra rằng nó là một phép phân tích viết dưới một dạng khác. Năm 1948, Alan Turing nghiên cứu sai số của phép khử trên những máy tính đầu tiên [@turing1948]. Ông mô tả phương pháp này như phép phân tích một ma trận thành một ma trận tam giác dưới và một ma trận tam giác trên. Tên gọi LU và quan điểm hiện đại, coi một thuật toán là một phép phân tích, nảy sinh từ công trình đó. [@golubvanloan2013, Chapter 3] trình bày phép khử theo cách này, cùng các chi tiết về chọn trụ và về việc đếm số phép tính.

Trong hơn một thế kỷ, mọi người đều mặc nhiên cho rằng tích của hai ma trận cỡ $n \times n$ cần khoảng $n^3$ phép nhân. Năm 1969, Volker Strassen chỉ ra rằng bảy tích khối là đủ cho tích của hai ma trận khối cỡ $2 \times 2$, do đó khoảng $n^{2.81}$ phép tính là đủ [@strassen1969]. @exr:strassen đi qua các công thức của ông. Những phương pháp sau này còn hạ số mũ xuống thấp hơn nữa, dưới $2.38$, nhưng hằng số của chúng lớn đến mức các chương trình không dùng chúng. Phép nhân theo ô của @sec:blocks, vẫn giữ số phép tính $n^3$ nhưng tận dụng tốt bộ nhớ của máy tính, mới là thứ các thư viện tính toán nhanh sử dụng.

## Đi tiếp từ đây

Ma trận là ngôn ngữ của phần còn lại của tập sách này. Chương 4 nghiên cứu không gian cột và không gian null của một ma trận, hai không gian con mà @fig:singular-collapse cho thấy đối với một ma trận suy biến. Chương 6 chỉ ra rằng mọi ánh xạ tuyến tính giữa các không gian hữu hạn chiều đều có một ma trận, như @rem:every-linear-map đã hứa, và rằng một phép đổi cơ sở là một tích $P^{-1}AP$. Chương 7 định nghĩa định thức, đại lượng quyết định khi nào một ma trận vuông khả nghịch và cho hệ số diện tích của một ánh xạ của mặt phẳng. Chương 8 tìm các phương mà một ma trận chỉ kéo giãn, và nhờ chúng tính các lũy thừa $A^k$; Chương 9 dùng các lũy thừa này cho đường đi trong đồ thị và cho xích Markov. Chương 11 giải các bài toán bình phương tối thiểu bằng $A^{\mathsf T}A$, và Chương 12 chứng minh rằng mỗi ma trận đối xứng có một bộ đầy đủ các phương vuông góc với nhau mà nó chỉ kéo giãn.

Ngoài tập sách này, mọi chương trình vẽ hình trong hai hoặc ba chiều đều dùng các ma trận cỡ $3 \times 3$ và $4 \times 4$, với thủ thuật của @exr:translation-trick cho các phép dời. Phân tích LU, với nhiều biến thể cho ma trận băng và ma trận thưa, là phần lõi của các chương trình tính toán mạch điện, kết cấu và thời tiết. Tích của các ma trận lớn là phép tính chính của mạng nơ-ron.

## Sách khác

[@strang2023, Chapter 2] trình bày cùng nội dung theo cùng thứ tự, từ phép khử đến $A = LU$, phép chuyển vị và hoán vị, với nhiều ví dụ số. [@axler2024, Chapter 3] xuất phát từ ánh xạ tuyến tính và chỉ định nghĩa ma trận của một ánh xạ sau khi có cơ sở; bạn nên đọc nó sau Chương 6 của tập sách này. [@golubvanloan2013, Chapter 1] xem tích ma trận như một bài toán tính toán, với các khối và bộ nhớ của máy tính, và Chương 3 của cùng cuốn sách trình bày phân tích LU.
