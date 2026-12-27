---
title: "Những cây cùng lớn lên"
source: content/C7-combinatorial-optimization/10-lp-rounding/06-lpro-steiner.md
source_hash: "34fca5ac"
translator: agent
reviewed_by: ""
---

Hai công ty đặt cáp trên bản đồ của chúng ta. Công ty thứ nhất có văn phòng ở A và G, công ty thứ hai ở C và F. Cáp chạy dọc theo các con đường, và một con đường có chi phí bằng độ dài của nó. Các công ty khác nhau có thể dùng chung một con đường. Ta mở những con đường nào? Đường ngắn nhất từ A đến G có độ dài 15, và con đường CF có độ dài 5. Gộp lại là 20. Nhưng có một phương án tốt hơn: các con đường AC, CF và FG có chi phí $6 + 5 + 6 = 17$, và cả hai công ty đều được nối.

::: definition def:lpro-steiner-forest (Rừng Steiner) {lean="none: Mathlib không có các bài toán thiết kế mạng"}
Cho $G = (V, E)$ là một đồ thị với các chi phí $c_e \ge 0$, và cho $(s_1, t_1), \dots, (s_r, t_r)$ là các cặp đỉnh. *Bài toán rừng Steiner* yêu cầu tìm một tập $F \subseteq E$ có chi phí nhỏ nhất sao cho với mỗi $i$, các đỉnh $s_i$ và $t_i$ nằm trong cùng một thành phần của $(V, F)$. Một tập $F$ có tính chất này và không có chu trình là một **rừng Steiner** cho các cặp đó. Ta gọi các đỉnh trong những cặp có $s_i \ne t_i$ là các *đỉnh bắt buộc*, và $k$ là số các đỉnh bắt buộc khác nhau.

Với một tập đỉnh $R \subseteq V$, một **cây Steiner** là một cây trong $G$ chứa mọi đỉnh của $R$. Việc tìm một cây rẻ nhất là trường hợp riêng với các cặp $(r, v)$, trong đó $r$ là một đỉnh cố định của $R$ và $v$ đi qua các đỉnh còn lại của $R$.
:::

Không chi phí nào âm. Vậy nếu ta bỏ một cạnh của một chu trình, thì nghiệm không kém đi, và có một nghiệm rẻ nhất là một rừng. Các đỉnh ở ngoài $R$ có thể giúp ích: trong một hình sao, mọi lá được nối với nhau qua tâm (@exr:lpro-steiner-cheaper). Với $R = V$, cây Steiner là một cây khung và dễ tìm. Với hai đỉnh, đó là một đường đi ngắn nhất. Nói chung bài toán là NP-khó, ngay cả với cây Steiner.

## Nhiều hào

