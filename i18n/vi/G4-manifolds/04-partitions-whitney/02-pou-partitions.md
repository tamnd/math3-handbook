---
title: Phân hoạch đơn vị trơn
source: content/G4-manifolds/04-partitions-whitney/02-pou-partitions.md
source_hash: "c8c538c7"
translator: agent
reviewed_by: ""
---

G1 đã dựng các phân hoạch đơn vị từ các hàm liên tục, trước hết cho các phủ hữu hạn của một không gian chuẩn tắc (@thm:ury-partition), rồi cho các không gian paracompact (@thm:metz-partition). Trên một đa tạp trơn, ta muốn các hàm này trơn, để chúng có thể nhân với các đối tượng trơn mà vẫn giữ chúng trơn. Mục này chứng minh rằng phân hoạch đơn vị trơn tồn tại trên mọi đa tạp trơn, với mọi phủ mở.

## Định nghĩa

Cho $(U_\alpha)_{\alpha \in A}$ là một phủ mở của một đa tạp trơn $M$. Tập chỉ số $A$ có thể vô hạn, và không đếm được. Một họ các tập con của $M$ là hữu hạn địa phương khi mỗi điểm của $M$ có một lân cận chỉ giao hữu hạn phần tử của họ (@def:metz-locally-finite).

::: definition def:pou-partition (Phân hoạch đơn vị trơn)
Cho $(U_\alpha)_{\alpha \in A}$ là một phủ mở của một đa tạp trơn $M$. Một **phân hoạch đơn vị trơn** phụ thuộc $(U_\alpha)$ là một họ $(\psi_\alpha)_{\alpha \in A}$ các hàm trơn $\psi_\alpha \colon M \to [0, 1]$ sao cho:

1. $\operatorname{supp} \psi_\alpha \subseteq U_\alpha$ với mỗi $\alpha$;
2. họ các giá $(\operatorname{supp} \psi_\alpha)$ hữu hạn địa phương;
3. $\sum_{\alpha \in A} \psi_\alpha(p) = 1$ với mỗi $p \in M$.
:::

::: lean def:pou-partition
:::

Theo điều kiện 2, mỗi điểm $p$ có một lân cận $W$ trên đó mọi $\psi_\alpha$ triệt tiêu, trừ hữu hạn hàm. Vậy tổng trong điều kiện 3 là một tổng hữu hạn trên $W$, và không đặt ra câu hỏi nào về sự hội tụ. Tổng quát hơn, với các hàm trơn bất kỳ $f_\alpha$ trên $U_\alpha$, tổng $\sum_\alpha \psi_\alpha f_\alpha$, trong đó mỗi số hạng được đặt bằng $0$ bên ngoài $U_\alpha$, là một tổng hữu hạn các hàm trơn trên $W$. Vậy nó trơn trên $M$. Đây là cách các phân hoạch đơn vị dán.

Điều kiện 1 đòi hỏi giá, vốn là tập đóng, nằm bên trong $U_\alpha$. Điều kiện yếu hơn $\psi_\alpha = 0$ bên ngoài $U_\alpha$ sẽ không đủ. Hàm $\psi_\alpha f_\alpha$ phải trơn gần mép của $U_\alpha$, và ở đó $f_\alpha$ có thể tiến ra vô cùng.

## Dãy vét cạn compact

Chứng minh sự tồn tại cần một cách cắt $M$ thành đếm được mảnh compact. Đây là chỗ các điều kiện của @def:smf-smooth-manifold, Hausdorff và thỏa tiên đề đếm được thứ hai, được dùng đến.

::: lemma lem:pou-compact-exhaustion (Dãy vét cạn compact)
Mỗi đa tạp tôpô $M$ có các tập compact $K_1, K_2, \dots$ với $K_j \subseteq \operatorname{int} K_{j+1}$ với mỗi $j$ và $\bigcup_j K_j = M$.
:::

::: proof
Mỗi điểm $p$ có một bản đồ $(U, \varphi)$, và một quả cầu $B$ quanh $\varphi(p)$ với $\bar{B} \subseteq \varphi(U)$. Tập $\varphi^{-1}(\bar{B})$ compact, và nó đóng vì $M$ là không gian Hausdorff. Vậy các tập mở có bao đóng compact tạo thành một cơ sở của tôpô. Mỗi tập mở của một cơ sở đếm được là hợp của các tập như vậy. Vậy, nhờ tiên đề đếm được thứ hai, ta có thể chọn đếm được tập mở $V_1, V_2, \dots$ có bao đóng compact phủ $M$ (mỗi phần tử của cơ sở đếm được nằm trong một tập như vậy là một trong các $V_i$).

