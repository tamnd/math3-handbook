---
title: "Các giá trị một nửa"
source: content/C7-combinatorial-optimization/10-lp-rounding/02-lpro-half-integral.md
source_hash: "224b3864"
translator: agent
reviewed_by: ""
---

Một phủ đỉnh của một đồ thị là một tập đỉnh chứa một đầu mút của mỗi cạnh. Bây giờ mỗi đỉnh $v$ có một trọng số $w_v \ge 0$, là giá của một người gác ở $v$, và ta tìm một [[vertex-cover|phủ đỉnh]] có tổng trọng số nhỏ nhất. Bài toán quy hoạch tuyến tính là
$$ \min \sum_{v \in V} w_v x_v \quad \text{với điều kiện} \quad x_u + x_v \ge 1 \ \text{ với mỗi cạnh } uv, \qquad x \ge 0 . $$ {#eq:lpro-cover-program}
Trong mục này, các đồ thị không có khuyên. Điều này không làm mất gì: một đỉnh có khuyên nằm trong mọi phủ, nên ta lấy nó trước và xóa nó đi. Các cạnh song song cho cùng một bất đẳng thức hai lần, và một đỉnh không có cạnh nhận giá trị 0 hoặc không tốn gì.

## Một chu trình có năm đỉnh

Lấy chu trình có năm đỉnh và các trọng số bằng 1. Đặt $\frac12$ vào mỗi đỉnh. Mỗi cạnh có tổng 1, và giá trị là $\frac52$. Không nghiệm nào rẻ hơn: cộng các bất đẳng thức của năm cạnh, thì mỗi đỉnh được tính hai lần, nên $2 \sum x_v \ge 5$. Một phủ thật cần ba đỉnh, vì hai đỉnh chạm vào nhiều nhất bốn cạnh.

Có phải $\frac12$ là một tính chất riêng của chu trình này không? Hãy thử tìm một đồ thị mà một góc của bài toán quy hoạch có một tọa độ $\frac13$.

## Mọi góc đều nửa nguyên

::: theorem thm:lpro-half-integral (Các giá trị một nửa) {lean="none: Mathlib không có góc của các bài toán quy hoạch tuyến tính trên đồ thị; được các phép thử Go kiểm tra"}
Cho $G = (V, E)$ là một đồ thị hữu hạn không có khuyên, và $P$ là tập nghiệm của @eq:lpro-cover-program.

1. Mỗi góc của $P$ chỉ có các tọa độ thuộc $\{0, \frac12, 1\}$. Tính chất này được gọi là **tính nửa nguyên**.
2. Cho $w \ge 0$. Bài toán quy hoạch có một nghiệm tối ưu với các tọa độ thuộc $\{0, \frac12, 1\}$. Với mỗi nghiệm $x$ như vậy, tập $S = \{v : x_v \ge \frac12\}$ là một phủ đỉnh với $w(S) \le 2L$, trong đó $L$ là giá trị của bài toán quy hoạch.
:::

::: proof
*Các tọa độ lớn.* Giả sử $x \in P$ có một tọa độ $x_v > 1$. Mỗi cạnh tại $v$ có tổng lớn hơn 1, vì tọa độ kia ít nhất là 0. Vậy ta có thể cộng vào $x_v$ hoặc trừ khỏi $x_v$ một số nhỏ $\varepsilon > 0$ mà vẫn ở trong $P$. Khi đó $x$ là trung điểm của hai điểm khác của $P$, nên nó không phải là góc.

*Các tọa độ nằm giữa.* Giả sử mọi tọa độ nhiều nhất là 1, và có một tọa độ không thuộc $\{0, \frac12, 1\}$. Ta đẩy các tọa độ ra xa $\frac12$ hoặc về phía $\frac12$, tất cả cùng một lúc. Đặt $z_v = 1$ nếu $\frac12 < x_v < 1$, đặt $z_v = -1$ nếu $0 < x_v < \frac12$, và $z_v = 0$ trong các trường hợp khác. Ta khẳng định rằng $x + \varepsilon z$ và $x - \varepsilon z$ nằm trong $P$ với một $\varepsilon > 0$ nhỏ.

Một tọa độ có $z_v \ne 0$ là số dương, nên nó vẫn dương nếu $\varepsilon$ nhỏ. Một cạnh có $x_u + x_v > 1$ vẫn được thỏa mãn nếu $\varepsilon$ nhỏ. Bây giờ giả sử $x_u + x_v = 1$. Nếu một trong hai tọa độ thuộc $\{0, \frac12, 1\}$, thì tọa độ kia cũng vậy, và không có gì thay đổi. Nếu không, một tọa độ lớn hơn $\frac12$ và tọa độ kia nhỏ hơn. Khi đó $z_u + z_v = 0$, và tổng vẫn là 1. Có hữu hạn điều kiện, nên có một $\varepsilon$ dùng được cho tất cả. Vì $z \ne 0$, điểm $x$ là trung điểm của hai điểm khác của $P$, nên nó không phải là góc.

*Phần thứ hai.* Tập $P$ không rỗng, vì nó chứa vectơ có mọi tọa độ bằng 1. Nó không chứa đường thẳng nào, vì $x \ge 0$, nên nó có một góc (@prop:cvxs-pointed). Giá trị ít nhất là 0, nên bài toán quy hoạch có một giá trị nhỏ nhất hữu hạn. Các điểm tối ưu tạo thành một tập đa diện khác rỗng không chứa đường thẳng nào, và tập này có một góc $x$. Nếu $x$ là trung điểm của hai điểm của $P$, thì cả hai đều tối ưu, vì không điểm nào của $P$ rẻ hơn. Vậy $x$ cũng là một góc của $P$. Nếu $x_u + x_v \ge 1$, thì một trong hai tọa độ ít nhất là $\frac12$. Vậy $S$ là một phủ. Với $v \in S$, ta có $1 \le 2 x_v$, do đó $w(S) \le \sum_{v \in S} 2 w_v x_v \le 2 L$.
:::

Tập $S$ chỉ cần một nghiệm tối ưu, không cần một góc. Với mọi $x$ tối ưu, hai câu cuối đều đúng. Một bài toán quy hoạch tuyến tính cỡ này giải được trong thời gian đa thức bằng phương pháp ellipsoid (Mục 2.8), và trong thực tế bằng phương pháp đơn hình. Vậy ta có một thuật toán với tỉ số 2 cho mọi trọng số (@def:gopt-ratio). Trong Mục 1.6, các cặp người gác chỉ có tỉ số này khi các trọng số bằng nhau.

Với chu trình có năm đỉnh, $S$ gồm cả năm đỉnh, và $5 = 2L$. Với đồ thị đầy đủ $K_n$, bài toán quy hoạch có giá trị $\frac n2$, và mỗi phủ cần $n - 1$ đỉnh (@exr:lpro-complete). Vậy $\operatorname{opt} / L$ tiến gần đến 2, và không chứng minh nào so sánh với $L$ cho được một tỉ số nhỏ hơn.

## Các giá trị 1 và 0 được giữ nguyên

Các tọa độ 1 và 0 của một nghiệm nửa nguyên không chỉ là một gợi ý. Trong @fig:lpro-halves, đỉnh s có giá trị 1, các đỉnh kề p và q của nó có giá trị 0, và chu trình a, b, c, d, e có giá trị $\frac12$ ở mọi đỉnh. Giá trị của bài toán quy hoạch là $\frac72$. Một phủ nhỏ nhất gồm s và ba đỉnh của chu trình. Nó chứa đỉnh có giá trị 1, và nó không chứa các đỉnh có giá trị 0. Luôn có thể làm như vậy.

::: figure fig:lpro-halves {fig=c7-lpro-halves width=0.95}
(a) Một nghiệm tối ưu của bài toán quy hoạch phủ đỉnh với các trọng số bằng 1. Đỉnh s tô kín có giá trị 1, các đỉnh tô một nửa có giá trị $\frac12$, và các đỉnh rỗng p và q có giá trị 0. (b) Phần còn lại khi đã bỏ s, p và q, cùng với một phủ nhỏ nhất.
:::

::: theorem thm:lpro-nemhauser-trotter (Nemhauser và Trotter) {lean="none: Mathlib không có bài toán quy hoạch tuyến tính trên đồ thị; được các phép thử Go kiểm tra"}
Cho $w \ge 0$, và $x$ là một nghiệm tối ưu của @eq:lpro-cover-program với các tọa độ thuộc $\{0, \frac12, 1\}$. Gọi $V_0$, $V_{1/2}$, $V_1$ là các tập đỉnh có các tọa độ này.

1. Có một phủ đỉnh có trọng số nhỏ nhất chứa toàn bộ $V_1$ và không chứa đỉnh nào của $V_0$.
2. Gọi $H$ là đồ thị trên $V_{1/2}$ với mọi cạnh của $G$ nằm trong tập này. Nếu $D$ là một phủ đỉnh rẻ nhất của $H$, thì $V_1 \cup D$ là một phủ đỉnh rẻ nhất của $G$. Nếu mọi trọng số bằng 1, thì $H$ có nhiều nhất $2 \operatorname{opt}(H)$ đỉnh, trong đó $\operatorname{opt}(H)$ là số đỉnh của $D$.
:::

::: proof
*Phần 1.* Gọi $C$ là một phủ đỉnh rẻ nhất của $G$, và đặt $C' = (C \setminus V_0) \cup V_1$. Trước hết ta chứng minh rằng $C'$ là một phủ. Nếu một cạnh có một đầu mút trong $V_0$, thì đầu mút kia có giá trị 1, nên nó thuộc $V_1 \subseteq C'$. Nếu một cạnh không có đầu mút nào trong $V_0$, thì đầu mút nằm trong $C$ vẫn còn trong $C'$.

Bây giờ ta so sánh các trọng số. Gọi $A = C \cap V_0$ là tập các đỉnh đã đi ra, và $B = V_1 \setminus C$ là tập các đỉnh đã đi vào. Ta phải chứng minh rằng $w(B) \le w(A)$. Hãy thay đổi nghiệm của bài toán quy hoạch: gọi $x'$ là $x$ sau khi cộng $\frac12$ trên $A$ và trừ $\frac12$ trên $B$. Vậy trên $A$ và trên $B$, giá trị của $x'$ là $\frac12$. $x'$ có chấp nhận được không? Chỉ một cạnh $uv$ với $u \in B$ mới có thể vi phạm điều kiện. Vì $u \notin C$, đầu mút kia $v$ thuộc $C$. Nếu $v \in V_0$, thì $v \in A$ và $x'_v = \frac12$. Nếu $v \in V_{1/2}$, thì cũng có $x'_v = \frac12$. Nếu $v \in V_1$, thì $v \notin B$ và $x'_v = 1$. Vậy $x'_u + x'_v \ge 1$. Vì $x$ tối ưu, $0 \le wx' - wx = \frac12 w(A) - \frac12 w(B)$. Vậy $w(C') = w(C) - w(A) + w(B) \le w(C)$, và $C'$ là một phủ rẻ nhất.