Một tập $U \subseteq V$ *tách* một cặp nếu nó chứa đúng một trong hai đỉnh $s_i$ và $t_i$. Khi đó mỗi nghiệm có một cạnh trong $\delta(U)$. Bài toán quy hoạch và bài toán đối ngẫu của nó là
$$ \min \sum_e c_e x_e \quad \text{với điều kiện} \quad x(\delta(U)) \ge 1 \ \text{ với mọi } U \text{ tách một cặp}, \qquad x \ge 0 ; $$ {#eq:lpro-forest-program}
$$ \max \sum_U y_U \quad \text{với điều kiện} \quad \sum_{U \, : \, e \in \delta(U)} y_U \le c_e \ \text{ với mỗi cạnh } e, \qquad y \ge 0 , $$ {#eq:lpro-forest-dual}
trong đó $U$ đi qua các tập tách một cặp. Có thể có nhiều tập như vậy theo hàm mũ, nhưng ta sẽ chỉ dùng một vài tập.

Với một đường đi ngắn nhất, một hào là đủ. Bây giờ ta cho một hào lớn lên quanh mỗi thành phần còn cần được nối, tất cả với cùng tốc độ.

::: algorithm alg:lpro-steiner-forest (Rừng Steiner với các hào lớn lên)
**Đầu vào.** Một đồ thị với các chi phí $c \ge 0$, và các cặp đỉnh, mỗi cặp được nối trong đồ thị.

**Đầu ra.** Một rừng Steiner $F'$, và một nghiệm chấp nhận được $y$ của @eq:lpro-forest-dual.

1. Bắt đầu với $F = \emptyset$ và $y = 0$.
2. Gọi một thành phần $U$ của $(V, F)$ là *hoạt động* nếu nó tách một cặp. Nếu không có thành phần nào hoạt động, hãy sang bước 4.
3. Tăng $y_U$ cho mọi thành phần hoạt động $U$ với cùng tốc độ, cho đến khi một cạnh $e$ nào đó giữa hai thành phần khác nhau được trả đủ: $\sum_{U : e \in \delta(U)} y_U = c_e$. Đưa một cạnh này vào $F$, kể cả khi nhiều cạnh được trả đủ cùng một lúc. Quay về bước 2.
4. Với mỗi cặp, lấy đường đi trong $F$ giữa hai đỉnh của nó. Gọi $F'$ là tập mọi cạnh trên các đường đi này. Trả về $F'$ và $y$.
:::

Một cạnh giữa hai thành phần hoạt động được trả từ cả hai phía, nên nó nhận tiền với tốc độ 2. Một cạnh giữa một thành phần hoạt động và một thành phần không hoạt động có tốc độ 1. Sự kiện tiếp theo đến sau khoảng thời gian là số nhỏ nhất trong các thương: số tiền $e$ còn thiếu, chia cho tốc độ của $e$. Đây là một vòng của chương trình. Biến `comp` chứa thành phần của mỗi đỉnh, `on` bằng 1 với các thành phần hoạt động, và `open` chứa phần còn phải trả của mỗi chi phí.

```go file=examples/C7/approx/moats.go region=wait
next, wait := -1, new(big.Rat) // the first edge that will be paid, and the time until then
for i, e := range g.Edges {
    u, v := comp[e.U], comp[e.V]
    if speed := on[u] + on[v]; u != v && speed > 0 {
        if t := new(big.Rat).Quo(open[i], rat(speed)); next < 0 || t.Cmp(wait) < 0 {
            next, wait = i, t
        }
    }
}
if next < 0 {
    return r, ErrApart
}
for i, e := range g.Edges {
    if u, v := comp[e.U], comp[e.V]; u != v {
        open[i].Sub(open[i], new(big.Rat).Mul(wait, rat(on[u]+on[v])))
    }
}
```

::: example ex:lpro-map-forest (Hai công ty trên bản đồ)
Lúc đầu, A, C, F và G hoạt động (@fig:lpro-moats). Con đường CF có độ dài 5 và nhận tiền từ cả hai phía, nên nó được trả đủ ở thời điểm $\frac52$. Bây giờ thành phần $\{C, F\}$ chứa cả hai văn phòng của công ty thứ hai và không tách gì cả. Nó dừng lại. Chỉ còn A và G lớn lên. Con đường AC đã nhận $\frac52$ từ C, và nó cần $\frac72$ từ A. Con đường FG đã nhận $\frac52$ từ F, và nó cần $\frac72$ từ G. Cả hai được trả đủ ở thời điểm $\frac72$. Chương trình lấy AC. Con đường FG vẫn nằm giữa hai thành phần, và nó theo sau với thời gian chờ là 0. Bây giờ không thành phần nào hoạt động.

Nghiệm đối ngẫu là $y_{\{A\}} = y_{\{G\}} = \frac72$ và $y_{\{C\}} = y_{\{F\}} = \frac52$, với tổng 12. Cả ba con đường đều cần, nên bước cuối không bỏ gì, và chi phí là 17. Định lý dưới đây cho $17 \le 1.5 \cdot 12 = 18$. Một phép tìm kiếm trên mọi tập con đường cho thấy 17 là giá trị tối ưu.
:::

::: figure fig:lpro-moats {fig=c7-lpro-moats width=0.98}
Các hào cho hai cặp A, G và C, F ở ba thời điểm. Phần dày có màu của một con đường là phần đã được trả. Các thị trấn được tô nằm trong các thành phần hoạt động. (a) Ở thời điểm $\frac32$, bốn hào đang lớn lên. (b) Ở thời điểm $\frac52$, con đường CF được trả đủ, và C và F dừng lại. (c) Ở thời điểm $\frac72$, các con đường AC và FG được trả đủ.
:::

Trong lần chạy này, bước cuối không có việc gì để làm. Đó là một sự tình cờ. Hãy lấy riêng cặp A, G. Hai hào lớn lên, và trên đường đi chúng mua cả những con đường khác: DG ở thời điểm 4, AB và AH ở 5, AC và FG ở 6, và CD ở $\frac{15}{2}$. Chúng có chi phí 31. Đường đi trong $F$ từ A đến G có các con đường AC, CD và DG. Bước cuối giữ ba con đường này và bỏ đi những con đường có tổng chi phí 16. Nghiệm đối ngẫu có giá trị 15, nên đường đi này là một đường đi ngắn nhất.

## Hai cạnh cho mỗi hào

Tỉ số đến từ đâu? Theo phép đếm của mục trước, ta cần biết $F'$ vượt qua các hào bao nhiêu lần. Một hào có thể bị vượt qua nhiều lần: hãy nghĩ đến một hình sao có tâm là một đỉnh bắt buộc. Nhưng ở mỗi thời điểm có nhiều hào, và số lần vượt qua *trung bình* nhỏ hơn 2. Lý do là trong một cây, tính trung bình, mỗi đỉnh có ít hơn hai đầu mút của các cạnh.

::: lemma lem:lpro-degrees (Các cạnh tại các thành phần hoạt động) {lean="none: một bước trong chứng minh của định lý"}
Xét một thời điểm bất kỳ của @alg:lpro-steiner-forest mà tập $\mathcal{A}$ các thành phần hoạt động khác rỗng. Khi đó
$$ \sum_{U \in \mathcal{A}} \lvert \delta(U) \cap F' \rvert \le 2 \lvert \mathcal{A} \rvert - 2 . $$
:::

::: proof
Gọi $F_0$ là tập $F$ ở thời điểm này. Co mỗi thành phần của $(V, F_0)$ lại thành một đỉnh, và giữ các cạnh của $F'$ giữa các thành phần khác nhau. Gọi đồ thị này là $H$. Số $\lvert \delta(U) \cap F' \rvert$ là bậc của $U$ trong $H$. Một chu trình trong $H$ sẽ cho một chu trình trong tập $F$ ở lúc kết thúc, vì mỗi thành phần được các cạnh của $F_0 \subseteq F$ nối liền. Nhưng $F$ là một rừng, nên $H$ là một rừng.

*Không có lá không hoạt động.* Giả sử $U$ có bậc 1 trong $H$, và gọi $e$ là cạnh thuộc $F'$ của nó. Theo bước 4, cạnh $e$ nằm trên đường đi trong $F$ giữa $s_i$ và $t_i$ với một $i$ nào đó. Mọi cạnh của đường đi này đều thuộc $F'$. Vậy đường đi này chỉ vượt qua ranh giới của $U$ một lần, ở $e$. Do đó $U$ chứa đúng một trong hai đỉnh $s_i$ và $t_i$, và $U$ hoạt động. Vậy một thành phần không hoạt động có bậc 0 hoặc có bậc ít nhất là 2.

*Phép đếm.* Xóa khỏi $H$ các thành phần không hoạt động có bậc 0. Gọi $N \ge 1$ là số đỉnh còn lại. Một rừng có $N$ đỉnh thì có nhiều nhất $N - 1$ cạnh (@prop:tree-forest-edges), nên tổng của mọi bậc nhiều nhất là $2N - 2$. Mỗi thành phần trong $N - \lvert \mathcal{A} \rvert$ thành phần không hoạt động có bậc ít nhất là 2. Vậy các thành phần hoạt động còn nhiều nhất $2N - 2 - 2(N - \lvert \mathcal{A} \rvert) = 2 \lvert \mathcal{A} \rvert - 2$.
:::

@fig:lpro-degrees cho thấy một đồ thị $H$ như vậy. Thuật toán cần bước cuối vì không thành phần không hoạt động nào được phép là một lá (@exr:lpro-deletion).

::: figure fig:lpro-degrees {fig=c7-lpro-degrees width=0.8}
Một đồ thị $H$ trong chứng minh. Các hình tròn tô là các thành phần hoạt động, và các hình vuông rỗng là các thành phần không hoạt động. Các số là các bậc. Năm thành phần hoạt động có tổng các bậc là $8 = 2 \cdot 5 - 2$, và mỗi thành phần không hoạt động có bậc 2.
:::

::: theorem thm:lpro-steiner-forest (Agrawal, Klein và Ravi; Goemans và Williamson) {lean="none: phát biểu nói về một thuật toán; được các phép thử Go kiểm tra"}
Cho $c \ge 0$, giả sử mỗi cặp được nối trong $G$, và gọi $k \ge 2$ là số các đỉnh bắt buộc khác nhau. Khi đó @alg:lpro-steiner-forest dừng sau nhiều nhất $n - 1$ vòng với một rừng Steiner $F'$ và một nghiệm chấp nhận được $y$ của @eq:lpro-forest-dual, và
$$ c(F') \le \Bigl( 2 - \frac2k \Bigr) \sum_U y_U \le \Bigl( 2 - \frac2k \Bigr) L \le \Bigl( 2 - \frac2k \Bigr) \operatorname{opt} , $$
trong đó $L$ là giá trị của @eq:lpro-forest-program. Với $n$ đỉnh, $m$ cạnh và $r$ cặp, $O(n(n + m + r))$ phép toán là đủ.
:::

::: proof
*Thuật toán dừng.* Giả sử $U$ hoạt động và tách cặp $(s_i, t_i)$. Hai đỉnh này được nối trong $G$, nên $\delta(U)$ có một cạnh. Số tiền của cạnh này tăng, nên sau một thời gian hữu hạn, một cạnh nào đó giữa hai thành phần được trả đủ. Mỗi vòng nối hai thành phần bằng một cạnh. Vậy $F$ luôn là một rừng, và có nhiều nhất $n - 1$ vòng. Trong một vòng, ta đi qua mọi đỉnh, mọi cạnh và mọi cặp một lần. Ở bước 4, mỗi đường đi trong $r$ đường đi cần $O(n)$ bước.

*Các nghiệm.* Số tiền của một cạnh chỉ tăng khi hai đầu mút của nó nằm trong hai thành phần khác nhau. Khi cạnh được trả đủ, thời gian dừng lại cho đến khi cạnh này nằm trong $F$ hoặc hai đầu mút của nó được nối theo một cách khác. Sau đó không hào nào vượt qua cạnh này nữa. Vậy $y$ chấp nhận được. Lúc kết thúc, không thành phần nào tách một cặp. Vậy với mỗi cặp, $F$ có một đường đi giữa hai đỉnh của nó, và đường đi này là duy nhất vì $F$ là một rừng. Tập $F'$ chứa mọi đường đi này.

*Chi phí.* Mỗi cạnh của $F'$ được trả đủ, do đó
$$ c(F') = \sum_{e \in F'} \ \sum_{U \, : \, e \in \delta(U)} y_U = \sum_U \lvert \delta(U) \cap F' \rvert \, y_U . $$
Cả tổng này và $\sum_U y_U$ đều tăng theo thời gian. Trong một khoảng thời gian ngắn $\tau$ không có sự kiện nào, tổng thứ nhất tăng thêm $\tau \sum_{U \in \mathcal{A}} \lvert \delta(U) \cap F' \rvert$, và tổng thứ hai tăng thêm $\tau \lvert \mathcal{A} \rvert$. Theo @lem:lpro-degrees, mức tăng thứ nhất nhiều nhất bằng $\frac{2 \lvert \mathcal{A} \rvert - 2}{\lvert \mathcal{A} \rvert} = 2 - \frac{2}{\lvert \mathcal{A} \rvert}$ lần mức tăng thứ hai. Mỗi thành phần hoạt động chứa một đỉnh bắt buộc, và các thành phần rời nhau, nên $\lvert \mathcal{A} \rvert \le k$. Lấy tổng trên toàn bộ thời gian, ta được bất đẳng thức thứ nhất. Các bất đẳng thức còn lại là đối ngẫu yếu và @eq:lpro-pattern.
:::

Với một cặp, ta có $k = 2$ và tỉ số 1. Vậy phương pháp tìm được một đường đi ngắn nhất bằng hai hào gặp nhau. Với $R = V$, mọi thành phần đều hoạt động cho đến lúc kết thúc. Mỗi cạnh được trả từ hai phía, nên các cạnh được trả đủ theo thứ tự của chi phí, và phương pháp tìm được một cây khung rẻ nhất. Nghiệm đối ngẫu chính là nghiệm của Mục 3.6, và nó có thể nhỏ hơn chi phí theo hệ số $2 - \frac2n$. Trong @exr:lpro-tight-forest, chính rừng tìm được có chi phí gần bằng $2 - \frac2k$ lần giá trị tối ưu.

Với các cấu trúc dữ liệu tốt, phương pháp chạy trong $O(n^2 \log n)$ bước [@goemanswilliamson1995a].

Một phương pháp đơn giản hơn cho cây Steiner cũng có tỉ số $2 - \frac2k$. Lấy một cây khung rẻ nhất của các đỉnh bắt buộc trong bao đóng mêtric, và thay các cạnh của nó bằng các đường đi ngắn nhất (@exr:lpro-double-tree). Với nhiều cặp, ta không biết những đỉnh bắt buộc nào thuộc cùng một cây. Các hào tìm ra điều này.

::: check chk:lpro-steiner
1. Lấy hai cặp A, B và G, D trên bản đồ. Chạy phương pháp bằng tay. Những con đường nào được mua, và giá trị đối ngẫu là bao nhiêu?
2. Trong @ex:lpro-map-forest, những tập $U$ nào có $y_U > 0$, và mỗi tập bị bao nhiêu con đường của $F'$ vượt qua?
3. Mọi chi phí bằng 0. Thuật toán trả về gì?
:::
