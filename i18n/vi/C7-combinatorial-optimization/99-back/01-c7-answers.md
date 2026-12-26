---
title: "Đáp án bài kiểm tra"
source: content/C7-combinatorial-optimization/99-back/01-c7-answers.md
source_hash: "9945d465"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:c7-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu ấy.

1. Giá trị lớn nhất là 9, tại $x = 3$ và $y = 1$. Bài toán đối ngẫu tìm giá trị nhỏ nhất của $4u + 6v$ với $u + v \ge 2$, $u + 3v \ge 3$, $u \ge 0$ và $v \ge 0$. Nghiệm $u = 3/2$, $v = 1/2$ của nó có giá trị $6 + 3 = 9$. Vậy mỗi cặp số được phép thỏa mãn $2x + 3y = \frac{3}{2}(x + y) + \frac{1}{2}(x + 3y) \le 9$. (C4, Mục 5.6.)
2. Các điểm cực biên là $(2, 0)$, $(0, 2)$ và $(2/3, 2/3)$. Tập này chứa các điểm có $x$ lớn tùy ý, nên nó là một tập đa diện mà không phải là một đa diện lồi. Tổng $x + y$ nhỏ nhất tại $(2/3, 2/3)$, với giá trị $4/3$. Tổng của hai điều kiện cuối cho $3x + 3y \ge 4$, và điều này chứng minh khẳng định đó. (C4, Mục 1.7 và 5.2.)
3. Hãy nhân ba bất đẳng thức với 1, 1 và 3 rồi cộng lại. Vế trái là $0$ và vế phải là $2 - 1 - 3 = -2$, nên $0 \le -2$, điều này sai. Bổ đề Farkas nói rằng một hệ bất đẳng thức tuyến tính không có nghiệm luôn có các hệ số nhân như vậy, tất cả đều không nhỏ hơn 0. (C4, Mục 1.6.)
4. Nghiệm vẫn là $(3, 1)$, vì nó thỏa mãn $x \le 5$. Tại đó điều kiện mới có $3 < 5$, nên biến của nó trong bài toán đối ngẫu bằng 0. Quy tắc này là điều kiện bù: một điều kiện không chặt tại nghiệm tốt nhất có giá 0. (C4, Mục 3.4 và 5.6.)
5. Ma trận nửa xác định dương đúng khi $1 - t^2 \ge 0$, tức là khi $-1 \le t \le 1$. Giá trị nhỏ nhất là $t = -1$. Trong bài toán đối ngẫu hãy lấy $y_1 = y_2 = -1/2$. Khi đó mọi phần tử của ma trận là $1/2$, nên nó nửa xác định dương, và tổng là $-1$. (C4, Mục 9.7.)
6. Bốn cạnh. Nếu $v$ được ghép với một tam giác, thì hai đỉnh còn lại của tam giác này ghép được với nhau, và mỗi tam giác trong hai tam giác kia có thêm một cạnh. Tập $U = \{v\}$ chứng minh rằng không thể nhiều hơn: khi bỏ $v$ có ba thành phần với số đỉnh lẻ, và chỉ một trong số đó dùng được $v$. Vậy ít nhất hai đỉnh không được ghép, và một cặp ghép có nhiều nhất $(10 - 2)/2 = 4$ cạnh. (D3, Mục 2.3.)
7. Cho $S$ là một tập đỉnh ở phía trái. $3|S|$ cạnh tại $S$ kết thúc trong tập $N(S)$ các đỉnh kề của nó, và tập này có nhiều nhất $3|N(S)|$ cạnh. Vậy $|N(S)| \ge |S|$, và định lý Hall cho một cặp ghép hoàn hảo. $n$ cạnh của nó cần $n$ đỉnh khác nhau của một phủ, và một phía là một phủ có $n$ đỉnh, nên phủ nhỏ nhất có $n$ đỉnh. (D1, Mục 12.2 và 12.3.)
8. Không. Một hành trình dùng mỗi cạnh một lần có nhiều nhất hai đỉnh bậc lẻ, là hai đầu của nó. Hãy thêm hai cạnh mới nối bốn đỉnh bậc lẻ thành hai cặp. Bây giờ mọi bậc đều chẵn, và có một hành trình khép kín dùng mỗi cạnh một lần. Hãy bỏ hai cạnh mới ra khỏi nó, và nó tách thành nhiều nhất hai hành trình cùng nhau dùng mỗi cạnh cũ một lần. (D1, Mục 10.5.)
9. Thuật toán tham lam lấy $b$ với trọng số 3, và sau đó không còn cạnh nào dùng được. Cặp ghép tốt nhất là $\{a, c\}$ với trọng số 4. Trong một matroid, một tập độc lập nhỏ hơn luôn mở rộng được bằng một phần tử của một tập độc lập lớn hơn. Ở đây $\{b\}$ nhỏ hơn $\{a, c\}$, mà không thêm được $a$ hay $c$ vào nó. (D12, Mục 7.5.)
10. Khoảng cách của $a$ là $2 - 1 = 1$, theo đường qua $b$, và khoảng cách của $t$ là $1 + 3 = 4$. Nếu tới được một chu trình có tổng âm, thì mỗi vòng thêm làm cho đường tới các đỉnh của nó ngắn đi, nên không có đường ngắn nhất. Thuật toán Bellman-Ford nhận ra điều này: một khoảng cách nào đó vẫn giảm ở vòng thứ $n$. (D12, Mục 6.5.)
11. Hãy gửi 2 trên $s \to a$, 2 trên $s \to b$, 1 trên $a \to b$, 1 trên $a \to t$ và 3 trên $b \to t$. Giá trị là 4. Lát cắt có $s$ và $a$ ở một phía có các cung $s \to b$, $a \to b$ và $a \to t$ với khả năng thông qua $2 + 1 + 1 = 4$, nên không luồng nào có giá trị lớn hơn. (D12, Mục 9.2 đến 9.4.)
12. Bài toán thuộc NP, nên mỗi câu trả lời “có” có một chứng chỉ kiểm tra được trong thời gian đa thức, và mỗi bài toán trong NP quy dẫn được về nó trong thời gian đa thức. Ở đây chứng chỉ là chính cái phủ. Với câu trả lời “không”, nói chung không ai biết một chứng chỉ ngắn. Nếu luôn có một chứng chỉ như vậy, thì NP sẽ bằng coNP. (D12, Mục 11.3, 11.5 và 11.6.)
13. Hãy lấy các đồ vật có trọng lượng 2 và 4. Giá trị của chúng là 9, còn cặp có trọng lượng 2 và 3 chỉ có 7. Số $W$ được viết bằng khoảng $\log_2 W$ chữ số, nên $nW$ có thể lớn theo hàm mũ của độ dài đầu vào. (D12, Mục 8.4.)
14. Với một vectơ $x$, dạng toàn phương là $(x_1 - x_2)^2 + (x_2 - x_3)^2 + (x_1 - x_3)^2 \ge 0$. Vectơ $(1, 1, 1)$ có giá trị riêng 0. Mỗi vectơ có tổng các tọa độ bằng 0 là một vectơ riêng ứng với giá trị riêng 3, nên các giá trị riêng là 0, 3 và 3. Ba vectơ có độ dài $\sqrt{2}$ với các góc $120°$ giữa chúng có các tích vô hướng $2 \cos 120° = -1$, đúng như ma trận yêu cầu. (A1, Mục 9.3, 12.3 và 12.4.)
15. Mỗi cạnh có hai đầu ở hai bên khác nhau với xác suất $1/2$. Kỳ vọng của số cạnh như vậy là tổng trên các cạnh, tức là $m/2$. Tổng này đúng ngay cả khi các biến cố của các cạnh phụ thuộc nhau. Trung bình không thể là $m/2$ nếu mọi cách chia tách ít hơn $m/2$ cạnh, nên có một cách chia tách ít nhất $m/2$ cạnh. (P1, Mục 4.1 và 4.4.)