*Phần 2.* Một đỉnh của $V_{1/2}$ không kề đỉnh nào trong $V_0$, vì $\frac12 + 0 < 1$. Vậy mỗi cạnh của $G$ có một đầu mút trong $V_1$, hoặc nó là một cạnh của $H$, và $V_1 \cup D$ là một phủ. Phủ $C'$ của phần 1 gồm $V_1$ và một phủ của $H$. Do đó $w(V_1 \cup D) \le w(C')$.

Bây giờ giả sử các trọng số bằng 1. Nếu bài toán quy hoạch của $H$ có một nghiệm $z$ với giá trị dưới $\frac12 \lvert V_{1/2} \rvert$, thì ta có thể đặt $z$ vào $x$ trên $V_{1/2}$. Các cạnh giữa $V_{1/2}$ và $V_1$ vẫn được thỏa mãn, và nghiệm mới rẻ hơn $x$. Điều này không thể xảy ra. Vậy bài toán quy hoạch của $H$ có giá trị $\frac12 \lvert V_{1/2} \rvert$, và số này nhiều nhất là $\operatorname{opt}(H)$.
:::

Vậy ta có thể lấy $V_1$, bỏ $V_0$, và làm việc trên $H$. Phần có các giá trị một nửa là phần lõi khó của bài toán. Trong phần thứ hai với các trọng số bằng 1, một lõi lớn cho ta biết rằng mọi phủ đều lớn. Nếu ta hỏi có phủ nào với nhiều nhất $k$ đỉnh không, thì $H$ có nhiều nhất $2(k - \lvert V_1 \rvert)$ đỉnh, hoặc câu trả lời là không. Sau bước này, cỡ của $G$ không còn quan trọng. Với các trọng số tổng quát, cận cho số đỉnh không còn đúng, vì $H$ có thể chứa nhiều đỉnh có trọng số 0.

::: pitfall pit:lpro-three (Giá trị một nửa là điều đặc biệt)
Định lý sai với các bất đẳng thức có ba ẩn. Nếu một hàng có dạng $x_u + x_v + x_w \ge 1$, thì các giá trị một phần ba có thể xuất hiện, như trong Mục 10.1. Các giá trị một nửa có được là nhờ mỗi cạnh có hai đầu mút.
:::

::: check chk:lpro-half-integral
1. Cho một nghiệm tối ưu nửa nguyên và tập $S$ của một đường đi có ba đỉnh với các trọng số bằng 1.
2. Một hình sao có tâm với trọng số 5 và ba lá với các trọng số 1, 1, 2. Tìm giá trị $L$ và một phủ rẻ nhất.
3. Tam giác có các trọng số 1, 1, 5. Tìm $L$ và $S$. $S$ cách phủ tốt nhất bao xa?
:::
