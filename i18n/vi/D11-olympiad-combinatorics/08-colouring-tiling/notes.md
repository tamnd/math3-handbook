---
title: Ghi chú
source: content/D11-olympiad-combinatorics/08-colouring-tiling/notes.md
source_hash: "3d9649ca"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bàn cờ bị cắt góc của @ex:tile-mutilated có trước lời giải bằng màu của nó. Nhà triết học M. Black đặt ra nó năm 1946 trong một cuốn sách về lập luận, và M. Gardner và S. W. Golomb sau đó làm cho nó được biết đến rộng rãi. R. E. Gomory tìm ra chứng minh của @thm:tile-gomory bằng một đường đi khép kín. R. Honsberger công bố nó năm 1973, trong một cuốn sách gồm các chứng minh ngắn dành cho độc giả phổ thông [@honsberger1973].

Golomb đặt tên polyomino năm 1954, trong một bài báo dùng các cách tô màu để xác định những bảng nào lát được bằng các polyomino nhỏ [@golomb1954]. Phép quy nạp theo các phần tư của @thm:tile-tromino đến từ bài báo này. Cuốn sách sau này của ông tập hợp bốn thập kỷ kết quả về polyomino [@golomb1994]. D. W. Walkup chứng minh năm 1965 rằng các tetromino chữ T lát được bảng $m \times n$ khi và chỉ khi 4 chia hết cả $m$ và $n$ [@walkup1965]. Điều kiện của @prop:tile-t-tetromino là nửa tô màu của định lý của ông.

N. G. de Bruijn nghiên cứu năm 1969 những viên gạch nào lấp đầy một hộp, và ông đưa ra cách tô màu bằng số phức của @sec:tile-weights cho mục đích này [@debruijn1969]. Định lý cạnh nguyên của @thm:tile-integer-side trở nên nổi tiếng nhờ S. Wagon, người đã thu thập mười bốn chứng minh của nó năm 1987 [@wagon1987]. Chứng minh bằng nửa đơn vị và chứng minh bằng tích phân của @exr:tile-integer-side-complex là hai trong số đó.

Hai bài toán Olympic của chương đến từ hai kỳ thi Olympic Toán học Quốc tế. Bài 3 của kỳ thi lần thứ 34, tổ chức tại Istanbul năm 1993, là trò chơi một người của @prop:tile-solitaire [@imo1993]. Bài 3 của kỳ thi lần thứ 45, tổ chức tại Athens năm 2004, là bài toán về các hình móc câu của @exr:tile-hooks [@imo2004]. Trong cả hai bài, một cách tô màu cho điều kiện cần, và phần lớn công việc dành cho phép xây dựng.

Hành trình của quân mã là một trong những bài toán cổ nhất về bàn cờ, và Euler đã viết về chúng năm 1759. A. J. Schwenk tìm ra năm 1991 chính xác những bảng hình chữ nhật nào có một hành trình khép kín của quân mã [@schwenk1991]. Một bảng có số hàng không vượt quá số cột có một hành trình như vậy, trừ khi cả hai cạnh đều lẻ, hoặc nó có 1, 2 hoặc 4 hàng, hoặc nó là một trong các bảng $3 \times 4$, $3 \times 6$ và $3 \times 8$. Trường hợp bốn hàng là @prop:tile-knight.

P. W. Kasteleyn [@kasteleyn1961] và, độc lập với ông, H. N. V. Temperley và M. E. Fisher [@temperley1961] tìm ra công thức @eq:tile-kasteleyn năm 1961. Họ muốn biết số cách đặt các phân tử gồm hai nguyên tử, các dimer, lên bề mặt một tinh thể. Kasteleyn viết số cặp ghép hoàn hảo của một đồ thị phẳng dưới dạng một Pfaffian, một căn bậc hai của một định thức, và phương pháp này đến nay vẫn đếm được các cách lát của hầu hết các miền.

## Đi tiếp từ đây

Một cách lát bằng domino của một bảng là một [[perfect-matching|cặp ghép hoàn hảo]] của đồ thị lưới của nó. D1 Chương 12 chứng minh định lý Hall, định lý cho biết khi nào một đồ thị hai phía có cặp ghép hoàn hảo, và điều kiện tô màu của @prop:tile-balance là trường hợp đơn giản nhất của điều kiện Hall. D3 Chương 2 chứng minh định lý Tutte cho cặp ghép trong mọi đồ thị. D3 Chương 10 viết các số đếm trên đồ thị dưới dạng định thức, phương pháp đứng sau @eq:tile-kasteleyn.

Chương trình của @sec:tile-counting là một ví dụ của phương pháp ma trận chuyển của D2 Chương 6. Bảng các hồ sơ đi từ một cột sang cột tiếp theo bằng một ma trận cố định, nên các số đếm $T(m, n)$ với $m$ cố định thỏa một hệ thức truy hồi tuyến tính theo $n$, và hàm sinh của chúng là hữu tỉ. Các hệ thức truy hồi cho hai, ba và bốn hàng trong chương này là ba trường hợp của sự kiện đó.

Các cách tô màu dùng nhiều thứ hơn số dẫn đến các nhóm lát của J. H. Conway và J. C. Lagarias, và đến các hàm độ cao của W. P. Thurston. Chúng giải quyết một số câu hỏi về cách lát mà không cách tô màu nào giải quyết được. Các cách lát bằng domino của các miền lớn cũng có một lý thuyết riêng. Trên một bảng có hình thoi, các cách lát chọn ngẫu nhiên bị cố định gần các góc và ngẫu nhiên bên trong một đường tròn, một sự kiện được tìm ra trong những năm 1990.

## Sách khác

[@engel1998] có một chương về các chứng minh tô màu với nhiều bài toán Olympic, và một chương về trò chơi và bất biến. [@golomb1994] là cuốn sách chuẩn về polyomino, từ các câu đố nhỏ đến các định lý về những bảng nào mỗi hình lát được. [@honsberger1973] trình bày chứng minh của Gomory và nhiều chứng minh ngắn khác về bàn cờ theo phong cách của chương này. [@wagon1987] là một bài tổng quan ngắn và dễ đọc, và mười bốn chứng minh của nó cho thấy một bài toán cho phép bao nhiêu cách tô màu khác nhau.
