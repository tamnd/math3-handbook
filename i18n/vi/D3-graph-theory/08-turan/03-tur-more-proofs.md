---
title: "Thêm hai cách chứng minh"
source: content/D3-graph-theory/08-turan/03-tur-more-proofs.md
source_hash: "347e6c9e"
translator: agent
reviewed_by: ""
---

Định lý Turán nói rằng một đồ thị thiếu ít cạnh thì có một clique lớn. Chuyển sang phần bù, nó nói rằng một đồ thị có ít cạnh thì có một tập độc lập lớn. Mục này chứng minh dạng phần bù bằng một thứ tự ngẫu nhiên, rồi chứng minh định lý lần thứ tư bằng một dạng toàn phương.

## Cận Caro-Wei

::: theorem thm:tur-caro-wei (Cận Caro-Wei)
Mọi đồ thị $G$ thỏa mãn
$$ \alpha(G) \ge \sum_{v} \frac{1}{\deg v + 1} . $$
:::

::: lean thm:tur-caro-wei
:::

Tổng ở vế phải là **cận Caro-Wei** của $G$. Với $K_n$ nó bằng $n \cdot \frac{1}{n} = 1$, và với một đồ thị không có cạnh nó bằng $n$; cả hai đều chính xác.

::: proof
Xếp các đỉnh theo một thứ tự ngẫu nhiên, với cả $n!$ thứ tự có khả năng như nhau. Cho $S$ là tập các đỉnh đứng trước mọi láng giềng của chúng. Nếu $u$ và $v$ kề nhau, một trong hai đứng trước, nên chúng không cùng thuộc $S$. Vậy $S$ là độc lập.

Cố định một đỉnh $v$. Đỉnh $v$ và $\deg v$ láng giềng của nó xuất hiện trong thứ tự theo một dãy nào đó, và mỗi đỉnh trong $\deg v + 1$ đỉnh này có khả năng như nhau để đứng đầu trong số chúng. Vậy $v \in S$ với xác suất $1/(\deg v + 1)$. Cho $X_v$ là biến chỉ báo của biến cố $v \in S$. Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite),
$$ \mathbb{E}\,|S| = \sum_v \mathbb{E}\, X_v = \sum_v \frac{1}{\deg v + 1} . $$
Theo @prop:dp-first-moment, có một thứ tự cho $|S| \ge \mathbb{E}\,|S|$, và tập $S$ này là một tập độc lập.
:::

@fig:tur-caro-wei cho một thứ tự. Chứng minh này là một thuật toán ngẫu nhiên, và kích thước đầu ra kỳ vọng của nó chính là cận.

::: figure fig:tur-caro-wei {fig=d3-tur-caro-wei width=0.62}
Một thứ tự ngẫu nhiên của tám đỉnh, ghi bằng các số từ 1 đến 8. Các đỉnh tô đậm đứng trước mọi láng giềng của chúng. Chúng tạo thành một tập độc lập kích thước 3, lớn hơn cận Caro-Wei $\frac{137}{60} \approx 2.28$ của đồ thị này.
:::

::: algorithm alg:tur-caro-wei (Thứ tự ngẫu nhiên Caro-Wei)
Đầu vào: một đồ thị $G$.

1. chọn ngẫu nhiên một thứ tự $v_1, \dots, v_n$ của các đỉnh
2. trả về tập $S$ gồm các $v_i$ sao cho mọi láng giềng của $v_i$ là một $v_j$ với $j > i$
:::

Trong `examples/D3/extremal`, hàm `CaroWei` nhận thứ tự làm đầu vào:

```go file=examples/D3/extremal/extremal.go region=carowei
var s []int
for _, v := range order {
    first := true
    for _, w := range g.Neighbors(v) {
        if pos[w] < pos[v] {
            first = false
            break
        }
    }
    if first {
        s = append(s, v)
    }
}
```

Phép kiểm thử chạy nó trên cả $n!$ thứ tự của các đồ thị ngẫu nhiên với $n \le 7$. Mọi đầu ra đều độc lập, và giá trị trung bình của $|S|$ bằng đúng cận Caro-Wei, như chứng minh khẳng định.

