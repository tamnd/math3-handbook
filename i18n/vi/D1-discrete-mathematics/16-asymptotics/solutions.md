---
title: Lời giải
source: content/D1-discrete-mathematics/16-asymptotics/solutions.md
source_hash: "5fd3b43a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:asy-cost
1. Trong trường hợp tốt nhất là một phép so sánh, khi $x = a_0$. Nếu $x$ có trong danh sách, trường hợp xấu nhất là $n$ phép so sánh, khi $x$ chỉ xuất hiện ở vị trí cuối cùng.
2. Nó so sánh 40 với 29 (ở vị trí 8), 50 (vị trí 12), 41 (vị trí 10) và 37 (vị trí 9). Khi đó $\mathit{lo} = \mathit{hi} = 10$, và nó trả về “không tìm thấy” sau 4 vòng.
3. Phần bên phải có độ dài $L - \lfloor L/2 \rfloor - 1 = \lceil L/2 \rceil - 1$, và số này không quá $\lfloor L/2 \rfloor$, vì $\lceil L/2 \rceil \le \lfloor L/2 \rfloor + 1$.
:::

::: answer chk:asy-big-o
1. $2n^3 + 10 n^2 \le 2n^3 + 10 n^3 = 12 n^3$ với $n \ge 1$, nên $C = 12$ và $n_0 = 1$ thỏa mãn. Với $C = 5/2$, ta cần $10 n^2 \le \frac{1}{2} n^3$, điều này đúng với $n \ge 20$.
2. Có: $2^{n+1} = 2 \cdot 2^n$, nên $C = 2$ thỏa mãn. Không: $2^{2n} \le C \, 2^n$ sẽ cho $2^n \le C$ với mọi $n$ đủ lớn, điều này sai.
3. Nếu $c \, |g(n)| \le |f(n)| \le C \, |g(n)|$ với $n \ge n_0$, thì $\frac{1}{C} |f(n)| \le |g(n)| \le \frac{1}{c} |f(n)|$ với $n \ge n_0$. Vậy $g(n) = \Theta(f(n))$, và chiều ngược lại là cùng lập luận đó với $f$ và $g$ đổi chỗ cho nhau.
:::

::: answer chk:asy-growth
1. $\log_2 n$, $\sqrt{n}$, $n^2$, $n^{100}$, $(1.01)^n$, $n!$. Phần 1 của @prop:growth-hierarchy với $c = 1.01$ đặt $n^{100}$ trước $(1.01)^n$, dù $(1.01)^n$ nhỏ hơn với mọi $n$ từ 2 đến khoảng $10^5$.
2. Một giây là $10^9$ bước. Vậy $n^2 \le 10^9$ cho $n \le 31\,622$, và $2^n \le 10^9$ cho $n \le 29$.
3. Với $n = 1$: $0.693 \le 1 \le 1$. Với $n = 2$: $1.099 \le 1.5 \le 1.693$. Với $n = 3$: $1.386 \le 1.833 \le 2.099$.
:::

::: answer chk:asy-sorting
1. Các nghịch thế là các cặp $(3, 1)$, $(3, 2)$ và $(5, 4)$, nên $I = 3$. Sắp xếp chèn thực hiện $1 + 2 + 1 + 2 = 6$ phép so sánh, nằm giữa $I = 3$ và $I + n - 1 = 7$.
2. Trên các danh sách đã sắp xếp, $a_0 \le a_1 \le \dots \le a_{n-1}$, vì đây là các danh sách không có nghịch thế nào. Mỗi lượt thực hiện một phép so sánh, nên có $n - 1$ phép so sánh.
3. Kết quả là $1, 2, 3, 4, 9, 10, 12$. Các phép so sánh là $1 : 2$, $4 : 2$, $4 : 3$, $4 : 10$ và $9 : 10$, vậy có 5 phép so sánh. Sau đó danh sách thứ nhất đã dùng hết, và $10, 12$ theo sau mà không cần phép so sánh nào.
:::

::: answer chk:asy-master
1. $a = 4 = 2^2$: $\Theta(n^2 \log n)$. $a = 8 > 2^2$: $\Theta(n^{\log_2 8}) = \Theta(n^3)$. $a = 1 < 2^1$: $\Theta(n)$.
2. Các tầng sâu nhất. Khối lượng công việc $c \, n^d r^j$ của tầng $j$ tăng theo $j$, nên tầng $k - 1$ làm nhiều việc nhất trong các tầng bên trong, và $a^k$ lá làm khối lượng công việc cùng bậc.
3. $T(n) = 9 T(n/3) + c n^2$ có $a = 9 = 3^2 = b^d$, nên thời gian chạy là $\Theta(n^2 \log n)$.
:::

