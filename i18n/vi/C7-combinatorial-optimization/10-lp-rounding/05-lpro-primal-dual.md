---
title: "Phương pháp gốc-đối ngẫu"
source: content/C7-combinatorial-optimization/10-lp-rounding/05-lpro-primal-dual.md
source_hash: "d00c1e4a"
translator: agent
reviewed_by: ""
---

Phép làm tròn trong Mục 10.2 cần một nghiệm tối ưu của một bài toán quy hoạch tuyến tính. Với một đồ thị có một triệu cạnh, việc này mất nhiều thời gian. Trong mục này, ta đạt cùng tỉ số đó mà chỉ xem mỗi cạnh một lần.

## Các cạnh trả tiền

Bốn thị trấn a, b, c, d nằm trên một đường vành đai, với các con đường ab, bc, cd và ad. Một người gác có chi phí 3 ở a, 4 ở b, 2 ở c và 5 ở d. Mỗi con đường cần một người gác ở một trong hai đầu của nó. Các con đường phải tự trả tiền cho những người gác. Quy tắc là công bằng: các con đường tại một thị trấn không được trả nhiều hơn chi phí của người gác ở đó. Đây là bài toán đối ngẫu của @eq:lpro-cover-program,
$$ \max \sum_{e \in E} y_e \quad \text{với điều kiện} \quad \sum_{e \in \delta(v)} y_e \le w_v \ \text{ với mỗi đỉnh } v, \qquad y \ge 0 , $$ {#eq:lpro-cover-dual}
trong đó $\delta(v)$ là tập các cạnh tại $v$.

Ta xét lần lượt các con đường, mỗi con đường một lần. Con đường ab trả nhiều nhất có thể. Thị trấn a nhận được 3 và b nhận được 4, nên ab trả 3. Bây giờ a đã được trả đủ, và ta cử một người gác đến đó. Ở b còn thiếu 1. Con đường bc trả được $\min\{1, 2\} = 1$, và b cũng được trả đủ. Con đường cd trả $\min\{1, 5\} = 1$, và c được trả đủ. Con đường ad đã có một người gác ở a, nên nó không trả gì. Ta có các người gác ở a, b, c với chi phí $3 + 4 + 2 = 9$, và các con đường trả $3 + 1 + 1 + 0 = 5$. @fig:lpro-price cho thấy tài khoản của mỗi thị trấn.

::: figure fig:lpro-price {fig=c7-lpro-price width=0.95}
(a) Đường vành đai với số tiền mà mỗi con đường trả. (b) Mỗi cột cao bằng trọng số của thị trấn, và các phần tô là những khoản tiền do các con đường của nó trả. Các cột của a, b và c đã đầy, và các thị trấn này có một người gác.
:::

Vì sao đây là một phương án tốt? Mỗi người gác được các con đường tại thị trấn của mình trả đủ. Và mỗi con đường trả nhiều nhất hai lần, mỗi đầu một lần. Vậy chi phí nhiều nhất là $2 \cdot 5 = 10$. Mặt khác, không phương án nào rẻ hơn 5, vì các khoản tiền này là một nghiệm chấp nhận được của @eq:lpro-cover-dual. Đây là phần chính của chương trình.

```go file=examples/C7/approx/cover.go region=price
open := append([]int(nil), w...) // what is still to be paid for each vertex
for i, e := range g.Edges {
    if in[e.U] || in[e.V] {
        continue
    }
    y[i] = min(open[e.U], open[e.V])
    for _, v := range []int{e.U, e.V} {
        open[v] -= y[i]
        if open[v] == 0 {
            in[v] = true
            cover = append(cover, v)
        }
    }
}
```

::: theorem thm:lpro-vertex-cover (Phủ đỉnh có trọng số) {lean="none: phát biểu nói về một thuật toán; bài tập exr:lpro-lean-cover chứng minh tỉ số trong Lean"}
Cho $G$ là một đồ thị không có khuyên, với $n$ đỉnh, $m$ cạnh và các trọng số $w_v \ge 0$. Phương pháp trên trả về một phủ đỉnh $C$ và một nghiệm chấp nhận được $y$ của @eq:lpro-cover-dual với
$$ w(C) \le 2 \sum_{e \in E} y_e \le 2L . $$
Ở đây $L$ là giá trị của @eq:lpro-cover-program. Phương pháp cần $O(n + m)$ phép cộng, phép trừ và phép so sánh các số, và nó có tỉ số 2.
:::

::: proof
Trong đoạn chương trình, số `open[v]` luôn là $w_v - \sum_{e \in \delta(v)} y_e$. Không bước nào làm nó âm, nên $y$ chấp nhận được. Sau bước cho một cạnh $uv$, một trong hai đầu mút nằm trong $C$: hoặc nó đã ở đó từ trước, hoặc số nhỏ hơn trong hai số đã trở thành 0. Các đỉnh không bao giờ rời $C$, nên $C$ là một phủ. Một đỉnh $v$ vào $C$ khi số của nó bằng 0, và sau đó số này vẫn bằng 0. Vậy $w_v = \sum_{e \in \delta(v)} y_e$ với $v \in C$, và
$$ w(C) = \sum_{v \in C} \ \sum_{e \in \delta(v)} y_e = \sum_{e \in E} \lvert e \cap C \rvert \, y_e \le 2 \sum_{e \in E} y_e , $$
trong đó $\lvert e \cap C \rvert$ là số đầu mút của $e$ nằm trong $C$. Phần còn lại là đối ngẫu yếu (@prop:pldy-duality) và $L \le \operatorname{opt}$. Mỗi đỉnh và mỗi cạnh cần một số phép toán bị chặn bởi một hằng số.
:::

Nếu mọi trọng số bằng 1, thì các cạnh có $y_e = 1$ tạo thành một cặp ghép mà không thể thêm cạnh nào vào, và ta gặp lại phương pháp của Mục 1.6. Một thị trấn có trọng số 0 được trả đủ ngay từ đầu. Nó nhận người gác khi ta xem con đường đầu tiên của nó chưa có người gác.

## Bỏ những gì không cần thiết

Trong ví dụ, ta có các người gác ở a, b, c. Có cần b không? Các con đường ab và bc có người gác ở a và c, nên có thể bỏ b. Khi đó chi phí là 5, và đây là giá trị của nghiệm đối ngẫu. Vậy $\{a, c\}$ là một phủ rẻ nhất, và ta có chứng minh cho điều đó. Để làm bước cuối, hãy đi qua các đỉnh đã chọn theo thứ tự ngược lại và bỏ mỗi đỉnh không cần thiết. Việc này không bao giờ gây hại, và bạn nghiên cứu nó trong @exr:lpro-minimal-cover. Với phủ đỉnh, nó không cải thiện tỉ số trong trường hợp xấu nhất. Với các mạng thì có.

Mẫu chung của mục này dùng được cho nhiều bài toán. Đó là **phương pháp gốc-đối ngẫu**:

1. Bắt đầu với $y = 0$ và với tập rỗng $F$, là một tập không chấp nhận được.
2. Chừng nào $F$ chưa chấp nhận được, hãy chọn một hoặc nhiều điều kiện bị vi phạm của bài toán gốc. Tăng các biến đối ngẫu của chúng với cùng tốc độ cho đến khi một bất đẳng thức đối ngẫu nào đó trở thành đẳng thức. Đưa phần tử của bất đẳng thức này vào $F$.
3. Đi qua $F$ và bỏ những gì không cần thiết.

Điều này liên hệ thế nào với điều kiện bù (@prop:pldy-slackness)? Hai nghiệm là tối ưu nếu hai nhóm điều kiện cùng đúng. Nhóm thứ nhất nói rằng những gì ta mua đều được trả đủ, và phương pháp giữ điều này. Nhóm thứ hai nói rằng một điều kiện có biến đối ngẫu dương thì đúng với dấu bằng, và phương pháp từ bỏ điều này. Nhưng nếu mỗi điều kiện có biến đối ngẫu dương được thỏa mãn nhiều nhất $\rho$ lần, thì chi phí nhiều nhất là $\rho \sum y$, theo phép tính trong chứng minh ở trên. Vậy một chứng minh cần một phép đếm: *ta thỏa mãn các điều kiện có trả tiền bao nhiêu lần?*

## Thuật toán Dijkstra cho một hào lớn lên

Với một bài toán cổ điển, số lần này là 1, và phương pháp tìm được một nghiệm tối ưu. Ta tìm một đường đi rẻ nhất giữa hai đỉnh khác nhau $s$ và $t$ trong một đồ thị vô hướng với các chi phí $c_e \ge 0$. Với $U \subseteq V$, gọi $\delta(U)$ là tập các cạnh có đúng một đầu mút trong $U$. Mỗi đường đi từ $s$ đến $t$ có một cạnh trong $\delta(U)$, nếu $s \in U$ và $t \notin U$. Điều này cho bài toán quy hoạch
$$ \min \sum_e c_e x_e \quad \text{với điều kiện} \quad x(\delta(U)) \ge 1 \ \text{ với mọi } U \text{ có } s \in U, \ t \notin U, \qquad x \ge 0 . $$ {#eq:lpro-path-program}
Bài toán đối ngẫu có một số $y_U \ge 0$ cho mỗi tập như vậy, và với mỗi cạnh $e$, tổng các $y_U$ có $e \in \delta(U)$ nhiều nhất là $c_e$. Hãy hình dung $y_U$ là bề rộng của một cái hào quanh $U$. Một đường đi từ $s$ đến $t$ phải vượt qua mọi hào, nên nó dài ít nhất bằng tổng các bề rộng. Mục 3.3 có hình ảnh này cho các đồ thị có hướng (@thm:spst-cut-packing).

Hãy chạy phương pháp. Điều kiện bị vi phạm mà ta chọn thuộc về thành phần $U$ của $s$ trong $(V, F)$. Ta tăng $y_U$ cho đến khi một cạnh của $\delta(U)$ được trả đủ, và ta đưa cạnh này vào $F$. Ta dừng khi $t$ nằm trong thành phần đó. Ở bước cuối, ta chỉ giữ đường đi $P$ trong $F$ từ $s$ đến $t$.

::: proposition prop:lpro-dijkstra (Đường đi ngắn nhất nhờ một hào) {lean="none: phát biểu nói về một thuật toán; được các phép thử Go kiểm tra"}
Giả sử có đường đi từ $s$ đến $t$, và $c \ge 0$. Đường đi $P$ có chi phí $c(P) = \sum_U y_U$. Vậy $P$ là một đường đi rẻ nhất từ $s$ đến $t$, và $y$ là một nghiệm tối ưu của bài toán đối ngẫu. Nếu một đỉnh $v$ gia nhập thành phần này, thì nó gia nhập ở thời điểm $d(s, v)$, và các đỉnh gia nhập theo một thứ tự mà thuật toán Dijkstra có thể thăm chúng.
:::

::: proof
Mỗi cạnh mới đi ra khỏi thành phần của $s$. Vậy $F$ luôn là một cây trên $U$, và $P$ tồn tại và là duy nhất. Mọi cạnh của $F$ đều được trả đủ, do đó
$$ c(P) = \sum_{e \in P} \ \sum_{U \, : \, e \in \delta(U)} y_U = \sum_U \lvert P \cap \delta(U) \rvert \, y_U . $$
Giả sử $y_U > 0$. Khi đó $U$ là thành phần này ở một thời điểm nào đó, và các cạnh của $F$ bên trong $U$ tạo thành một cây trên $U$. Nếu $P$ có hai cạnh trở lên trong $\delta(U)$, thì nó sẽ rời $U$ rồi quay lại. Phần này của $P$ và cây trên $U$ gộp lại sẽ cho một chu trình trong $F$. Vậy $\lvert P \cap \delta(U) \rvert = 1$, và $c(P) = \sum_U y_U$. Theo đối ngẫu yếu, $P$ và $y$ đều tối ưu.

Cho đến thời điểm $v$ gia nhập, lần chạy sẽ giống hệt như vậy nếu thay $t$ bằng $v$. Vậy tổng của mọi $y_U$ ở thời điểm này, cũng chính là thời gian đã trôi qua, bằng $d(s, v)$. Một cạnh $uv$ với $u$ ở trong và $v$ ở ngoài nhận tiền từ thời điểm $d(s, u)$, nên nó được trả đủ ở thời điểm $d(s, u) + c_{uv}$. Phương pháp lấy một cạnh có số này nhỏ nhất. Đây là quy tắc của @alg:dijkstra.
:::

Trên bản đồ của chúng ta, một hào lớn lên từ A chạm tới G ở thời điểm 15. Khi đó phương pháp đã mua bảy con đường, và bước cuối giữ ba trong số đó: AC, CD và DG, với chi phí 15. Không có bước cuối thì hoàn toàn không có tỉ số nào. Hãy hình dung có nhiều ngõ cụt ngắn tại $s$: ta sẽ mua tất cả chúng.

::: check chk:lpro-primal-dual
1. Chạy phương pháp trên đường vành đai theo thứ tự cd, ad, ab, bc. Bạn được gì trước và sau bước cuối?
2. Một hình sao có tâm với trọng số 5 và các lá với các trọng số 1, 1, 2. Chạy phương pháp. So sánh với tỉ số 2.
3. Giả sử hai cạnh được trả đủ cùng một lúc trong lần chạy cho một đường đi ngắn nhất. Điều gì xảy ra nếu cả hai cạnh dẫn đến cùng một đỉnh mới?
:::
