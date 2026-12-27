---
title: "Có ít phân số ở một góc"
source: content/C7-combinatorial-optimization/10-lp-rounding/08-lpro-corner.md
source_hash: "6fa112c2"
translator: agent
reviewed_by: ""
---

Hai máy phải làm bốn việc. Một việc chạy trên một máy, và các máy khác nhau: bảng cho số giờ. Sớm nhất thì khi nào mọi việc có thể xong?

| | Việc 1 | Việc 2 | Việc 3 | Việc 4 |
| --- | ---: | ---: | ---: | ---: |
| Máy 1 | 4 | 6 | 2 | 6 |
| Máy 2 | 7 | 7 | 7 | 5 |

Tổng quát, có $m$ máy và $n$ việc, và $p_{ij} \ge 0$ là thời gian của việc $j$ trên máy $i$. Các thời gian là số nguyên. Ta được phép bỏ các cặp không dùng được, nhưng mỗi việc có ít nhất một máy dùng được. *Thời gian hoàn thành* (makespan) của một phương án là tải lớn nhất của một máy, và ta muốn một phương án có thời gian hoàn thành nhỏ nhất $\operatorname{opt}$. Bài toán này là NP-khó.

## Bài toán quy hoạch đúng

Ý tưởng đầu tiên cho một bài toán quy hoạch là làm cho $T$ nhỏ nhất với điều kiện các tải nhiều nhất là $T$. Bài toán này quá yếu. Một việc cần $m$ giờ trên mỗi máy trong $m$ máy có thể chia thành $m$ phần bằng nhau. Khi đó mỗi máy làm một giờ, và $T = 1$, dù việc này cần $m$ giờ. Một việc cần hơn $T$ giờ trên một máy thì không thể chạy trên máy đó trong một phương án có thời gian hoàn thành $T$. Vậy ta cấm các cặp như thế. Với một số nguyên $T$ cho trước, ta tìm một nghiệm của
$$ \sum_i x_{ij} = 1 \ \text{ với mỗi việc } j, \qquad \sum_j p_{ij} x_{ij} \le T \ \text{ với mỗi máy } i, \qquad x \ge 0 , $$ {#eq:lpro-jobs}
trong đó chỉ các cặp có $p_{ij} \le T$ mới có một ẩn. Một phương án có thời gian hoàn thành $\operatorname{opt}$ là một nghiệm với $T = \operatorname{opt}$. Nếu $T$ có nghiệm, thì $T + 1$ cũng có nghiệm. Vậy gọi $T^*$ là số nguyên nhỏ nhất có nghiệm. Ta có $T^* \le \operatorname{opt}$.

Với các việc của ta, $T^* = 9$. Các việc 1 và 3 vào máy 1. Các việc 2 và 4 bị chia: $\frac14$ trên máy 1 và $\frac34$ trên máy 2. Các tải là $4 + 2 + \frac14 (6 + 6) = 9$ và $\frac34 (7 + 5) = 9$. Chỉ hai việc bị chia. Đây không phải là sự tình cờ nếu ta lấy một góc.

## Đồ thị của các việc bị chia

Với một nghiệm $x$, hãy vẽ một đồ thị $B$. Các đỉnh của nó là các việc và các máy, và $ij$ là một cạnh nếu $x_{ij} > 0$. Một việc có một cạnh là *việc nguyên*, và một việc có hai cạnh trở lên là *việc bị chia*. @fig:lpro-jobs cho thấy đồ thị này của ví dụ.

::: figure fig:lpro-jobs {fig=c7-lpro-jobs width=0.95}
(a) Đồ thị $B$ của góc với $T = 9$, trong đó các máy là hình vuông và các việc là hình tròn. Các việc 1 và 3 là việc nguyên. Các việc bị chia 2 và 4 cùng với hai máy tạo thành một chu trình. (b) Các cạnh dày là một cặp ghép phủ các việc bị chia. Cùng với các việc nguyên, đây là một phương án có các tải 12 và 7.
:::

::: lemma lem:lpro-split-jobs (Mỗi việc bị chia có máy riêng của nó) {lean="none: một bước trong chứng minh của định lý"}
Cho $x$ là một góc của tập nghiệm của @eq:lpro-jobs.

1. Mỗi tập cạnh của $B$ có số phần tử nhiều nhất bằng số đầu mút của nó.
2. $B$ có một cặp ghép phủ mọi việc bị chia.
:::

::: proof
*Phần 1.* Giả sử một tập cạnh $E'$ có nhiều phần tử hơn số đầu mút. Ta tìm các số $z_{ij}$ với $ij \in E'$, không phải tất cả đều bằng 0, sao cho $\sum_i z_{ij} = 0$ với mỗi việc $j$ và $\sum_j p_{ij} z_{ij} = 0$ với mỗi máy $i$ trong các đầu mút của $E'$. Số phương trình này ít hơn số ẩn, nên có một $z$ như vậy. Đặt $z_{ij} = 0$ với mọi cặp khác. Khi đó $x + \varepsilon z$ và $x - \varepsilon z$ là các nghiệm của @eq:lpro-jobs với một $\varepsilon > 0$ nhỏ: mọi tổng giữ nguyên, và một thành phần của $x$ thay đổi thì vốn dương. Vậy $x$ không phải là một góc.

*Phần 2.* Gọi $J'$ là một tập các việc bị chia, và $N(J')$ là tập các đỉnh kề với chúng trong $B$. Gọi $E'$ là tập mọi cạnh tại $J'$. Mỗi việc bị chia có ít nhất hai cạnh, nên $2 \lvert J' \rvert \le \lvert E' \rvert$. Theo phần 1, $\lvert E' \rvert \le \lvert J' \rvert + \lvert N(J') \rvert$. Do đó $\lvert N(J') \rvert \ge \lvert J' \rvert$. Điều này đúng với mỗi $J'$, nên theo định lý Hall (@thm:hall), có một cặp ghép phủ mọi việc bị chia.
:::

