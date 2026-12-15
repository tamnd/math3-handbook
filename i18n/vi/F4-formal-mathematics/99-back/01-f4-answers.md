---
title: Đáp án bài kiểm tra
source: content/F4-formal-mathematics/99-back/01-f4-answers.md
source_hash: "3081fc04"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:f4-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của F1 hay A1 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Có. Mệnh đề $\neg q \to \neg p$ là phản đảo của $p \to q$, và hai mệnh đề này tương đương logic. Vậy hễ $p \to q$ đúng thì $\neg q \to \neg p$ đúng, và phép kéo theo giữa chúng đúng ở cả bốn hàng của bảng chân trị. (F1, Mục 1.4 và 1.5.)
2. Có một $\varepsilon > 0$ sao cho với mọi $N$ có một $n \ge N$ với $|a_n| \ge \varepsilon$. (F1, Mục 2.3.)
3. Cho $n$ lẻ, nên $n = 2k + 1$ với một số nguyên $k$. Khi đó $n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, và $2k^2 + 2k$ là một số nguyên, nên $n^2$ lẻ. (F1, Mục 3.2.)
4. Với $n = 1$ cả hai vế đều bằng 1. Giả sử $1 + 3 + \dots + (2n - 1) = n^2$ với một $n \ge 1$ nào đó. Cộng số lẻ tiếp theo $2(n + 1) - 1 = 2n + 1$ vào cả hai vế. Vế phải trở thành $n^2 + 2n + 1 = (n + 1)^2$, chính là khẳng định cho $n + 1$. Theo quy nạp, khẳng định đúng với mọi $n \ge 1$. (F1, Mục 7.2.)
5. $1! = 1 \cdot 0! = 1$, $2! = 2 \cdot 1! = 2$, $3! = 3 \cdot 2! = 6$ và $4! = 4 \cdot 3! = 24$. Định lý đệ quy nói rằng một giá trị ban đầu và một quy tắc cho giá trị tiếp theo cho đúng một hàm trên các số tự nhiên. (F1, Mục 7.5 và 11.1.)
6. Cho $x \in A \cap (B \cup C)$. Khi đó $x \in A$, và $x \in B$ hoặc $x \in C$. Trong trường hợp đầu $x \in A \cap B$, và trong trường hợp sau $x \in A \cap C$, nên $x$ thuộc hợp của hai tập đó. Với bao hàm theo chiều kia, cho $x \in (A \cap B) \cup (A \cap C)$. Trong cả hai trường hợp $x \in A$, và $x$ thuộc $B$ hoặc thuộc $C$, nên $x \in A \cap (B \cup C)$. Hai tập có cùng các phần tử, nên chúng bằng nhau. (F1, Mục 4.2 và 4.4.)
7. Ảnh là $f([-1, 2]) = [0, 4]$, vì $x^2$ nhận mọi giá trị từ 0 (tại $x = 0$) đến 4 (tại $x = 2$) trên khoảng đó. Nghịch ảnh là $f^{-1}([1, 4]) = [-2, -1] \cup [1, 2]$. Hàm này không phải là đơn ánh, vì $f(-1) = f(1)$. (F1, Mục 5.2 và 5.4.)
8. Cho $f : A \to B$ và $g : B \to C$ là các đơn ánh, và giả sử $g(f(x)) = g(f(y))$. Vì $g$ là đơn ánh, $f(x) = f(y)$. Vì $f$ là đơn ánh, $x = y$. Vậy $g \circ f$ là đơn ánh. (F1, Mục 5.3 và 5.4.)
9. Phản xạ: 3 chia hết $a - a = 0$. Đối xứng: nếu $a - b = 3k$ thì $b - a = 3(-k)$. Bắc cầu: nếu $a - b = 3k$ và $b - c = 3l$ thì $a - c = 3(k + l)$. Ba lớp là các bội của 3, các số nguyên có dạng $3k + 1$ và các số nguyên có dạng $3k + 2$. (F1, Mục 6.2 và 6.3, và Mục 9.4.)
10. Mục tiêu lúc đầu là $p \land q$. Tactic `constructor` tách nó thành hai mục tiêu, $p$ và $q$, vì một chứng minh của $p \land q$ là một chứng minh của $p$ cùng với một chứng minh của $q$. Dòng `· exact hp` đóng mục tiêu thứ nhất bằng giả thiết `hp : p`, và dòng `· exact hq` đóng mục tiêu thứ hai bằng `hq : q`. (F1, Mục 12.4.)
11. Tệp biên dịch được, kèm một cảnh báo rằng khai báo dùng `sorry`. Lệnh `#print axioms` liệt kê tiên đề `sorryAx`, tiên đề này chứng minh được mọi mệnh đề, kể cả các mệnh đề sai. Vậy định lý chưa được chứng minh. (F1, Mục 12.6.)
12. Vectơ $(0, 0, 0)$ thuộc tập đó. Nếu $x + y + z = 0$ và $x' + y' + z' = 0$ thì tổng các tọa độ của tổng là $0 + 0 = 0$, và với một vô hướng $c$, tổng các tọa độ của $c(x, y, z)$ là $c \cdot 0 = 0$. Vậy tập đó là một không gian con. Các biến $y$ và $z$ là biến tự do, và $x = -y - z$, nên $(-1, 1, 0)$ và $(-1, 0, 1)$ tạo thành một cơ sở, và số chiều là 2. (A1, Mục 4.3, 5.3 và 5.4.)
13. Hạt nhân của $T$ là tập các $v \in V$ với $T(v) = 0$, và ảnh là tập mọi $T(v)$ với $v \in V$. Vì $T(0) = 0$, hạt nhân chứa 0. Nếu $T(u) = 0$ và $T(v) = 0$ thì $T(u + v) = T(u) + T(v) = 0$ và $T(cu) = cT(u) = 0$. Vậy hạt nhân là một không gian con. (A1, Mục 6.2.)
14. Với một ánh xạ tuyến tính $T : V \to W$ mà $V$ có số chiều hữu hạn, $\dim V = \dim \ker T + \dim \operatorname{im} T$. Ở đây $T(1, 0, 0, 0) = (1, 0)$ và $T(0, 0, 1, 0) = (0, 1)$, nên ảnh là $\mathbb{R}^2$, có số chiều 2. Khi đó hạt nhân có số chiều $4 - 2 = 2$, và các vectơ $(1, -1, 0, 0)$ và $(0, 0, 1, -1)$ tạo thành một cơ sở của nó. (A1, Mục 6.3.)
15. Các cột là $T(1, 0) = (1, 3)$ và $T(0, 1) = (2, 0)$, nên ma trận là $A = \begin{bmatrix} 1 & 2 \\ 3 & 0 \end{bmatrix}$. Ma trận của $T \circ T$ là $A^2 = \begin{bmatrix} 7 & 2 \\ 3 & 6 \end{bmatrix}$. (A1, Mục 6.4.)