::: answer chk:asy-dijkstra
1. Giờ đây việc hoàn tất $b$ đặt $D(c) = 1 + 4 = 5$. Thuật toán hoàn tất $s$ (0), $b$ (1), $a$ (3), $c$ (5), $d$ (7), $t$ (10), theo cùng thứ tự như trước. Các khoảng cách của $c$, $d$ và $t$ giảm 3, và $D(a) = 3$ không đổi.
2. Dòng 4 chỉ xét các cạnh $uv$ có $v \notin F$. Theo @thm:dijkstra-correct, giá trị đó đã đúng, nên không thể có giá trị nào nhỏ hơn.
3. Theo thứ tự khoảng cách tới $s$, từng lớp một, giống như tìm kiếm theo chiều rộng. Trong cùng một lớp, thứ tự phụ thuộc vào cách thuật toán xử lý các trường hợp bằng nhau.
:::

::: answer chk:asy-beyond
1. $6! = 720$ và $2^9 = 512 < 720 \le 1024 = 2^{10}$, nên cận là 10. Sắp xếp trộn thực hiện tới $6 \cdot 3 - 8 + 1 = 11$ phép so sánh, nhiều hơn cận một phép. Phương pháp của Ford và Johnson cần 10.
2. Sắp xếp trộn so sánh phần tử thứ hai và thứ ba, rồi trộn phần tử thứ nhất với cặp đã sắp xếp, bằng 1 hoặc 2 phép so sánh nữa. Cây có chiều cao 3 và 6 lá ở các độ sâu 2 và 3.
3. Nó nằm trong P: theo @prop:tree-forest-edges, một đồ thị có chu trình khi và chỉ khi $m > n - c$, và tìm kiếm theo chiều rộng tìm ra số thành phần $c$ trong $O(n + m)$ bước. Vậy nó cũng nằm trong NP. Một chứng chỉ là một chu trình: kiểm tra rằng các đỉnh của nó phân biệt và các đỉnh liên tiếp kề nhau.
:::

## Bài tập

::: solution exr:asy-order
Thứ tự là
$$ (\log_2 n)^{10}, \quad 10^6 n, \quad n \log_2 n, \quad n^{3/2}, \quad \frac{n^2}{\log_2 n}, \quad 2^{n/2}, \quad 3^n, \quad n! . $$
Thương của mỗi hàm chia cho hàm tiếp theo dần tới 0. Trước hết, $(\log_2 n)^{10}/(10^6 n) \to 0$ theo phần 3 của @prop:growth-hierarchy. Tiếp theo, $10^6 n / (n \log_2 n) = 10^6 / \log_2 n \to 0$. Cả $n \log_2 n / n^{3/2}$ và $n^{3/2} / (n^2 / \log_2 n)$ đều bằng $\log_2 n / \sqrt{n}$, dần tới 0 theo nhận xét sau @prop:growth-hierarchy với $\varepsilon = 1/2$. Sau đó $(n^2/\log_2 n) / 2^{n/2} \le n^2 / (\sqrt{2})^n \to 0$ theo phần 1 với $c = \sqrt{2}$. Tiếp theo, $2^{n/2} / 3^n = (\sqrt{2}/3)^n \le 2^{-n} \to 0$. Cuối cùng, $3^n / n! \to 0$ theo phần 2. Hằng số $10^6$ không làm thay đổi vị trí của $10^6 n$ (quy tắc 1 của @thm:big-o-rules), dù $10^6 n$ lớn hơn $n \log_2 n$ cho đến $n = 2^{10^6}$.
:::

::: solution exr:asy-constants
1. Với $n \ge 1$, $|5n^3 - 2n^2 + 100| \le 5n^3 + 2n^3 + 100 n^3 = 107 n^3$, nên $C = 107$ và $n_0 = 1$.
2. Với $n \ge 20$, $10 n \le n^2/2$, nên $n^2 - 10 n \ge n^2/2$. Lấy $c = 1/2$ và $n_0 = 20$.
3. Cho $4^j \le n < 4^{j+1}$ với $j \ge 3$. Khi đó $\log_2 n < 2j + 2$ và $\sqrt{n} \ge 2^j$. Theo quy nạp theo $j$, $2j + 2 \le 2^j$ với $j \ge 3$: điều này đúng với $j = 3$ ($8 \le 8$), và $2j + 2 \le 2^j$ cho $2(j+1) + 2 \le 2^j + 2 \le 2^{j+1}$. Vậy $\log_2 n \le \sqrt{n}$ với $n \ge 64$. Khi đó $\sqrt{n} + \log_2 n \le 2 \sqrt{n}$, nên $C = 2$ và $n_0 = 64$.
4. Với $n \ge 1$, $n^5 \le (n + 1)^5 \le (2n)^5 = 32 n^5$. Lấy $c = 1$, $C = 32$ và $n_0 = 1$.
5. $2^{n+10} = 1024 \cdot 2^n$, nên $C = 1024$. Nếu $4^n \le C \, 2^n$ với $n \ge n_0$, thì $2^n \le C$ với mọi $n$ như vậy, điều này sai.
:::