::: corollary cor:tur-independence (Bậc trung bình)
Một đồ thị với $n$ đỉnh và bậc trung bình $d$ có $\alpha(G) \ge \dfrac{n}{d + 1}$.
:::

::: proof
Theo Cauchy-Schwarz cho các vectơ có các thành phần $(\deg v + 1)^{-1/2}$ và $(\deg v + 1)^{1/2}$,
$$ n^2 \le \sum_v \frac{1}{\deg v + 1} \cdot \sum_v (\deg v + 1) = \sum_v \frac{1}{\deg v + 1} \cdot n(d + 1) . $$
Chia cho $n(d+1)$ và dùng @thm:tur-caro-wei.
:::

::: lean cor:tur-independence
:::

## Định lý Turán từ cận Caro-Wei

Cho $G$ có $n$ đỉnh, $m$ cạnh và không có $K_{r+1}$. Phần bù $\overline{G}$ của nó có $\alpha(\overline{G}) = \omega(G) \le r$. Bậc trung bình của $\overline{G}$ là $n - 1 - d$, trong đó $d = 2m/n$ là bậc trung bình của $G$. Theo @cor:tur-independence,
$$ r \ge \alpha(\overline{G}) \ge \frac{n}{n - d} , $$
nên $n - d \ge n/r$, và $m = nd/2 \le \left(1 - \frac{1}{r}\right) \frac{n^2}{2}$. Đây là cận của định lý Turán khi $r$ chia hết $n$. Với các $n$ khác nó yếu hơn $t_r(n)$ một chút, nhưng nó đến từ một khẳng định về mọi đồ thị, không chỉ những đồ thị không có $K_{r+1}$.

## Định lý Motzkin-Straus

Cách chứng minh thứ tư biến đồ thị thành một hàm số. Cho $G$ có các đỉnh $1, \dots, n$ và ma trận kề $A$. Trên đơn hình
$$ \Delta = \{ x \in \mathbb{R}^n : x_v \ge 0 \text{ với mọi } v, \ x_1 + \dots + x_n = 1 \} $$
xét dạng toàn phương
$$ f(x) = \sum_{uv \in E} x_u x_v = \tfrac{1}{2}\, x^{\mathsf{T}} A x . $$
Hãy xem $x$ như một cách chia một đơn vị khối lượng cho các đỉnh; khi đó $f(x)$ là khối lượng mà các cạnh thu được.

::: theorem thm:tur-motzkin-straus (Định lý Motzkin-Straus) {lean="none: an optimization over the simplex; the proof is long"}
Với mọi đồ thị $G$ có ít nhất một đỉnh,
$$ \max_{x \in \Delta} f(x) = \frac{1}{2}\left(1 - \frac{1}{\omega(G)}\right) . $$
:::

Cận dưới thì dễ. Đặt khối lượng $1/\omega$ lên mỗi đỉnh của một clique lớn nhất $K$ và $0$ ở các đỉnh khác. Khi đó $f(x) = \binom{\omega}{2} / \omega^2 = \frac{1}{2}(1 - 1/\omega)$. Cận trên dời khối lượng giữa hai đỉnh không kề nhau, giống như phép đối xứng hóa dời các cạnh (@exr:tur-motzkin-straus).

Bây giờ cho $G$ không có $K_{r+1}$, nên $\omega(G) \le r$. Đặt khối lượng $1/n$ lên mọi đỉnh. Khi đó $f(x) = m/n^2$, và định lý cho $m/n^2 \le \frac{1}{2}(1 - 1/r)$. Đây lại là cận Turán $m \le (1 - 1/r)\, n^2/2$. Chương 10 trở lại dạng này với các trị riêng của $A$.

::: check chk:tur-more-proofs
1. Tính cận Caro-Wei của hình sao $K_{1,n}$ và so sánh nó với $\alpha(K_{1,n})$.
2. Tính cận Caro-Wei của $T_r(n)$ khi $r$ chia hết $n$. $\alpha(T_r(n))$ bằng bao nhiêu?
3. Tìm một điểm $x \in \Delta$ với $f(x) = \frac{1}{4}$ cho chu trình 5 đỉnh. Có điểm nào cho giá trị lớn hơn không?
:::
