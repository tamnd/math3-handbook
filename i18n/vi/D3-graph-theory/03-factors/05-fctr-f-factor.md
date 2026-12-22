---
title: Định lý f-nhân tử của Tutte
source: content/D3-graph-theory/03-factors/05-fctr-f-factor.md
source_hash: "d752bf53"
translator: agent
reviewed_by: ""
---

Một $k$-nhân tử đòi cùng một bậc tại mọi đỉnh. Thường thì mỗi đỉnh có một bậc mục tiêu riêng. Tutte đưa câu hỏi tổng quát này về các cặp ghép hoàn hảo.

## f-nhân tử và khối ghép

::: definition def:fctr-f-factor ($f$-nhân tử)
Cho $G$ là một đồ thị và $f$ là một hàm từ $V(G)$ vào các số nguyên không âm. Một **f-nhân tử** của $G$ là một nhân tử $H$ của $G$ với $\deg_H(v) = f(v)$ với mọi đỉnh $v$.
:::

::: lean def:fctr-f-factor
:::

Một $k$-nhân tử là một $f$-nhân tử với $f(v) = k$ với mọi $v$. Nếu $f(v) > \deg_G(v)$ với một $v$ nào đó, thì không có $f$-nhân tử. Ngược lại, khối ghép của Tutte biến $G$ thành một đồ thị $G_f$ như sau.

- Mỗi đỉnh $v$ bậc $d$ trở thành $d$ đỉnh *ngoài*, mỗi đỉnh ứng với một cạnh tại $v$, và $d - f(v)$ đỉnh *trong*.
- Mỗi đỉnh trong của $v$ kề với mọi đỉnh ngoài của $v$.
- Mỗi cạnh $uv$ của $G$ nối đỉnh ngoài của $u$ ứng với $uv$ với đỉnh ngoài của $v$ ứng với $uv$.

@fig:fctr-gadget cho thấy khối ghép của một đỉnh.

::: figure fig:fctr-gadget {fig=d3-fctr-gadget width=0.6}
Trái: một đỉnh $v$ có bốn cạnh và $f(v) = 2$. Phải: khối ghép của nó, với bốn đỉnh ngoài $o_1, \dots, o_4$ và $4 - 2 = 2$ đỉnh trong rỗng. Các đỉnh trong lấy $o_1$ và $o_3$ trong cặp ghép. Các đỉnh $o_2$ và $o_4$ phải được ghép dọc theo cạnh của chúng, nên $v$ giữ lại hai cạnh $e_2$ và $e_4$.
:::

::: theorem thm:fctr-gadget (Khối ghép của Tutte) {lean="none: Mathlib has no f-factors; the gadget graph and its matchings are a long proof"}
Giả sử $f(v) \le \deg_G(v)$ với mọi đỉnh $v$. Khi đó $G$ có một $f$-nhân tử khi và chỉ khi $G_f$ có một cặp ghép hoàn hảo.
:::

::: proof
Cho $H$ là một $f$-nhân tử. Với mỗi cạnh của $H$, ghép hai đỉnh ngoài của nó với nhau. Tại mỗi đỉnh $v$, điều này để lại $\deg_G(v) - f(v)$ đỉnh ngoài của $v$ còn tự do, bằng số đỉnh trong của $v$. Mỗi đỉnh trong kề với tất cả các đỉnh đó, nên ta có thể ghép chúng thành từng cặp. Kết quả là một cặp ghép hoàn hảo của $G_f$.

Ngược lại, cho $N$ là một cặp ghép hoàn hảo của $G_f$. Các đỉnh kề của một đỉnh trong của $v$ là các đỉnh ngoài của $v$, nên các đỉnh trong của $v$ lấy $\deg_G(v) - f(v)$ đỉnh ngoài của $v$. $f(v)$ đỉnh ngoài còn lại của $v$ được ghép với các đỉnh đối tác qua các cạnh của chúng trong $G$. Cho $H$ là tập các cạnh của $G$ có hai đỉnh ngoài được ghép với nhau. Khi đó mỗi đỉnh $v$ nằm trên đúng $f(v)$ cạnh của $H$, nên $H$ là một $f$-nhân tử.
:::

Khối ghép có $\sum_v (2 \deg_G(v) - f(v)) = 4m - \sum_v f(v)$ đỉnh. Vậy thuật toán bông hoa quyết định trong thời gian đa thức $G$ có một $f$-nhân tử hay không, và tìm ra một nhân tử như vậy.

::: algorithm alg:fctr-f-factor (Một $f$-nhân tử nhờ khối ghép)
1. nếu $f(v) > \deg_G(v)$ với một $v$ nào đó, trả về rằng không có $f$-nhân tử
2. dựng khối ghép $G_f$
3. tìm một cặp ghép cực đại $N$ của $G_f$ bằng @alg:gmat-blossom
4. nếu $N$ không hoàn hảo, trả về rằng không có $f$-nhân tử
5. trả về các cạnh $uv$ của $G$ có hai đỉnh ngoài được ghép với nhau trong $N$
:::

Hàm `FFactor` của `examples/D3/factors` dựng khối ghép như sau. Mảng `end` chứa hai đỉnh ngoài của mỗi cạnh.

