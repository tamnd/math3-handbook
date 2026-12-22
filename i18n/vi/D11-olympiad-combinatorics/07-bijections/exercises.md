---
title: Bài tập
source: content/D11-olympiad-combinatorics/07-bijections/exercises.md
source_hash: "b5a33c4f"
translator: agent
reviewed_by: ""
---

::: exercise exr:bij-compositions-k {level=1}
(a) 7 có bao nhiêu hợp thành thành 3 phần? Hợp thành nào của 7 có các vạch sau chấm thứ hai và chấm thứ sáu, trong bức tranh của @ex:bij-compositions? (b) Chứng minh rằng số hợp thành của $n$ thành $k$ phần, mỗi phần ít nhất là 2, bằng $\binom{n - k - 1}{k - 1}$. Bớt 1 khỏi mỗi phần.
:::

::: exercise exr:bij-ones-twos {level=1}
Gọi $f_n$ là số hợp thành của $n$ thành các phần lẻ, và $g_n$ là số hợp thành của $n$ thành các phần 1 và 2, với $g_0 = 1$. (a) Thay mỗi phần lẻ $2j + 1$ bằng một phần 1 theo sau là $j$ phần 2. Chứng minh rằng điều này cho một song ánh từ các hợp thành của $n$ thành các phần lẻ đến các hợp thành của $n$ thành các số 1 và 2 bắt đầu bằng 1, và do đó $f_n = g_{n-1}$ với $n \ge 1$. (b) Chứng minh rằng $g_n = g_{n-1} + g_{n-2}$ với $n \ge 2$, nên các $g_n$ là các số Fibonacci $1, 1, 2, 3, 5, 8, \dots$ Kiểm tra $f_5 = 5$ bằng một danh sách.
:::

::: exercise exr:bij-catalan-read {level=1}
Dùng các ánh xạ của @sec:bij-catalan cho từ Dyck $UDUUDD$. Tìm cây nhị phân của nó, cách đặt dấu ngoặc của $abcd$ của nó, và phép tam giác phân của ngũ giác với các đỉnh $0, 1, 2, 3, 4$ của nó. Tìm cột của nó trong @fig:bij-catalan-family.
:::

::: exercise exr:bij-cycle-small {level=1}
Tìm các điểm xuất phát tốt của $1, 1, -1, 0, 1, -1, 1$ quanh một vòng tròn. Vẽ bước đi của các tổng riêng, như trong @fig:bij-cycle-lemma, và kiểm tra rằng số điểm xuất phát tốt bằng tổng.
:::

::: exercise exr:bij-glaisher-small {level=1}
Dùng ánh xạ $g$ của @thm:bij-glaisher với $k = 2$. (a) Tìm $g(7 + 3 + 3 + 1 + 1 + 1 + 1)$. (b) Tìm phân hoạch $\lambda$ thành các phần lẻ với $g(\lambda) = 8 + 4 + 3 + 2$.
:::

::: exercise exr:bij-franklin-eight {level=1}
Liệt kê các phân hoạch của 8 thành các phần phân biệt. Ghép chúng thành cặp bằng nước đi của Franklin, và kiểm tra rằng $e(8) = o(8)$, như @thm:bij-pentagonal khẳng định.
:::

::: exercise exr:bij-rotation-three {level=1}
Lấy $p = 3$ trong chứng minh của @prop:bij-imo1995. (a) Tìm các quỹ đạo của $\{1, 2, 5\}$ và của $\{3, 4, 6\}$, với các tổng theo môđun 3. (b) Liệt kê 8 tập con của $\{1, \dots, 6\}$ có 3 phần tử và tổng chia hết cho 3.
:::

::: exercise exr:bij-imo1989-small {level=1}
Lấy $n = 2$ trong @prop:bij-imo1989, với các cặp bạn $1, 3$ và $2, 4$. Liệt kê 8 hoán vị của $\{1, 2, 3, 4\}$ không có P, và tìm ảnh của mỗi hoán vị qua ánh xạ $f$ của chứng minh. Kiểm tra rằng 8 ảnh đôi một khác nhau và mỗi ảnh có đúng một cặp bạn đứng cạnh nhau.
:::

::: exercise exr:bij-ballot {level=2}
Trong một cuộc bầu cử, ứng viên A nhận $a$ phiếu và ứng viên B nhận $b$ phiếu, với $a > b$. Các phiếu được kiểm từng phiếu một, theo một thứ tự ngẫu nhiên. (a) Dùng @prop:bij-good-words để chứng minh rằng A dẫn trước ngặt trong suốt cuộc kiểm phiếu với xác suất $(a - b)/(a + b)$. (b) Liệt kê các thứ tự với $a = 3$ và $b = 2$, và kiểm tra giá trị $1/5$. (c) So sánh chứng minh này với chứng minh của @thm:ballot bằng phép phản xạ.
:::

