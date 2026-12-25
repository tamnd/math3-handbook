---
title: Phân hoạch tập hợp và số Stirling loại hai
source: content/D1-discrete-mathematics/08-partitions-stirling/01-set-partitions.md
source_hash: "5dcfaba3"
translator: agent
reviewed_by: ""
---

Một phân hoạch của một tập $A$ là một tập gồm các khối khác rỗng, đôi một rời nhau và phủ $A$ (@def:partition). F1 Chương 6 đã chỉ ra rằng các phân hoạch của $A$ chính là các quan hệ tương đương trên $A$ (@thm:equivalence-partition). Trong chương này ta đếm chúng. Tên của các phần tử không ảnh hưởng đến số đếm, nên ta lấy $A = [n] = \{1, \dots, n\}$.

## Phân hoạch thành $k$ khối

::: definition def:set-partition (Phân hoạch của $[n]$ thành $k$ khối)
Cho $n, k \ge 0$ là các số nguyên. Một phân hoạch của $[n]$ thành $k$ khối là một [[partition]] của $[n]$ có đúng $k$ khối. Ta viết nó thành một từ có các vạch ngăn: mỗi khối liệt kê các phần tử của nó theo thứ tự tăng dần, và các khối nối tiếp nhau theo thứ tự của phần tử nhỏ nhất của chúng.
:::

::: lean def:set-partition
:::

Vậy $13|24$ là phân hoạch $\{\{1, 3\}, \{2, 4\}\}$ của $[4]$ thành hai khối, và $1|2|34$ có ba khối. Với các quy tắc này, mỗi phân hoạch có đúng một từ. Với $n = 0$, tập rỗng có đúng một phân hoạch, là tập rỗng các khối, và phân hoạch đó có $k = 0$ khối.

::: definition def:stirling-second (Số Stirling loại hai)
Cho $n, k \ge 0$ là các số nguyên. **Số Stirling loại hai** $S(n, k)$ là số phân hoạch của $[n]$ thành $k$ khối.
:::

::: lean def:stirling-second
:::

Một song ánh giữa hai tập chuyển các phân hoạch của tập này thành các phân hoạch của tập kia, từng khối một. Vậy mỗi tập có $n$ phần tử có $S(n, k)$ phân hoạch thành $k$ khối. Một số giá trị suy ra ngay từ định nghĩa:

- $S(0, 0) = 1$, và $S(n, 0) = 0$ với $n \ge 1$, vì một tập khác rỗng cần ít nhất một khối;
- $S(n, k) = 0$ với $k > n$, vì mỗi khối chứa ít nhất một phần tử;
- $S(n, 1) = 1$ và $S(n, n) = 1$ với $n \ge 1$: một khối chứa mọi phần tử, hoặc $n$ khối, mỗi khối một phần tử.

@fig:ptn-set-partitions liệt kê các phân hoạch của $[4]$, và nó cho $S(4, 1), \dots, S(4, 4) = 1, 7, 6, 1$. Chương 5 đã tìm ra công thức
$$ S(n, k) = \frac{1}{k!} \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n $$
bằng cách đếm các toàn ánh (@prop:ie-stirling-formula). Công thức có các dấu trừ và một phép chia, nên nó không cho thấy $S(n, k)$ là một số nguyên không âm. Một hệ thức truy hồi chỉ có phép cộng cho một cách tính tốt hơn.

## Hệ thức truy hồi