Phần 1 nói rằng mỗi thành phần của $B$ là một cây hoặc có đúng một chu trình. Nếu có $m$ máy, thì nhiều nhất $m$ việc bị chia, với số việc bất kỳ.

::: theorem thm:lpro-scheduling (Lenstra, Shmoys và Tardos) {lean="none: phát biểu nói về một thuật toán và các góc của một bài toán quy hoạch; được các phép thử Go kiểm tra"}
Lấy một góc $x$ của tập nghiệm của @eq:lpro-jobs với $T = T^*$. Giao mỗi việc nguyên cho máy của nó, và mỗi việc bị chia cho máy của nó trong một cặp ghép của @lem:lpro-split-jobs. Thời gian hoàn thành của phương án này nhiều nhất là
$$ 2 T^* \le 2 \operatorname{opt} . $$
Phương án này tìm được trong thời gian đa thức.
:::

::: proof
Gọi $i$ là một máy. Các việc nguyên của nó có $x_{ij} = 1$, nên tổng thời gian của chúng nhiều nhất là $\sum_j p_{ij} x_{ij} \le T^*$. Cặp ghép giao cho $i$ thêm nhiều nhất một việc $j$. Cặp $ij$ có một ẩn trong bài toán quy hoạch, nên $p_{ij} \le T^*$. Cộng lại, tải nhiều nhất là $2 T^*$.

*Thời gian.* Giao mỗi việc cho máy nhanh nhất của nó. Thời gian hoàn thành nhiều nhất là tổng $W$ của các thời gian này, nên $0 \le T^* \le W$. Ta tìm $T^*$ bằng cách chia đôi khoảng này, với $O(\log (W + 2))$ bài toán quy hoạch. Mỗi bài toán có kích thước đa thức và được quyết định trong thời gian đa thức, chẳng hạn bằng phương pháp ellipsoid (Mục 2.8). Từ một nghiệm, ta đi đến một góc trong ít bước. Ta tìm một hướng $z \ne 0$ bằng 0 ở những chỗ $x$ bằng 0 và giữ nguyên mọi phương trình cùng mọi tải bằng $T^*$. Chừng nào còn một hướng như vậy, ta đi theo $z$ hoặc $-z$. Ta dừng lại khi có thêm một thành phần của $x$ bằng 0 hoặc thêm một tải bằng $T^*$. Tập nghiệm bị chặn, nên điều này xảy ra. Có nhiều nhất $mn + m$ bước. Một cặp ghép thì dễ tìm.
:::

