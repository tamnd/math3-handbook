---
title: "Đáp án bài kiểm tra"
source: content/D7-extremal-combinatorics/99-back/01-d7-answers.md
source_hash: "a36425e4"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:d7-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó rồi làm lại câu hỏi.

1. Con số này là $\lfloor 9^2/4 \rfloor = 20$. Chỉ $K_{4,5}$ có 20 cạnh và không có tam giác. (D3, Mục 8.1 và 8.2.)
2. Các phần có kích thước 4, 3 và 3, nên số cạnh là $4 \cdot 3 + 4 \cdot 3 + 3 \cdot 3 = 33$. Theo định lý Turán, trong các đồ thị trên 10 đỉnh không có $K_4$, không đồ thị nào có nhiều cạnh hơn, và $T_3(10)$ là đồ thị duy nhất có 33 cạnh. (D3, Mục 8.2.)
3. Các sắc số là 3, 2 và 3. Vậy $\operatorname{ex}(n, C_7)$ và $\operatorname{ex}(n, K_{2,2,2})$ đều bằng $(1/4 + o(1))n^2$, và $\operatorname{ex}(n, K_{3,3}) = o(n^2)$. (D3, Mục 8.6.)
4. Mỗi đỉnh có $\binom42 = 6$ cặp láng giềng. Một cặp đỉnh được đếm nhiều nhất một lần, vì hai đỉnh kề chung sẽ cho một chu trình độ dài 4. Vậy $6n \le \binom n2 = n(n-1)/2$, và từ đó $n - 1 \ge 12$. (D3, Mục 8.5.)
5. Các trị riêng là 3 và $-3$, đều có bội 1, và 0 có bội 4. Đồ thị là chính quy bậc 3 với 6 đỉnh. Cận tỉ số là $6 \cdot 3/(3 + 3) = 3$, và mỗi phía của $K_{3,3}$ là một tập độc lập có kích thước 3. (D3, Mục 10.5 và 10.6.)
6. Đồ thị $K_{10}$ có 120 tam giác, và mỗi tam giác được giữ lại với xác suất $1/8$. Trung bình là 15. Vậy có một đồ thị trên 10 đỉnh có nhiều nhất 15 tam giác. Đồ thị không có cạnh cũng cho thấy điều này, và một lập luận như vậy nói được nhiều hơn khi đồ thị còn phải có nhiều cạnh. (D4, Mục 1.2.)
7. Theo bất đẳng thức Bollobás, $h \le \binom{2+3}{2} = 10$. Hãy lấy 10 tập con có kích thước 2 của $\{1, \ldots, 5\}$ làm các tập $A_i$, và các phần bù của chúng làm các tập $B_i$. (D4, Mục 1.4.)
8. Số bản sao trung bình là khoảng $n^4p^6/24$. Phần dày nhất của $K_4$ là chính $K_4$, với 6 cạnh trên 4 đỉnh, nên ngưỡng là $n^{-2/3}$. Vì $n^{-1/2}$ lớn hơn $n^{-2/3}$ nhiều, xác suất tiến tới 1. (D4, Mục 4.3.)
9. Một đỉnh $v$ là đỉnh kề chung với xác suất $(d(v)/n)^2$. Số trung bình là $\sum_v d(v)^2/n^2$. Theo tính lồi, $\sum_v d(v)^2 \ge n (n/2)^2$, nên trung bình ít nhất là $n/4$. (D4, Mục 6.2.)
10. Theo bất đẳng thức hiệu bị chặn, xác suất này nhiều nhất là $e^{-2 \cdot 100^2/1000} = e^{-20}$, khoảng $2 \cdot 10^{-9}$. (D4, Mục 7.2.)
11. Ba tập khác nhau tạo thành một hoa hướng dương có 3 cánh hoa nếu giao của hai tập bất kỳ trong chúng luôn là cùng một tập. Bổ đề của Erdős và Rado cần nhiều hơn $2! \cdot 2^2 = 8$ tập, nên 9 tập là đủ. Các cạnh của hai tam giác không có điểm chung là 6 tập không có hoa hướng dương như vậy. Không có ba tập nào trong chúng rời nhau từng đôi, và không có ba tập nào có chung một điểm. (D4, Mục 12.6.)
12. Một đỉnh của $K_6$ có 5 cạnh, nên ít nhất 3 cạnh trong số đó có cùng một màu, chẳng hạn màu đỏ. Nếu một cạnh giữa hai trong ba đầu mút kia là đỏ, thì có một tam giác đỏ. Nếu không, ba đầu mút đó tạo thành một tam giác xanh. Trong $K_5$, hãy tô các cạnh của một hình ngũ giác màu đỏ và năm đường chéo màu xanh. (D1, Mục 14.1.)
13. Có 21 cặp, và mỗi bộ ba chứa 3 cặp, nên có 7 bộ ba. Điểm 1 nằm trong 6 cặp, và mỗi bộ ba chứa điểm 1 có 2 cặp trong số đó, nên có 3 bộ ba như vậy. (D1, Mục 1.5.)
14. Định thức của $M$ là 2, nên hạng trên $\mathbb{Q}$ là 3. Trên $\mathbb{F}_2$, định thức bằng 0. Hai hàng đầu độc lập tuyến tính và hàng thứ ba là tổng của chúng, nên hạng là 2. Không gian $\mathbb{F}_2^3$ có số chiều 3, nên nhiều nhất 3 vectơ của nó độc lập tuyến tính. (A1, Mục 4.7 và 5.4.)
15. Bất đẳng thức Jensen áp dụng cho hàm $x^2$ cho ta $\mathbb{E}[X^2] \ge 25$, và giá trị là $5 + 25 = 30$. Nếu $X = 0$ thì $|X - 5| \ge 5$. Vậy xác suất nhiều nhất là $5/5^2 = 1/5$. (P1, Mục 4.6 và 4.7.)
