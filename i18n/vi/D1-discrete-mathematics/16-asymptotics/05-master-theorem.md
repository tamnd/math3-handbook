---
title: Chia để trị
source: content/D1-discrete-mathematics/16-asymptotics/05-master-theorem.md
source_hash: "ae45c5fe"
translator: agent
reviewed_by: ""
---

Tìm kiếm nhị phân và sắp xếp trộn đi theo cùng một kế hoạch, gọi là chia để trị. Chia đầu vào thành các phần có cùng kích thước, giải mỗi phần bằng cùng phương pháp, và kết hợp các câu trả lời. Nếu một đầu vào kích thước $n$ thực hiện $a$ lời gọi trên các đầu vào kích thước $n/b$, và việc chia và việc kết hợp mất $f(n)$ bước, thì thời gian chạy thỏa mãn
$$ T(n) = a \, T(n/b) + f(n) . $$ {#eq:asy-divide-conquer}
Tìm kiếm nhị phân có $a = 1$, $b = 2$ và $f(n) = 1$: một phép so sánh, rồi một nửa. Sắp xếp trộn có $a = 2$, $b = 2$ và $f(n) = n$. Mục này giải các hệ thức truy hồi như vậy, như Chương 6 đã báo trước.

## Một ví dụ thứ ba

Hai số có $n$ chữ số có thể được nhân bằng phương pháp ở trường với khoảng $n^2$ tích của các chữ số. Năm 1960, A. Karatsuba tìm ra một cách nhanh hơn [@karatsuba1962]. Cho $n$ chẵn và $B = 10^{n/2}$, và viết các số dưới dạng $x = x_1 B + x_0$ và $y = y_1 B + y_0$, với $x_0, x_1, y_0, y_1$ có $n/2$ chữ số. Khi đó
$$ x y = x_1 y_1 B^2 + (x_1 y_0 + x_0 y_1) B + x_0 y_0 , $$
và hệ số ở giữa là
$$ x_1 y_0 + x_0 y_1 = (x_1 + x_0)(y_1 + y_0) - x_1 y_1 - x_0 y_0 . $$
Vậy ba tích của các số có khoảng $n/2$ chữ số là đủ: $x_1 y_1$, $x_0 y_0$ và $(x_1 + x_0)(y_1 + y_0)$. Các phép cộng và các phép dịch theo lũy thừa của $B$ mất $c n$ bước. Nếu mỗi tích trong ba tích được tính bằng cùng phương pháp, thời gian chạy thỏa mãn $T(n) = 3 T(n/2) + c n$. Điều này có tốt hơn $n^2$ không?

## Định lý thợ

Ta giải @eq:asy-divide-conquer khi $f(n)$ là một hằng số nhân với một lũy thừa của $n$, và trước hết với các kích thước $n = b^k$, khi phép chia luôn cho một số nguyên. @fig:master-cases cho thấy ý tưởng. Hãy mở hệ thức truy hồi thành một cây các lời gọi: gốc thực hiện $f(n)$ bước, $a$ con của nó mỗi con thực hiện $f(n/b)$ bước, $a^2$ cháu mỗi cháu thực hiện $f(n/b^2)$ bước, và cứ thế. Câu trả lời phụ thuộc vào việc khối lượng công việc trên mỗi tầng giảm đi, giữ nguyên, hay tăng lên từ gốc đến các lá.

::: figure fig:master-cases {fig=d1-master-cases width=1.0}
Ba trường hợp của định lý thợ dưới dạng các cây lời gọi. Thanh ở bên phải mỗi tầng cho thấy khối lượng công việc của tầng đó. (a) Các tầng giảm theo thừa số $1/2$, và gốc chiếm ưu thế. (b) Mọi tầng có cùng khối lượng công việc $n$. (c) Các tầng tăng theo thừa số 2, và các lá chiếm ưu thế.
:::

::: theorem thm:master-theorem (Định lý thợ, dạng đơn giản)
Cho $a \ge 1$, $b \ge 2$ và $d \ge 0$ là các số nguyên, và cho $c > 0$ và $c_0 \ge 0$ là các số thực. Cho $T(1) = c_0$ và
$$ T(n) = a \, T(n/b) + c \, n^d \qquad \text{với } n = b, b^2, b^3, \dots $$
Khi đó, với $n$ chạy qua các lũy thừa của $b$,
$$ T(n) = \begin{cases} \Theta(n^d) & \text{nếu } a < b^d , \\ \Theta(n^d \log n) & \text{nếu } a = b^d , \\ \Theta(n^{\log_b a}) & \text{nếu } a > b^d . \end{cases} $$
Ở đây $n^{\log_b a}$ có nghĩa là $a^k$ với $n = b^k$.
:::

::: proof
Cho $n = b^k$ với $k \ge 1$. Áp dụng hệ thức truy hồi $k$ lần:
$$ T(b^k) = c \, b^{dk} + a \, T(b^{k-1}) = c \, b^{dk} + a c \, b^{d(k-1)} + a^2 \, T(b^{k-2}) = \dots = a^k c_0 + c \sum_{j=0}^{k-1} a^j \, b^{d(k-j)} . $$
Số hạng có chỉ số $j$ là khối lượng công việc của tầng $j$ của cây: $a^j$ lời gọi trên các đầu vào kích thước $b^{k-j}$. Đặt $r = a / b^d$, thừa số từ một tầng sang tầng tiếp theo. Khi đó $a^j b^{d(k-j)} = b^{dk} r^j = n^d r^j$, và
$$ T(n) = a^k c_0 + c \, n^d \sum_{j=0}^{k-1} r^j . $$ {#eq:asy-master-sum}
Tổng này là một tổng cấp số nhân.

Nếu $r < 1$, tổng nằm giữa số hạng đầu tiên 1 của nó và $1/(1 - r)$. Ngoài ra $a^k = r^k b^{dk} \le n^d$. Vậy $c \, n^d \le T(n) \le (c_0 + c/(1 - r)) \, n^d$, và $T(n) = \Theta(n^d)$.

Nếu $r = 1$, thì $a^k = b^{dk} = n^d$, và mỗi số hạng trong $k$ số hạng của tổng bằng 1. Vậy $T(n) = n^d (c_0 + c k)$ với $k = \log_b n$. Với $n \ge b$, ta có $k \ge 1$, nên $c \, n^d \log_b n \le T(n) \le (c_0 + c) \, n^d \log_b n$, và $T(n) = \Theta(n^d \log n)$.

Nếu $r > 1$, tổng là $(r^k - 1)/(r - 1) \le r^k/(r - 1)$, và $n^d r^k = b^{dk} r^k = a^k$. Vậy $T(n) \le (c_0 + c/(r - 1)) \, a^k$. Với một cận dưới, giữ lại số hạng cuối $j = k - 1$ của tổng: $T(n) \ge c \, n^d r^{k-1} = (c/r) \, a^k$. Vậy $T(n) = \Theta(a^k)$.
:::

Chứng minh cho thấy nhiều hơn những gì định lý nói. Trong trường hợp thứ nhất, khối lượng công việc ở gốc, $c n^d$, đã cho tốc độ tăng. Trong trường hợp thứ ba, $a^k$ lá của cây cho tốc độ tăng, và $a^k = n^{\log_b a}$ vì $\log_b n = k$. Trong trường hợp ở giữa, mọi tầng trong $k + 1$ tầng có cùng khối lượng công việc, và logarit đếm số tầng.

::: example ex:asy-master-examples (Bốn hệ thức truy hồi)
- Tìm kiếm nhị phân: $a = 1$, $b = 2$, $d = 0$. Ở đây $a = b^d = 1$, nên $T(n) = \Theta(\log n)$.
- Sắp xếp trộn: $a = 2$, $b = 2$, $d = 1$. Ở đây $a = b^d$, nên $T(n) = \Theta(n \log n)$, như Mục 4 đã tìm ra.
- Karatsuba: $a = 3$, $b = 2$, $d = 1$. Ở đây $a > b^d$, nên $T(n) = \Theta(n^{\log_2 3})$, và $\log_2 3 \approx 1.585$. Số này nhỏ hơn $n^2$ rất nhiều khi $n$ lớn.
- Phương pháp Strassen nhân hai ma trận $n \times n$ bằng 7 tích của các ma trận kích thước $n/2$, thay vì 8 [@strassen1969]. Vậy $T(n) = 7 T(n/2) + c n^2$, với $a = 7 > 4 = b^d$, và $T(n) = \Theta(n^{\log_2 7})$, với $\log_2 7 \approx 2.807$, nhỏ hơn $n^3$ của phương pháp thông thường.
:::

## Mọi kích thước

Định lý chỉ nói về các lũy thừa của $b$. Các đầu vào thực tế có đủ mọi kích thước, và khi đó các hệ thức truy hồi chứa $\lfloor n/b \rfloor$ và $\lceil n/b \rceil$. Khi $T$ không giảm, các lũy thừa của $b$ là đủ.

::: corollary cor:asy-master-all-n (Định lý thợ cho mọi kích thước)
Cho $T(n)$ được định nghĩa với mọi $n \ge 1$ và không giảm, và giả sử nó thỏa mãn các giả thiết của @thm:master-theorem với các lũy thừa của $b$. Khi đó kết luận của định lý đúng với mọi $n \ge b$, trong đó $n^{\log_b a}$ có nghĩa là $a^{\log_b n}$.
:::

::: proof
Gọi $g$ là hàm trong kết luận: $n^d$, hoặc $n^d \log_b n$, hoặc $a^{\log_b n}$. Mỗi hàm này đều không giảm, và việc nhân $n$ với $b$ nhân $g(n)$ với không quá một hằng số $M$: với $b^d$, với không quá $2 b^d$ khi $n \ge b$, hoặc với $a$. Cho $b^k \le n < b^{k+1}$ với $k \ge 1$. Định lý cho $c_1$ và $C_1$ với $c_1 g(b^j) \le T(b^j) \le C_1 g(b^j)$ với mọi $j \ge 1$. Khi đó
$$ T(n) \le T(b^{k+1}) \le C_1 \, g(b^{k+1}) \le C_1 M \, g(b^k) \le C_1 M \, g(n) , $$
và theo cách tương tự $T(n) \ge T(b^k) \ge c_1 g(b^k) \ge (c_1/M) \, g(b^{k+1}) \ge (c_1/M) \, g(n)$.
:::

Trong thực tế, bạn thường kiểm tra trực tiếp từ thuật toán rằng $T$ không giảm. Chẳng hạn, với tìm kiếm nhị phân, một đầu vào lớn hơn không bao giờ cần ít bước hơn trong trường hợp xấu nhất, vì khoảng của một danh sách dài hơn không bao giờ ngắn hơn. Với sắp xếp trộn, Mục 4 đã cho một cận với mọi $n$ mà không cần hệ quả này.

::: pitfall pit:asy-master-not-all (Không phải hệ thức truy hồi nào cũng phù hợp)
Định lý cần $f(n) = c n^d$. Với $T(n) = 2 T(n/2) + n \log_2 n$, khối lượng công việc ở tầng $j$ là $n (\log_2 n - j)$, không phải là một tỉ số không đổi từ tầng này sang tầng khác, cũng không phải là hằng số. Cộng các tầng lại cho $\Theta(n \log^2 n)$, một trường hợp mà dạng đơn giản không bao gồm. Các hệ thức truy hồi có các phần với kích thước khác nhau, chẳng hạn $T(n) = T(n/3) + T(2n/3) + n$, cần định lý của Akra và Bazzi (@exr:asy-akra-bazzi).
:::

::: check chk:asy-master
1. Giải $T(n) = 4 T(n/2) + n^2$, $T(n) = 8 T(n/2) + n^2$ và $T(n) = T(n/2) + n$ bằng định lý thợ.
2. Trong chứng minh, tầng nào của cây thực hiện nhiều công việc nhất khi $r > 1$?
3. Một phương pháp chia một bài toán thành 9 phần có kích thước bằng một phần ba và kết hợp chúng trong $c n^2$ bước. Thời gian chạy của nó là bao nhiêu?
:::