Đặt $K_1 = \bar{V}_1$. Giả sử $K_j$ đã được dựng. Nó compact và được phủ bởi các $V_i$, nên $K_j \subseteq V_1 \cup \dots \cup V_m$ với một $m$ nào đó, và ta có thể lấy $m \ge j + 1$. Đặt $K_{j+1} = \bar{V}_1 \cup \dots \cup \bar{V}_m$. Nó compact, phần trong của nó chứa $V_1 \cup \dots \cup V_m \supseteq K_j$, và nó chứa $V_{j+1}$. Vậy hợp của các $K_j$ chứa mọi $V_i$, và hợp đó là $M$.
:::

::: lean lem:pou-compact-exhaustion
:::

Trên $\mathbb{R}^n$, các quả cầu đóng $K_j = \bar{B}_j$ là một dãy vét cạn compact. Trên một đa tạp compact, ta có thể lấy $K_j = M$ với mọi $j$. Đường thẳng dài của G1 (@prop:metz-long-line) không có dãy vét cạn compact nào, vì mỗi tập compact của nó nằm trong một đoạn đầu đếm được.

## Sự tồn tại

::: theorem thm:pou-partition-exists (Sự tồn tại của phân hoạch đơn vị trơn)
Cho $M$ là một đa tạp trơn và $(U_\alpha)_{\alpha \in A}$ là một phủ mở của $M$. Khi đó có một phân hoạch đơn vị trơn $(\psi_\alpha)_{\alpha \in A}$ phụ thuộc $(U_\alpha)$.
:::

::: proof
Lấy một dãy vét cạn compact $(K_j)$ theo @lem:pou-compact-exhaustion, và đặt $K_0 = K_{-1} = \varnothing$. Với $j \ge 0$, đặt
$$ A_j = K_{j+1} \setminus \operatorname{int} K_j , \qquad W_j = \operatorname{int} K_{j+2} \setminus K_{j-1} . $$
Vành $A_j$ compact, vì là một tập con đóng của $K_{j+1}$, và nó nằm trong tập mở $W_j$. Các vành này phủ $M$: với $p \in M$, lấy $j$ nhỏ nhất sao cho $p \in K_{j+1}$; khi đó $p \notin K_j$, nên $p \in A_j$.

Cố định $j$. Với mỗi $p \in A_j$, chọn một chỉ số $\alpha(p)$ với $p \in U_{\alpha(p)}$. Theo @lem:tgt-bump, có một hàm trơn $\beta_p \colon M \to [0, 1]$ bằng $1$ trên một lân cận mở $V_p$ của $p$, với giá nằm trong một tập con compact của $U_{\alpha(p)} \cap W_j$. Các tập $V_p$ phủ tập compact $A_j$, nên hữu hạn tập trong số đó đã phủ nó. Gom các hàm tương ứng với mọi $j$ lại, và đánh số chúng là $\beta_1, \beta_2, \dots$, với chỉ số $\alpha(k)$ của hàm $\beta_k$.

Các giá của các $\beta_k$ hữu hạn địa phương. Một điểm $p$ nằm trong tập mở $\operatorname{int} K_{i+1}$ với một $i$ nào đó. Một hàm của bước $j$ có giá nằm trong $W_j \subseteq M \setminus K_{j-1}$, tập này không giao $\operatorname{int} K_{i+1}$ khi $j - 1 \ge i + 1$. Vậy chỉ các bước $j \le i + 1$ giao lân cận này của $p$, mỗi bước với hữu hạn hàm.

Vậy $\beta = \sum_k \beta_k$ là một hàm trơn trên $M$. Nó dương ở mọi nơi: mỗi $p$ nằm trong một vành $A_j$ nào đó, nên nằm trong một $V_q$ nào đó, nơi $\beta_q = 1$. Đặt
$$ \psi_\alpha = \frac{1}{\beta} \sum_{k \, : \, \alpha(k) = \alpha} \beta_k , $$
hàm này bằng $0$ khi không có $k$ nào với $\alpha(k) = \alpha$. Mỗi $\psi_\alpha$ trơn, nhận giá trị trong $[0, 1]$, và $\sum_\alpha \psi_\alpha = \beta/\beta = 1$. Hợp của một họ hữu hạn địa phương các tập đóng là tập đóng, nên giá của $\psi_\alpha$ nằm trong hợp các giá của các $\beta_k$ với $\alpha(k) = \alpha$, và hợp này nằm trong $U_\alpha$. Cuối cùng, một lân cận của $p$ chỉ giao hữu hạn giá của các $\beta_k$ thì chỉ giao hữu hạn giá của các $\psi_\alpha$.
:::

::: lean thm:pou-partition-exists
:::

Bước cuối gom lại một họ đếm được đánh chỉ số theo $k$ thành một họ đánh chỉ số theo phủ. Các giá của các $\beta_k$ compact, nhưng các giá của các $\psi_\alpha$ không nhất thiết compact. Với một phủ hữu hạn của một đa tạp compact, chứng minh cho hữu hạn hàm.

