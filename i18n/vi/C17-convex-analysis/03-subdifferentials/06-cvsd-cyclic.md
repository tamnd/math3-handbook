---
title: "Các tập đơn điệu tuần hoàn"
source: content/C17-convex-analysis/03-subdifferentials/06-cvsd-cyclic.md
source_hash: "347685ea"
translator: agent
reviewed_by: ""
---

Những tập cặp $(x, y)$ nào là một phần của một dưới vi phân? Trên $\mathbb{R}$, đồ thị của $\partial f$ đi lên: nếu $y \in \partial f(x)$ và $v \in \partial f(u)$, thì $(x - u)(y - v) \ge 0$. Trong mặt phẳng, tiêu chuẩn này quá yếu. Phép quay $R(x_1, x_2) = (-x_2, x_1)$ thỏa mãn $\langle x - u, R x - R u \rangle = 0$, nhưng nó không phải là một gradient. Mục này đưa ra tiêu chuẩn đúng, và một công thức dựng $f$ từ các cặp.

## Định nghĩa

Cho $X$ là một không gian lồi địa phương. Một tập $\Gamma \subseteq X \times X^*$ đơn điệu khi $\langle x - u, y - v \rangle \ge 0$ với mọi $(x, y), (u, v) \in \Gamma$.

::: definition def:cvsd-cyclically-monotone (Tập đơn điệu tuần hoàn) {lean="none: Mathlib không có tập đơn điệu tuần hoàn"}
Một tập $\Gamma \subseteq X \times X^*$ là một **tập đơn điệu tuần hoàn** khi với mỗi $n \ge 1$ và mọi $(x_0, y_0), \dots, (x_n, y_n) \in \Gamma$, với $x_{n+1} = x_0$,
$$ \sum_{i=0}^{n} \langle x_{i+1} - x_i, y_i \rangle \le 0 . $$ {#eq:cvsd-cyclic}
:::

Với $n = 1$, tổng là $-\langle x_1 - x_0, y_1 - y_0 \rangle$, nên mỗi tập đơn điệu tuần hoàn đều đơn điệu. Đồ thị của $\partial f$ đơn điệu tuần hoàn với mỗi $f \colon X \to (-\infty, +\infty]$. Thật vậy, với $y_i \in \partial f(x_i)$, các giá trị $f(x_i)$ hữu hạn và $f(x_{i+1}) - f(x_i) \ge \langle x_{i+1} - x_i, y_i \rangle$. Tổng của các vế trái dọc theo chu trình bằng $0$.

## Định lý Rockafellar

::: theorem thm:cvsd-rockafellar (Rockafellar) {lean="none: Mathlib không có dưới vi phân của một hàm nhận giá trị thực mở rộng trên một không gian lồi địa phương"}
Cho $X$ là một không gian lồi địa phương, và cho $\Gamma \subseteq X \times X^*$ không rỗng. Khi đó $\Gamma$ đơn điệu tuần hoàn khi và chỉ khi tồn tại một hàm $f$ chính thường, lồi, nửa liên tục dưới sao cho $y \in \partial f(x)$ với mọi $(x, y) \in \Gamma$. Nếu $\Gamma$ đơn điệu tuần hoàn và $(x_0, y_0) \in \Gamma$, thì một hàm $f$ như vậy là
$$ f(x) = \sup \Bigl\{ \langle x - x_n, y_n \rangle + \sum_{i=0}^{n-1} \langle x_{i+1} - x_i, y_i \rangle : n \ge 0 , \ (x_1, y_1), \dots, (x_n, y_n) \in \Gamma \Bigr\} , $$ {#eq:cvsd-rockafellar}
và nó có $f(x_0) = 0$.
:::

::: proof
Đoạn văn phía trên định lý cho chiều "khi". Cho $\Gamma$ đơn điệu tuần hoàn, và định nghĩa $f$ bằng @eq:cvsd-rockafellar. Mỗi số hạng là một hàm afin liên tục của $x$, nên $f$ lồi và nửa liên tục dưới. Số hạng với $n = 0$ là $\langle x - x_0, y_0 \rangle$, nên $f > -\infty$ và $f(x_0) \ge 0$. Tại $x = x_0$, mỗi số hạng là tổng @eq:cvsd-cyclic của chu trình $x_0, \dots, x_n$, nên $f(x_0) \le 0$. Vậy $f(x_0) = 0$.

Cho $(x, y) \in \Gamma$ và $u \in X$. Ta nối thêm $(x_{n+1}, y_{n+1}) = (x, y)$ vào một dãy cặp $(x_1, y_1), \dots, (x_n, y_n)$. Số hạng của dãy dài hơn tại $u$ là
$$ \langle u - x, y \rangle + \Bigl( \langle x - x_n, y_n \rangle + \sum_{i=0}^{n-1} \langle x_{i+1} - x_i, y_i \rangle \Bigr) \le f(u) . $$
Biểu thức trong ngoặc là số hạng của dãy cũ tại $x$. Lấy supremum trên các dãy cũ, ta được $f(u) \ge f(x) + \langle u - x, y \rangle$. Nếu $f(x) = +\infty$, thì $f(u) = +\infty$ với mọi $u$, điều này mâu thuẫn với $f(x_0) = 0$. Vậy $f(x)$ hữu hạn, $f$ chính thường, và $y \in \partial f(x)$.
:::

## Đường thẳng thực

::: proposition prop:cvsd-real-line (Các tập đơn điệu trên đường thẳng) {lean="none: Mathlib không có tập đơn điệu tuần hoàn"}
Mỗi tập đơn điệu $\Gamma \subseteq \mathbb{R} \times \mathbb{R}$ đều đơn điệu tuần hoàn.
:::

::: proof
Ta quy nạp theo độ dài $n + 1$ của chu trình, với các chỉ số lấy theo modulo $n + 1$. Các chu trình có độ dài $1$ và $2$ cho $0$ và $-(x_1 - x_0)(y_1 - y_0) \le 0$. Cho $n \ge 2$. Nếu mọi $x_i$ bằng nhau, thì tổng bằng $0$. Nếu không, có một $k$ với $x_k = \max_i x_i$ và $x_{k-1} < x_k$. Khi đó tính đơn điệu cho $y_{k-1} \le y_k$. Bỏ $(x_k, y_k)$ khỏi chu trình. Tổng cũ trừ đi tổng mới là
$$ (x_k - x_{k-1}) y_{k-1} + (x_{k+1} - x_k) y_k - (x_{k+1} - x_{k-1}) y_{k-1} = (x_{k+1} - x_k)(y_k - y_{k-1}) \le 0 . $$
Vậy tổng cũ không vượt quá tổng mới, và theo giả thiết quy nạp, tổng mới không vượt quá $0$.
:::

Vậy trên $\mathbb{R}$, các tập đơn điệu chính là các tập con của các đồ thị $\partial f$. Trong mặt phẳng, phép quay $R$ đơn điệu, nhưng chu trình $(1, 0), (0, 1), (-1, 0)$ với $y_i = R x_i$ cho
$$ \langle x_1 - x_0, R x_0 \rangle + \langle x_2 - x_1, R x_1 \rangle + \langle x_0 - x_2, R x_2 \rangle = 1 + 1 + 0 = 2 > 0 . $$
Ở đây $\langle x_{i+1} - x_i, R x_i \rangle$ là diện tích có hướng $x_{i,1} x_{i+1,2} - x_{i,2} x_{i+1,1}$ của hình bình hành dựng trên $x_i$ và $x_{i+1}$, như @fig:cvsd-cycle cho thấy. Vậy đồ thị của $R$ không nằm trong đồ thị $\partial f$ nào.

::: figure fig:cvsd-cycle {fig=c17-cvsd-cycle width=0.6}
Trường quay $R x$ tại ba điểm $(1, 0)$, $(0, 1)$ và $(-1, 0)$, và chu trình đi qua chúng. Trên hai bước đầu, trường hướng về phía trước, còn trên bước cuối nó vuông góc với bước đi. Vậy tổng @eq:cvsd-cyclic là $1 + 1 + 0 = 2 > 0$, gấp đôi diện tích của tam giác được tô màu.
:::

## Ba cặp và hàm của chúng

Với một tập hữu hạn $\Gamma = \{ (x_j, y_j) : j = 0, \dots, m \}$ trong $\mathbb{R}^d \times \mathbb{R}^d$, đặt $w_{ij} = \langle x_j - x_i, y_i \rangle$. Khi đó @eq:cvsd-cyclic nói rằng mỗi chu trình của đồ thị đầy đủ với các trọng số $w_{ij}$ có tổng không vượt quá $0$. Cho $\varphi_j$ là trọng số lớn nhất của một đường đi từ $0$ tới $j$, với $\Gamma$ đơn điệu tuần hoàn. Khi đó @eq:cvsd-rockafellar trở thành
$$ f(x) = \max_j \bigl( \varphi_j + \langle x - x_j, y_j \rangle \bigr) . $$
Hàm `Potential` tính $\varphi$ bằng phương pháp Bellman-Ford cho các đường đi dài nhất. Sau $m$ vòng, nó thử thêm một vòng nữa. Nếu vẫn có một đường đi dài thêm, nó trả về một chu trình có tổng dương.

```go file=examples/C17/subdifferential/cyclic.go region=potential
n := len(p)
phi = make([]float64, n)
pred := make([]int, n)
for j := range phi {
    phi[j] = math.Inf(-1)
    pred[j] = -1
}
phi[0] = 0
relax := func() int { // one round; it returns a node that improved, or -1
    last := -1
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            if i == j || math.IsInf(phi[i], -1) {
                continue
            }
            if v := phi[i] + Weight(p, i, j); v > phi[j]+tol {
                phi[j], pred[j], last = v, i, j
            }
        }
    }
    return last
}
for r := 1; r < n; r++ {
    relax()
}
j := relax()
if j < 0 {
    return phi, nil, true
}
// A path that still improves after n - 1 rounds runs through a cycle.
// Walk back n steps to stand on it, then follow it once.
for k := 0; k < n; k++ {
    j = pred[j]
}
cycle = []int{j}
for i := pred[j]; i != j; i = pred[i] {
    cycle = append(cycle, i)
}
for a, b := 0, len(cycle)-1; a < b; a, b = a+1, b-1 { // forward order
    cycle[a], cycle[b] = cycle[b], cycle[a]
}
return nil, cycle, false
```

Lấy các cặp $x_0 = (0, 0)$, $y_0 = (0, 0)$; $x_1 = (1, 0)$, $y_1 = (1, 1)$; $x_2 = (1, 1)$, $y_2 = (2, 2)$. Các trọng số là
$$ w_{01} = 0 , \quad w_{02} = 0 , \quad w_{10} = -1 , \quad w_{12} = 1 , \quad w_{20} = -4 , \quad w_{21} = -2 . $$
Ba chu trình độ dài $2$ có các tổng $-1$, $-4$ và $-1$ ứng với các cặp chỉ số $\{0, 1\}$, $\{0, 2\}$ và $\{1, 2\}$, và cả hai chu trình độ dài $3$ đều có tổng $-3$. Vậy $\Gamma$ đơn điệu tuần hoàn. Các đường đi dài nhất cho $\varphi_0 = 0$, $\varphi_1 = \max(0, w_{02} + w_{21}) = 0$ và $\varphi_2 = \max(0, w_{01} + w_{12}) = 1$, và
$$ f(x) = \max(0, \ x_1 + x_2 - 1, \ 2 x_1 + 2 x_2 - 3) . $$
Tại $(1, 0)$, hai mảnh đầu tích cực, nên $\partial f(1, 0) = \operatorname{conv} \{ (0, 0), (1, 1) \}$ theo @prop:cvsd-max-rule. Tại $(1, 1)$, hai mảnh cuối tích cực, và $\partial f(1, 1) = \operatorname{conv} \{ (1, 1), (2, 2) \}$. Mỗi $y_j$ thuộc $\partial f(x_j)$. Phép thử `TestThreePoints` kiểm tra các số này, và `TestRotation` tìm ra chu trình của phép quay.

::: check chk:cvsd-cyclic
1. Tập $\{ (0, 1), (1, 0) \} \subseteq \mathbb{R} \times \mathbb{R}$ có đơn điệu tuần hoàn không?
2. Với ba cặp ở trên, tính $f(2, 0)$ và $f(0, 3)$.
3. Cho $\Gamma = \{ (x, A x) : x \in \mathbb{R}^2 \}$ với một ma trận đối xứng nửa xác định dương $A$. Hãy đưa ra một hàm $f$ như trong @thm:cvsd-rockafellar.
:::
