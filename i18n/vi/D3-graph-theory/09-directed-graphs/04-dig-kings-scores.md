---
title: "Vua và điểm số"
source: content/D3-graph-theory/09-directed-graphs/04-dig-kings-scores.md
source_hash: "1f8b8e79"
translator: agent
reviewed_by: ""
---

Một giải đấu xếp hạng các đấu thủ, nhưng thường không có cách xếp hạng nào công bằng: trong một chu trình có hướng độ dài 3, mỗi đấu thủ thắng một người và thua một người. Mục này hỏi các điểm số có thể nói lên điều gì. Một đấu thủ thắng nhiều nhất thì gần với mọi người, và các danh sách điểm có thể xảy ra có một phép kiểm tra đơn giản.

## Vua

::: definition def:dig-king (Vua)
Một **vua** của một giải đấu $T$ là một đỉnh $v$ tới được mọi đỉnh khác theo một đường đi có hướng độ dài nhiều nhất 2. Vậy với mỗi $w \ne v$, hoặc $v \to w$, hoặc $v \to x \to w$ với một đỉnh $x$ nào đó.
:::

::: lean def:dig-king
:::

Năm 1953, H. G. Landau nghiên cứu trật tự mổ nhau trong đàn gà mái [@landau1953]. Ông nhận thấy con gà thắng nhiều nhất luôn là một vua.

::: theorem thm:dig-landau-king (Định lý Landau về vua)
Trong mọi giải đấu, một đỉnh có điểm lớn nhất là một vua.
:::

::: proof
Cho $v$ có điểm lớn nhất, và cho $w \ne v$ là một đỉnh mà $v$ không thắng, nên $w \to v$. Giả sử không đỉnh nào mà $v$ thắng lại thắng $w$. Khi đó $w$ thắng mọi đỉnh mà $v$ thắng, và nó cũng thắng $v$. Vậy $s(w) \ge s(v) + 1$, trái với cách chọn $v$. Vậy $v \to x \to w$ với một $x$ nào đó.
:::

::: lean thm:dig-landau-king
:::

@fig:dig-king cho các đường đi từ một vua. Một giải đấu có thể có nhiều vua: trong chu trình có hướng độ dài 3, cả ba đỉnh đều là vua. Một đỉnh thắng mọi đỉnh khác là vua duy nhất. Nếu không đỉnh nào thắng mọi đỉnh khác, thì có ít nhất ba vua (@exr:dig-three-kings).

::: figure fig:dig-king {fig=d3-dig-king width=0.62}
Một giải đấu trên sáu đỉnh. Vua $v$ có điểm lớn nhất, bằng 3. Nó thắng $a$, $b$ và $c$ theo các cung nét đậm, và nó tới được $d$ và $e$, hai đỉnh thắng $v$, theo các đường đi nét đứt $v \to a \to d$ và $v \to b \to e$. Các cung khác là nét mảnh.
:::

## Dãy điểm

::: definition def:dig-score-sequence (Dãy điểm)
**Dãy điểm** của một giải đấu trên $n$ đỉnh là danh sách các điểm của nó theo thứ tự tăng dần, $s_1 \le s_2 \le \dots \le s_n$.
:::

::: lean def:dig-score-sequence
:::

Các điểm thỏa mãn một điều kiện cần đơn giản. Bất kỳ $k$ đỉnh nào cũng đấu $\binom{k}{2}$ trận với nhau, và mỗi trận này cho một điểm cho một trong $k$ đỉnh đó. Vậy tổng $k$ điểm nhỏ nhất ít nhất là $\binom{k}{2}$. Landau đã chứng minh rằng điều kiện này là đủ.

