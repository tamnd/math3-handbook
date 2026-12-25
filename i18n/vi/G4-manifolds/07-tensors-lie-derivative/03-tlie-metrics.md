---
title: Mêtric Riemann
source: content/G4-manifolds/07-tensors-lie-derivative/03-tlie-metrics.md
source_hash: "1c7a3911"
translator: agent
reviewed_by: ""
---

Một [[inner-product|tích trong]] trên một không gian vectơ đo độ dài và góc. Một mêtric Riemann đặt một tích trong như vậy lên mỗi không gian tiếp xúc của một đa tạp, và đòi hỏi nó biến thiên trơn theo điểm.

::: definition def:tlie-riemannian-metric (Mêtric Riemann)
Một **mêtric Riemann** trên một đa tạp trơn $M$ là một trường $2$-tensor hiệp biến đối xứng trơn $g$ trên $M$ xác định dương tại mỗi điểm: $g_p(v, v) > 0$ với mỗi $p \in M$ và mỗi $v \ne 0$ trong $T_pM$.
:::

::: lean def:tlie-riemannian-metric
:::

::: definition def:tlie-riemannian-manifold (Đa tạp Riemann)
Một **đa tạp Riemann** là một cặp $(M, g)$ gồm một đa tạp trơn $M$ và một mêtric Riemann $g$ trên $M$.
:::

::: lean def:tlie-riemannian-manifold
:::