::: solution exr:asy-count-loops
(a) Số lần đếm là $\sum_{i=1}^{n} \sum_{j=1}^{i} j = \sum_{i=1}^{n} \frac{i(i+1)}{2} = \frac{n(n+1)(n+2)}{6}$, nên là $\Theta(n^3)$ theo @cor:asy-polynomial. Đẳng thức cuối suy ra bằng quy nạp theo $n$.

(b) Sau $t$ lượt, $m = \lfloor n / 2^t \rfloor$, vì chia đôi và làm tròn xuống hai lần cũng giống như chia cho 4 và làm tròn xuống. Vòng lặp dừng ở $t$ đầu tiên có $\lfloor n / 2^t \rfloor \le 1$, tức là $n < 2^{t+1}$. Với $n \ge 1$, đây là $t = \lfloor \log_2 n \rfloor$. Vậy số lần đếm là $\lfloor \log_2 n \rfloor = \Theta(\log n)$.

(c) Với một $i$ cố định, sau $t$ lượt thì $j = 2^t$, và vòng lặp dừng ở $t$ đầu tiên có $2^t \ge i$. Vậy số lần đếm bên trong là $\lceil \log_2 i \rceil$, và tổng là $\sum_{i=1}^{n} \lceil \log_2 i \rceil$. Mỗi số hạng không quá $\log_2 n + 1$, nên tổng không quá $n (\log_2 n + 1) = O(n \log n)$. Với cận dưới, giữ lại các số hạng có $i \ge n/2$: có ít nhất $n/2$ số hạng như vậy, mỗi số hạng ít nhất bằng $\log_2 (n/2) = \log_2 n - 1$. Vậy tổng ít nhất bằng $\frac{n}{2} (\log_2 n - 1) \ge \frac{n}{4} \log_2 n$ với $n \ge 4$.
:::

::: solution exr:asy-dijkstra-run
Lúc bắt đầu $D(s) = 0$. Việc hoàn tất $s$ cho $D(a) = 7$, $D(b) = 2$, $D(c) = 6$, tất cả đều có $P = s$. Việc hoàn tất $b$ (2) hạ $D(a)$ xuống $2 + 3 = 5$ với $P(a) = b$; với $c$, $2 + 4 = 6$ không nhỏ hơn, nên $D(c) = 6$ giữ nguyên. Việc hoàn tất $a$ (5) cho $D(d) = 5 + 2 = 7$ với $P(d) = a$. Việc hoàn tất $c$ (6) giữ nguyên $D(d) = 7$, vì $6 + 5 = 11$. Cuối cùng, $d$ được hoàn tất với 7.

| đỉnh | $s$ | $b$ | $a$ | $c$ | $d$ |
| --- | --- | --- | --- | --- | --- |
| $D$ | 0 | 2 | 5 | 6 | 7 |
| $P$ | | $s$ | $b$ | $s$ | $a$ |

Cây các đường đi ngắn nhất có các cạnh $sb$, $ba$, $sc$ và $ad$.
:::

::: solution exr:asy-big-o-rules
Giả sử $|f_1(n)| \le C_1 |g_1(n)|$ với $n \ge n_1$, và $|f_2(n)| \le C_2 |g_2(n)|$ với $n \ge n_2$. Đặt $N = \max(n_1, n_2)$.