Trong ví dụ, phương án giao việc 2 cho máy 2 và việc 4 cho máy 1. Các tải là $4 + 2 + 6 = 12$ và 7. Thời gian hoàn thành 12 nhỏ hơn $2 T^* = 18$, và phép tìm kiếm trên tất cả 16 phương án cho thấy nó tối ưu.

Chứng minh gần như không làm tròn gì. Một góc được xác định bởi các phương trình, và ngoài các thành phần bằng 0 thì chỉ có $n + m$ phương trình. Vậy phần lớn các việc là việc nguyên. Nói chung: *nếu một bài toán quy hoạch có ít hàng, thì các góc của nó có ít phân số.*

## Làm tròn một ít, rồi giải lại

Một góc có nhiều phân số vẫn có thể có một thành phần lớn. Khi đó ta làm tròn thành phần này lên, và ta giải bài toán quy hoạch cho phần còn lại. Cách này được gọi là [phép làm tròn lặp]{.idx} (iterative rounding). Trường hợp nổi tiếng nhất là một mạng phải chịu được các sự cố. Mỗi cặp đỉnh $\{s, t\}$ có một yêu cầu $r(s, t)$, là một số nguyên ít nhất bằng 0. Ta tìm một tập cạnh rẻ nhất chứa ít nhất $r(s, t)$ đường đi giữa $s$ và $t$ đôi một không có cạnh chung. Với các yêu cầu 0 và 1, đây là bài toán rừng Steiner. Gọi $g(U)$ là yêu cầu lớn nhất của một cặp bị $U$ tách. Theo định lý Menger, bài toán quy hoạch là
$$ \min \sum_e c_e x_e \quad \text{với điều kiện} \quad x(\delta(U)) \ge g(U) \ \text{ với mọi } U \text{ có } \emptyset \ne U \subsetneq V , \qquad 0 \le x_e \le 1 . $$ {#eq:lpro-network}

::: theorem thm:lpro-jain (Jain, phát biểu) {lean="none: được phát biểu kèm nguồn"}
Giả sử @eq:lpro-network có nghiệm, và có một yêu cầu dương. Khi đó mỗi góc của tập nghiệm của nó có một thành phần $x_e \ge \frac12$. Điều này vẫn đúng với các bài toán quy hoạch xuất hiện khi một số cạnh đã được mua và các số $g(U)$ được giảm đi theo số cạnh đã mua trong $\delta(U)$, chừng nào một số trong các số này còn dương.
:::

Chứng minh có trong [@jain2001]. Nó đếm, như ta đã làm với các việc, nhưng nó cần một họ các tập lồng nhau cho phép đếm. Hệ quả thì dễ. Giải bài toán quy hoạch, mua mọi cạnh có $x_e \ge \frac12$, giảm các số, và lặp lại. Mỗi cạnh được mua với giá nhiều nhất gấp hai lần phần của nó trong bài toán quy hoạch, và phần còn lại của $x$ vẫn chấp nhận được đối với bài toán quy hoạch tiếp theo. Vậy tổng chi phí nhiều nhất là $2L$.

::: check chk:lpro-corner
1. Tìm cặp ghép còn lại trong đồ thị của ví dụ. Nó cho thời gian hoàn thành nào?
2. Có 3 máy và 100 việc. Có ít nhất bao nhiêu việc của một góc là việc nguyên?
3. Một việc cần 5 giờ trên mỗi máy trong 5 máy. $T^*$ là bao nhiêu?
4. Chứng minh của định lý sẽ hỏng ở đâu nếu không có quy tắc là chỉ các cặp có $p_{ij} \le T$ mới có một ẩn?
:::