Ta viết $\langle v, w \rangle_g = g_p(v, w)$ và $\lvert v \rvert_g = \sqrt{g_p(v, v)}$ với $v, w \in T_pM$. Trong một bản đồ,
$$ g = \sum_{i, j} g_{ij} \, dx^i \, dx^j , \qquad g_{ij} = g\Big( \frac{\partial}{\partial x^i}, \frac{\partial}{\partial x^j} \Big) , $$ {#eq:tlie-metric-components}
với các tích đối xứng của @eq:tlie-symmetric-product. Tại mỗi điểm, ma trận $(g_{ij})$ đối xứng và [[positive-definite|xác định dương]], và các phần tử của nó là các hàm trơn. Mêtric Euclid của $\mathbb{R}^n$ là $\bar{g} = (dx^1)^2 + \dots + (dx^n)^2$, tức tích vô hướng tại mỗi điểm. Trong tọa độ cực nó là $dr^2 + r^2 \, dt^2$, theo @eq:tlie-polar-metric.

## Mêtric cảm sinh

Phần lớn các mêtric trong chương này đến từ $\mathbb{R}^N$. Một vectơ tiếp xúc của một đa tạp con của $\mathbb{R}^N$ là một vectơ của $\mathbb{R}^N$, nên tích vô hướng đo được nó. Tổng quát hơn, một mêtric kéo lùi được dọc theo mỗi phép dìm (@def:sie-immersion).

::: proposition prop:tlie-induced-metric (Mêtric cảm sinh) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $F \colon M \to N$ là một phép dìm và $h$ là một mêtric Riemann trên $N$. Khi đó $F^*h$ là một mêtric Riemann trên $M$. Đặc biệt, một đa tạp con nhúng $M \subseteq \mathbb{R}^N$ có mêtric $\iota^*\bar{g}$, trong đó $\iota^*\bar{g}(v, w) = v \cdot w$ với mọi $v, w \in T_pM \subseteq \mathbb{R}^N$. Nếu $\psi$ là nghịch đảo của một bản đồ của $M$, các thành phần của mêtric này là
$$ g_{ij} = \frac{\partial \psi}{\partial u^i} \cdot \frac{\partial \psi}{\partial u^j} . $$ {#eq:tlie-induced-components}
:::

::: proof
Trường tensor $F^*h$ trơn và đối xứng, theo @eq:tlie-pullback-tensor. Với $v \ne 0$ trong $T_pM$, ta có $dF_p(v) \ne 0$ vì $dF_p$ đơn ánh, nên $(F^*h)_p(v, v) = h(dF_p v, dF_p v) > 0$. Với phép bao hàm $\iota$, ánh xạ $d\iota_p$ biến $v \in T_pM$ thành chính nó, xem như một vectơ của $\mathbb{R}^N$ (@prop:sie-tangent-subspace). Trong bản đồ, $\partial/\partial u^i$ đi tới cột $\partial\psi/\partial u^i$ của $D\psi$, và điều này cho @eq:tlie-induced-components.
:::

Mêtric $\iota^*\bar{g}$ là **mêtric cảm sinh** của đa tạp con. **Mêtric tròn** của mặt cầu $S^n$ là mêtric cảm sinh từ $\mathbb{R}^{n + 1}$. Trong kinh độ và vĩ độ $(\theta, \varphi)$ nó là $\cos^2\varphi \, d\theta^2 + d\varphi^2$, theo @eq:tlie-induced-components, và đây chính là @eq:ffm-sphere của G3. Trong bản đồ chiếu nổi nó có một dạng đơn giản.

::: proposition prop:tlie-round-metric (Mêtric tròn trong bản đồ chiếu nổi) {lean="none: thư viện này chưa phát biểu kết quả này"}
Trong bản đồ chiếu nổi $\varphi_N$ của @eq:smf-stereographic, với các tọa độ $(u, v)$, mêtric tròn của $S^2$ là
$$ g = \frac{4 \, (du^2 + dv^2)}{(1 + u^2 + v^2)^2} . $$ {#eq:tlie-round-metric}
:::

::: proof
Đặt $D = 1 + u^2 + v^2$. Nghịch đảo của bản đồ là
$$ \psi(u, v) = \Big( \frac{2u}{D}, \ \frac{2v}{D}, \ 1 - \frac{2}{D} \Big) . $$
Nó nằm trên $S^2$, và $\varphi_N(\psi(u, v)) = (u, v)$, vì $1 - z = 2/D$. Các đạo hàm riêng của nó là
$$ \frac{\partial\psi}{\partial u} = \frac{1}{D^2} \big( 2D - 4u^2, \ -4uv, \ 4u \big) , \qquad \frac{\partial\psi}{\partial v} = \frac{1}{D^2} \big( -4uv, \ 2D - 4v^2, \ 4v \big) . $$
Khi đó $D^4 g_{11} = (2D - 4u^2)^2 + 16u^2v^2 + 16u^2 = 4D^2 - 16u^2 D + 16u^2(u^2 + v^2 + 1) = 4D^2$. Tương tự, $D^4 g_{22} = 4D^2$, và
$$ D^4 g_{12} = -4uv(2D - 4u^2) - 4uv(2D - 4v^2) + 16uv = -16uvD + 16uv(u^2 + v^2 + 1) = 0 . $$
Vậy $g_{11} = g_{22} = 4/D^2$ và $g_{12} = 0$, theo @eq:tlie-induced-components.
:::

Ma trận của @eq:tlie-round-metric là một bội của ma trận đơn vị, nên bản đồ bảo toàn góc: nó là ánh xạ bảo giác của @prop:ffm-stereographic-conformal. Nó không bảo toàn độ dài. Một vectơ tại điểm $(u, v)$ có độ dài Euclid $\ell$ thì có độ dài $2\ell/D$ trên mặt cầu. Gần $0$, mặt cầu đo được gấp đôi mặt phẳng, còn ở xa $0$ nó đo được ít hơn nhiều. @fig:tlie-round-metric cho thấy hiệu ứng này trên các đường tròn: các đường tròn cùng một bán kính trên $S^2$ trở thành các đường tròn trong mặt phẳng lớn dần khi tâm của chúng đi xa khỏi $0$.

::: figure fig:tlie-round-metric {fig=g4-tlie-round-metric width=1.0}
Mêtric tròn trong bản đồ chiếu nổi. (a) Năm đường tròn trên $S^2$ có cùng bán kính $0.3$, đo trên mặt cầu, có tâm nằm trên một kinh tuyến tại các vĩ độ $-90°$, $-55°$, $-20°$, $15°$ và $50°$. (b) Ảnh của chúng qua $\varphi_N$. Các ảnh là những đường tròn. Với các đường tròn nhỏ, bán kính gần bằng $0.3 \, D/2$, với $D = 1 + u^2 + v^2$ tại ảnh của tâm. Các bán kính tăng từ khoảng $0.15$ tại gốc tọa độ tới khoảng $1.56$ tại vĩ độ $50°$, nơi $0.3 \, D/2$ chỉ là $1.28$.
:::

Mặt xuyến có hai mêtric mà ta sẽ so sánh. Mặt xuyến tròn xoay với các bán kính $a > b > 0$ (@eq:smf-torus) nhận từ $\mathbb{R}^3$ mêtric
$$ g_{\mathrm{rev}} = (a + b\cos v)^2 \, du^2 + b^2 \, dv^2 $$ {#eq:tlie-torus-metric}
trong các góc $(u, v)$, theo @exr:tlie-torus-metric. Tích $S^1 \times S^1 \subseteq \mathbb{R}^4$ của hai đường tròn đơn vị là ảnh của $(u, v) \mapsto (\cos u, \sin u, \cos v, \sin v)$. Các đạo hàm riêng của ánh xạ này trực chuẩn, nên mêtric cảm sinh của nó là
$$ g_{\mathrm{flat}} = du^2 + dv^2 . $$ {#eq:tlie-flat-torus}
Cả hai đều là mêtric trên cùng một đa tạp, mặt xuyến $T^2$, với cùng các bản đồ góc. Đối với $g_{\mathrm{flat}}$, phép tham số hóa bằng các góc ánh xạ mỗi hình vuông mở nhỏ lên một tập mở của $T^2$ mà không thay đổi độ dài nào. Xuyến dẹt là hình vuông với các cạnh đối diện được dán lại, tức mặt trừu tượng của @ex:egr-flat-torus. Đối với $g_{\mathrm{rev}}$, các đường tròn $v = \text{const}$ có độ dài $2\pi(a + b\cos v)$, thay đổi theo $v$. Các phần (b) và (c) của @fig:tlie-opening cho thấy sự khác biệt, và @exr:tlie-tori-not-isometric chứng minh rằng không có ánh xạ nào biến mêtric này thành mêtric kia.

## Mọi đa tạp đều có mêtric

Các tích trong trên một không gian vectơ tạo thành một nón lồi. Nếu $g_1$ và $g_2$ là các tích trong và $s, t \ge 0$ không đồng thời bằng $0$, thì $s g_1 + t g_2$ là một tích trong, vì $s g_1(v, v) + t g_2(v, v) > 0$ với $v \ne 0$. Một phân hoạch đơn vị tạo ra những tổng như vậy của các mêtric địa phương.

::: theorem thm:tlie-metric-exists (Sự tồn tại của mêtric Riemann) {lean="none: thư viện này có mêtric Riemann và các phân hoạch đơn vị trơn, nhưng không có kết quả này"}
Mọi đa tạp trơn $M$ đều có một mêtric Riemann.
:::

::: proof
Cho $(U_\alpha, \varphi_\alpha)$ là các bản đồ của một tập bản đồ của $M$. Trên $U_\alpha$, kéo lùi $g_\alpha = \varphi_\alpha^* \bar{g}$ của mêtric Euclid là một mêtric Riemann, theo @prop:tlie-induced-metric, vì một bản đồ là một vi phôi lên ảnh của nó. Theo @thm:pou-partition-exists, có một phân hoạch đơn vị trơn $(\psi_\alpha)$ với $\operatorname{supp} \psi_\alpha \subseteq U_\alpha$. Đặt
$$ g = \sum_\alpha \psi_\alpha \, g_\alpha , $$ {#eq:tlie-glued-metric}
trong đó $\psi_\alpha g_\alpha$ được hiểu là $0$ bên ngoài $U_\alpha$. Mỗi số hạng là một trường $2$-tensor đối xứng trơn trên $M$: trên $U_\alpha$ nó trơn, và nó bằng $0$ trên tập mở $M \setminus \operatorname{supp}\psi_\alpha$. Các giá hữu hạn địa phương, nên gần mỗi điểm chỉ có hữu hạn số hạng khác $0$, và $g$ trơn và đối xứng. Tại $p$, mỗi số hạng $\psi_\alpha(p) g_\alpha(v, v)$ không nhỏ hơn $0$. Có một $\psi_\alpha(p)$ dương, vì các $\psi_\alpha(p)$ có tổng bằng $1$. Với $v \ne 0$ số hạng đó dương, nên $g_p(v, v) > 0$.
:::

Đây là mêtric phân thớ @eq:vbd-bundle-metric của Chương 6 cho phân thớ $E = TM$ với các phép tầm thường hóa của các bản đồ. @fig:tlie-metric-glue cho thấy cách xây dựng này trên $S^1$, với hai bản đồ. Mêtric của định lý phụ thuộc vào nhiều lựa chọn, và một đa tạp có nhiều mêtric. Hình học Riemann của G8 nghiên cứu những tính chất nào của $(M, g)$ phụ thuộc vào $g$.

::: figure fig:tlie-metric-glue {fig=g4-tlie-metric-glue width=1.0}
Một mêtric trên $S^1$ được dán từ hai bản đồ, theo góc $\theta$. (a) Một phân hoạch đơn vị $\psi_1 + \psi_2 = 1$, với $\psi_1 = 0$ gần cực bắc $\theta = \pi/2$ và $\psi_2 = 0$ gần cực nam $\theta = -\pi/2$. (b) Các mêtric của các bản đồ chiếu nổi từ cực bắc và từ cực nam, $g_1 = d\theta^2/(1 - \sin\theta)^2$ và $g_2 = d\theta^2/(1 + \sin\theta)^2$, mỗi mêtric xác định ở ngoài một cực. Hình cũng cho thấy mêtric dán $g = (\psi_1 / (1 - \sin\theta)^2 + \psi_2 / (1 + \sin\theta)^2) \, d\theta^2$, trơn và dương trên toàn bộ $S^1$.
:::

## Độ dài và khoảng cách

::: definition def:tlie-length (Độ dài của một đường cong)
Cho $(M, g)$ là một đa tạp Riemann, và cho $\gamma \colon [a, b] \to M$ trơn từng khúc. Độ dài của nó là
$$ L_g(\gamma) = \int_a^b \lvert \gamma'(t) \rvert_g \, dt , $$ {#eq:tlie-length}
tức tổng các tích phân trên các khoảng của một phân hoạch mà trên đó $\gamma$ trơn.
:::

::: lean def:tlie-length
:::

Trong một bản đồ, $\lvert \gamma'(t) \rvert_g = \big( \sum_{i, j} g_{ij}(\gamma(t)) \, (\gamma^i)'(t) \, (\gamma^j)'(t) \big)^{1/2}$. Một phép đổi tham số không làm thay đổi độ dài, theo quy tắc đổi biến, vì tốc độ được nhân với $\lvert \phi'(s) \rvert$. Với mêtric cảm sinh của một đa tạp con của $\mathbb{R}^N$, đại lượng $\lvert \gamma'(t) \rvert_g$ là độ dài Euclid của $\gamma'(t)$. Vậy $L_g(\gamma)$ là [[arc-length|độ dài cung]] của $\gamma$ như một đường cong trong $\mathbb{R}^N$, và trên một mặt của G3 nó là độ dài của @def:ffm-length. Trong bản đồ chiếu nổi, đường tròn bán kính $\rho$ quanh $0$ có tốc độ $2\rho/(1 + \rho^2)$ đối với mêtric @eq:tlie-round-metric khi nó được chạy theo $t \mapsto (\rho\cos t, \rho\sin t)$, với tốc độ $\rho$ trong mặt phẳng. Vậy độ dài của nó trên $S^2$ là $4\pi\rho/(1 + \rho^2)$. Đây là một vĩ tuyến, và đường tròn đơn vị là xích đạo, có độ dài $2\pi$.

Nói chung tích phân này không có công thức tường minh, và ta tính nó bằng công thức Simpson.

::: algorithm alg:tlie-length (Độ dài của một đường cong trong một bản đồ)
Đầu vào: các thành phần $g_{ij}$ của một mêtric trong một bản đồ, như các hàm của $\mathbf{x}$; một đường cong trơn $\mathbf{c} \colon [a, b] \to \mathbb{R}^n$ trong bản đồ cùng với vận tốc $\mathbf{c}'$ của nó; một số khoảng $m$ chẵn.

1. Đặt $h = (b - a)/m$ và $t_k = a + kh$ với $k = 0, \dots, m$.
2. Tính các tốc độ $s_k = \big( \mathbf{c}'(t_k)^{\mathsf T} \, G(\mathbf{c}(t_k)) \, \mathbf{c}'(t_k) \big)^{1/2}$, với ma trận $G = (g_{ij})$.
3. Trả về $\frac{h}{3} \big( s_0 + 4s_1 + 2s_2 + 4s_3 + \dots + 2s_{m - 2} + 4s_{m - 1} + s_m \big)$.

Đầu ra: một xấp xỉ của $L_g(\mathbf{c})$. Nếu tốc độ trơn trên $[a, b]$, sai số là $O(h^4)$.
:::

```go file=examples/G4/metric/metric.go region=length
// Metric is a Riemannian metric on an open set of R^n, given by its matrix of components g_ij(x) at the point x.
type Metric func(x []float64) [][]float64

// Curve is a smooth curve in a chart: it returns the point c(t) and the velocity c'(t).
type Curve func(t float64) (x, v []float64)

// Speed returns |v|_g = sqrt(g_ij(x) v^i v^j), the length of the vector v at x for the metric g.
func Speed(g Metric, x, v []float64) float64 {
    G := g(x)
    s := 0.0
    for i := range v {
        for j := range v {
            s += G[i][j] * v[i] * v[j]
        }
    }
    return math.Sqrt(s)
}

// Length returns the length of the curve c on [a, b] for the metric g, by Simpson's rule with n subintervals
// (n is rounded up to an even number).
func Length(g Metric, c Curve, a, b float64, n int) float64 {
    if n%2 == 1 {
        n++
    }
    h := (b - a) / float64(n)
    s := 0.0
    for k := 0; k <= n; k++ {
        x, v := c(a + float64(k)*h)
        w := 2.0
        if k == 0 || k == n {
            w = 1
        } else if k%2 == 1 {
            w = 4
        }
        s += w * Speed(g, x, v)
    }
    return s * h / 3
}

// ImageLength returns the length of the polygon through the points psi(c(t_k)) for n + 1 equally spaced times on
// [a, b], an approximation of the length of the image of c under a map psi into R^N.
func ImageLength(psi func(x []float64) []float64, c Curve, a, b float64, n int) float64 {
    h := (b - a) / float64(n)
    x0, _ := c(a)
    p := psi(x0)
    s := 0.0
    for k := 1; k <= n; k++ {
        x, _ := c(a + float64(k)*h)
        q := psi(x)
        d := 0.0
        for i := range q {
            d += (q[i] - p[i]) * (q[i] - p[i])
        }
        s += math.Sqrt(d)
        p = q
    }
    return s
}
```

Các phép thử kiểm tra các vĩ tuyến trong bản đồ chiếu nổi so với $4\pi\rho/(1 + \rho^2)$, và các đường tròn $u = \text{const}$ và $v = \text{const}$ của mặt xuyến tròn xoay so với $2\pi b$ và $2\pi(a + b\cos v)$. Với một đường cong không có dạng đóng, chúng so sánh độ dài theo mêtric với độ dài của ảnh của đường cong trong $\mathbb{R}^3$, được tính như độ dài của một đường gấp khúc mịn. Hai giá trị khớp nhau tới $10^{-9}$, như @prop:tlie-induced-metric dự đoán.

Đường ngắn nhất từ $p$ tới $q$ đo khoảng cách giữa chúng.

::: definition def:tlie-riemannian-distance (Khoảng cách Riemann)
Cho $(M, g)$ là một đa tạp Riemann liên thông. **Khoảng cách Riemann** của $p, q \in M$ là
$$ d_g(p, q) = \inf \{ L_g(\gamma) : \gamma \text{ là một đường cong trơn từng khúc từ } p \text{ tới } q \} . $$ {#eq:tlie-distance}
:::

::: lean def:tlie-riemannian-distance
:::

Trên $\mathbb{R}^n$ với $\bar{g}$, ta có $d_g(p, q) = \lVert p - q \rVert$, vì đoạn thẳng là đường cong ngắn nhất. Trên $S^2$ với mêtric tròn, khoảng cách là góc $\arccos(p \cdot q)$ giữa hai điểm, tức độ dài của cung ngắn hơn của một đường tròn lớn (@exr:tlie-sphere-distance). @fig:tlie-distance so sánh cung này với một đường cong khác giữa cùng hai điểm đó.

::: figure fig:tlie-distance {fig=g4-tlie-distance width=1.0}
Hai đường cong trên $S^2$ với mêtric tròn, nối các điểm $p$ và $q$ ở vĩ độ $45°$ có kinh độ chênh nhau $90°$. (a) Cung của vĩ tuyến, có độ dài $\pi/(2\sqrt{2}) \approx 1.1107$, và cung của đường tròn lớn qua $p$ và $q$, có độ dài $\pi/3 \approx 1.0472$. (b) Cùng các đường cong đó trong bản đồ chiếu nổi, nơi đường tròn lớn là một cung của một đường tròn và vĩ tuyến là một cung quanh gốc tọa độ. Đường tròn lớn trông dài hơn trong bản đồ, nhưng mêtric @eq:tlie-round-metric cho nó trọng số nhỏ hơn.
:::

::: theorem thm:tlie-distance-metrizes (Khoảng cách Riemann cho tôpô) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $(M, g)$ là một đa tạp Riemann liên thông. Khi đó $d_g$ là một [[metric-space|mêtric]] trên $M$, và các tập mở của không gian mêtric $(M, d_g)$ chính là các tập mở của $M$.
:::

::: proof
Hai điểm bất kỳ $p$ và $q$ được nối bởi một đường cong trơn từng khúc. Các điểm mà $p$ có thể tới được theo cách này tạo thành một tập mở, vì mỗi điểm của một quả cầu bản đồ tới được tâm của nó dọc theo một đoạn thẳng trong bản đồ. Các điểm còn lại tạo thành một tập mở vì cùng lý do. Vì $M$ liên thông, mọi điểm đều tới được, và $d_g(p, q)$ hữu hạn. Một đường cong hằng cho $d_g(p, p) = 0$. Đảo chiều một đường cong cho $d_g(p, q) = d_g(q, p)$, và nối tiếp một đường cong bởi một đường cong khác cho bất đẳng thức tam giác.

Cố định $p$ và một bản đồ $\varphi$ tại $p$ với $\varphi(p) = 0$ mà ảnh chứa quả cầu đóng $\bar{B}_r$ bán kính $r$ quanh $0$. Đặt $W = \varphi^{-1}(B_r)$. Trong bản đồ, ánh xạ $(\mathbf{x}, \mathbf{v}) \mapsto \lvert \mathbf{v} \rvert_g$ liên tục và dương trên tập compact $\bar{B}_r \times S^{n - 1}$. Gọi $c > 0$ và $C$ là giá trị nhỏ nhất và giá trị lớn nhất của nó. Theo tính thuần nhất,
$$ c \, \lVert \mathbf{v} \rVert \le \lvert \mathbf{v} \rvert_g \le C \, \lVert \mathbf{v} \rVert \qquad \text{tại mỗi điểm của } \bar{B}_r . $$ {#eq:tlie-compare-norms}

Cho $\gamma$ là một đường cong trơn từng khúc từ $p$ tới $q$. Nếu $\gamma$ nằm trong $W$, thì $L_g(\gamma) \ge c$ nhân với độ dài Euclid của $\varphi \circ \gamma$, mà độ dài này ít nhất là $\lVert \varphi(q) \rVert$. Nếu không, gọi $t^*$ là thời điểm đầu tiên với $\gamma(t^*) \notin W$. Tập $\varphi^{-1}(\bar{B}_r)$ compact, nên nó đóng trong không gian Hausdorff $M$. Nó chứa $\gamma(t)$ với $t < t^*$, nên nó chứa $\gamma(t^*)$, và $\lVert \varphi(\gamma(t^*)) \rVert = r$. Phần của $\gamma$ cho tới $t^*$ có độ dài ít nhất là $cr$. Trong cả hai trường hợp $L_g(\gamma) \ge c \min(r, \lVert \varphi(q) \rVert)$, với $\lVert \varphi(q) \rVert$ được đọc là $r$ khi $q \notin W$. Đoạn thẳng $s \mapsto \varphi^{-1}(s\varphi(q))$ cho cận trên. Vậy
$$ d_g(p, q) \ge c \, \min(r, \lVert \varphi(q) \rVert) , \qquad d_g(p, q) \le C \, \lVert \varphi(q) \rVert \ \text{ với } q \in W . $$ {#eq:tlie-distance-bounds}
Với $q \ne p$ trong $W$, ta có $\varphi(q) \ne 0$, và với $q \notin W$ cận thứ nhất là $cr$. Vậy $d_g(p, q) > 0$, và $d_g$ là một mêtric.

Theo @eq:tlie-distance-bounds, quả cầu $B_{d}(p, \varepsilon)$ của mêtric $d_g$ nằm trong $\varphi^{-1}(B_{\varepsilon/c})$ khi $\varepsilon \le cr$, và nó chứa $\varphi^{-1}(B_{\varepsilon/C})$ khi $\varepsilon \le Cr$. Cho $U$ mở trong $M$ và $p \in U$. Chọn bản đồ nằm trong $U$. Khi đó $B_d(p, \varepsilon) \subseteq U$ với $\varepsilon$ nhỏ, nên $U$ mở đối với $d_g$. Ngược lại, cho $q \in B_d(p, \rho)$ và $\delta = \rho - d_g(p, q)$. Theo bao hàm thức thứ hai tại $q$, quả cầu $B_d(q, \delta)$ chứa một quả cầu bản đồ quanh $q$, và $B_d(q, \delta) \subseteq B_d(p, \rho)$ theo bất đẳng thức tam giác. Vậy mỗi quả cầu của $d_g$ mở trong $M$, và mỗi tập mở đối với $d_g$ cũng vậy.
:::

Mỗi đa tạp có một mêtric theo @thm:tlie-metric-exists, và mỗi thành phần của nó mở và liên thông. Trên một thành phần, $d_g$ cho tôpô. Giữa hai điểm thuộc hai thành phần khác nhau, ta đặt khoảng cách bằng $1$, và thay $d_g$ bởi $\min(d_g, 1)$. Kết quả là một mêtric cho tôpô của $M$. Vậy mọi đa tạp trơn là một [[metrizable-space|không gian khả mêtric]], như @exr:metz-manifold của G1 đã yêu cầu. Với các đa tạp tôpô, G1 thu được cùng kết quả này từ định lý Urysohn mà không cần mêtric nào.

## Phép đẳng cự

::: definition def:tlie-isometry (Phép đẳng cự)
Cho $(M, g)$ và $(N, h)$ là các đa tạp Riemann. Một **phép đẳng cự giữa các đa tạp Riemann** là một vi phôi $F \colon M \to N$ với $F^*h = g$, tức là $\langle dF_p v, dF_p w \rangle_h = \langle v, w \rangle_g$ với mọi $p$ và mọi $v, w \in T_pM$. Một vi phôi địa phương với $F^*h = g$ là một phép đẳng cự địa phương.
:::

::: lean def:tlie-isometry
:::

Một phép đẳng cự bảo toàn độ dài của các đường cong, vì $\lvert (F \circ \gamma)'(t) \rvert_h = \lvert dF(\gamma'(t)) \rvert_h = \lvert \gamma'(t) \rvert_g$. Nó ánh xạ các đường cong từ $p$ tới $q$ lên các đường cong từ $F(p)$ tới $F(q)$, nên nó bảo toàn khoảng cách: $d_h(F(p), F(q)) = d_g(p, q)$. Các phép đẳng cự từ $(M, g)$ lên chính nó tạo thành một nhóm với phép hợp thành.

::: example ex:tlie-sphere-isometries (Các phép đẳng cự của mặt cầu)
Cho $A$ là một ma trận trực giao cỡ $3 \times 3$. Ánh xạ tuyến tính $A$ bảo toàn tích vô hướng, nên nó ánh xạ $S^2$ lên chính nó, và thu hẹp $F$ của nó là một vi phôi của $S^2$. Vi phân của nó chính là $A$, trên các vectơ tiếp xúc với $S^2$. Vậy $\langle dF v, dF w \rangle = Av \cdot Aw = v \cdot w$, và $F$ là một phép đẳng cự của mêtric tròn. Các phép quay quanh một trục và ánh xạ xuyên tâm đối $\mathbf{x} \mapsto -\mathbf{x}$ là những ví dụ.
:::

::: example ex:tlie-so3-metric (Mêtric của nhóm các phép quay)
Nhóm $\mathrm{SO}(3)$ là một đa tạp con nhúng của không gian ma trận $\mathbb{R}^{3 \times 3} = \mathbb{R}^9$, theo @prop:sie-orthogonal-group. Tích vô hướng của $\mathbb{R}^9$ là $\langle A, B \rangle = \operatorname{tr}(A^{\mathsf T} B)$, và $\mathrm{SO}(3)$ nhận mêtric cảm sinh của nó. Với một phép quay $R$, các ánh xạ $A \mapsto RA$ và $A \mapsto AR$ là các ánh xạ tuyến tính của $\mathbb{R}^9$ bảo toàn tích này: $\operatorname{tr}((RA)^{\mathsf T} RB) = \operatorname{tr}(A^{\mathsf T} R^{\mathsf T} R B) = \operatorname{tr}(A^{\mathsf T} B)$, và tương tự cho $AR$ theo tính chất hoán vị vòng quanh của vết. Chúng ánh xạ $\mathrm{SO}(3)$ lên chính nó, nên chúng là các phép đẳng cự. Một mêtric có tính chất này được gọi là song bất biến. Chương 12 dùng các mêtric song bất biến trên các nhóm Lie.
:::

::: check chk:tlie-metrics
1. $g = du^2 + 2 \, du \, dv + dv^2$ có phải là một mêtric Riemann trên $\mathbb{R}^2$ không? Còn $du^2 + du \, dv + dv^2$ thì sao?
2. Dùng @eq:tlie-induced-components để tìm mêtric cảm sinh trên đồ thị của $f(x, y) = x^2 + y^2$, trong bản đồ $(x, y)$.
3. Trong bản đồ chiếu nổi, đoạn thẳng từ $(0, 0)$ tới $(1, 0)$ dài bao nhiêu đối với mêtric tròn? Nó là đường cong nào trên $S^2$?
:::