1. $|a f_1(n)| \le (|a| + 1) C_1 |g_1(n)|$ với $n \ge n_1$. Ta dùng $|a| + 1$ chứ không phải $|a|$, vì hằng số phải dương.
2. Theo bất đẳng thức tam giác, $|f_1(n) + f_2(n)| \le C_1 |g_1(n)| + C_2 |g_2(n)| \le \max(C_1, C_2) (|g_1(n)| + |g_2(n)|)$ với $n \ge N$. Nếu thêm $|g_1(n)| \le |g_2(n)|$, thì vế phải không quá $2 \max(C_1, C_2) |g_2(n)|$.
3. $|f_1(n) f_2(n)| \le C_1 C_2 |g_1(n) g_2(n)|$ với $n \ge N$.
4. Giả sử $|g_1(n)| \le C_3 |h(n)|$ với $n \ge n_3$. Khi đó $|f_1(n)| \le C_1 C_3 |h(n)|$ với $n \ge \max(n_1, n_3)$.
5. $\bigl| \sum_{k=1}^{n} u(k) \bigr| \le \sum_{k=1}^{n} |u(k)| \le C \sum_{k=1}^{n} v(k)$ với mọi $n \ge 1$, và vế phải không âm.
:::

::: solution exr:asy-binary-cost
1. Nếu $x < a_0$, thì $a_{\mathit{mid}} > x$ ở mọi vòng, nên mỗi vòng đặt $\mathit{hi} = \mathit{mid}$, và độ dài mới là phần bên trái, $\lfloor L/2 \rfloor$. Vậy các độ dài là $n, \lfloor n/2 \rfloor, \lfloor n/4 \rfloor, \dots$, và vòng $t + 1$ diễn ra khi và chỉ khi $\lfloor n / 2^t \rfloor \ge 1$, tức là $2^t \le n$. Đây là các vòng ứng với $t = 0, 1, \dots, \lfloor \log_2 n \rfloor$, nên có $\lfloor \log_2 n \rfloor + 1$ vòng. Cùng với @prop:asy-binary-search, $R(n) = \lfloor \log_2 n \rfloor + 1$.
2. Nếu $L = 2^j - 1$ với $j \ge 1$, thì $h = \lfloor L/2 \rfloor = 2^{j-1} - 1$, và phần bên phải cũng có độ dài $L - h - 1 = 2^{j-1} - 1$. Một lần tìm một số không có trong danh sách không bao giờ trả về sớm. Vậy các độ dài là $2^k - 1, 2^{k-1} - 1, \dots, 1, 0$, và lần tìm mất đúng $k$ vòng.
3. Các độ dài là $16, 7, 3, 1, 0$, nên có 4 vòng, ít hơn một vòng so với $x < a_0$. Với độ dài $L$ chẵn, phần bên phải có độ dài $L/2 - 1$, ít hơn phần bên trái một, vì điểm giữa được chọn ở bên phải tâm.
:::

