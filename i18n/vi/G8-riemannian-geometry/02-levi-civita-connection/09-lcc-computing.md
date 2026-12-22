---
title: "Tính phép vận chuyển"
source: content/G8-riemannian-geometry/02-levi-civita-connection/09-lcc-computing.md
source_hash: "b79c6cc8"
translator: agent
reviewed_by: ""
---

Một chương trình tính phép vận chuyển cần hai phần: các ký hiệu Christoffel của một mêtric cho bởi công thức, và một phương pháp cho phương trình tuyến tính @eq:lcc-parallel-equation. Gói chương trình là `examples/G8/connection`.

## Các ký hiệu Christoffel

Các ký hiệu này cần các đạo hàm cấp một của $g_{ij}$. Một số đối ngẫu $a + \sum_i a_i \varepsilon_i$ với $\varepsilon_i \varepsilon_j = 0$ mang một giá trị và mọi đạo hàm riêng của nó. Phép nhân các số đối ngẫu là quy tắc tích, và một hàm $h$ tác động bởi $h(a) + h'(a) \sum_i a_i \varepsilon_i$. Nếu bạn tính công thức của $g_{ij}$ tại $x^i + \varepsilon_i$, kết quả chứa $g_{ij}(x)$ và mọi $\partial_l g_{ij}(x)$, không có sai số nào ngoài sai số làm tròn.

::: algorithm alg:lcc-christoffel (Các ký hiệu Christoffel của một mêtric)
Đầu vào: một mêtric $g$ trên các số đối ngẫu và một điểm $x$.

1. Tính $h = g(x^1 + \varepsilon_1, \dots, x^n + \varepsilon_n)$.
2. Tính ma trận nghịch đảo $(g^{kl})$ của ma trận các giá trị của $h$.
3. Trả về các tổng trong @eq:lcc-christoffel, với $\partial_l g_{ij}$ đọc từ $h$.
:::

```go file=examples/G8/connection/connection.go region=christoffel
// Christoffel returns the symbols G[k][i][j] of the Levi-Civita connection of the metric g at the point x.
func Christoffel(g Metric, x []float64) [][][]float64 {
    n := len(x)
    at := make([]Dual, n)
    for i, v := range x {
        at[i] = Var(v, i)
    }
    h := g(at) // h[i][j].D[l] is the derivative of g_ij in the direction l
    inv := inverse(h)
    G := make([][][]float64, n)
    for k := range G {
        G[k] = make([][]float64, n)
        for i := range G[k] {
            G[k][i] = make([]float64, n)
            for j := range G[k][i] {
                for l := range n {
                    G[k][i][j] += inv[k][l] * (h[j][l].D[i] + h[i][l].D[j] - h[i][j].D[l]) / 2
                }
            }
        }
    }
    return G
}
```

## Các bước Runge-Kutta

::: algorithm alg:lcc-transport (Phép vận chuyển dọc theo một đường cong)
Đầu vào: một mêtric $g$, một đường cong $c$, một vectơ $v$ tại $c(a)$, và số bước $n$.

1. Đặt $F(t, v)^k = -\Gamma^k_{ij}(c(t)) \, \dot{c}^i(t) \, v^j$, như trong @eq:lcc-along-chart.
2. Trong mỗi bước có độ dài $h = (b - a)/n$, tính $F$ bốn lần theo quy tắc Runge-Kutta, rồi cộng vào $v$ trung bình có trọng số nhân với $h$.
3. Trả về $v$ sau $n$ bước.
:::

Hàm `Transport` của gói này làm đúng như vậy. Sai số sau toàn bộ đường cong xấp xỉ một hằng số nhân với $h^4$. Vĩ tuyến ở góc $60^\circ$ là một phép thử, vì kết quả chính xác là $-v$. @fig:lcc-error cho thấy sai số với từ $4$ đến $256$ bước. Khi độ dài bước giảm một nửa, sai số giảm theo hệ số $16.0$.

::: figure fig:lcc-error {fig=g8-lcc-error width=0.8}
Sai số của chương trình sau một vòng quanh vĩ tuyến ở góc $60^\circ$ trên mặt cầu, theo số bước $n$, trên hai thang lôgarit. Sai số là $9.9 \cdot 10^{-3}$ với $n = 4$ và $5.9 \cdot 10^{-10}$ với $n = 256$. Đường thẳng có hệ số góc $-4$.
:::

## Hai phép thử

Trên một mặt có định hướng, phép vận chuyển quanh biên định hướng dương của một miền đơn quay mỗi vectơ một góc $\int K \, dA$, sai khác các bội của $2\pi$ (@thm:lgb-holonomy). Trên mặt cầu, đây là @eq:lcc-latitude-angle. Trên ellipsoid của @fig:lcc-transport, lấy các đường cong $(\varphi, \theta) = (1.2 + r \cos t, \, 0.5 + r \sin t)$. Chương trình tính góc bằng phép vận chuyển với $300$ bước, và tính tích phân của $K$ trên đĩa bằng một tổng riêng.

| $r$ | Góc tính bằng phép vận chuyển | Tích phân của $K$ |
| --- | --- | --- |
| 0.1 | 0.040584 | 0.040584 |
| 0.4 | 0.656210 | 0.656210 |
| 0.5 | 1.016184 | 1.016184 |

Các thành phần của một vectơ song song thay đổi ngay cả khi độ dài của vectơ không đổi. Vì thế, hãy kiểm tra độ dài bằng $g_{ij} v^i v^j$, không phải bằng $\sum_i (v^i)^2$.

::: check chk:lcc-computing
1. Tính $\sin(x + \varepsilon)$ và $1/(x + \varepsilon)$ với $\varepsilon^2 = 0$.
2. Sai số là $3.9 \cdot 10^{-5}$ với $16$ bước. Với $160$ bước, nó khoảng bao nhiêu?
:::