::: exercise exr:bij-ternary {level=2}
Một cây tam phân là một lá, hoặc một nút trong với một cây con trái, một cây con giữa và một cây con phải, mỗi cây con là một cây tam phân. (a) Chứng minh rằng một cây tam phân có $n$ nút trong thì có $2n + 1$ lá. (b) Đọc cây theo thứ tự trước: gốc, rồi cây con trái, cây con giữa và cây con phải. Viết $1$ cho một lá và $-2$ cho một nút trong, rồi đảo ngược từ. Chứng minh rằng đây là một song ánh từ các cây tam phân có $n$ nút trong đến các từ gồm $2n + 1$ chữ $1$ và $n$ chữ $-2$ có mọi tổng riêng dương. (c) Dùng @thm:bij-cycle-lemma để chứng minh rằng có $\frac{1}{2n + 1} \binom{3n}{n}$ cây như vậy. Kiểm tra $n = 1$ và $n = 2$ bằng cách vẽ các cây.
:::

::: exercise exr:bij-handshakes {level=2}
Quanh một bàn tròn có $2n$ người ngồi, đánh số $1, \dots, 2n$ theo thứ tự. Họ bắt tay theo $n$ cặp cùng một lúc, và không có hai cánh tay nào bắt chéo nhau. Đi quanh bàn từ người 1, và viết $U$ cho một người có người bắt tay đến sau và $D$ cho một người có người bắt tay đến trước. Chứng minh rằng điều này cho một song ánh đến các từ Dyck độ dài $2n$, nên số cách là $C_n$. Vẽ 5 cách với $n = 3$.
:::

::: exercise exr:bij-staircase {level=2}
(a) Cho $k \ge 1$. Chứng minh rằng số phân hoạch của $n$ thành $k$ phần phân biệt bằng số phân hoạch của $n - \binom{k}{2}$ thành đúng $k$ phần. Bỏ $k - 1, k - 2, \dots, 1, 0$ ô khỏi các hàng của biểu đồ. (b) Kiểm tra điều này với $n = 10$ và $k = 3$ bằng hai danh sách.
:::

::: exercise exr:bij-surjection-zero {level=2}
Cho $m, n \ge 1$. Cho $X$ là tập các cặp $(S, h)$, trong đó $S \subseteq [n]$ và $h$ là một ánh xạ từ $[m]$ đến $[n] \setminus S$, với dấu $(-1)^{\lvert S \rvert}$. (a) Chứng minh rằng tổng các dấu bằng $\sum_{k=0}^{n} (-1)^k \binom{n}{k} (n - k)^m$. (b) Cho $\varphi$ thêm phần tử nhỏ nhất của $[n]$ không phải là giá trị của $h$ vào $S$, hoặc bỏ nó ra khỏi $S$. Chứng minh rằng $\varphi$ là một phép đối hợp đổi dấu, và tìm các điểm bất động của nó. (c) Suy ra rằng tổng bằng 0 khi $m < n$ và bằng $n!$ khi $m = n$.
:::

::: exercise exr:bij-subset-sums-p {level=2}
Cho $p$ là một số nguyên tố lẻ. Chứng minh rằng số tập con của $\{1, 2, \dots, p\}$, với kích thước bất kỳ, có tổng chia hết cho $p$ là $(2^p - 2)/p + 2$. Dùng phép dịch cộng 1 vào mỗi phần tử, với $p + 1$ được đọc là 1. Kiểm tra các giá trị 4 và 8 với $p = 3$ và $p = 5$ bằng danh sách.
:::

::: exercise exr:bij-binary-partitions {level=2}
Gọi $b(n)$ là số phân hoạch của $n$ thành các lũy thừa của 2, với $b(0) = 1$. (a) Chứng minh rằng $b(2m + 1) = b(2m)$ với $m \ge 0$. Dùng một phần 1. (b) Chứng minh rằng $b(2m) = b(2m - 1) + b(m)$ với $m \ge 1$. Chia theo việc có phần 1 hay không, và chia đôi các phần khi không có. (c) Tính $b(n)$ với $n \le 10$, và liệt kê 6 phân hoạch của 6.
:::

::: exercise exr:bij-compute {level=2 compute=true}
Viết một chương trình kiểm tra các số đếm của chương này bằng vét cạn. (a) Với bài toán các ngọn đèn của @prop:bij-lamps, tính $N$ và $M$ với $n = 2, 3$ và $k = n, n + 2, n + 4$, và kiểm tra $N = 2^{k - n} M$. (b) Với @prop:bij-imo1995, đếm các tập con tốt với $p = 3, 5, 7$. (c) Đếm các từ Dyck độ dài $2n$ với $n \le 10$, và so sánh với $\binom{2n}{n}/(n + 1)$.
:::

::: exercise exr:bij-chung-feller {level=3}
Một từ gồm $n$ chữ $U$ và $n$ chữ $D$ là một đường đi từ độ cao 0 đến độ cao 0. Một bước nằm dưới trục khi nó xuống dưới độ cao 0 ở một trong hai đầu. Chứng minh rằng với mỗi $j = 0, 1, \dots, n$, có đúng $C_n$ trong $\binom{2n}{n}$ từ có $2j$ bước nằm dưới trục.
:::

