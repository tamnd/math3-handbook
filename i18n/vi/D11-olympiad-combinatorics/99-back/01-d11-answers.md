---
title: Đáp án bài kiểm tra
source: content/D11-olympiad-combinatorics/99-back/01-d11-answers.md
source_hash: "634b62ff"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:d11-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của F1 hay D1 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Với $n = 1$ cả hai vế đều bằng 1. Nếu $1 + 3 + \dots + (2n - 1) = n^2$, thì cộng thêm $2n + 1$ cho $n^2 + 2n + 1 = (n + 1)^2$, chính là mệnh đề với $n + 1$. (F1, Mục 7.1 và 7.2.)
2. Các trường hợp $12 = 4 + 4 + 4$, $13 = 4 + 4 + 5$, $14 = 4 + 5 + 5$ và $15 = 5 + 5 + 5$ đều đúng. Cho $n \ge 16$, và giả sử mệnh đề đúng với mọi số nguyên từ 12 đến $n - 1$. Khi đó $n - 4 \ge 12$ là tổng của các số 4 và 5, và thêm một số 4 nữa cho $n$. (F1, Mục 7.3.)
3. Giả sử $x^2 - y^2 = 1$ với $x, y \ge 1$. Khi đó $(x - y)(x + y) = 1$. Thừa số $x + y$ là số nguyên dương, nên $x - y$ cũng dương, và cả hai thừa số là các số nguyên dương có tích bằng 1. Vậy $x + y = 1$. Nhưng $x + y \ge 2$, mâu thuẫn. (F1, Mục 3.4.)
4. Tập các ước của $n$ lớn hơn 1 chứa $n$, nên nó khác rỗng, và theo nguyên lý sắp thứ tự tốt, nó có phần tử nhỏ nhất $d$. Nếu $d$ không phải số nguyên tố, thì $d = ab$ với $1 < a < d$. Khi đó $a$ chia hết $n$ và $a < d$, trái với cách chọn $d$. Vậy $d$ là một ước nguyên tố của $n$. (F1, Mục 7.4 và 9.1.)
5. $2^3 = 8 \equiv 1 \pmod 7$, nên $2^{99} = (2^3)^{33} \equiv 1$ và $2^{100} \equiv 2$. Số dư là 2. (F1, Mục 9.4.)
6. Viết $n = a_k 10^k + \dots + a_1 10 + a_0$ với các chữ số $a_i$. Vì $10 \equiv 1 \pmod 9$, mỗi $10^i \equiv 1$, nên $n \equiv a_k + \dots + a_1 + a_0 \pmod 9$. (F1, Mục 8.6 và 9.4.)
7. Có năm số dư khi chia cho 5, và sáu số nguyên. Theo nguyên lý chuồng bồ câu, hai trong các số nguyên đó có cùng số dư, và hiệu của chúng chia hết cho 5. (F1, Mục 10.2; D1, Mục 4.1.)
8. $\binom{10}{3} = \frac{10 \cdot 9 \cdot 8}{3 \cdot 2 \cdot 1} = 120$. Một tập có $n$ phần tử có $2^n$ tập con, vì mỗi phần tử hoặc nằm trong tập con hoặc không. Đếm theo kích thước, có $\binom{n}{k}$ tập con có $k$ phần tử, với $k = 0, 1, \dots, n$. Hai cách đếm bằng nhau. (D1, Mục 1.5, 3.1 và 3.2.)
9. Với 20 người, có. Tổng các bậc là $20 \cdot 3 = 60$, là số chẵn, và một đồ thị như vậy tồn tại. Xếp 10 người trên mỗi đường tròn trong hai đường tròn. Mỗi người bắt tay hai người bên cạnh trên cùng đường tròn và người ở cùng vị trí trên đường tròn kia. Với 21 người, không. Tổng các bậc sẽ là $63$, nhưng theo bổ đề bắt tay, nó bằng hai lần số cái bắt tay, nên nó là số chẵn. (D1, Mục 1.6 và 9.3.)
10. Viên gạch cuối cùng phủ một ô hoặc hai ô, nên $a_n = a_{n-1} + a_{n-2}$ với $n \ge 3$, với $a_1 = 1$ và $a_2 = 2$. Các giá trị là $1, 2, 3, 5, 8, 13, 21, 34, 55, 89$, nên $a_{10} = 89$. Đây là các số Fibonacci, dịch đi một vị trí. (D1, Mục 6.1; F1, Mục 7.5.)
11. Một đường đi có 8 bước, trong đó 4 bước sang phải, nên có $\binom{8}{4} = 70$ đường đi. Các đường đi không bao giờ vượt lên trên đường thẳng được đếm bằng số Catalan $C_4 = \frac{1}{5} \binom{8}{4} = 14$. (D1, Mục 3.5 và 7.4.)
12. Một cây có $n$ đỉnh có $n - 1$ cạnh, nên cây này có 9 cạnh, và tổng các bậc của nó là 18. Mỗi đỉnh có bậc ít nhất 1, vì cây liên thông và có nhiều hơn một đỉnh. Nếu nhiều nhất một đỉnh có bậc 1, tổng các bậc sẽ ít nhất là $1 + 2 \cdot 9 = 19$. Vậy có ít nhất hai đỉnh là lá. (D1, Mục 11.1 và 11.2.)
13. Đồ thị lập phương là đồ thị hai phía: đặt các xâu có số chữ số một chẵn ở một phía và các xâu còn lại ở phía kia. Một cạnh đổi một bit, nên nó thay đổi số chữ số một đi 1 và nối hai phía. $K_4$ không phải là đồ thị hai phía, vì nó chứa một tam giác, và một đồ thị hai phía không có chu trình độ dài lẻ. (D1, Mục 9.4 và 10.7.)
14. Không. Ba học sinh A, B và C chỉ có thể làm hai công việc 1 và 2. Điều kiện Hall đòi hỏi mọi tập học sinh đều làm được ít nhất số công việc bằng số thành viên của nó, và tập này vi phạm điều kiện đó. (D1, Mục 12.2.)
15. Lấy một người $p$. Trong năm người còn lại, theo nguyên lý chuồng bồ câu, ít nhất ba người quen $p$ hoặc ít nhất ba người không quen $p$. Giả sử $a$, $b$ và $c$ quen $p$; trường hợp kia giống hệt, chỉ cần đổi các từ. Nếu hai trong ba người $a$, $b$ và $c$ quen nhau, họ cùng với $p$ tạo thành ba người đôi một quen nhau. Nếu không, thì $a$, $b$ và $c$ đôi một không quen nhau. (D1, Mục 14.1.)
