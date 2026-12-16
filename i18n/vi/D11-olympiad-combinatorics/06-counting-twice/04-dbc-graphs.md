---
title: "Đếm trong đồ thị"
source: content/D11-olympiad-combinatorics/06-counting-twice/04-dbc-graphs.md
source_hash: "9bf9753d"
translator: agent
reviewed_by: ""
---

Một đồ thị là một hệ tập mà các tập là các cạnh của nó, mỗi cạnh kích thước 2. Bổ đề bắt tay (@thm:handshake) là @eq:dbc-rows-columns cho hệ này: các bậc cộng lại bằng hai lần số cạnh. Mục này đếm mẫu lớn hơn kế tiếp, một đường đi có hai cạnh.

## Quả anh đào

Trong một đồ thị đơn, một quả anh đào (cherry) là một đường đi $u - v - w$ với hai cạnh $uv$ và $vw$, trong đó $u \ne w$. Đỉnh $v$ là đỉnh giữa của nó, và $\{u, w\}$ là cặp đầu mút của nó. Thứ tự của $u$ và $w$ không quan trọng, nên $u - v - w$ và $w - v - u$ là cùng một quả anh đào. @fig:dbc-cherries đếm các quả anh đào của một đồ thị theo hai cách.

::: figure fig:dbc-cherries {fig=d11-dbc-cherries}
Trái: một đồ thị trên sáu đỉnh, mỗi đỉnh được ghi $\binom{\deg(v)}{2}$, số quả anh đào có đỉnh giữa $v$. Quả anh đào $1 - 0 - 5$ được vẽ đậm. Các số ghi cộng lại được $6 + 3 + 3 + 3 + 3 + 1 = 19$. Phải: cùng đồ thị đó, với cặp $\{1, 3\}$ và ba láng giềng chung của nó $0$, $2$ và $4$. Cặp này là đầu mút của ba quả anh đào. Số láng giềng chung của cả 15 cặp cộng lại cũng được 19.
:::

