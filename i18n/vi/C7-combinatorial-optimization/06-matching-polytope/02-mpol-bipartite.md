---
title: "Trở lại với hai phía"
source: content/C7-combinatorial-optimization/06-matching-polytope/02-mpol-bipartite.md
source_hash: "87fca6ac"
translator: agent
reviewed_by: ""
---

Ba người đầu bếp chia nhau ba việc trong một ngày. Hàng $i$ của ma trận cho biết người đầu bếp $i$ dành bao nhiêu phần của ngày cho mỗi việc:
$$ A = \frac16 \begin{pmatrix} 3 & 2 & 1 \\ 0 & 4 & 2 \\ 3 & 0 & 3 \end{pmatrix} . $$ {#eq:mpol-cooks}
Mỗi hàng có tổng 1, nên mỗi người đầu bếp làm việc cả ngày. Mỗi cột có tổng 1, nên mỗi việc được làm suốt cả ngày. Có kế hoạch nào mà tại mỗi thời điểm, mỗi người đầu bếp có một việc và mỗi việc có một người đầu bếp không? Hãy thử tìm một kế hoạch như thế với các phần sáu của ngày trước khi đọc tiếp.

Tại mỗi thời điểm, kế hoạch là một hoán vị: nó giao cho người đầu bếp $i$ việc $\pi(i)$. Người đầu bếp 2 không bao giờ làm việc 1, và người đầu bếp 3 không bao giờ làm việc 2. Vậy chỉ có thể có ba hoán vị. Ma trận $P_1$ có các số 1 ở các vị trí 11, 22, 33, ma trận $P_2$ ở 12, 23, 31, và $P_3$ ở 13, 22, 31. Phần tử $\frac36$ ở vị trí 11 chỉ xuất hiện trong $P_1$, phần tử $\frac26$ ở 12 chỉ xuất hiện trong $P_2$, và phần tử $\frac16$ ở 13 chỉ xuất hiện trong $P_3$. Vậy ứng viên duy nhất là $A = \frac12 P_1 + \frac13 P_2 + \frac16 P_3$, và nó đúng ở cả chín vị trí. Các đầu bếp làm theo $P_1$ trong nửa ngày, theo $P_2$ trong một phần ba ngày và theo $P_3$ trong một phần sáu ngày. @fig:mpol-birkhoff cho thấy tổng này.

::: figure fig:mpol-birkhoff {fig=c7-mpol-birkhoff width=0.95}
Ma trận của các đầu bếp là tổng của ba ma trận hoán vị với các trọng số 1/2, 1/3 và 1/6. Một ô vuông được tô kín là một phần tử 1. Ở bên trái, các ô vuông có cỡ theo giá trị của các phần tử.
:::

## Ma trận ngẫu nhiên kép

::: definition def:mpol-doubly-stochastic (Ma trận ngẫu nhiên kép)
Một ma trận vuông với các phần tử thực là một **ma trận ngẫu nhiên kép** nếu không có phần tử nào âm và mỗi hàng, mỗi cột đều có tổng 1.
:::

Một ma trận hoán vị là một ma trận ngẫu nhiên kép có các phần tử là 0 và 1. Một tổ hợp lồi của các ma trận ngẫu nhiên kép cũng là một ma trận ngẫu nhiên kép. D1 chứng minh trong @exr:match-birkhoff, bằng định lý Hall, rằng không còn ma trận nào khác. Sau đây là một chứng minh chỉ đếm các ràng buộc chặt.

::: theorem thm:mpol-birkhoff (Birkhoff và von Neumann) {lean="none: Mathlib có kết quả này dưới tên extremePoints_doublyStochastic; một bài tập của chương này dùng nó"}
Cho $n \ge 1$. Tập $D_n$ các ma trận ngẫu nhiên kép cỡ $n \times n$ là bao lồi của $n!$ ma trận hoán vị, và các ma trận hoán vị là các góc của nó.
:::

::: proof
Tập $D_n$ là một tập đa diện trong $\mathbb{R}^{n \times n}$. Nó nằm trong khối lập phương gồm mọi ma trận có các phần tử từ 0 đến 1, và các điểm nguyên của nó là các ma trận hoán vị. Theo @cor:pldy-right-system, chỉ cần chứng minh rằng mỗi góc của $D_n$ là một ma trận nguyên. Ta dùng quy nạp theo $n$. Với $n = 1$, ma trận duy nhất là $(1)$.

Giả sử $n \ge 2$, và $A$ là một góc. Theo @prop:cvxs-extreme-active, có $n^2$ ràng buộc độc lập tuyến tính và chặt tại $A$. Hệ $2n$ phương trình của các hàng và các cột có hạng nhiều nhất là $2n - 1$, vì tổng của các phương trình hàng bằng tổng của các phương trình cột. Vậy ít nhất $n^2 - 2n + 1$ ràng buộc chặt có dạng $a_{ij} = 0$. Do đó $A$ có nhiều nhất $2n - 1$ phần tử dương.

Mỗi hàng trong $n$ hàng có ít nhất một phần tử dương. Nếu hàng nào cũng có ít nhất hai phần tử dương thì có ít nhất $2n$ phần tử dương. Vậy có một hàng $i$ chỉ có một phần tử dương $a_{ij}$, và phần tử này bằng 1. Phần còn lại của cột $j$ bằng 0. Xóa hàng $i$ và cột $j$. Ta còn lại một ma trận ngẫu nhiên kép $A'$. Nó là một góc của $D_{n-1}$. Thật vậy, nếu $A'$ là trung điểm của hai ma trận khác trong tập này, thì ta có thể đặt lại hàng và cột ấy vào cả hai, và $A$ sẽ không phải là một góc. Theo giả thiết quy nạp, $A'$ là một ma trận nguyên, và $A$ cũng vậy.
:::

Đây là **định lý Birkhoff-von Neumann**. Nó còn cho một thuật toán. Chương trình tìm một hoán vị $\pi$ mà mọi vị trí của nó đều có phần tử dương. Nó trừ đi ma trận hoán vị ấy với trọng số là phần tử nhỏ nhất trong các phần tử này, và lặp lại việc đó với phần còn lại.

```go file=examples/C7/matchpoly/birkhoff.go region=decompose
for rest := big.NewRat(1, 1); rest.Sign() > 0; { // rest is the sum of each row of left
    col := positive(left)
    w := new(big.Rat).Set(rest)
    for i, j := range col {
        if left[i][j].Cmp(w) < 0 {
            w.Set(left[i][j])
        }
    }
    for i, j := range col { // at least one entry becomes 0
        left[i][j].Sub(left[i][j], w)
    }
    rest.Sub(rest, w)
    terms = append(terms, Term{w, col})
}
```

Vì sao cách này đúng? Sau một số vòng, mọi hàng và mọi cột của ma trận `left` có cùng một tổng `rest`. Nếu `rest` dương thì `left` chia cho `rest` là một ma trận ngẫu nhiên kép. Theo định lý, nó là một tổ hợp lồi của các ma trận hoán vị, và mỗi ma trận có trọng số dương trong tổ hợp này có mọi số 1 ở các phần tử dương. Vậy `positive` tìm được một hoán vị. Đó là một cặp ghép hoàn hảo trong một đồ thị hai phía, và các đường tăng tìm được nó trong $O(n^3)$ bước. Mỗi vòng làm cho ít nhất một phần tử thành 0, và vòng cuối cùng làm cho $n$ phần tử thành 0. Vậy có nhiều nhất $n^2 - n + 1$ vòng, và tất cả là $O(n^5)$ bước. Thật ra $(n-1)^2 + 1$ ma trận luôn luôn là đủ (@exr:mpol-birkhoff-count).

::: pitfall pit:mpol-unique (Tổ hợp lồi không duy nhất)
Ma trận $3 \times 3$ có mọi phần tử bằng $\frac13$ là tổ hợp lồi của ba phép quay $\operatorname{id}$, $1 \to 2 \to 3 \to 1$ và $1 \to 3 \to 2 \to 1$ với các trọng số $\frac13$. Nó cũng là tổ hợp lồi của ba hoán vị đổi chỗ hai số. Vậy bảng của một kế hoạch không xác định được kế hoạch đó.
:::

## Các cặp ghép của một đồ thị hai phía

Một ma trận hoán vị là một cặp ghép hoàn hảo của đồ thị hai phía đầy đủ có các hàng ở một phía và các cột ở phía kia. Vậy định lý mô tả đa diện cặp ghép hoàn hảo của đồ thị này mà không cần lát cắt lẻ nào. Điều đó cũng đúng với mỗi đồ thị hai phía, và cả với các cặp ghép không hoàn hảo.

::: definition def:mpol-matching (Đa diện cặp ghép) {lean="none: Mathlib có cặp ghép của đồ thị đơn, nhưng không có bao lồi của các vectơ liên thuộc của chúng"}
**Đa diện cặp ghép** của một đồ thị $G = (V, E)$ là bao lồi của các vectơ liên thuộc của mọi cặp ghép của $G$ trong $\mathbb{R}^E$. Ta viết $\operatorname{M}(G)$ cho nó.
:::

Tập rỗng là một cặp ghép, nên $\operatorname{M}(G)$ luôn chứa điểm 0.

::: theorem thm:mpol-bipartite (Các cặp ghép của một đồ thị hai phía) {lean="none: Mathlib chỉ có trường hợp ma trận ngẫu nhiên kép"}
Cho $G = (V, E)$ là một đồ thị hai phía. Khi đó
$$ \operatorname{M}(G) = \{ x \in \mathbb{R}^E : x \ge 0, \ x(\delta(v)) \le 1 \text{ với mỗi } v \in V \} , $$
$$ \operatorname{PM}(G) = \{ x \in \mathbb{R}^E : x \ge 0, \ x(\delta(v)) = 1 \text{ với mỗi } v \in V \} . $$
:::

::: proof
Gọi $Q$ là tập thứ nhất ở vế phải. Mỗi cạnh có một đầu mút, nên $0 \le x_e \le 1$ trên $Q$, và $Q$ bị chặn. Các điểm nguyên của nó là các vectơ liên thuộc của các cặp ghép. Ta chứng minh rằng mỗi góc $x$ của $Q$ là một điểm nguyên. Khi đó @cor:pldy-right-system cho khẳng định thứ nhất.

Gọi $F$ là tập các cạnh có $0 < x_e < 1$, và giả sử $F$ khác rỗng.

*Một chu trình.* Giả sử $F$ chứa một chu trình. Chu trình này có độ dài chẵn, vì $G$ là đồ thị hai phía. (Hai cạnh song song là một chu trình có độ dài 2.) Lần lượt cộng $\varepsilon$ và $-\varepsilon$ vào các giá trị dọc theo chu trình. Không có tổng $x(\delta(v))$ nào thay đổi. Với $\varepsilon > 0$ nhỏ, điểm mới nằm trong $Q$, và điểm mà ta được với $-\varepsilon$ cũng vậy. Điểm $x$ là trung điểm của hai điểm này, nên nó không phải là một góc.

*Một đường đi.* Nếu $F$ không chứa chu trình nào, hãy lấy một đường đi dài nhất trong $F$. Đầu mút $u$ của nó chỉ có một cạnh của $F$, vì nếu không thì đường đi còn có thể dài hơn hoặc sẽ có một chu trình. Các cạnh khác tại $u$ có giá trị 0 hoặc 1. Giá trị 1 không thể có, vì tổng tại $u$ nhiều nhất là 1. Vậy $x(\delta(u)) < 1$. Điều tương tự đúng tại đầu mút kia. Lần lượt cộng $\varepsilon$ và $-\varepsilon$ dọc theo đường đi. Các tổng tại các đỉnh bên trong không thay đổi, và hai đầu mút còn chỗ trống. Một lần nữa $x$ là trung điểm của hai điểm của $Q$, nên không phải là một góc.

Vậy $F$ rỗng, và $x$ là một điểm nguyên.

Với khẳng định thứ hai, giả sử $x \ge 0$ thỏa các phương trình. Theo khẳng định thứ nhất, $x$ là một tổ hợp lồi của các cặp ghép. Với mỗi đỉnh $v$, tổng $x(\delta(v)) = 1$ là trung bình của các số $\lvert M \cap \delta(v) \rvert \le 1$. Vậy mỗi cặp ghép có trọng số dương phủ $v$, và nó là hoàn hảo.
:::

Theo cách nói của @def:pldy-integral-polyhedron, cả hai tập đa diện đều nguyên. Một tập lẻ $U$ có nhiều đỉnh ở phía này hơn ở phía kia, và riêng các phương trình đã buộc phần chênh lệch phải đi qua lát cắt.

## Định lý Kőnig từ tính đối ngẫu

D1 chứng minh rằng trong một đồ thị hai phía, cỡ lớn nhất của một cặp ghép bằng cỡ nhỏ nhất của một phủ đỉnh (@thm:konig). Quy hoạch tuyến tính cho một chứng minh khác. Gọi $\nu$ là cỡ lớn nhất của một cặp ghép. Theo @thm:mpol-bipartite và @prop:pldy-linear-over-hull, nó là giá trị lớn nhất của $\sum_e x_e$ trên các $x \ge 0$ có $x(\delta(v)) \le 1$. Theo @prop:pldy-duality, nó cũng là giá trị nhỏ nhất của bài toán đối ngẫu
$$ \min \sum_{v \in V} y_v \quad \text{với điều kiện} \quad y \ge 0, \quad y_u + y_v \ge 1 \text{ với mỗi cạnh } uv . $$ {#eq:mpol-cover-program}
Một phủ đỉnh là một nghiệm có các thành phần 0 và 1. Có nghiệm tối ưu nào thuộc loại này không? Lấy một nghiệm tối ưu $y$, và gọi $A$ và $B$ là hai phía của đồ thị. Chọn một ngưỡng $0 < \theta \le 1$ và đặt
$$ C_\theta = \{a \in A : y_a \ge \theta\} \cup \{b \in B : y_b > 1 - \theta\} . $$
Đây là một phủ đỉnh: nếu $ab$ là một cạnh có $y_a < \theta$ thì $y_b \ge 1 - y_a > 1 - \theta$. Nó lớn bao nhiêu? Lấy $\theta$ ngẫu nhiên trong khoảng từ 0 đến 1. Đỉnh $a$ nằm trong $C_\theta$ với xác suất $\min(y_a, 1)$, và $b$ với xác suất $\min(y_b, 1)$. Vậy cỡ kỳ vọng của $C_\theta$ nhiều nhất là $\sum_v y_v = \nu$. Do đó có một $C_\theta$ có cỡ nhiều nhất bằng số này. Không có phủ nào có ít hơn $\nu$ đỉnh, vì mỗi cạnh của một cặp ghép lớn nhất cần một đỉnh riêng. Vậy hai số bằng nhau.

::: check chk:mpol-bipartite
1. Ma trận có các hàng $(\frac12, \frac12)$ và $(\frac12, \frac12)$ là một tổ hợp lồi của hai ma trận. Đó là hai ma trận nào? Tổ hợp lồi này có duy nhất không?
2. Theo phép đếm trong chứng minh, một góc $4 \times 4$ của $D_4$ có ít nhất bao nhiêu ràng buộc chặt dạng $a_{ij} = 0$? Thật ra nó có bao nhiêu?
3. Một đường đi có ba cạnh 12, 23, 34. Tìm mọi góc của đa diện cặp ghép của nó.
4. Lấy $y = (\frac12, \frac12, \frac12, \frac12)$ trên một chu trình có bốn đỉnh. Những phủ $C_\theta$ nào xuất hiện?
:::
