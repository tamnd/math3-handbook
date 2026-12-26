---
title: "Suy biến và hiện tượng xoay vòng"
source: content/C4-optimization/05-linear-programming/04-lpsx-degeneracy.md
source_hash: "9620680d"
translator: agent
reviewed_by: ""
---

@thm:lpsx-simplex-finite đã giả sử mọi biến cơ sở đều dương. Nhiều bài toán thực tế vi phạm giả thiết này, và khi đó một phép xoay có thể đổi cơ sở mà không dời điểm. Mục này cho thấy khi đó phương pháp có thể quay lại một cơ sở nó đã đi qua, và đưa ra một quy tắc xoay ngăn điều đó.

## Đỉnh suy biến

::: definition def:lpsx-degenerate (Nghiệm cơ sở chấp nhận được suy biến)
Một nghiệm cơ sở chấp nhận được $x$ của cơ sở $B$ là một **nghiệm cơ sở chấp nhận được suy biến** nếu $x_{B(i)} = 0$ với một $i$ nào đó, tức là nếu $x$ có ít hơn $m$ thành phần dương.
:::

::: lean def:lpsx-degenerate
:::

Tại một $x$ suy biến, có nhiều hơn $n - m$ ràng buộc $x_j \ge 0$ là tích cực. Khi đó nhiều cơ sở có thể ứng với cùng một điểm: bất kỳ $m$ cột độc lập nào chứa các cột của các thành phần dương đều cho một cơ sở có nghiệm cơ sở là $x$. Về mặt hình học, có nhiều siêu phẳng đi qua đỉnh hơn số mà số chiều của nó cần. @fig:lpsx-degenerate minh họa điều này trong mặt phẳng và trong không gian.

::: figure fig:lpsx-degenerate {fig=c4-lpsx-degenerate width=0.95}
Các đỉnh suy biến. (a) Hình vuông đơn vị với ràng buộc thêm $x + y \le 2$. Ba đường thẳng đi qua góc $(1, 1)$, và hai đường bất kỳ trong số đó xác định góc này. (b) Một hình chóp đáy vuông với đỉnh chóp $(\frac12, \frac12, 1)$. Bốn mặt phẳng đi qua đỉnh chóp, và ba mặt phẳng bất kỳ trong số đó xác định nó. Ở dạng chuẩn, mỗi tập ràng buộc tích cực xác định đỉnh cho một cơ sở, nên nhiều cơ sở ứng với cùng một đỉnh.
:::

Tại một cơ sở suy biến, phép thử tỉ số có thể cho $\theta^* = 0$: nếu $x_{B(i)} = 0$ và $d_i > 0$, thì $x_s$ không thể tăng chút nào. Khi đó phép xoay là một phép xoay suy biến. Nó đổi cơ sở, nhưng theo @prop:lpsx-ratio-test điểm và chi phí giữ nguyên. Nói chung một phép xoay suy biến không phải là lãng phí, vì cơ sở kế tiếp có thể cho phép một bước dương. Nhưng một chuỗi các phép xoay suy biến cũng có thể quay lại một cơ sở mà nó đã đi qua. Khi đó một quy tắc xoay tất định lặp lại cùng các phép xoay mãi mãi. Đây là **hiện tượng xoay vòng**.

## Ví dụ của Beale