Theo đỉnh giữa: một đỉnh $v$ có bậc $\deg(v)$ là đỉnh giữa của một quả anh đào cho mỗi cặp láng giềng của nó, tức là của $\binom{\deg(v)}{2}$ quả anh đào. Theo đầu mút: một cặp $\{u, w\}$ gồm hai đỉnh khác nhau là đầu mút của một quả anh đào cho mỗi láng giềng chung. Vậy
$$ \sum_{v} \binom{\deg(v)}{2} = \sum_{\{u, w\}} \lvert N(u) \cap N(w) \rvert , $$ {#eq:dbc-cherries}
trong đó $N(u)$ là tập các láng giềng của $u$, và tổng ở vế phải chạy trên $\binom{n}{2}$ cặp đỉnh khác nhau. Đây là @eq:dbc-pairs cho hệ tập mà các tập là các lân cận $N(v)$: tập $N(v)$ chứa cặp $\{u, w\}$ đúng khi $v$ là một láng giềng chung.

Vế trái của @eq:dbc-cherries chỉ phụ thuộc vào các bậc, và @lem:dbc-convex chặn dưới nó. Vế phải nhỏ khi đồ thị không có chu trình ngắn. Hai cận dưới đây đến từ sự căng thẳng này.

## Không có tam giác

::: example ex:dbc-mantel (Cận Mantel)
Một đồ thị trên $n$ đỉnh không có tam giác có nhiều nhất $n^2/4$ cạnh. Gọi $e$ là số cạnh. Nếu $uv$ là một cạnh, thì $u$ và $v$ không có láng giềng chung, vì một láng giềng chung sẽ khép kín một tam giác. Vậy $N(u)$ và $N(v)$ rời nhau, và $\deg(u) + \deg(v) \le n$. Cộng điều này trên $e$ cạnh:
$$ \sum_{uv} \bigl( \deg(u) + \deg(v) \bigr) \le n e . $$
Ở vế trái, mỗi đỉnh $v$ xuất hiện một lần cho mỗi cạnh trong $\deg(v)$ cạnh của nó, nên vế trái là $\sum_v \deg(v)^2$. Theo chứng minh của @lem:dbc-convex và bổ đề bắt tay, $\sum_v \deg(v)^2 \ge (\sum_v \deg(v))^2 / n = 4e^2/n$. Vậy $4e^2/n \le ne$, và $e \le n^2/4$.
:::

Cận này sắc với $n$ chẵn. Đồ thị hai phía đầy đủ $K_{n/2, n/2}$ có $n^2/4$ cạnh và không có tam giác, vì một tam giác cần một chu trình lẻ. @exr:dbc-mantel-sharp xét $n$ lẻ. W. Mantel chứng minh cận này năm 1907. Dạng tổng quát của nó cho các đồ thị không có đồ thị con đầy đủ trên $r$ đỉnh là định lý Turán, chủ đề của D3 Chương 8.

Chứng minh đã đếm mỗi cạnh $uv$ với trọng số $\deg(u) + \deg(v)$, rồi đếm cùng tổng đó theo các đỉnh. Đó là @eq:dbc-swap cho bảng các đỉnh và các cạnh, với trọng số $\deg(v)$ ở ô của $v$ và một cạnh tại $v$.

## Không có chu trình độ dài 4

Một đồ thị có một chu trình $u - w - v - w' - u$ độ dài 4 đúng khi có hai đỉnh khác nhau $u$ và $v$ có hai láng giềng chung $w \ne w'$. Vậy một đồ thị không có chu trình độ dài 4 có $\lvert N(u) \cap N(w) \rvert \le 1$ với mỗi cặp, và vế phải của @eq:dbc-cherries nhiều nhất là $\binom{n}{2}$. Đồ thị Petersen của @fig:dbc-no-c4 là một ví dụ. Nó không có chu trình độ dài 3 hay 4, và 30 quả anh đào của nó có 30 cặp đầu mút khác nhau.

::: figure fig:dbc-no-c4 {fig=d11-dbc-no-c4}
Đồ thị Petersen: mười đỉnh bậc 3, mười lăm cạnh, và không có chu trình độ dài 3 hay 4. $10 \binom{3}{2} = 30$ quả anh đào của nó có đầu mút ở 30 cặp khác nhau, trong số $\binom{10}{2} = 45$ cặp đỉnh. Hai đỉnh được đánh dấu không kề nhau, và quả anh đào đậm là quả duy nhất nối chúng.
:::

::: proposition prop:dbc-no-c4 (Đồ thị không có chu trình độ dài 4)
Một đồ thị trên $n$ đỉnh không có chu trình độ dài 4 có nhiều nhất
$$ \frac{n}{4} \bigl( 1 + \sqrt{4n - 3} \bigr) $$
cạnh.
:::

::: proof
Gọi $e$ là số cạnh, khi đó bậc trung bình là $d = 2e/n$ theo bổ đề bắt tay. Hai đỉnh khác nhau có nhiều nhất một láng giềng chung, nên vế phải của @eq:dbc-cherries nhiều nhất là $\binom{n}{2}$. Theo @lem:dbc-convex, vế trái ít nhất là $n \binom{d}{2}$. Vậy
$$ n \cdot \frac{d (d - 1)}{2} \le \frac{n (n - 1)}{2} , \qquad \text{tức là,} \qquad d^2 - d - (n - 1) \le 0 . $$
Các nghiệm của $t^2 - t - (n - 1)$ là $\frac12 (1 \pm \sqrt{4n - 3})$, và $d$ nằm giữa chúng. Vậy $d \le \frac12 (1 + \sqrt{4n - 3})$, và $e = nd/2$ cho cận.
:::

Với $n$ lớn, cận này khoảng $\frac12 n^{3/2}$, nhỏ hơn rất nhiều so với $n^2/4$ cạnh mà một đồ thị không có tam giác có thể có. Với đồ thị Petersen, $n = 10$ cho cận $\frac{10}{4}(1 + \sqrt{37}) \approx 17.7$, và đồ thị có 15 cạnh. Các đồ thị dựng từ các điểm và các đường của các mặt phẳng hữu hạn, như mặt phẳng Fano của Mục 1, đến gần cận này với $n$ lớn. @exr:dbc-bipartite-c4 chứng minh cùng loại cận cho các đồ thị hai phía, nơi đồ thị liên thuộc của mặt phẳng Fano đạt đúng cận.

Cùng phép đếm đó hoạt động cho các mẫu khác. Nếu mỗi cặp đỉnh có nhiều nhất $s$ láng giềng chung, vế phải của @eq:dbc-cherries nhiều nhất là $s \binom{n}{2}$. @exr:dbc-imo1989 dùng điều này với $s = 2$ cho các điểm và đường tròn trong mặt phẳng. Nếu mẫu là đồ thị hai phía đầy đủ $K_{t,t}$, thì các cặp trở thành các tập gồm $t$ đỉnh, và phép đếm cho cận Kővári, Sós và Turán (@exr:dbc-kst).

::: check chk:dbc-graphs
1. Đếm các quả anh đào của đồ thị lập phương $Q_3$, đồ thị 3-chính quy trên 8 đỉnh, theo đỉnh giữa. Rồi đếm chúng theo đầu mút. Những cặp đỉnh nào có láng giềng chung, và có bao nhiêu?
2. Kiểm tra @eq:dbc-cherries cho chu trình $C_5$. Có bao nhiêu cặp đỉnh không có láng giềng chung?
3. Tính cận của @prop:dbc-no-c4 với $n = 5$, và tìm một đồ thị trên 5 đỉnh có 6 cạnh và không có chu trình độ dài 4.
:::