Định lý cũng cho thấy một đa tạp trơn là paracompact: với một phủ mở cho trước, các tập mở $\{ \psi_\alpha > 0 \}$ tạo thành một phủ mịn hơn mở hữu hạn địa phương. Đây là khẳng định của Chương 1 rằng một đa tạp có cơ sở đếm được là paracompact, và khi đó @thm:metz-partition cho các phân hoạch đơn vị liên tục. Chứng minh ở trên không dùng @thm:metz-partition, vì nó cần các hàm trơn và dựng chúng trực tiếp.

## Phân hoạch đơn vị trên đường tròn và mặt cầu

Trên $S^1$, ta viết các điểm bằng góc $\theta$ của chúng, và viết $d(\theta, c) \in [0, \pi]$ cho góc giữa các điểm có góc $\theta$ và $c$. Đặt $c_k = 2\pi (k - 1)/3$ với $k = 1, 2, 3$, và cho $U_k$ là cung mở gồm các điểm với $d(\theta, c_k) < 1.4$. Vì $1.4 > \pi/3$, ba cung này phủ đường tròn, như ở @fig:pou-opening. Việc tính phân hoạch đơn vị trong hình làm theo chứng minh ở trên, với một hàm bướu cho mỗi cung.

::: algorithm alg:pou-partition (Một phân hoạch đơn vị trên đường tròn)
Đầu vào: các tâm $c_1, c_2, c_3$ của ba cung, các bán kính $0 < r < R < w$ với $r > \pi/3$ và $w < \pi$, và một số $m$ điểm thử.

1. Với $k = 1, 2, 3$, đặt $\beta_k(\theta) = h\big( (R^2 - d(\theta, c_k)^2)/(R^2 - r^2) \big)$, với hàm bậc thang $h$ của @eq:pou-step.
2. Đặt $\beta = \beta_1 + \beta_2 + \beta_3$ và $\psi_k = \beta_k/\beta$.
3. Tại các góc $\theta_i = 2\pi i/m$, $i = 0, \dots, m - 1$, tính sai số $\max_i \lvert \psi_1 + \psi_2 + \psi_3 - 1 \rvert$, và kiểm tra rằng $\psi_k(\theta_i) = 0$ mỗi khi $d(\theta_i, c_k) \ge R$.

Đầu ra: ba hàm $\psi_k$, sai số lớn nhất của tổng, và kết quả kiểm tra các giá.
:::

Hàm $\beta_k$ trơn: $d(\theta, c_k)^2 = (\theta - c_k)^2$ trơn gần các góc có $d < R$, với một cách chọn $\theta$ thích hợp. Và $\beta_k = 0$ gần các góc có $d \ge R$, kể cả điểm đối diện $c_k$, nơi $d$ không trơn. Ngoài ra $\beta_k = 1$ ở nơi $d(\theta, c_k) \le r$, và ba cung đóng này phủ đường tròn vì $r > \pi/3$. Vậy $\beta \ge 1$, và bước 2 không bao giờ chia cho $0$. Giá của $\psi_k$ là cung đóng $d(\theta, c_k) \le R$, nằm trong $U_k$ khi $R < 1.4$. Gói `examples/G4/whitney` chạy thuật toán với $r = 1.1$, $R = 1.3$ và $w = 1.4$.

