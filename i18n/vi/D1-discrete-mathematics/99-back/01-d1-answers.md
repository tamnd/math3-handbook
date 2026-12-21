---
title: Đáp án bài kiểm tra
source: content/D1-discrete-mathematics/99-back/01-d1-answers.md
source_hash: "3396d99e"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:d1-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của F1 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. $A \times B = \{(1, x), (1, y), (2, x), (2, y), (3, x), (3, y)\}$. Tập này có $3 \cdot 2 = 6$ phần tử, và $\mathcal{P}(A)$ có $2^3 = 8$ phần tử: tập rỗng, ba tập có một phần tử, ba tập có hai phần tử, và $A$. (F1, Mục 4.6.)
2. $A \cap B = \{6, 12, 18\}$, các bội của 6. Tập $A$ có 10 phần tử và $B$ có 6 phần tử. Phép hợp đếm các phần tử của $A$ và của $B$, nhưng khi đó ba phần tử của $A \cap B$ bị đếm hai lần, nên $\lvert A \cup B \rvert = 10 + 6 - 3 = 13$. Bạn cũng có thể liệt kê 13 phần tử đó và đếm chúng. (F1, Mục 4.3.)
3. Hàm $f$ là đơn ánh, vì $2m = 2n$ cho $m = n$. Hàm này không là toàn ánh, vì không có số nguyên $n$ nào với $2n = 1$. Hàm $g$ là song ánh, và hàm ngược của nó là $g^{-1}(n) = n - 3$. Hàm $h$ không là đơn ánh, vì $h(-1) = h(1)$, và không là toàn ánh, vì không có số thực $x$ nào với $x^2 = -1$. (F1, Mục 5.4 và 5.5.)
4. Một hàm là một cách chọn $f(1)$, $f(2)$ và $f(3)$, mỗi giá trị chọn từ hai giá trị, nên có $2^3 = 8$ hàm. Không hàm nào là đơn ánh, vì ba phần tử không thể đi tới ba giá trị khác nhau trong một tập có hai phần tử. Một hàm là toàn ánh khi nó nhận cả hai giá trị. Chỉ hai hàm hằng nhận một giá trị, nên có $8 - 2 = 6$ hàm là toàn ánh. (F1, Mục 5.4 và 5.6.)
5. Quan hệ này có tính phản xạ, vì $3$ chia hết $a - a = 0$. Quan hệ có tính đối xứng, vì $b - a = -(a - b)$. Quan hệ có tính bắc cầu, vì $a - c = (a - b) + (b - c)$ là tổng của hai bội của $3$. Có ba lớp: các bội của 3, các số nguyên $3k + 1$ và các số nguyên $3k + 2$. Mỗi số nguyên nằm trong đúng một lớp, nên các lớp tạo thành một phân hoạch của $\mathbb{Z}$ thành ba tập. (F1, Mục 6.2, 6.3 và 6.4.)
6. Với $n = 1$, cả hai vế bằng $2$. Giả sử công thức đúng với $n$. Khi đó tổng đến $n + 1$ là $\frac{n(n + 1)(n + 2)}{3} + (n + 1)(n + 2) = \frac{(n + 1)(n + 2)(n + 3)}{3}$, chính là công thức cho $n + 1$. (F1, Mục 7.2.)
7. $a_1 = 3$, $a_2 = 7$, $a_3 = 15$ và $a_4 = 31$, nên ta đoán $a_n = 2^{n+1} - 1$. Công thức đúng với $n = 0$. Nếu $a_{n-1} = 2^n - 1$, thì $a_n = 2(2^n - 1) + 1 = 2^{n+1} - 1$. (F1, Mục 7.2 và 7.5.)
8. $F_2, \dots, F_{10}$ là $1, 2, 3, 5, 8, 13, 21, 34, 55$. Với cận trên, $F_1 = 1 \le 1$ và $F_2 = 1 \le 2$. Với $n \ge 3$, giả sử cận đúng với mọi chỉ số nhỏ hơn, từ 1 trở đi. Khi đó $F_n = F_{n-1} + F_{n-2} \le 2^{n-2} + 2^{n-3} \le 2^{n-2} + 2^{n-2} = 2^{n-1}$. Bước quy nạp dùng hai chỉ số $n - 1$ và $n - 2$, nên nó cần quy nạp mạnh và hai trường hợp cơ sở. (F1, Mục 7.3 và 7.5.)
9. Mỗi số của một hàng là tổng của hai số ngay trên nó, nên hàng $n = 6$ là $1, 6, 15, 20, 15, 6, 1$. Định lý nhị thức cho $(x + y)^4 = x^4 + 4x^3 y + 6x^2 y^2 + 4x y^3 + y^4$. Đặt $x = y = 1$ trong định lý nhị thức cho $(x + y)^5$: tổng thứ nhất là $2^5 = 32$. Đặt $x = 1$ và $y = -1$: tổng thứ hai là $0^5 = 0$. (F1, Mục 7.6.)
10. $-17 = 5 \cdot (-4) + 3$, nên thương là $-4$ và số dư là $3$. Số dư không bao giờ âm, nên thương không phải là $-3$. Thuật toán Euclid cho $84 = 2 \cdot 36 + 12$ và $36 = 3 \cdot 12 + 0$, nên $\gcd(84, 36) = 12$. Dòng thứ nhất cho $12 = 84 \cdot 1 + 36 \cdot (-2)$, nên $s = 1$ và $t = -2$ là một đáp án. (F1, Mục 8.3, 8.4 và 8.5.)
11. $2^{10} = 1024 = 93 \cdot 11 + 1$, nên $2^{10} \bmod 11 = 1$. Đây cũng là định lý Fermat nhỏ với $p = 11$. Với lũy thừa thứ hai, $3^6 \equiv 1 \pmod 7$ theo định lý Fermat, và $100 = 6 \cdot 16 + 4$, nên $3^{100} \equiv 3^4 = 81 \equiv 4 \pmod 7$. Các số nguyên trong $\{1, \dots, 12\}$ không có ước chung với 12 là $1, 5, 7, 11$, nên $\varphi(12) = 4$. Vì 7 là số nguyên tố, $\varphi(7) = 6$. (F1, Mục 9.4 và 9.5.)
12. Nếu $n + 1$ đồ vật được bỏ vào $n$ hộp, thì có một hộp chứa ít nhất hai đồ vật. Các số dư khi chia cho 4 là $0, 1, 2, 3$. Đây là bốn hộp cho năm số nguyên, nên hai trong các số nguyên đó có cùng số dư. Ngoài ra $\lfloor 17/5 \rfloor = 3$ và $\lfloor -17/5 \rfloor = -4$, vì $-17/5 = -3.4$ và phần nguyên của $x$ là số nguyên lớn nhất không vượt quá $x$. (F1, Mục 5.4 và 10.2.)
13. Hàm $n \mapsto 2n + 1$ là một song ánh từ $\mathbb{N}$ đến các số tự nhiên lẻ. Hàm ngược của nó là $m \mapsto (m - 1)/2$. Một đơn ánh từ $\{1, \dots, 5\}$ đến $\{1, \dots, 4\}$ sẽ bỏ năm phần tử vào bốn hộp mà không có hai phần tử nào cùng một hộp, và nguyên lý chuồng bồ câu nói rằng điều này không thể xảy ra. (F1, Mục 10.1 và 10.2.)
14. $x^2 - 5x + 6 = (x - 2)(x - 3)$, nên các nghiệm là $2$ và $3$. Công thức nghiệm của phương trình bậc hai cho $r = \frac{1 + \sqrt{5}}{2}$ và $s = \frac{1 - \sqrt{5}}{2}$ cho phương trình thứ hai. Khi đó $r + s = 1$, và $rs = \frac{1 - 5}{4} = -1$. (Đại số phổ thông. D1, Mục 6.2 dùng nó cho phương trình đặc trưng, và Mục 6.5 dùng nó cho các số Fibonacci.)
15. $x^3 - 2x + 1 = (x - 1)(x^2 + x - 1)$, với số dư $0$. Với các phân thức, nhân với $(1 - x)(1 - 2x)$: bạn cần $1 = A(1 - 2x) + B(1 - x)$ với mọi $x$. Đặt $x = 1$: $1 = -A$, nên $A = -1$. Đặt $x = \frac{1}{2}$: $1 = \frac{B}{2}$, nên $B = 2$. (Đại số phổ thông. D1, Mục 7.3 nhắc lại phân thức đơn giản.)