::: solution exr:asy-insertion-invariant
Trước lần kiểm tra đầu tiên, $j = i$, phần thứ nhất là $a_0, \dots, a_{i-1} = b_0, \dots, b_{i-1}$, và phần thứ hai rỗng. Giả sử bất biến đúng và phép kiểm tra thành công, tức là $j > 0$ và $a_{j-1} = b_{j-1} > x$. Dòng 4 ghi $b_{j-1}$ vào vị trí $j$ và giảm $j$ đi 1. Với giá trị mới $j' = j - 1$, các vị trí $0, \dots, j' - 1$ không đổi và chứa $b_0, \dots, b_{j'-1}$. Các vị trí $j' + 1, \dots, i$ chứa $b_{j'}, b_{j'+1}, \dots, b_{i-1}$, và $b_{j'} > x$ theo phép kiểm tra, nên bất biến lại đúng.

Vòng lặp dừng, vì $j$ giảm 1 trong mỗi lượt và phép kiểm tra thất bại khi $j = 0$. Khi nó dừng, $j = 0$ hoặc $a_{j-1} = b_{j-1} \le x$. Trong trường hợp thứ hai, mọi số trong $b_0 \le \dots \le b_{j-1}$ đều không quá $x$, vì các $b$ đã được sắp xếp. Dòng 5 đặt $x$ vào vị trí $j$, nên danh sách $a_0, \dots, a_i$ trở thành $b_0, \dots, b_{j-1}, x, b_j, \dots, b_{i-1}$. Danh sách này đã được sắp xếp, vì $b_{j-1} \le x < b_j$, và nó chứa các phần tử cũ cùng với $x$.
:::

::: solution exr:asy-merge-proof
Bất biến của vòng lặp là: đầu ra gồm $x_0, \dots, x_{i-1}$ và $y_0, \dots, y_{j-1}$, nó đã được sắp xếp, và phần tử cuối của nó không quá $x_i$ (nếu $i < p$) và không quá $y_j$ (nếu $j < q$). Nó đúng lúc bắt đầu, với một đầu ra rỗng. Giả sử $x_i \le y_j$, nên thuật toán nối $x_i$. Đầu ra vẫn đã được sắp xếp, vì phần tử cuối của nó không quá $x_i$. Phần tử cuối mới $x_i$ không quá $x_{i+1}$, vì $x$ đã được sắp xếp, và không quá $y_j$. Trường hợp $x_i > y_j$ cũng vậy, với vai trò đổi chỗ cho nhau. Khi vòng lặp dừng, một danh sách đã dùng hết, và phần còn lại của danh sách kia đã được sắp xếp và bắt đầu bằng một phần tử ít nhất bằng phần tử cuối của đầu ra. Vậy đầu ra cuối cùng đã được sắp xếp và chứa cả $p + q$ phần tử.

Mỗi phép so sánh nối một phần tử, và phần tử cuối cùng luôn được nối mà không cần so sánh. Vậy có nhiều nhất $p + q - 1$ phép so sánh.
:::

::: solution exr:asy-merge-count
1. Mỗi vòng của vòng lặp thực hiện một phép so sánh và nối thêm một phần tử. Vòng lặp chỉ dừng khi một danh sách đã dùng hết, nên mọi phần tử của danh sách đó đã được nối thêm bởi các vòng của vòng lặp, và có ít nhất $\min(p, q)$ vòng. Nếu $p \le q$ và mọi phần tử của $x$ nhỏ hơn mọi phần tử của $y$, vòng lặp lấy $x_0, \dots, x_{p-1}$ với $p$ phép so sánh rồi dừng.
2. Với $n = 2^k$, tầng $j$ của cây, đếm từ dưới lên với $j = 1, \dots, k$, trộn $n/2^j$ cặp danh sách có độ dài $2^{j-1}$. Mỗi lần trộn thực hiện ít nhất $2^{j-1}$ phép so sánh, nên tầng đó thực hiện ít nhất $n/2$. Có $k = \log_2 n$ tầng, nên có ít nhất $\frac{n}{2} \log_2 n$ phép so sánh. Cùng với @prop:asy-merge-cost, số phép so sánh là $\Theta(n \log n)$ trên mọi đầu vào.
3. Trên $1, 3, 2, 4$, mỗi nửa cần một phép so sánh, và việc trộn $1, 3$ với $2, 4$ cần 3: tổng cộng 5. Trên $1, 2, 3, 4$, việc trộn $1, 2$ với $3, 4$ chỉ cần 2: tổng cộng 4.
:::

::: solution exr:asy-harmonic
1. $H_{2n} - H_n = \frac{1}{n+1} + \dots + \frac{1}{2n}$ có $n$ số hạng, mỗi số hạng nằm giữa $\frac{1}{2n}$ và $\frac{1}{n}$. Vậy tổng nằm giữa $\frac12$ và 1.
2. Nếu $n \ge 22\,026$, thì $n + 1 > e^{10}$, và $H_n \ge \ln(n + 1) > 10$. Nếu $n \le 8103$, thì $n < e^9$, và $H_n \le 1 + \ln n < 10$.
3. Với một $k$ cố định, vòng lặp trong chạy qua các bội $k, 2k, \dots$ của $k$ cho đến $n$, và có $\lfloor n/k \rfloor$ bội như vậy. Vì $n/k - 1 < \lfloor n/k \rfloor \le n/k$, số lần đếm nằm giữa $n H_n - n$ và $n H_n$. Theo @prop:harmonic-log, $n \ln(n+1) - n \le \text{số lần đếm} \le n + n \ln n$, nên số lần đếm là $\Theta(n \log n)$. (Cận dưới $n \ln(n+1) - n \ge \frac{1}{2} n \ln n$ đúng với $n \ge e^2$, nên đúng với $n \ge 8$.)
:::

::: solution exr:asy-master-apply
1. $a = 3 = 3^1$: $\Theta(n \log n)$.
2. $a = 2 > 4^0 = 1$: $\Theta(n^{\log_4 2}) = \Theta(\sqrt{n})$.
3. $b^d = 4^{1/2} = 2 = a$: $\Theta(\sqrt{n} \log n)$. Chứng minh chỉ dùng $b^{dk} = (b^k)^d$ và tổng cấp số nhân với $r = a/b^d$, các điều này cũng đúng với $d \ge 0$ thực.
4. $a = 16 > 4^1$: $\Theta(n^{\log_4 16}) = \Theta(n^2)$.
5. $a = 2 < 2^3$: $\Theta(n^3)$.
6. Định lý không áp dụng được: đầu vào giảm đi 1, chứ không giảm theo một thừa số $b$. Mở ra ta được $T(n) = T(1) + 2 + 3 + \dots + n = T(1) + \frac{n(n+1)}{2} - 1 = \Theta(n^2)$.
:::

::: solution exr:asy-dijkstra-negative
1. Các trọng số mới là $w(sa) = 4$, $w(sb) = 5$ và $w(ab) = 0$. Các đường đi ngắn nhất là $s, a$ có độ dài 4 và $s, a, b$ có độ dài 4. Trong đồ thị cũ, trong số các đường đi, $s, b, a$ có độ dài 1 ngắn hơn $s, a$ có độ dài 2. Vậy đường đi ngắn nhất tới $a$ thay đổi.
2. Cho $w(st) = 3$, $w(sx) = 1$ và $w(xt) = 1$. Đường đi ngắn nhất từ $s$ đến $t$ là $s, x, t$ có độ dài 2. Cộng 2 vào mỗi trọng số: bây giờ $s, t$ có độ dài 5, và $s, x, t$ có độ dài 6. Việc cộng một hằng số ưu ái các đường đi có ít cạnh.
3. Khi $u$ được hoàn tất, $D(u) \le D(v)$ với mọi $v$ chưa hoàn tất, theo dòng 3. Dòng 5 đặt các giá trị mới $D(u) + w(uv) \ge D(u)$. Vậy sau vòng đó mọi đỉnh chưa hoàn tất vẫn có $D \ge D(u)$, và đỉnh được hoàn tất tiếp theo có giá trị ít nhất bằng $D(u)$. Theo quy nạp, các giá trị đã hoàn tất không bao giờ giảm, và theo @thm:dijkstra-correct chúng là các khoảng cách.
:::

::: solution exr:asy-growth-proof
1. Viết $c = 1 + h$ với $h > 0$. Theo định lý nhị thức (@prop:bin-expansion), mọi số hạng của $(1 + h)^n$ đều không âm, nên $c^n \ge \binom{n}{k+1} h^{k+1}$ khi $n \ge k + 1$. Khi $n \ge 2k + 2$, mỗi thừa số $n, n - 1, \dots, n - k$ của $\binom{n}{k+1} = \frac{n (n-1) \cdots (n-k)}{(k+1)!}$ đều ít nhất bằng $n/2$. Vậy
$$ \frac{n^k}{c^n} \le \frac{n^k \, (k+1)! \, 2^{k+1}}{n^{k+1} \, h^{k+1}} = \frac{D}{n} , \qquad D = \frac{(k+1)! \, 2^{k+1}}{h^{k+1}} . $$
Cho trước $\delta > 0$, ta có $D/n < \delta$ khi $n > D/\delta$. Vậy $n^k / c^n \to 0$.
2. Cho $m$ là một số nguyên với $m \ge 2c$. Với $n > m$,
$$ \frac{c^n}{n!} = \frac{c^m}{m!} \cdot \frac{c}{m+1} \cdot \frac{c}{m+2} \cdots \frac{c}{n} \le \frac{c^m}{m!} \Bigl(\frac{1}{2}\Bigr)^{n-m} , $$
và vế phải tiến tới 0. Tiếp theo, $\frac{n!}{n^n} = \frac{1}{n} \cdot \frac{2}{n} \cdots \frac{n}{n} \le \frac{1}{n}$, vì mỗi thừa số sau thừa số đầu tiên đều không quá 1.
3. Đặt $m = \lfloor \log_2 n \rfloor$, để $2^m \le n$ và $\log_2 n < m + 1$. Khi đó $(\log_2 n)^k / n < (m+1)^k / 2^m$. Theo phần 1 với $c = 2$, và vì $(m+1)^k \le 2^k m^k$ khi $m \ge 1$, vế phải tiến tới 0 khi $m$ tăng, và $m$ tăng theo $n$.

Với danh sách: $\log_2 n / n \to 0$ là phần 3 với $k = 1$. Tiếp theo, $n / (n \log_2 n) = 1/\log_2 n \to 0$, vì $\log_2 n > 1/\delta$ khi $n > 2^{1/\delta}$. Rồi $n \log_2 n / n^2 = \log_2 n / n \to 0$ lại theo phần 3, và $n^2 / n^3 = 1/n \to 0$. Phần 1 với $c = 2$ đặt $n^3$ trước $2^n$. Vì $(2/3)^n \le n / (3/2)^n$, phần 1 với $c = 3/2$ đặt $2^n$ trước $3^n$. Phần 2 với $c = 3$ đặt $3^n$ trước $n!$, và $n!/n^n \to 0$ kết thúc danh sách.
:::

::: solution exr:asy-master-all-n
Gọi $g$ là hàm trong kết luận: $n^d$, hoặc $n^d \log_b n$, hoặc $a^{\log_b n}$. Mỗi hàm này đều không giảm, và việc nhân $n$ với $b$ nhân $g(n)$ với không quá một hằng số $M$: với $b^d$, với không quá $2 b^d$ khi $n \ge b$, hoặc với $a$. Cho $b^k \le n < b^{k+1}$ với $k \ge 1$. Định lý cho $c_1$ và $C_1$ với $c_1 g(b^j) \le T(b^j) \le C_1 g(b^j)$ với mọi $j \ge 1$. Khi đó
$$ T(n) \le T(b^{k+1}) \le C_1 \, g(b^{k+1}) \le C_1 M \, g(b^k) \le C_1 M \, g(n) , $$
và theo cách tương tự $T(n) \ge T(b^k) \ge c_1 g(b^k) \ge (c_1/M) \, g(b^{k+1}) \ge (c_1/M) \, g(n)$.
:::

::: solution exr:asy-dijkstra-invariant
Tiếp theo, (I3) đúng sau vòng đó. Cho $v \notin F \cup \{u\}$, và gọi $W$ là một $(F \cup \{u\})$-hành trình ngắn nhất từ $s$ đến $v$. Nếu $W$ không đi qua $u$, nó là một $F$-hành trình, và độ dài của nó ít nhất bằng $D(v)$ cũ. Nếu đỉnh đứng trước $v$ trên $W$ là $u$, độ dài của nó ít nhất bằng $d_w(s, u) + w(uv) = D(u) + w(uv)$. Nếu $W$ đi qua $u$ sớm hơn, thì đỉnh $x$ đứng trước $v$ nằm trong $F$. Thay phần của $W$ cho đến $x$ bằng một đường đi ngắn nhất từ $s$ đến $x$. Theo (I1) và (I2), áp dụng vào lúc $x$ được hoàn tất, một đường đi như vậy chạy theo $P$ bên trong các đỉnh được hoàn tất trước $x$. Hành trình mới không dài hơn và tránh $u$, nên độ dài của nó lại ít nhất bằng $D(v)$ cũ. Vậy độ dài nhỏ nhất của một $(F \cup \{u\})$-hành trình tới $v$ là giá trị nhỏ hơn trong $D(v)$ cũ và $D(u) + w(uv)$, và đây là $D(v)$ mới sau các dòng 4 và 5. Dòng 5 cũng giữ (I1).

Vòng lặp chạy nhiều nhất một lần cho mỗi đỉnh, nên nó dừng. Khi đó $D(v) = d_w(s, v)$ với $v \in F$, theo (I2). Cho $v \notin F$. Khi đó $D(v) = \infty$ theo điều kiện ở dòng 2. Nếu có một hành trình nào đó đi từ $s$ đến $v$, đỉnh đầu tiên $y$ của nó nằm ngoài $F$ sẽ có $D(y) < \infty$ theo (I3), và vòng lặp đã không dừng. Vậy $d_w(s, v) = \infty = D(v)$. Cuối cùng, theo (I1), các giá trị $D(P(v)), D(P(P(v))), \dots$ giảm xuống, hoặc giữ nguyên dọc theo các cạnh có trọng số 0, và mỗi bước theo $P$ đi tới một đỉnh được hoàn tất sớm hơn. Vậy hành trình ngược theo $P$ đến được $s$ mà không lặp lại đỉnh nào. Độ dài của nó là $D(v) = d_w(s, v)$, nên nó là một đường đi ngắn nhất.
:::

::: solution exr:asy-timing
Các con số phụ thuộc vào máy tính. Máy chủ của chúng tôi cho các thời gian của @fig:timing-plot.

1. Các số mũ khớp được nên gần với 2 và 1. Các lần chạy ngắn bị nhiễu nhiều nhất, nên các giá trị lớn nhất của $n$ quyết định các độ dốc.
2. Từ 3.89 giây tại $n = 128\,000$, tốc độ tăng $n^2$ dự đoán $3.89 \cdot (10^6 / 128\,000)^2 \approx 237$ giây, khoảng 4 phút. Chúng tôi đo được 414 giây. Một triệu số chiếm 8 megabyte, nhiều hơn bộ nhớ đệm nhanh của bộ xử lý, nên mỗi bước đọc bộ nhớ chậm hơn; các chương trình khác cũng dùng máy. Số bước là đúng, nhưng thời gian cho mỗi bước không phải là hằng số.
3. Trên một danh sách đã sắp xếp, sắp xếp chèn thực hiện $n - 1$ phép so sánh và không có lần dịch nào, nên nó nhanh hơn sắp xếp trộn. Trên một danh sách theo thứ tự giảm, nó thực hiện $\binom{n}{2}$ phép so sánh, khoảng gấp đôi $n^2/4$ của một danh sách ngẫu nhiên, và nó mất khoảng gấp đôi thời gian. Sắp xếp trộn thay đổi ít: trên cả hai danh sách, mỗi lần trộn dừng sau $\min(p, q)$ phép so sánh, khoảng một nửa số phép so sánh của nó trên một danh sách ngẫu nhiên.
:::

::: solution exr:asy-lean
Hai sự kiện của thư viện cho hai phần:

```lean
example (l : List ℕ) :
    (l.mergeSort fun x y => decide (x ≤ y)).SortedLE ∧
    (l.mergeSort fun x y => decide (x ≤ y)).Perm l :=
  ⟨List.sortedLE_mergeSort, List.mergeSort_perm l _⟩
```

Phép tính cho `[1, 2, 3, 4, 5, 6]`. `List.sortedLE_mergeSort` nói rằng kết quả đã được sắp xếp, và `List.mergeSort_perm` nói rằng kết quả là một hoán vị của `l`, tức là nó có cùng các phần tử, mỗi phần tử xuất hiện cùng số lần như trong `l`. Cùng nhau, chúng là @thm:merge-sort-correct cho các danh sách số tự nhiên.
:::

::: hint exr:asy-master-general
Cho $T_1$ và $T_2$ có cùng giá trị ban đầu $T(1)$ và các hệ thức truy hồi với $c_1 n^d$ và $c_2 n^d$. Chứng minh $T_1(b^k) \le T(b^k) \le T_2(b^k)$ bằng quy nạp theo $k$, dùng $a \ge 1$. Sau đó áp dụng @thm:master-theorem cho $T_1$ và $T_2$; chứng minh đúng với $d \ge 0$ thực, như trong @exr:asy-master-apply. Cả hai cho cùng một bậc tăng, nên $T$ cũng có bậc tăng đó.
:::

::: hint exr:asy-sorting-average
1. Với một đỉnh duy nhất, $N = 1$ và $S = 0$. Nếu gốc có một con, cây con của con đó có cùng các lá, mỗi lá cao hơn một tầng, và có ít đỉnh hơn. Ngược lại $S = S_1 + S_2 + N \ge N_1 \log_2 N_1 + N_2 \log_2 N_2 + N \ge N \log_2 (N/2) + N = N \log_2 N$.
2. Các thứ tự đầu vào khác nhau đến các lá khác nhau. Bỏ các lá mà không đầu vào nào đến được, và thay mỗi đỉnh có một con bằng con của nó; điều này không làm tăng độ sâu của $n!$ lá còn lại. Số phép so sánh trung bình là $S / n! \ge \log_2 n!$.
3. Hai thứ tự cần 2 phép so sánh và bốn thứ tự cần 3, nên trung bình là $16/6 = 8/3 \approx 2.67$.
:::

::: hint exr:asy-akra-bazzi
1. $a \, b^{-p} = 1$ cho $p = \log_b a$. Tích phân của $u^{d - p - 1}$ từ 1 đến $n$ bị chặn nếu $d < p$, bằng $\ln n$ nếu $d = p$, và là $\Theta(n^{d-p})$ nếu $d > p$.
2. $\frac13 + \frac23 = 1$, nên $p = 1$, và $\int_1^n u / u^2 \, du = \ln n$. Vậy $T(n) = \Theta(n (1 + \ln n)) = \Theta(n \log n)$.
3. Các giá trị $T(1), \dots, T(7)$ là $1, 1, 5, 10, 16, 17, 24$, và $C = 3$ thỏa mãn với $2 \le n \le 7$. Với $n \ge 8$, đặt $m = \lfloor n/3 \rfloor$. Cả $\log_2 m$ và $\log_2(n - m)$ đều không quá $\log_2 n - \log_2 \frac43$, nên $T(n) \le C n \log_2 n - C n \log_2 \frac43 + n$. Số này không quá $C n \log_2 n$ khi $C \log_2 \frac43 \ge 1$, tức là $C \ge 2.41$.
4. Các kích thước trên một tầng cộng lại không quá $n$. Nhánh ngắn nhất kết thúc sau khoảng $\log_3 n$ tầng và nhánh dài nhất sau khoảng $\log_{3/2} n$ tầng. Vậy tổng nằm giữa khoảng $n \log_3 n$ và $n \log_{3/2} n$.
:::
