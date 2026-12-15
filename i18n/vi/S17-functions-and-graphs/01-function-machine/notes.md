---
title: "Ghi chú"
source: content/S17-functions-and-graphs/01-function-machine/notes.md
source_hash: "64018de6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Từ “hàm số” có một lịch sử lâu dài. Leibniz dùng nó vào tháng 8 năm 1673, vẫn theo nghĩa thông thường, cho những đường “thực hiện một chức năng nào đó” trong một hình vẽ. Trong một bức thư gửi Leibniz ngày 2 tháng 9 năm 1694, Johann Bernoulli gọi một hàm số là “một đại lượng được tạo thành bằng cách nào đó từ các đại lượng bất định và các đại lượng không đổi” [@oconnor2005fn].

Euler đặt hàm số làm đối tượng trung tâm trong cuốn sách Introductio in analysin infinitorum năm 1748 của ông. Ông viết rằng “một hàm số của một đại lượng biến thiên là một biểu thức giải tích được tạo thành theo bất kỳ cách nào từ đại lượng biến thiên đó và các số hoặc các đại lượng không đổi” [@oconnor2005fn; @euler1748]. Vậy với Euler, một hàm số là một công thức.

Việc nghiên cứu nhiệt đã thay đổi quan điểm này. Năm 1822, Fourier viết rằng “hàm số $f(x)$ biểu diễn một dãy các giá trị hay tung độ, mỗi giá trị đều tùy ý”. Năm 1837, Dirichlet chấp nhận ý tưởng rộng này. Ông đưa ra một hàm số trên $[0, 1]$ bằng 0 tại các số hữu tỉ và bằng 1 tại các số vô tỉ, một quy tắc không có công thức và không thể vẽ [@oconnor2005fn]. Đây là hàm số của @exr:dom-dirichlet. Định nghĩa trong chương này, một quy tắc cho mỗi đầu vào của một tập tương ứng với một đầu ra, gần với quan điểm của Fourier và Dirichlet. Kleiner [@kleiner1989] kể lại toàn bộ câu chuyện.

Năm 1960, Suppes định nghĩa hàm số chỉ bằng tập hợp. Một hàm số là một tập các cặp $(x, y)$ trong đó không có hai cặp nào có cùng $x$ mà khác $y$ [@oconnor2005fn]. Đây là đồ thị của @def:dom-graph, và điều kiện đó là phép thử đường thẳng đứng của @thm:dom-vertical-line.

## Kiến thức này dẫn tới đâu

Mọi chương của cuốn sách này đều dùng các ý tưởng của chương này. Chương 2 dịch chuyển các đồ thị, Chương 5 ghép hai hàm số thành một, và Chương 6 cho một hàm số chạy ngược lại. Phương pháp của Mục 5, “giải $f(x) = y$ theo $x$”, quay lại ở Chương 6 thành phương pháp tìm hàm số ngược. Cách chứng minh hai phần cho một tập giá trị quay lại ở Chương 11, nơi các giá trị bị thiếu của một hàm phân thức trở thành các tiệm cận.

Thương $\frac{f(x + h) - f(x)}{h}$ của Mục 2 là điểm khởi đầu của giải tích. N1 nghiên cứu điều xảy ra với nó khi $h$ tiến gần tới 0. Định nghĩa hàm số bằng tập hợp là điểm khởi đầu của tập F1 về tập hợp và hàm số.

## Sách tham khảo

Gelfand, Glagoleva và Shnol [@gelfand1990b] dạy hàm số qua đồ thị của chúng, với nhiều bài toán yêu cầu người đọc vẽ và đọc đồ thị. Rusczyk và Crawford [@rusczyk2008] trình bày hàm số, tập xác định và tập giá trị của chúng với nhiều bài toán theo phong cách thi đấu. Sách giáo khoa lớp 10 của Nhật Bản [@kodaira1996] trình bày hàm số và đồ thị của chúng, bao gồm hàm số bậc hai và giá trị lớn nhất, nhỏ nhất của nó trên một khoảng.