E. Beale đã tìm ra một bài toán với $7$ biến và $3$ phương trình mà trên đó quy tắc Dantzig xoay vòng [@beale1955]. Ta dùng dạng của [@bertsimas1997]:
$$ \begin{aligned} \text{cực tiểu hóa } \ & -\tfrac34 x_4 + 20 x_5 - \tfrac12 x_6 + 6 x_7 \\ \text{với ràng buộc } \ & x_1 + \tfrac14 x_4 - 8 x_5 - x_6 + 9 x_7 = 0 , \\ & x_2 + \tfrac12 x_4 - 12 x_5 - \tfrac12 x_6 + 3 x_7 = 0 , \\ & x_3 + x_6 = 1 , \qquad x \ge 0 . \end{aligned} $$ {#eq:lpsx-beale}
Cơ sở $x_1, x_2, x_3$ có nghiệm cơ sở chấp nhận được $x = (0, 0, 1, 0, 0, 0, 0)$. Nó suy biến, vì $x_1 = x_2 = 0$.

::: proposition prop:lpsx-beale-cycles (Ví dụ của Beale xoay vòng) {lean="none: khẳng định nói về một lần chạy của phương pháp đơn hình, phương pháp chưa có phiên bản Lean trong Mathlib"}
Chạy @alg:lpsx-tableau trên @eq:lpsx-beale từ cơ sở $x_1, x_2, x_3$, với quy tắc Dantzig cho biến vào và chỉ số nhỏ nhất khi có hòa trong phép thử tỉ số. Khi đó sáu phép xoay

| Phép xoay | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Vào | $x_4$ | $x_5$ | $x_6$ | $x_7$ | $x_1$ | $x_2$ |
| Ra | $x_1$ | $x_2$ | $x_4$ | $x_5$ | $x_6$ | $x_7$ |

đều suy biến, và chúng đưa cơ sở trở về $x_1, x_2, x_3$. Vậy phương pháp xoay vòng.
:::

::: proof
Mỗi bước là một phép tính trên bảng đơn hình. Ban đầu các chi phí rút gọn chính là các chi phí, vì $c_B = 0$. Chi phí âm nhất là $-\frac34$, nên $x_4$ vào cơ sở. Cột của nó có các phần tử $\frac14$ và $\frac12$ ở các hàng của $x_1$ và $x_2$, cả hai có tỉ số $0$, và phần hòa thuộc về $x_1$. Năm phép xoay còn lại được tìm theo cùng cách. Trong mỗi phép xoay, biến ra khỏi cơ sở có giá trị $0$, nên $\theta^* = 0$, và điểm vẫn ở $x$. Phép kiểm `TestBeale` của gói kiểm tra cả sáu bảng đơn hình bằng số học chính xác.
:::

Chi phí không bao giờ rời khỏi $0$, trong khi giá trị tối ưu là $-\frac54$, tại điểm $(\frac34, 0, 0, 1, 0, 1, 0)$. Điểm $x$ không tối ưu, nhưng phương pháp vẫn không bao giờ rời khỏi nó.

## Quy tắc Bland

::: definition def:lpsx-bland (Quy tắc Bland)
**Quy tắc Bland** chọn biến vào $x_s$ có chỉ số $s$ nhỏ nhất trong số các biến có $\bar c_s < 0$. Trong phép thử tỉ số, trong số các hàng đạt cực tiểu, nó chọn hàng có biến cơ sở mang chỉ số nhỏ nhất.
:::

::: lean def:lpsx-bland
:::

Quy tắc này là của R. Bland [@bland1977]. Đó là quy tắc của các bước 2 và 4 của @alg:lpsx-tableau với chỉ số nhỏ nhất ở cả hai chỗ. Trên ví dụ của Beale, nó thực hiện ba phép xoay đầu giống quy tắc Dantzig. Tại cơ sở thứ tư, nó đưa $x_1$ vào, trong khi quy tắc Dantzig đưa $x_7$ vào, và nó kết thúc sau sáu phép xoay tại điểm tối ưu.

::: theorem thm:lpsx-bland (Quy tắc Bland không xoay vòng) {lean="none: khẳng định nói về các lần chạy của phương pháp đơn hình, phương pháp chưa có phiên bản Lean trong Mathlib"}
Với quy tắc Bland, @alg:lpsx-tableau không bao giờ đi qua một cơ sở hai lần. Vậy nó dừng sau nhiều nhất $\binom{n}{m}$ phép xoay, với một nghiệm cơ sở chấp nhận được tối ưu hoặc với một chứng minh rằng $p^* = -\infty$.
:::

Chứng minh có ba bước. Thứ nhất, một vòng lặp ở yên tại một điểm, và các biến vào hoặc ra khỏi cơ sở trong vòng bằng $0$ tại đó. Thứ hai, lấy chỉ số lớn nhất $q$ của một biến như vậy, và so sánh cơ sở nơi $q$ ra với cơ sở nơi $q$ vào. Một hướng của cơ sở thứ nhất và các chi phí rút gọn của cơ sở thứ hai cho một tổng có dấu đã biết. Thứ ba, dấu này buộc phải có một chỉ số nhỏ hơn hòa với $q$ trong phép thử tỉ số, và quy tắc Bland lẽ ra đã chọn chỉ số đó.

::: proof
Giả sử phương pháp đi qua một cơ sở hai lần. Vì quy tắc là tất định, các cơ sở giữa hai lần đi qua tạo thành một vòng $B^0, B^1, \dots, B^k = B^0$. Chi phí không bao giờ tăng và quay về giá trị ban đầu, nên mọi phép xoay của vòng có $\theta^* = 0$, và mọi cơ sở của vòng có cùng nghiệm cơ sở $x$. Gọi một biến là bất định nếu nó vào cơ sở tại một phép xoay nào đó của vòng. Mỗi biến bất định là phi cơ sở tại một cơ sở nào đó của vòng, nên $x_j = 0$ với mọi $j$ bất định. Gọi $q$ là chỉ số bất định lớn nhất.

Biến $x_q$ vào cơ sở tại một phép xoay nào đó của vòng, và vòng quay lại cơ sở ngay trước phép xoay đó, nơi $x_q$ là phi cơ sở. Vậy $x_q$ cũng ra khỏi cơ sở tại một phép xoay nào đó. Gọi $B$ là một cơ sở của vòng tại đó $x_q$ ra, và gọi $x_s$ là biến vào tại đó. Khi đó $s$ bất định và $s \ne q$, nên $s < q$. Gọi $B'$ là một cơ sở của vòng tại đó $x_q$ vào, với các chi phí rút gọn $\bar c'$. Vì quy tắc Bland đã chọn $q$ tại $B'$,
$$ \bar c'_q < 0 \quad \text{và} \quad \bar c'_j \ge 0 \ \text{với mọi } j < q . $$ {#eq:lpsx-bland-choice}

Đặt $d = A_B^{-1} A_s$, và định nghĩa $z \in \mathbb{R}^n$ bởi $z_s = 1$, $z_{B(i)} = -d_i$, và $z_j = 0$ với các $j$ còn lại. Khi đó $Az = A_s - A_B d = 0$. Với mọi vectơ $y$, $\langle c - A^{\mathsf T} y, z \rangle = \langle c, z \rangle$. Với các nhân tử của $B$, điều này cho $\langle c, z \rangle = \bar c_s$, vì các chi phí rút gọn của $B$ bằng $0$ trên $B$. Với các nhân tử của $B'$, nó cho
$$ \sum_{j} \bar c'_j z_j = \bar c_s < 0 . $$ {#eq:lpsx-bland-sum}

Xét các số hạng của @eq:lpsx-bland-sum. Với $j = s$, số hạng là $\bar c'_s \ge 0$, theo @eq:lpsx-bland-choice và $s < q$. Với $j = q$, giả sử $x_q$ nằm ở hàng $r$ của $B$. Vì $q$ ra tại $B$, $d_r > 0$, nên $z_q = -d_r < 0$ và số hạng $\bar c'_q z_q$ dương. Vậy có một số hạng khác âm: tồn tại $j \ne s, q$ với $\bar c'_j z_j < 0$. Vì $z_j \ne 0$, $j$ là biến cơ sở tại $B$. Vì $\bar c'_j \ne 0$, $j$ là phi cơ sở tại $B'$. Vậy $x_j$ ra khỏi cơ sở tại một phép xoay nào đó giữa $B$ và $B'$. Vì vòng quay lại $B$, $x_j$ lại vào cơ sở tại một phép xoay sau đó. Vậy $j$ bất định và $j < q$. Theo @eq:lpsx-bland-choice $\bar c'_j \ge 0$, nên $\bar c'_j > 0$ và $z_j < 0$. Ở hàng $i$ của $x_j$ tại $B$, điều này có nghĩa là $d_i > 0$. Vì $j$ bất định, $x_j = 0$, và tỉ số của hàng $i$ là $0 = \theta^*$. Vậy các hàng của $x_j$ và $x_q$ hòa nhau trong phép thử tỉ số tại $B$, và quy tắc Bland chọn chỉ số nhỏ hơn, tức là $j$, chứ không phải $q$. Mâu thuẫn này cho thấy không có cơ sở nào được đi qua hai lần.

Có nhiều nhất $\binom{n}{m}$ cơ sở. Vậy phương pháp dừng sau nhiều nhất $\binom{n}{m}$ phép xoay, ở bước 1 hoặc bước 3 của @alg:lpsx-tableau.
:::

Quy tắc Bland trả giá cho sự an toàn của nó bằng tốc độ. Nó bỏ qua độ lớn của các chi phí rút gọn, và trên hầu hết các bài toán nó cần nhiều phép xoay hơn quy tắc Dantzig, như @sec:lpsx-applications cho thấy. Hai cách thoát khác có từ trước. Quy tắc từ điển của Dantzig, Orden và Wolfe phá thế hòa của phép thử tỉ số bằng các hàng của $A_B^{-1}$, mỗi hàng chia cho $d_i$ của nó và so sánh từng phần tử. Điều này có tác dụng như một nhiễu loạn của $b$ bởi $(\varepsilon, \varepsilon^2, \dots, \varepsilon^m)$ với một $\varepsilon > 0$ rất nhỏ [@dantzig1963]. Nó cũng không bao giờ xoay vòng và để tự do việc chọn biến vào. Dù sao các chương trình dùng số dấu phẩy động cũng không kiểm tra một số $0$ chính xác: chúng làm nhiễu $b$ bởi các lượng ngẫu nhiên nhỏ, và khi đó hiện tượng xoay vòng hiếm gặp trong thực tế. Nhưng các chuỗi dài phép xoay suy biến, gọi là sự trì trệ, thường gặp trên các bài toán lớn.

::: check chk:lpsx-degeneracy
Viết hình vuông của @fig:lpsx-degenerate (a) ở dạng chuẩn với các biến bù $s_1$, $s_2$, $s_3$ của $x \le 1$, $y \le 1$ và $x + y \le 2$. Liệt kê các cơ sở ứng với góc $(1, 1)$, và chứng tỏ rằng mỗi cơ sở đều suy biến.
:::
