---
title: Phơi bày cạnh và phơi bày đỉnh
source: content/D4-probabilistic-method/07-exposure-martingales/02-expo-exposure.md
source_hash: "eccaf03a"
translator: agent
reviewed_by: ""
---

Một hàm của $G(n, p)$ là một hàm của $N = \binom{n}{2}$ biến chỉ báo độc lập, mỗi biến ứng với một cặp đỉnh. Ta làm lộ các biến chỉ báo này theo một thứ tự cố định và theo dõi trung bình có điều kiện của hàm. Điều này cho một martingale bắt đầu tại trung bình và kết thúc tại giá trị của hàm.

## Martingale phơi bày

Trong cả chương, các cặp của $[n]$ được xếp theo thứ tự
$$ \{1, 2\}, \ \{1, 3\}, \ \{2, 3\}, \ \{1, 4\}, \ \{2, 4\}, \ \{3, 4\}, \ \{1, 5\}, \ \dots , $$
tức là xếp theo đỉnh lớn hơn trước rồi theo đỉnh nhỏ hơn. Ta gọi chúng là $e_1, \dots, e_N$. Có $\binom{i}{2}$ cặp đầu tiên là các cặp nằm trong $[i]$. Với một đồ thị $G$ trên $[n]$, đặt $I_j(G)$ bằng 1 nếu $e_j$ là một cạnh của $G$ và bằng 0 nếu không.

::: definition def:expo-exposure (Martingale phơi bày) {lean="none: the exposure filtrations of `G(n, p)` need the coordinates of `binomialRandom`, not in Mathlib"}
Cho $f$ là một hàm thực trên các đồ thị có tập đỉnh $[n]$, và cho $G = G(n, p)$.

1. Với $0 \le i \le N$, đặt $\mathcal{F}_i = \sigma(I_1(G), \dots, I_i(G))$ và $X_i = \mathbb{E}[f(G) \mid \mathcal{F}_i]$. Dãy $X_0, \dots, X_N$ là **martingale phơi bày cạnh** của $f$.
2. Với $1 \le i \le n$, đặt $\mathcal{F}'_i = \mathcal{F}_{\binom{i}{2}}$, tức là $\sigma$-đại số của các cặp nằm trong $[i]$, và $Y_i = \mathbb{E}[f(G) \mid \mathcal{F}'_i]$. Dãy $Y_1, \dots, Y_n$ là **martingale phơi bày đỉnh** của $f$.
:::