::: theorem thm:stirling-second-recurrence (Hệ thức truy hồi cho $S(n, k)$)
Với mọi số nguyên $n, k \ge 1$,
$$ S(n, k) = k \, S(n - 1, k) + S(n - 1, k - 1) . $$ {#eq:ptn-second-rule}
:::

::: proof
Sắp xếp các phân hoạch của $[n]$ thành $k$ khối theo khối chứa $n$.

Trong lớp thứ nhất, khối của $n$ là $\{n\}$. Bỏ khối này đi. Phần còn lại là một phân hoạch của $[n - 1]$ thành $k - 1$ khối. Ngược lại, thêm khối $\{n\}$ vào một phân hoạch của $[n - 1]$ thành $k - 1$ khối, bạn được một phân hoạch thuộc lớp thứ nhất. Hai ánh xạ này ngược nhau, nên lớp thứ nhất có $S(n - 1, k - 1)$ phần tử.

Trong lớp thứ hai, khối của $n$ còn có các phần tử khác. Bỏ $n$ khỏi khối của nó. Khối đó vẫn khác rỗng, nên kết quả là một phân hoạch $\pi$ của $[n - 1]$ thành $k$ khối. Mỗi $\pi$ xuất hiện theo đúng $k$ cách, vì $n$ có thể đã nằm trong bất kỳ khối nào trong $k$ khối của $\pi$, và $k$ cách đó cho các phân hoạch khác nhau. Vậy lớp thứ hai có $k \, S(n - 1, k)$ phần tử. Quy tắc cộng (@thm:sum-rule) cộng hai lớp lại.
:::

::: lean thm:stirling-second-recurrence
:::

Với $n = 4$ và $k = 2$, chứng minh diễn ra như sau. Khối $\{4\}$ cùng với một phân hoạch của $[3]$ thành một khối cho $123|4$. Đặt 4 vào một trong hai khối của mỗi phân hoạch trong ba phân hoạch $1|23$, $12|3$ và $13|2$ của $[3]$, bạn được thêm sáu phân hoạch. Vậy $S(4, 2) = 2 \cdot 3 + 1 = 7$.

Hệ thức truy hồi và các giá trị $S(0, 0) = 1$ và $S(n, 0) = 0$ với $n \ge 1$ xác định mọi số. Viết chúng thành một tam giác, với hàng $n$ chứa $S(n, 0), \dots, S(n, n)$. Khi đó mỗi số bằng $k$ lần số ngay phía trên nó cộng với số ở phía trên bên trái nó, như trong tam giác Pascal có thêm trọng số. @fig:ptn-stirling-triangle cho thấy các hàng 0 đến 7.

::: figure fig:ptn-stirling-triangle {fig=d1-stirling-triangle width=0.85}
Các số Stirling loại hai $S(n, k)$ với $n \le 7$. Số $S(6, 3) = 90$ đến từ hai số phía trên nó: $3 \cdot 25 + 15 = 90$, theo @eq:ptn-second-rule với $k = 3$.
:::

::: example ex:ptn-toys-again (Đồ chơi trong túi)
Chương 5 đã cho sáu món đồ chơi khác nhau vào ba chiếc túi trơn, không túi nào rỗng, theo $S(6, 3) = 90$ cách (@ex:ie-toys). Tam giác cho cùng số đó mà không cần phép chia: $S(6, 3) = 3 \, S(5, 3) + S(5, 2) = 3 \cdot 25 + 15 = 90$.
:::

Cột thứ hai có dạng đơn giản: $S(n, 2) = 2^{n-1} - 1$ với $n \ge 1$, như Chương 5 đã tìm ra. Đường chéo kề cạnh biên là $S(n, n - 1) = \binom{n}{2}$, vì một phân hoạch như thế có một khối hai phần tử và mọi khối còn lại đều có một phần tử.

## Lũy thừa và giai thừa giảm

Chương 2 đã định nghĩa giai thừa giảm $n^{\underline{k}}$ cho các số nguyên $n$ (@def:falling-factorial). Cùng tích đó có nghĩa với mọi số $x$: $x^{\underline{k}} = x (x - 1) \cdots (x - k + 1)$, với $x^{\underline{0}} = 1$. Nó là một đa thức bậc $k$ theo $x$. Các số Stirling loại hai chuyển lũy thừa thành giai thừa giảm.

::: proposition prop:powers-by-falling-factorials (Lũy thừa qua giai thừa giảm)
Với mỗi số nguyên $n \ge 0$ và mỗi số $x$,
$$ x^n = \sum_{k=0}^{n} S(n, k) \, x^{\underline{k}} . $$ {#eq:ptn-powers}
:::

::: proof
Trước hết cho $x = m$ là một số nguyên dương, và đếm các hàm $f \colon [n] \to [m]$ theo hai cách. Theo @thm:count-functions, có $m^n$ hàm như vậy. Bây giờ sắp xếp chúng theo cỡ $k$ của ảnh. Một hàm $f$ như thế cho một phân hoạch của $[n]$ thành $k$ khối, là các tập khác rỗng $f^{-1}(y)$. Nó cũng cho một đơn ánh từ tập các khối vào $[m]$, gửi mỗi khối tới giá trị chung của $f$ trên khối đó. Ngược lại, một phân hoạch thành $k$ khối và một đơn ánh từ tập các khối của nó vào $[m]$ cho đúng một hàm có ảnh cỡ $k$. Theo quy tắc nhân và @thm:count-injections, có $S(n, k) \, m^{\underline{k}}$ hàm như vậy, và quy tắc cộng cho @eq:ptn-powers với $x = m$.

Cả hai vế của @eq:ptn-powers là đa thức theo $x$. Hiệu của chúng là một đa thức có vô hạn nghiệm, là mọi số nguyên dương. Một đa thức khác không có số nghiệm không vượt quá bậc của nó, nên hiệu là đa thức không.
:::

::: lean prop:powers-by-falling-factorials
:::

Với $n = 3$, mệnh đề nói rằng $x^3 = x + 3 x (x - 1) + x (x - 1) (x - 2)$, điều mà bạn có thể kiểm tra bằng cách khai triển. Chứng minh của phần thứ hai có một tên gọi, lập luận đa thức: một đẳng thức giữa các đa thức đúng với mọi $x$ ngay khi nó đúng với vô hạn giá trị.

Giai thừa giảm dễ lấy tổng. Vì $j^{\underline{k}} = k! \binom{j}{k}$, đẳng thức gậy khúc côn cầu (@thm:hockey-stick) cho
$$ \sum_{j=0}^{m-1} j^{\underline{k}} = k! \binom{m}{k+1} = \frac{m^{\underline{k+1}}}{k + 1} . $$
Cùng với @eq:ptn-powers, điều này cho tổng của mọi lũy thừa.

::: example ex:ptn-sum-cubes (Tổng các lập phương)
Theo @eq:ptn-powers với $n = 3$,
$$ \sum_{j=0}^{m-1} j^3 = \sum_{j=0}^{m-1} \bigl( j^{\underline{1}} + 3 j^{\underline{2}} + j^{\underline{3}} \bigr) = \frac{m^{\underline{2}}}{2} + m^{\underline{3}} + \frac{m^{\underline{4}}}{4} . $$
Với $m = 4$, vế trái là $0 + 1 + 8 + 27 = 36$, và vế phải là $6 + 24 + 6 = 36$. Khai triển ra, vế phải là $\bigl( m (m - 1) / 2 \bigr)^2$.
:::

Phần đầu của chứng minh cũng giải thích công thức của Chương 5. Một toàn ánh từ $[n]$ lên $[k]$ là một hàm có ảnh cỡ $k$, nên có $S(n, k) \, k^{\underline{k}} = k! \, S(n, k)$ toàn ánh như vậy, như @prop:ie-stirling-formula đã nói.

::: check chk:ptn-set-partitions
1. Dùng hàng 7 của @fig:ptn-stirling-triangle để tính $S(8, 3)$.
2. Viết $x^4$ thành tổng của các giai thừa giảm.
3. Có bao nhiêu cách chia 5 người thành hai nhóm, không nhóm nào rỗng và các nhóm không có tên?
:::
