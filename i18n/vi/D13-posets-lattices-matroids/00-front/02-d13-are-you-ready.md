---
title: "Bạn đã sẵn sàng chưa?"
source: content/D13-posets-lattices-matroids/00-front/02-d13-are-you-ready.md
source_hash: "2f3ea1db"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ D1 Toán rời rạc, D2 Tổ hợp, D3 Lý thuyết đồ thị và A1 Đại số tuyến tính. Bài có 15 câu hỏi. Hãy làm với bút chì, và vẽ hình cho mỗi tập sắp thứ tự và mỗi đồ thị. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:d13-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1 và 2 cần từ Chương 1 trở đi, và các Câu 3 đến 6 cần từ Chương 6 trở đi. Câu 7 và 8 cần cho Mục 1.6 và 1.8. Câu 9, 10 và 11 cần từ Chương 9 trở đi. Câu 13 và 15 cần từ Mục 4.4 trở đi. Câu 12 và 14 cần cho các Phần III và IV, từ Chương 8 trở đi.

## Tập sắp thứ tự và hàm Möbius

Trong các Câu 1 đến 4, $D_{12}$ là tập các ước của 12, sắp thứ tự theo quan hệ chia hết.

1. Vẽ biểu đồ Hasse của $D_{12}$. Tìm mọi xích dài nhất. Một xích dài nhất có bao nhiêu phần tử, và độ dài của nó là bao nhiêu? Tìm mọi phản xích có số phần tử lớn nhất.
2. Trong dàn $D_{12}$, tính $4 \vee 6$ và $4 \wedge 6$. Trong dàn các tập con của $\{1, 2, 3\}$, hội và giao của hai tập con là gì?
3. Tính $\mu(1, 12)$ và $\mu(1, 6)$ trong $D_{12}$. Phát biểu quy tắc cho $\mu(1, n)$ trong tập các ước của $n$. Sau đó dùng nghịch đảo Möbius để tìm giá trị $\varphi(12)$ của hàm phi Euler từ đẳng thức $\sum_{d \mid n} \varphi(d) = n$.
4. Tính $\mu(\emptyset, \{1, 2, 3\})$ trong các tập con của $\{1, 2, 3\}$ theo định nghĩa bằng truy hồi. $\mu(\emptyset, S)$ bằng bao nhiêu với một tập $S$ có $k$ phần tử?
5. Hình thoi $M_3$ có một phần tử nhỏ nhất $\hat 0$, ba phần tử $a, b, c$ đôi một không so sánh được, và một phần tử lớn nhất $\hat 1$. Tính $\mu(\hat 0, \hat 1)$.
6. Trong các tập con của $\{1, 2, 3\}$, đếm các xích từ $\emptyset$ đến $\{1, 2, 3\}$ theo độ dài $i$ của chúng, trong đó một xích có độ dài $i$ có $i + 1$ phần tử. Gọi các số đếm là $c_1, c_2, c_3$. Kiểm tra rằng $\sum_i (-1)^i c_i$ là giá trị ở Câu 4. Định lý nào nói điều này?

## Đồ thị

7. Một đồ thị hai phía có các đỉnh $a, b, c, d$ ở bên trái và $1, 2, 3, 4$ ở bên phải. Đỉnh $a$ được nối với 1, các đỉnh $b$ và $c$ được nối với 1 và 2, và $d$ được nối với 2, 3 và 4. Tìm một cặp ghép lớn nhất và một phủ đỉnh nhỏ nhất. Tìm một tập các đỉnh bên trái cho thấy, qua điều kiện Hall, rằng không có cặp ghép nào phủ hết phía trái.
8. Tìm sắc số và clique lớn nhất của chu trình $C_5$. $C_5$ có phải là một đồ thị hoàn hảo không? Đường đi có 4 đỉnh có hoàn hảo không?
9. Tính đa thức sắc độ $P(C_4, t)$ của chu trình có 4 đỉnh bằng phép xóa và phép co. Tìm $P(C_4, 2)$ và $P(C_4, 3)$.
10. Đếm các phép định hướng không chu trình của $C_4$, và so sánh số đếm được với $P(C_4, -1)$. Định lý nào giải thích kết quả?
11. Khối lập phương $Q_3$ là một đồ thị phẳng đã vẽ có 8 đỉnh và 12 cạnh. Nó có bao nhiêu mặt? Mô tả đồ thị đối ngẫu của nó, với số đỉnh, số cạnh và số mặt.

## Hạng và trường hữu hạn

12. Cho $A$ là ma trận có các hàng $(1, 1, 0)$, $(0, 1, 1)$ và $(1, 0, 1)$. Tính định thức của nó. Tìm hạng của nó trên các số thực và trên $\mathbb{F}_2$.
13. $\mathbb{F}_2^3$ có bao nhiêu không gian con có số chiều 1, và bao nhiêu không gian con có số chiều 2?
14. Có bao nhiêu điểm $(x, y)$ của $\mathbb{F}_p^2$ không nằm trên đường nào trong ba đường thẳng $x = 0$, $y = 0$ và $x = y$? Hãy cho một công thức theo $p$ và giá trị khi $p = 5$.
15. Trên $\mathbb{F}_3$, tìm số chiều của hạt nhân của ánh xạ $(x, y, z) \mapsto x + y + z$ từ $\mathbb{F}_3^3$ đến $\mathbb{F}_3$, và số vectơ trong hạt nhân đó.