```go file=examples/D3/factors/factors.go region=gadget
edges := g.Edges()
outer := make([][]int, g.N()) // outer[v] lists the outer vertices of v
end := make([][2]int, len(edges))
size := 0
for i, e := range edges {
    for s, v := range e {
        end[i][s] = size
        outer[v] = append(outer[v], size)
        size++
    }
}
var inner [][]int
for v := range outer {
    k := len(outer[v]) - f[v] // the number of inner vertices of v
    if k < 0 {
        return nil // f(v) is larger than the degree of v
    }
    for ; k > 0; k-- {
        inner = append(inner, append([]int{size}, outer[v]...))
        size++
    }
}
h := graphs.New(size)
for _, e := range end {
    _ = h.AddEdge(e[0], e[1])
}
for _, in := range inner {
    for _, x := range in[1:] {
        _ = h.AddEdge(in[0], x)
    }
}
```

Sau đó `blossom.Max` tìm cặp ghép cho khối ghép, và các cạnh có hai đầu ngoài được ghép tạo thành nhân tử. Phép thử so sánh `FFactor` với một phép duyệt mọi tập cạnh trên 1500 đồ thị ngẫu nhiên có nhiều nhất 8 đỉnh, với các giá trị ngẫu nhiên của $f$. Nó cũng tìm một 1-nhân tử của đồ thị Petersen.

## Định lý f-nhân tử

Định lý Tutte áp dụng cho $G_f$ cho một điều kiện trên chính $G$. Với một tập đỉnh $X$, viết $f(X) = \sum_{v \in X} f(v)$. Với hai tập rời nhau $S$ và $T$, gọi một thành phần $C$ của $G - S - T$ là *lẻ* khi $f(C)$ cộng với số cạnh giữa $C$ và $T$ là lẻ, và cho $q(S, T)$ là số thành phần lẻ.

::: theorem thm:fctr-f-factor (Định lý $f$-nhân tử của Tutte) {lean="none: Tutte's f-factor theorem is not in Mathlib; the proof is long"}
Một đồ thị $G$ có một $f$-nhân tử khi và chỉ khi
$$ f(S) - f(T) + \sum_{v \in T} \deg_{G - S}(v) - q(S, T) \ge 0 $$
với mọi cặp tập đỉnh rời nhau $S$ và $T$.
:::

Với $f(v) = 1$ với mọi $v$ và $T = \emptyset$, điều kiện nói rằng $\lvert S \rvert \ge \operatorname{odd}(G - S)$. Đây là định lý Tutte. Ta không chứng minh trường hợp tổng quát. Chứng minh ngắn của Tutte áp dụng định lý Tutte cho $G_f$ với một cách chọn tập cẩn thận [@tutte1954]; xem thêm [@lovasz1986] và [@akiyama2011].

## Dãy bậc

Một đồ thị đơn có các bậc $d_1, \dots, d_n$ là một $f$-nhân tử của $K_n$ với $f(v_i) = d_i$. Với $K_n$, điều kiện của @thm:fctr-f-factor có một dạng đơn giản. Erdős và Gallai tìm ra nó trước tiên, bằng cách khác.

::: theorem thm:fctr-erdos-gallai (Erdős và Gallai) {lean="none: the Erdős-Gallai theorem is not in Mathlib; the proof is long"}
Cho $d_1 \ge d_2 \ge \dots \ge d_n \ge 0$ là các số nguyên. Chúng là các bậc của một đồ thị đơn khi và chỉ khi $d_1 + \dots + d_n$ chẵn và với mỗi $k = 1, \dots, n$
$$ \sum_{i \le k} d_i \le k(k - 1) + \sum_{i > k} \min(d_i, k) . $$
:::

Tính cần là một phép đếm. $k$ đỉnh có bậc lớn nhất có nhiều nhất $k(k - 1)$ đầu cạnh nằm trên các cạnh giữa chúng với nhau. Mỗi đỉnh khác $v_i$ gửi nhiều nhất $\min(d_i, k)$ cạnh tới chúng. Tính đủ suy ra từ @thm:fctr-f-factor cho $K_n$, với $S$ là các đỉnh bậc lớn và $T$ là các đỉnh bậc nhỏ.

Dãy $3, 3, 3, 1$ có tổng chẵn, nhưng với $k = 2$ điều kiện trở thành $6 \le 2 + 2 + 1$, và điều này sai. Vậy không đồ thị đơn nào có các bậc này. Thật vậy, ba đỉnh bậc 3 khi đó mỗi đỉnh sẽ kề với cả ba đỉnh còn lại, và đỉnh cuối cùng sẽ có bậc 3.

::: check chk:fctr-f-factor
1. $G_f$ có bao nhiêu đỉnh khi $G$ là đồ thị Petersen và $f(v) = 1$ với mọi $v$?
2. $G_f$ là gì khi $f(v) = \deg_G(v)$ với mọi $v$? Nó cho $f$-nhân tử nào?
3. $4, 4, 4, 1, 1$ có phải là dãy bậc của một đồ thị đơn không?
:::
