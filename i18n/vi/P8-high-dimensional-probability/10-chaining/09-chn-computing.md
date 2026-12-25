---
title: "Tính tổng entropy"
source: content/P8-high-dimensional-probability/10-chaining/09-chn-computing.md
source_hash: "6b7163db"
translator: agent
reviewed_by: ""
---

Với một tập hữu hạn, khó tìm được các số phủ chính xác. Một cách chọn tham lam cho các lưới tốt với mọi bán kính trong một lần chạy: luôn thêm điểm xa các điểm trước đó nhất.

::: algorithm alg:chn-dudley (Tổng entropy bằng các lưới tham lam)
1. cho trước các điểm $t_1, \ldots, t_V$ với một khoảng cách $d$
2. đặt $j = 1$, $c_1 = t_1$, $Q = 0$ và $\rho_1 = \max_i d(t_i, c_1)$
3. trong khi $\rho_j > 0$, thực hiện
4. | cho $c_{j+1}$ là một điểm $t_i$ có khoảng cách lớn nhất đến tập $\{c_1, \ldots, c_j\}$
5. | đặt $\rho_{j+1} = \max_i \min_{l \le j+1} d(t_i, c_l)$
6. | cộng $(\rho_j - \rho_{j+1}) \sqrt{\log(j+1)}$ vào $Q$, và cộng $1$ vào $j$
7. trả về $Q$
:::

::: proposition prop:chn-greedy (Lưới tham lam tốt ở mỗi bán kính) {lean="none: Mathlib không có lưới tham lam"}
Cho $T = \{t_1, \ldots, t_V\}$. Cho $G(\varepsilon)$ là số $j$ nhỏ nhất có $\rho_j < \varepsilon$. Khi đó $N(T, d, \varepsilon) \le G(\varepsilon) \le N(T, d, \varepsilon/2)$. Vậy $Q = \int_0^\infty \sqrt{\log G(\varepsilon)} \, d\varepsilon$ thỏa mãn $I \le Q \le 2I$ với tích phân entropy $I$ của $T$.
:::

::: proof
Trong số các tâm, $j = G(\varepsilon)$ tâm đầu tiên tạo thành một lưới bán kính $\varepsilon$, vì $\rho_j < \varepsilon$. Với $j \ge 2$, mỗi tâm $c_i$ với $2 \le i \le j$ có khoảng cách $\rho_{i-1} \ge \rho_{j-1} \ge \varepsilon$ đến các tâm trước đó. Vậy $G(\varepsilon) \le P(T, d, \varepsilon) \le N(T, d, \varepsilon/2)$ theo @prop:rmn-packing. Tích phân của $\sqrt{\log N(T, d, \varepsilon/2)}$ là $2I$. Với $\rho_{j+1} < \varepsilon \le \rho_j$, ta có $G(\varepsilon) = j + 1$, và từ đó suy ra công thức cho $Q$.
:::

Với $X_t = \langle g, t \rangle$, suy ra $w(T) \le 4 \sqrt2 \, I \le 4 \sqrt 2 \, Q$. Các khoảng cách đến tập các tâm được giữ trong một danh sách, nên chi phí nhiều nhất là chừng $V^2$ lần tính khoảng cách.

```go file=examples/P8/chaining/chaining.go region=nets

// Nets lists the points in the greedy order, which starts at points[0] and
// then always takes a point with the largest distance from the points before
// it. The number radii[j] is the largest distance of a point from the first
// j+1 points of the order, and the last radius is 0.
func Nets(points [][]float64) (order []int, radii []float64) {
    near := make([]float64, len(points))
    for i := range near {
        near[i] = math.Inf(1)
    }
    next := 0
    for {
        order = append(order, next)
        near[next] = 0
        c := points[next]
        for i, p := range points {
            near[i] = min(near[i], Dist(p, c))
            if near[i] > near[next] {
                next = i
            }
        }
        radii = append(radii, near[next])
        if near[next] == 0 {
            return order, radii
        }
    }
}
```

Độ rộng của cùng tập này được @alg:gcp-width ước lượng từ các mẫu. Bảng dưới đây dành cho $200$ điểm Gauss chuẩn tắc trong $\mathbb{R}^n$ và $10000$ mẫu của $g$.

| $n$ | Tổng entropy $Q$ | Cận $4 \sqrt 2 \, Q$ | Ước lượng của $w(T)$ |
|---|---|---|---|
| $2$ | $5.58$ | $31.6$ | $3.38$ |
| $5$ | $8.53$ | $48.2$ | $5.64$ |
| $20$ | $18.15$ | $102.7$ | $12.46$ |

Trong cả ba trường hợp, $w(T)$ nằm giữa $Q/2$ và $Q$.

::: check chk:chn-computing
1. Hãy chạy @alg:chn-dudley bằng tay với các điểm $0, 1, 3$ trên đường thẳng, với $c_1 = 0$.
2. Số $Q$ thay đổi thế nào nếu mọi điểm được nhân với $2$? Còn $w(T)$ thay đổi thế nào?
:::