```go file=examples/G4/whitney/partition.go region=partition
// Flat is the function g(t) = exp(-1/t) for t > 0 and 0 for t <= 0, smooth with all derivatives 0 at 0.
func Flat(t float64) float64 {
    if t <= 0 {
        return 0
    }
    return math.Exp(-1 / t)
}

// Step is the smooth step h(t) = g(t)/(g(t) + g(1 - t)): 0 for t <= 0, 1 for t >= 1, increasing in between.
func Step(t float64) float64 {
    a, b := Flat(t), Flat(1-t)
    return a / (a + b)
}

// AngleDist returns the angle in [0, pi] between the points of the circle with the angles s and t.
func AngleDist(s, t float64) float64 {
    d := math.Mod(math.Abs(s-t), 2*math.Pi)
    if d > math.Pi {
        d = 2*math.Pi - d
    }
    return d
}

// Arcs is a cover of the circle by open arcs of half-width W about the angles C, with bumps that are 1 within the
// angle R1 of their centre and 0 beyond the angle R2, where R1 < R2 < W.
type Arcs struct {
    C         []float64
    R1, R2, W float64
}

// Bump returns the bump beta_k(t) = h((R2^2 - d^2)/(R2^2 - R1^2)) of the arc k, with d the angle to its centre.
func (a Arcs) Bump(k int, t float64) float64 {
    d := AngleDist(t, a.C[k])
    return Step((a.R2*a.R2 - d*d) / (a.R2*a.R2 - a.R1*a.R1))
}

// Partition returns the values psi_k(t) = beta_k(t) / sum_j beta_j(t) of the partition of unity at the angle t.
func (a Arcs) Partition(t float64) []float64 {
    psi := make([]float64, len(a.C))
    sum := 0.0
    for k := range a.C {
        psi[k] = a.Bump(k, t)
        sum += psi[k]
    }
    for k := range psi {
        psi[k] /= sum
    }
    return psi
}

// Check evaluates the partition at m equally spaced angles. It returns the largest error |sum_k psi_k - 1| and
// whether each psi_k vanishes at the test angles at least R2 away from its centre, so outside its arc.
func (a Arcs) Check(m int) (maxErr float64, supportsOK bool) {
    supportsOK = true
    for i := 0; i < m; i++ {
        t := 2 * math.Pi * float64(i) / float64(m)
        psi := a.Partition(t)
        sum := 0.0
        for k, p := range psi {
            sum += p
            if AngleDist(t, a.C[k]) >= a.R2 && p != 0 {
                supportsOK = false
            }
        }
        maxErr = math.Max(maxErr, math.Abs(sum-1))
    }
    return maxErr, supportsOK
}

// ThreeArcs is the cover of the chapter: centres 0, 2pi/3, 4pi/3, with R1 = 1.1, R2 = 1.3 and W = 1.4.
func ThreeArcs() Arcs {
    return Arcs{C: []float64{0, 2 * math.Pi / 3, 4 * math.Pi / 3}, R1: 1.1, R2: 1.3, W: 1.4}
}
```

Trên $S^1$, sai số của tổng là sai số làm tròn của các số dấu phẩy động, khoảng $10^{-16}$: đồng nhất thức $\sum \psi_k = 1$ đúng chính xác trong phép tính đại số của bước 2.

Trên $S^2$, hai bản đồ chiếu nổi $\varphi_N$ và $\varphi_S$ của Chương 1 có miền $U_N = S^2 \setminus \{ N \}$ và $U_S = S^2 \setminus \{ S \}$. Đặt
$$ \psi_S(x, y, z) = h(2z + 1) , \qquad \psi_N(x, y, z) = h(-2z) . $$ {#eq:pou-sphere-partition}
Theo @lem:pou-step, $\psi_S + \psi_N = h(2z + 1) + h\big( 1 - (2z + 1) \big) = 1$. Hàm $\psi_S$ bằng $0$ ở nơi $z \le -1/2$, nên giá của nó nằm trong $U_S$. Hàm $\psi_N$ bằng $0$ ở nơi $z \ge 0$, nên giá của nó nằm trong $U_N$. Vậy $(\psi_N, \psi_S)$ là một phân hoạch đơn vị trơn phụ thuộc $(U_N, U_S)$. @fig:pou-sphere-partition tô màu hai hàm này.

::: figure fig:pou-sphere-partition {fig=g4-pou-sphere-partition width=1.0}
Phân hoạch đơn vị @eq:pou-sphere-partition trên $S^2$. (a) Hàm $\psi_S(x, y, z) = h(2z + 1)$, màu đậm ở nơi nó bằng $1$ và màu nhạt ở nơi nó bằng $0$; nó triệt tiêu trên chỏm $z \le -1/2$ quanh cực nam $S$. (b) Hàm $\psi_N = 1 - \psi_S$, triệt tiêu trên nửa mặt cầu trên. Mỗi giá tránh một cực, nên nó nằm trong miền của một bản đồ chiếu nổi.
:::

Bây giờ một hàm $f$ trên $S^2$ là tổng của $\psi_N f$ và $\psi_S f$. Hàm thứ nhất sống trong bản đồ $\varphi_N$, bản đồ này thấy toàn bộ giá của nó, còn hàm thứ hai sống trong bản đồ $\varphi_S$. Nhiều chứng minh trên đa tạp bắt đầu bằng cách tách này: chứng minh một khẳng định cho các hàm có giá trong một bản đồ, rồi cộng lại.

::: check chk:pou-partitions
1. Trên $\mathbb{R}$ với phủ $U_1 = (-\infty, 1)$ và $U_2 = (-1, \infty)$, hãy viết một phân hoạch đơn vị trơn phụ thuộc phủ này bằng hàm bậc thang $h$.
2. Hãy cho một dãy vét cạn compact của đĩa mở $\{ \lVert \mathbf{x} \rVert < 1 \}$ trong $\mathbb{R}^2$.
3. Vì sao không thể có phân hoạch đơn vị trơn nào trên $S^1$ phụ thuộc phủ gồm một cung $S^1 \setminus \{ (1, 0) \}$ và tập $\{ (1, 0) \}$?
:::
