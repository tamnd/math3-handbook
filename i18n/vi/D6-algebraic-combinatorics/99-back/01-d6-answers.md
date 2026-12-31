---
title: "Đáp án bài kiểm tra"
source: content/D6-algebraic-combinatorics/99-back/01-d6-answers.md
source_hash: "bdf0fcc5"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:d6-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc ghi tên mục dạy kỹ năng đó. Nếu bạn sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Biểu đồ có các hàng gồm $4$, $2$ và $1$ ô. Các cột của nó có $3$, $2$, $1$ và $1$ ô, nên $\lambda' = (3, 2, 1, 1)$. Các phần của $\lambda'$ là độ dài của các cột không rỗng của $\lambda$. Hàng thứ nhất có một ô trong mỗi cột không rỗng, nên có $\lambda_1$ cột như vậy. (D1, Mục 8.4; A8, Mục 8.1.)
2. Số $1$ nằm ở ô góc $(1, 1)$. Một trong các số $2$, $3$, $4$ đứng bên phải nó, và hai số còn lại đứng dưới nó theo thứ tự tăng. Với một vạch giữa các hàng, các bảng là $12|3|4$, $13|2|4$ và $14|2|3$. (A8, Mục 9.1.)
3. Hàng thứ nhất có các độ dài móc $5$, $2$, $1$, và các ô bên dưới có $2$ và $1$. Tích là $20$, nên có $5!/20 = 6$ bảng. (A8, Mục 9.6.)
4. Các tổng riêng là $3, 4, 5$ và $2, 4, 5$. Mỗi số của dãy thứ nhất ít nhất cũng lớn bằng số tương ứng, nên $(3, 1, 1)$ trội hơn $(2, 2, 1)$. Với $n = 6$, các tổng riêng của $(4, 1, 1)$ là $4, 5, 6$ và của $(3, 3)$ là $3, 6, 6$. Không dãy nào lớn hơn hoặc bằng dãy kia ở mọi vị trí. (A8, Mục 8.3.)
5. Kiểu chu trình là $(3, 2)$. Một hoán vị giao hoán với $w$ giữ nguyên mỗi chu trình trong hai chu trình, và nó tác động lên mỗi chu trình như một lũy thừa của chu trình ấy. Vậy tâm hóa tử có $3 \cdot 2 = 6$ phần tử, và $w$ có $120/6 = 20$ phần tử liên hợp. (A8, Mục 8.1.)
6. Các lớp của $1$, $(1\ 2)$ và $(1\ 2\ 3)$ có cỡ $1$, $3$ và $2$. Đặc trưng tầm thường là $1, 1, 1$. Đặc trưng dấu là $1, -1, 1$. Đặc trưng thứ ba là $2, 0, -1$. (A8, Mục 3.3 và 4.2.)
7. Vết của một hoán vị là số điểm cố định của nó, nên $\pi$ có các giá trị $3, 1, 0$. Khi đó $\langle \pi, \pi \rangle = (1 \cdot 9 + 3 \cdot 1 + 2 \cdot 0)/6 = 2$. Vậy $\pi$ là tổng của hai đặc trưng bất khả quy khác nhau. Nó chứa đặc trưng tầm thường, và $\pi - 1 = (2, 0, -1)$ là hàng thứ ba của bảng. (A8, Mục 3.3 và 3.4.)
8. Bậc là $3 \cdot 1 = 3$. Giá trị tại $(1\ 2)$ là $\frac{1}{2} \sum_x \psi(x^{-1} (1\ 2) x)$, lấy theo các $x \in S_3$ với $x^{-1} (1\ 2) x \in H$. Đó là hai phần tử của tâm hóa tử của $(1\ 2)$, nên giá trị là $\frac{1}{2} \cdot 2 \cdot (-1) = -1$. Không phần tử liên hợp nào của một $3$-chu trình nằm trong $H$, nên giá trị tại đó là $0$. Đặc trưng $3, -1, 0$ là tổng của đặc trưng dấu và đặc trưng bậc $2$. (A8, Mục 5.2.)
9. $\binom{4}{2}_q = \frac{(1 - q^4)(1 - q^3)}{(1 - q)(1 - q^2)} = (1 + q^2)(1 + q + q^2) = 1 + q + 2q^2 + q^3 + q^4$. Hệ số của $q^2$ đếm các phân hoạch của $2$ có biểu đồ nằm trong hình vuông $2 \times 2$. Đó là $(2)$ và $(1, 1)$. (D2, Mục 4.2 và 4.3.)
10. Các điểm giảm ở vị trí $1$ và $3$, vì $3 > 1$ và $4 > 2$. Vậy chỉ số chính là $4$. Các nghịch thế là các cặp $(3, 1)$, $(3, 2)$ và $(4, 2)$, nên có $3$ nghịch thế. Sáu hoán vị $123, 132, 213, 231, 312, 321$ có chỉ số chính $0, 2, 1, 2, 1, 3$, và tổng là $1 + 2q + 2q^2 + q^3$. (D2, Mục 3.2 và 3.3.)
11. Gán cho một tập con $A$ dấu $(-1)^{|A|}$. Bỏ $1$ khỏi $A$ nếu nó nằm trong $A$, và thêm nó vào nếu không. Ánh xạ này là ánh xạ ngược của chính nó, nó đổi dấu, và nó không có điểm bất động, vì $n \geq 1$. Vậy các dấu có tổng bằng $0$. (D2, Mục 1.2.)
12. Mỗi cặp trong hai cặp đầu mút đã cho có $\binom{4}{2} = 6$ đường đi. Từ $(0, 1)$ đến $(3, 2)$ có $\binom{4}{1} = 4$ đường đi, và từ $(1, 0)$ đến $(2, 3)$ có $4$. Nếu đổi chỗ các điểm cuối, hai đường đi phải gặp nhau. Vậy bổ đề Lindström-Gessel-Viennot cho $6 \cdot 6 - 4 \cdot 4 = 20$ cặp. (D2, Mục 2.2 và 2.3.)
13. Hàm sinh là $\frac{1}{(1 - q)(1 - q^2)(1 - q^3)}$, và nó bắt đầu bằng $1 + q + 2q^2 + 3q^3 + 4q^4 + 5q^5 + 7q^6$. Phân hoạch liên hợp của một phân hoạch có các phần không quá $3$ có không quá $3$ phần, và điều ngược lại cũng đúng. Vậy phép lấy liên hợp là một song ánh giữa hai tập với mỗi cỡ. (D2, Mục 5.1.)
14. Bốn vectơ $e_i \otimes e_j$ tạo thành một cơ sở. Vì $\tau^2 = 1$, các giá trị riêng nằm trong số $1$ và $-1$. Các vectơ $e_1 \otimes e_1$, $e_2 \otimes e_2$ và $e_1 \otimes e_2 + e_2 \otimes e_1$ có giá trị riêng $1$. Vectơ $e_1 \otimes e_2 - e_2 \otimes e_1$ có giá trị riêng $-1$. Bốn vectơ này độc lập tuyến tính, nên chúng là cơ sở của hai không gian riêng. (A2, Mục 11.3.)
15. Một vectơ được $S_3$ giữ cố định đúng khi ba tọa độ của nó bằng nhau. Vậy thành phần đẳng hình ứng với biểu diễn tầm thường là đường thẳng sinh bởi $(1, 1, 1)$. Các vectơ có tổng tọa độ bằng $0$ tạo thành một phần bù bất biến có số chiều $2$. Theo câu 7, đặc trưng của nó là bất khả quy. Vậy mặt phẳng này là thành phần đẳng hình còn lại. (A6, Mục 10.6; A8, Mục 2.5.)