::: theorem thm:dig-landau-scores (Định lý Landau về dãy điểm) {lean="none: Mathlib has no tournaments and no score sequences; the proof is long"}
Các số nguyên $0 \le s_1 \le s_2 \le \dots \le s_n$ là dãy điểm của một giải đấu khi và chỉ khi
$$ \sum_{i=1}^{k} s_i \ge \binom{k}{2} \quad \text{với } k = 1, \dots, n, \quad \text{và có đẳng thức khi } k = n . $$ {#eq:dig-landau}
:::

::: proof
Ta đã chứng minh ở trên rằng điều kiện là cần. Với chiều ngược lại, cho các $s_i$ thỏa mãn @eq:dig-landau, và lấy các đỉnh $1, \dots, n$. Ta tìm một định hướng của $K_n$ trong đó đỉnh $i$ thắng đúng $s_i$ trận. Dựng một đồ thị hai phía $H$. Phía $X$ của nó có một đỉnh cho mỗi cặp $\{u, v\}$ các đỉnh, tức là một trận đấu. Phía $Y$ của nó có $s_v$ bản sao của mỗi đỉnh $v$. Một trận $\{u, v\}$ kề với mọi bản sao của $u$ và mọi bản sao của $v$.

Ta kiểm tra điều kiện Hall (@thm:hall) cho $X$. Cho $S$ là một tập các trận, và cho $U$ là tập các đỉnh tham gia các trận đó, với $\lvert U \rvert = k$. Các láng giềng của $S$ là mọi bản sao của các đỉnh của $U$, nên
$$ \lvert N(S) \rvert = \sum_{v \in U} s_v \ge s_1 + \dots + s_k \ge \binom{k}{2} \ge \lvert S \rvert . $$
Bất đẳng thức thứ nhất đúng vì $s_1, \dots, s_k$ là $k$ giá trị nhỏ nhất, và bất đẳng thức cuối đúng vì các trận của $S$ là các cặp bên trong $U$. Vậy $H$ có một cặp ghép phủ $X$. Cả hai phía đều có $\binom{n}{2}$ đỉnh, theo đẳng thức khi $k = n$, nên cặp ghép cũng phủ $Y$. Cho đội thắng của mỗi trận là đỉnh có bản sao được ghép với trận đó. Khi đó đỉnh $v$ thắng đúng $s_v$ trận được ghép với các bản sao của nó.
:::

Phép kiểm tra chỉ cần một lần sắp xếp và một lượt duyệt. Hàm `Landau` trong `examples/D3/digraph` làm việc này, và phép kiểm thử chạy nó trên mọi giải đấu có nhiều nhất sáu đỉnh.

```go file=examples/D3/digraph/digraph.go region=landau
s = slices.Sorted(slices.Values(s))
sum := 0
for k, x := range s {
    sum += x
    if sum < (k+1)*k/2 { // the k+1 smallest scores
        return false
    }
}
n := len(s)
return sum == n*(n-1)/2
```

Điều kiện nói rằng dãy điểm nằm phía trên bậc thang $0, 1, \dots, n - 1$ của giải đấu bắc cầu, theo nghĩa tổng riêng. @fig:dig-landau cho bốn dãy điểm trên bốn đỉnh. Một giải đấu là mạnh đúng khi mỗi tổng riêng với $k < n$ lớn hơn hẳn $\binom{k}{2}$ (@exr:dig-strong-scores).

::: figure fig:dig-landau {fig=d3-dig-landau width=0.9}
Bốn dãy điểm của các giải đấu trên bốn đỉnh, được vẽ thành các cột có chiều cao $s_1, \dots, s_4$. Đường viền nét đứt là bậc thang $0, 1, 2, 3$ của giải đấu bắc cầu. Các tổng riêng của mỗi dãy ít nhất bằng các tổng riêng của bậc thang, và các tổng đều bằng 6.
:::

## Tam giác vòng và các mảnh bắc cầu

Các điểm cũng đếm các chu trình có hướng độ dài 3, gọi là các [tam giác vòng]{.idx}. Ba đỉnh tạo thành hoặc một tam giác vòng hoặc một giải đấu bắc cầu, và một giải đấu bắc cầu như vậy có đúng một đỉnh thắng hai đỉnh kia. Một đỉnh $v$ thắng cả hai đỉnh của đúng $\binom{s(v)}{2}$ cặp. Vậy số tam giác vòng là
$$ \binom{n}{3} - \sum_{v} \binom{s(v)}{2} . $$ {#eq:dig-cyclic-triangles}
Theo tính lồi, tổng này nhỏ nhất khi các điểm bằng nhau nhiều nhất có thể, nên dãy điểm quyết định một giải đấu cách một bảng xếp hạng bao xa.

Mọi giải đấu trên $n$ đỉnh chứa một giải đấu bắc cầu trên $1 + \lfloor \log_2 n \rfloor$ đỉnh. Thật vậy, có một đỉnh $v$ có điểm ít nhất $(n - 1)/2$, giá trị trung bình, nên nó thắng ít nhất $\lfloor n/2 \rfloor$ đỉnh. Lấy $v$ và, theo quy nạp, một giải đấu bắc cầu trong số các đỉnh mà $v$ thắng. Cận này có bậc đúng. Một giải đấu ngẫu nhiên, với mỗi trận được quyết định bằng một đồng xu cân đối, chứa trung bình
$$ \binom{n}{k} \, k! \, 2^{-\binom{k}{2}} < \left(n \, 2^{-(k-1)/2}\right)^{k} $$
giải đấu bắc cầu trên $k$ đỉnh. Với $k \ge 2 \log_2 n + 2$, số này nhỏ hơn 1, nên theo nguyên lý mômen thứ nhất (@prop:dp-first-moment) có một giải đấu không chứa giải đấu nào như vậy.

::: check chk:dig-kings-scores
1. $(0, 2, 2, 2)$ có phải là một dãy điểm không? Còn $(0, 0, 3, 3)$ thì sao?
2. Tìm các vua của giải đấu trên $\{1, 2, 3, 4\}$ trong đó 1 thắng mọi đỉnh khác và $2 \to 3 \to 4 \to 2$.
3. Dùng @eq:dig-cyclic-triangles để đếm các tam giác vòng của một giải đấu trên năm đỉnh có mọi điểm đều bằng 2.
:::