::: exercise exr:bij-imo2002 {level=3}
Cho $n \ge 1$, và cho $S$ là tập các điểm $(h, k)$ với $h, k \ge 0$ nguyên và $h + k < n$. Mỗi điểm của $S$ có màu đỏ hoặc xanh, sao cho nếu $(h, k)$ đỏ và $h' \le h$, $k' \le k$, thì $(h', k')$ đỏ. Một tập loại 1 là một tập gồm $n$ điểm xanh có các thành phần thứ nhất khác nhau, và một tập loại 2 là một tập gồm $n$ điểm xanh có các thành phần thứ hai khác nhau. Chứng minh rằng số tập loại 1 bằng số tập loại 2 [@imo2002].
:::

::: exercise exr:bij-even-derangements {level=3}
Gọi $d_n$ là số hoán vị không điểm bất động chẵn của $[n]$ trừ đi số hoán vị không điểm bất động lẻ. (a) Theo dõi dấu của một hoán vị qua chứng minh của @prop:bij-derangement-recurrence, và chứng minh rằng $d_n = -(n - 1)(d_{n-1} + d_{n-2})$ với $n \ge 2$, với $d_0 = 1$ và $d_1 = 0$. (b) Suy ra rằng $d_n = (-1)^{n-1} (n - 1)$ với $n \ge 1$. (c) Kiểm tra $n = 4$ với 9 hoán vị không điểm bất động của $[4]$.
:::

::: exercise exr:bij-imo1989-bonferroni {level=3}
Bài tập này đưa ra chứng minh thứ hai của @prop:bij-imo1989. Cho $A_i$ là tập các hoán vị của $\{1, \dots, 2n\}$ trong đó $i$ và $i + n$ đứng cạnh nhau. (a) Chứng minh rằng $\lvert \bigcup_i A_i \rvert \ge \sum_i \lvert A_i \rvert - \sum_{i < j} \lvert A_i \cap A_j \rvert$. Đếm xem một hoán vị nằm trong đúng $t$ tập được đếm bao nhiêu lần ở vế phải. (b) Tính $\lvert A_i \rvert$ và $\lvert A_i \cap A_j \rvert$, và chứng minh rằng hơn một nửa trong $(2n)!$ hoán vị có P.
:::

::: exercise exr:bij-k-subsets-shift {level=3}
Cho $n \ge 2$ và $1 \le k < n$, với $\gcd(k, n) = 1$. (a) Chứng minh rằng với mỗi $r$, có đúng $\binom{n}{k}/n$ tập con $k$ phần tử của $\{0, 1, \dots, n - 1\}$ có tổng chia cho $n$ dư $r$. Dùng phép dịch cộng 1 theo môđun $n$ vào mọi phần tử. (b) Chứng tỏ bằng danh sách các tập con 2 phần tử của $\{0, 1, 2, 3\}$ rằng không thể bỏ điều kiện $\gcd(k, n) = 1$.
:::

::: exercise exr:bij-lamps-count {level=3}
Gọi $M$ là số dãy gồm $k$ lần đổi trạng thái các đèn $1, \dots, n$ trong đó mỗi đèn được đổi trạng thái một số lẻ lần, như trong @prop:bij-lamps. Chứng minh rằng
$$ M = \frac{1}{2^n} \sum_{j=0}^{n} (-1)^j \binom{n}{j} (n - 2j)^k . $$
Kiểm tra các giá trị $M = 8$ với $n = 2$, $k = 4$ và $M = 60$ với $n = 3$, $k = 5$.
:::

::: exercise exr:bij-hook {level=4 source=frame1954}
Một phân hoạch $\lambda$ của $n$ có một biểu đồ gồm $n$ ô. Một cách điền chuẩn viết các số $1, \dots, n$ vào các ô, mỗi ô một số, sao cho chúng tăng dọc theo mỗi hàng sang phải và xuống dưới theo mỗi cột. Móc của một ô gồm chính ô đó, các ô bên phải nó trong hàng của nó và các ô bên dưới nó trong cột của nó, và $h(c)$ là số ô của móc. Chứng minh rằng số cách điền chuẩn là $n! / \prod_c h(c)$. Kiểm tra rằng hình dạng $n + n$, với hai hàng gồm $n$ ô, cho $C_n$.
:::

## Cùng trao đổi

- Trong chương này, một song ánh chứng minh một đẳng thức mà trước đó một hệ thức truy hồi hoặc một hàm sinh đã chứng minh. Thảo luận với một người bạn xem song ánh cho ta điều gì mà chứng minh kia không cho. Dùng các số Catalan và định lý số ngũ giác làm ví dụ.
- Giảng @thm:bij-cycle-lemma cho một người bạn với một bước đi vẽ trên giấy kẻ ô, như trong @fig:bij-cycle-lemma. Để bạn của bạn tìm các điểm xuất phát tốt bằng mắt trước khi bạn đưa ra chứng minh.
- Một dự án nhỏ: mở rộng chương trình `examples/D11/catalan` với một ánh xạ từ các từ Dyck đến các cách bắt tay của @exr:bij-handshakes, và kiểm tra nó trên mọi từ với $n \le 8$. Rồi thêm nước đi của Franklin, và kiểm tra @thm:bij-pentagonal với $n \le 50$.