Cả hai đều là một **martingale phơi bày** của $f$. Không gian là hữu hạn, nên các trung bình có điều kiện là các giá trị trung bình (P1, @def:conditional-expectation). Với $a \in \{0, 1\}^i$, gọi $g_i(a)$ là trung bình của $f$ trên $G(n, p)$ khi biết $I_j(G) = a_j$ với $j \le i$:
$$ g_i(a) = \sum_{b \in \{0, 1\}^{N - i}} f(G_{a b}) \, p^{|b|} (1 - p)^{N - i - |b|} , $$ {#eq:expo-average}
trong đó $G_{ab}$ là đồ thị có các biến chỉ báo $a_1, \dots, a_i, b_1, \dots, b_{N - i}$ và $|b|$ là số chữ số 1 trong $b$. Khi đó $X_i = g_i(I_1(G), \dots, I_i(G))$ và $Y_i = X_{\binom{i}{2}}$.

::: proposition prop:expo-doob-exposure (Martingale phơi bày là martingale Doob) {lean="none: rests on def:expo-exposure"}
Cho $f$ và $G$ như trong @def:expo-exposure.

1. Dãy $(X_i)$ là một martingale đối với bộ lọc $(\mathcal{F}_i)$, với $X_0 = \mathbb{E}[f(G)]$ và $X_N = f(G)$.
2. Dãy $(Y_i)$ là một martingale đối với $(\mathcal{F}'_i)$, với $Y_1 = \mathbb{E}[f(G)]$ và $Y_n = f(G)$.
3. Nếu $|f(H) - f(H')| \le 1$ mỗi khi $H$ và $H'$ khác nhau đúng ở một cặp thì $|X_i - X_{i-1}| \le 1$ với $1 \le i \le N$. Nếu $|f(H) - f(H')| \le 1$ mỗi khi $H$ và $H'$ chỉ khác nhau ở các cặp chứa một đỉnh thì $|Y_i - Y_{i-1}| \le 1$ với $2 \le i \le n$.
:::

::: proof
1. Các $\sigma$-đại số $\mathcal{F}_i$ tăng dần, nên chúng tạo thành một bộ lọc (P3, @def:mart-filtration). Biến $X_i$ là trung bình có điều kiện của biến bị chặn $f(G)$ khi biết $\mathcal{F}_i$, nên $(X_i)$ là martingale Doob của phần 4 trong P3, @prop:mart-examples. Vì $\sigma$-đại số $\mathcal{F}_0$ tầm thường nên $X_0 = \mathbb{E}[f(G)]$. Các biến chỉ báo của mọi cặp xác định $G$, nên $X_N = f(G)$.

2. Dãy $(\mathcal{F}'_i)$ là một dãy con của $(\mathcal{F}_i)$, nên lập luận trên vẫn áp dụng được. Không có cặp nào nằm trong $[1]$, nên $\mathcal{F}'_1$ tầm thường.

3. Theo @eq:expo-average và tính độc lập của các biến chỉ báo, $g_{i-1}(a) = (1 - p) \, g_i(a, 0) + p \, g_i(a, 1)$. Mỗi đồ thị $G_{a0b}$ chỉ khác $G_{a1b}$ ở cặp $e_i$, nên $|g_i(a, 1) - g_i(a, 0)| \le 1$. Do đó $X_i - X_{i-1}$ bằng $p (g_i(a, 0) - g_i(a, 1))$ hoặc $(1 - p)(g_i(a, 1) - g_i(a, 0))$, và giá trị tuyệt đối của nó không quá 1. Với phơi bày đỉnh, đặt $k = \binom{i - 1}{2}$ và $r = i - 1$, là số cặp $\{j, i\}$ với $j < i$. Tương tự, $g_k(a)$ là một trung bình có trọng số của các giá trị $g_{k + r}(a, c)$ với $c \in \{0, 1\}^r$. Hai giá trị như vậy khác nhau không quá 1, vì các đồ thị chỉ khác nhau ở các cặp tại đỉnh $i$. Vậy $Y_i = g_{k + r}(a, c)$ cách trung bình $Y_{i-1}$ của chúng không quá 1.
:::

::: example ex:expo-clique-four (Số clique trên bốn đỉnh)
Gọi $\omega(G)$ là số clique của $G$, tức là cỡ lớn nhất của một clique, và cho $G = G(4, 1/2)$. Trong 64 đồ thị trên $[4]$, có 1 đồ thị với $\omega = 1$, 40 đồ thị với $\omega = 2$, 22 đồ thị với $\omega = 3$ và 1 đồ thị với $\omega = 4$. Vậy $X_0 = \mathbb{E}[\omega(G)] = 151/64 \approx 2.36$. Nếu $\{1, 2\}$ là một cạnh thì còn lại 32 đồ thị, và $X_1 = 81/32$. Thêm hay xóa một cạnh làm $\omega$ thay đổi không quá 1, nên mỗi bước có độ lớn không quá 1. @fig:expo-exposure cho thấy toàn bộ cây các trung bình có điều kiện.
:::

::: figure fig:expo-exposure {fig=d4-expo-exposure width=1}
Martingale phơi bày cạnh của số clique của $G(4, 1/2)$. Mỗi trung bình có điều kiện là trung bình cộng của hai nút con. Đường được đánh dấu đi theo đồ thị có các cạnh $\{1, 2\}, \{1, 3\}, \{1, 4\}, \{3, 4\}$ (hạt giống 7): $151/64, 81/32, 11/4, 19/8, 11/4, 5/2, 3$.
:::

Các trung bình trong @eq:expo-average cho một thuật toán với các đồ thị nhỏ.

::: algorithm alg:expo-exposure-path (Đường đi của một martingale phơi bày)
1. với mỗi $x \in \{0, 1\}^N$, đặt $a[x] = f(G_x)$, trong đó $G_x$ có cạnh $e_j$ khi $x_j = 1$
2. đặt $X_N = a[x^*]$, trong đó $x^*$ chứa các biến chỉ báo của đồ thị đã cho
3. với $k = N, N - 1, \dots, 1$: thay mỗi $a[x]$, với $x$ được đánh chỉ số bởi $k - 1$ biến chỉ báo đầu tiên của nó, bằng $(1 - p) \, a[x, 0] + p \, a[x, 1]$, và đặt $X_{k-1}$ là giá trị tại $k - 1$ biến chỉ báo đầu tiên của $x^*$
4. trả về $X_0, \dots, X_N$
:::

Chương trình cần $2^N$ giá trị, nên nó dừng ở $n = 7$, với $N = 21$.

```go file=examples/D4/martingale/martingale.go region=exposure
// ExposurePath gives the edge exposure martingale X_0, ..., X_m of f for G(n, p) along the graph g, where n = g.N,
// m = C(n, 2) and the edges come in the order of Edges: X_i is the mean of f over G(n, p) given that the first i
// edges agree with g. The vertex exposure martingale at vertex i is X_{C(i, 2)}. It needs n <= MaxExposure and 0 <= p <= 1.
func ExposurePath(g Graph, p float64, f func(Graph) float64) ([]float64, error) {
    if g.N < 0 || g.N > MaxExposure {
        return nil, ErrSize
    }
    if !(p >= 0 && p <= 1) {
        return nil, ErrProb
    }
    edges := Edges(g.N)
    m := len(edges)
    // a[x] is f of the graph in which edge j is present when bit j of x is set.
    a := make([]float64, 1<<uint(m))
    h, _ := NewGraph(g.N)
    for x := range a {
        for v := range h.Adj {
            h.Adj[v] = 0
        }
        for j, e := range edges {
            if x>>uint(j)&1 == 1 {
                h.Toggle(e[0], e[1])
            }
        }
        a[x] = f(h)
    }
    // own holds the edges of g as a bit set in the same order.
    own := 0
    for j, e := range edges {
        if g.HasEdge(e[0], e[1]) {
            own |= 1 << uint(j)
        }
    }
    path := make([]float64, m+1)
    path[m] = a[own]
    for k := m - 1; k >= 0; k-- {
        // Average out edge k: then a[x] for x < 2^k is the mean given the edges 0, ..., k-1 of x.
        half := 1 << uint(k)
        for x := 0; x < half; x++ {
            a[x] = (1-p)*a[x] + p*a[x+half]
        }
        path[k] = a[own&(half-1)]
    }
    return path, nil
}
```

Phép thử `TestExposurePath` chạy chương trình cho số clique trên $G(4, 1/2)$. Nó kiểm tra rằng đường đi bắt đầu tại trung bình, kết thúc tại $\omega$, và di chuyển không quá 1 ở mỗi bước. Nó cũng kiểm tra đúng đường đi của @fig:expo-exposure.

## Hàm Lipschitz của đồ thị

Phần 3 của @prop:expo-doob-exposure gợi ý một cái tên cho hai điều kiện trên.

::: definition def:expo-lipschitz (Hàm Lipschitz theo cạnh và theo đỉnh)
Cho $f$ là một hàm thực trên các đồ thị có tập đỉnh $[n]$.

1. Hàm $f$ là một **hàm Lipschitz theo cạnh** nếu $|f(H) - f(H')| \le 1$ với mọi đồ thị $H$ và $H'$ khác nhau đúng ở một cặp.
2. Hàm $f$ là một **hàm Lipschitz theo đỉnh** nếu $|f(H) - f(H')| \le 1$ với mọi đồ thị $H$ và $H'$ trùng nhau trên mọi cặp không chứa đỉnh $v$, với một $v \in [n]$ nào đó.
:::

::: lean def:expo-lipschitz
:::

Một hàm Lipschitz theo đỉnh thì Lipschitz theo cạnh, vì mỗi cặp chứa một đỉnh. Số cạnh là Lipschitz theo cạnh nhưng không Lipschitz theo đỉnh khi $n \ge 3$. Sắc số là Lipschitz theo đỉnh. Thật vậy, nếu $H$ và $H'$ trùng nhau ngoài đỉnh $v$, ta tô $H' - v$ như $H - v$ và cho $v$ một màu mới, nên $\chi(H') \le \chi(H - v) + 1 \le \chi(H) + 1$. Lập luận này cũng áp dụng cho số clique và số độc lập. Đây là các [[lipschitz-map|ánh xạ Lipschitz]] với hằng số 1 (N3, @def:mcont-lipschitz) đối với khoảng cách đếm số cặp hoặc số đỉnh mà tại đó hai đồ thị khác nhau.

## Bất đẳng thức hiệu bị chặn

Định lý sau là công cụ chính của chương.

::: theorem thm:expo-bounded-differences (Bất đẳng thức hiệu bị chặn) {lean="none: McDiarmid's inequality is not in Mathlib; the martingale proof is long"}
Cho $\xi_1, \dots, \xi_N$ là các biến ngẫu nhiên độc lập, trong đó $\xi_k$ nhận giá trị trong một tập hữu hạn $\Omega_k$. Cho $f \colon \Omega_1 \times \cdots \times \Omega_N \to \mathbb{R}$, và cho $c_1, \dots, c_N \ge 0$ thỏa $|f(x) - f(x')| \le c_k$ mỗi khi $x$ và $x'$ chỉ khác nhau ở tọa độ $k$. Đặt $C = \sum_{k=1}^N c_k^2 > 0$ và $Z = f(\xi_1, \dots, \xi_N)$. Khi đó với mỗi $t > 0$,
$$ \mathbb{P}(Z - \mathbb{E}Z \ge t) \le e^{-2t^2/C} \qquad \text{và} \qquad \mathbb{P}(Z - \mathbb{E}Z \le -t) \le e^{-2t^2/C} . $$ {#eq:expo-bounded-differences}
:::

::: proof
Với $0 \le k \le N$ và $x_j \in \Omega_j$, đặt $g_k(x_1, \dots, x_k) = \mathbb{E}[f(x_1, \dots, x_k, \xi_{k+1}, \dots, \xi_N)]$, một tổng hữu hạn. Đặt $M_k = g_k(\xi_1, \dots, \xi_k)$. Khi đó $M_0 = \mathbb{E}Z$ và $M_N = Z$, và $(M_k)$ là martingale Doob của $Z$ đối với $\sigma(\xi_1, \dots, \xi_k)$.

Cố định $k \ge 1$ và $y = (x_1, \dots, x_{k-1})$. Vì $\xi_k$ độc lập với các biến khác nên $g_{k-1}(y) = \mathbb{E}[g_k(y, \xi_k)]$. Đặt $h(\omega) = g_k(y, \omega) - g_{k-1}(y)$ với $\omega \in \Omega_k$. Khi đó $\mathbb{E}[h(\xi_k)] = 0$. Với $\omega, \omega' \in \Omega_k$, hiệu $g_k(y, \omega) - g_k(y, \omega')$ là một trung bình của các hiệu của $f$ tại những điểm chỉ khác nhau ở tọa độ $k$, nên $|h(\omega) - h(\omega')| \le c_k$. Vậy $h(\xi_k)$ nằm trong khoảng $[a, a + c_k]$ với $a = \min h$, và bổ đề Hoeffding (P1, @lem:lln-hoeffding-lemma) cho
$$ \mathbb{E}\big[ e^{s h(\xi_k)} \big] \le e^{s^2 c_k^2/8} \qquad \text{với } s \in \mathbb{R} . $$
Khi biết $(\xi_1, \dots, \xi_{k-1}) = y$, bước $M_k - M_{k-1}$ bằng $h(\xi_k)$, và $\xi_k$ vẫn có cùng phân phối. Lấy tổng theo $y$,
$$ \mathbb{E}\big[ e^{s (M_k - M_0)} \big] = \sum_y \mathbb{P}\big( (\xi_1, \dots, \xi_{k-1}) = y \big) \, e^{s (g_{k-1}(y) - M_0)} \, \mathbb{E}\big[ e^{s h(\xi_k)} \big] \le e^{s^2 c_k^2/8} \, \mathbb{E}\big[ e^{s (M_{k-1} - M_0)} \big] . $$
Bằng quy nạp theo $k$, ta được $\mathbb{E}[e^{s(Z - \mathbb{E}Z)}] \le e^{s^2 C/8}$. Với $s > 0$, bất đẳng thức Markov (P1, @thm:markov-inequality) cho $\mathbb{P}(Z - \mathbb{E}Z \ge t) \le e^{-st + s^2 C/8}$. Chọn $s = 4t/C$ ta được $e^{-2t^2/C}$. Với đuôi dưới, ta áp dụng điều này cho $-f$, hàm có cùng các hằng số.
:::

Với một tổng các biến độc lập nhận hữu hạn giá trị, $\xi_k \in [a_k, b_k]$, định lý cho bất đẳng thức Hoeffding (P1, @thm:hoeffding), với $c_k = b_k - a_k$. Phần 2 của P3, @prop:mart-azuma cho số mũ $-t^2/(2C)$, nhỏ hơn bốn lần, vì nó chặn mỗi bước bởi $|D_k| \le c_k$ chứ không bởi một khoảng có độ dài $c_k$. P3, @exr:mart-mcdiarmid phác thảo cùng cải tiến này. Định lý cũng đúng cho các biến trong những không gian đo được tùy ý [@mcdiarmid1989].

Với một hàm của $G(n, p)$, có hai cách chọn tọa độ tự nhiên.

::: corollary cor:expo-graph-lipschitz (Hàm Lipschitz của đồ thị ngẫu nhiên) {lean="none: rests on thm:expo-bounded-differences"}
Cho $G = G(n, p)$ với $n \ge 2$, đặt $N = \binom{n}{2}$, và cho $\lambda > 0$.

1. Nếu $f$ là Lipschitz theo cạnh thì $\mathbb{P}\big( f(G) - \mathbb{E}f(G) \ge \lambda \sqrt{N} \big) \le e^{-2\lambda^2}$.
2. Nếu $f$ là Lipschitz theo đỉnh thì $\mathbb{P}\big( f(G) - \mathbb{E}f(G) \ge \lambda \sqrt{n - 1} \big) \le e^{-2\lambda^2}$.

Các cận tương tự đúng cho $\mathbb{P}(f(G) - \mathbb{E}f(G) \le -\lambda \sqrt{N})$ và $\mathbb{P}(f(G) - \mathbb{E}f(G) \le -\lambda \sqrt{n - 1})$.
:::

::: proof
1. Lấy $N$ biến chỉ báo $I_j(G)$ làm các biến, với $\Omega_j = \{0, 1\}$ và $c_j = 1$. Khi đó $C = N$, và @thm:expo-bounded-differences với $t = \lambda \sqrt{N}$ cho cận cần tìm.
2. Với $k = 2, \dots, n$, gọi $\xi_k$ là vectơ các biến chỉ báo của các cặp $\{j, k\}$ với $j < k$, nhận giá trị trong $\Omega_k = \{0, 1\}^{k - 1}$. Có $n - 1$ vectơ này, chúng độc lập vì dùng những tập cặp rời nhau, và cùng nhau chúng xác định $G$. Đổi $\xi_k$ chỉ làm thay đổi các cặp tại đỉnh $k$, nên $c_k = 1$, $C = n - 1$, và $t = \lambda \sqrt{n - 1}$ cho cận cần tìm.
:::

Các martingale trong hai chứng minh trên là martingale phơi bày cạnh và martingale phơi bày đỉnh của $f$. Dạng theo đỉnh cho một cửa sổ cỡ $\sqrt{n}$ thay cho $n$, nhưng nó cần điều kiện mạnh hơn.

::: example ex:expo-triangles (Số tam giác)
Gọi $T$ là số tam giác của $G(30, 1/2)$. Khi đó $\mathbb{E}T = \binom{30}{3}/8 = 507.5$, và mỗi cặp nằm trong 28 tam giác, nên đổi một cặp làm $T$ thay đổi không quá 28. Vậy $T/28$ là Lipschitz theo cạnh, và phần 1 của @cor:expo-graph-lipschitz với cả hai đuôi cho
$$ \mathbb{P}(|T - 507.5| \ge 28 s) \le 2 e^{-2 s^2/435} \qquad \text{với } s > 0 . $$
Cận này chỉ nhỏ hơn 1 khi $s > 12.2$, và chỉ nhỏ hơn 0.05 khi $s > 28.3$. Phương sai của $T$ là $5582.5$, nên độ lệch chuẩn của nó vào khoảng $74.7$, tức là $2.67$ theo đơn vị 28. @fig:expo-bounded so sánh cận này với các mẫu.
:::

::: figure fig:expo-bounded {fig=d4-expo-bounded width=1}
Số tam giác $T$ của $G(30, 1/2)$: tỉ lệ trong 2000 mẫu (hạt giống 8) có $|T - 507.5| \ge 28 s$, so với cận $\min(1, 2e^{-2s^2/435})$ của @ex:expo-triangles. Tỉ lệ quan sát được là 0.4585 tại $s = 2$ và 0.1285 tại $s = 4$.
:::

Cận này có đúng dạng Gauss nhưng sai thang đo, vì định lý phải trả giá cho cặp xấu nhất.

::: check chk:expo-exposure
1. Hãy tìm $X_1$ trong @ex:expo-clique-four khi $\{1, 2\}$ không phải là một cạnh.
2. Số đỉnh cô lập của một đồ thị có Lipschitz theo cạnh không? Có Lipschitz theo đỉnh không?
3. @thm:expo-bounded-differences cho gì với số lần ra mặt ngửa trong 100 lần tung một đồng xu cân đối, với $t = 15$?
:::
