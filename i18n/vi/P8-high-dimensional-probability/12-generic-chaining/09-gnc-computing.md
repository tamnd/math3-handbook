---
title: "Tính toán"
source: content/P8-high-dimensional-probability/12-generic-chaining/09-gnc-computing.md
source_hash: "cab23baa"
translator: agent
reviewed_by: ""
---

Để chặn trên $\gamma_2$, chỉ cần một dãy tốt. Phương pháp sau đây là tham lam, giống như @alg:chn-dudley, nhưng tâm tiếp theo là điểm có tổng lớn nhất tính đến lúc đó.

::: algorithm alg:gnc-partition (Dãy phân hoạch tham lam)
1. cho trước các điểm $t_1, \ldots, t_V$ có một khoảng cách $d$
2. cho $c_1$ là một điểm mà khoảng cách lớn nhất từ điểm đó đến các điểm khác là nhỏ nhất, và $T_0 = \{c_1\}$
3. đặt $c(t) = c_1$ và $s(t) = d(t, c_1)$ với mỗi điểm $t$
4. với $m = 1, 2, \ldots$, trong khi còn có $d(t, c(t)) > 0$, thực hiện
5. | đặt $T_m = T_{m-1}$
6. | trong khi $\lvert T_m \rvert < 2^{2^m}$ và còn có $d(t, c(t)) > 0$, thực hiện
7. | | cho $q$ là một điểm có $d(q, c(q)) > 0$ và có giá trị $s(q) + 2^{m/2} d(q, c(q))$ lớn nhất
8. | | cho $c' = c(q)$; với mỗi $t$ có $c(t) = c'$ và $d(t, q) < d(t, c(t))$, đặt $c(t) = q$
9. | | thêm $q$ vào $T_m$
10. | cộng $2^{m/2} d(t, c(t))$ vào $s(t)$ với mỗi $t$
11. trả về $Q = \max_t s(t)$
:::

Các điểm có cùng tâm $c(t)$ tạo thành một phần, và bước 8 cắt một phần thành hai. Vậy các phần của mỗi mức bị cắt tiếp ở mức sau. Các tập $T_m$ là một dãy chấp nhận được và $d(t, T_m) \le d(t, c(t))$. Do đó
$$ \gamma_2(T, d) \le Q , \qquad w(T) \le 5 \, Q $$ {#eq:gnc-computing}
với $T \subset \mathbb{R}^n$ có $V$ điểm. Không có gì bảo đảm rằng $Q$ không vượt quá một hằng số nhân với $\gamma_2(T, d)$. Phương pháp của Mục 12.4 có bảo đảm này, nhưng cần $F(H)$ của nhiều tập con $H$. Mỗi tâm mới tốn $V$ khoảng cách, nên chi phí khoảng $V^2$. Chương trình đặt các bước từ 6 đến 10 trong một hàm.

```go file=examples/P8/generic/generic.go region=level

// Level cuts parts until the partition has size parts or all distances from
// the centres are 0. Then it adds weight times the distance to each sum.
func (p *Cut) Level(size int, weight float64) {
    for len(p.centres) < size {
        c, most := -1, 0.0
        for t, d := range p.away {
            if v := p.sum[t] + weight*d; d > 0 && v > most {
                c, most = t, v
            }
        }
        if c < 0 {
            break
        }
        old := p.part[c]
        for t := range p.part {
            if d := p.dist(t, c); p.part[t] == old && d < p.away[t] {
                p.part[t], p.away[t] = c, d
            }
        }
        p.centres = append(p.centres, c)
    }
    for t, d := range p.away {
        p.sum[t] += weight * d
    }
}
```

Với các điểm của Mục 12.1, phương pháp tìm được đúng các tập $T_m$ của @ex:gnc-first-points. Tâm đầu tiên là $t_n$, và sau đó phương pháp lấy các điểm theo thứ tự của $k$. Tổng thứ nhất trong bảng luôn dưới $5.8$ với mọi $n$. Tổng thứ hai không bị chặn, nhưng chỉ tăng như $\log \log n$.

| $n$ | $\sup_t \sum_m 2^{m/2} d(t, T_m)$ | $\sum_m \sup_t 2^{m/2} d(t, T_m)$ |
|---|---|---|
| $10$ | $2.05$ | $2.34$ |
| $1000$ | $3.83$ | $4.85$ |
| $100000$ | $4.53$ | $6.19$ |

Bảng thứ hai gồm $200$ điểm Gauss trong $\mathbb{R}^n$ của Mục 10.9 và $200$ điểm đầu tiên của Mục 12.1. Các kỳ vọng được tính từ $10000$ mẫu, riêng ở hàng cuối được tính từ một tích phân.

| Tập | Tổng entropy của @alg:chn-dudley | $Q$ của @alg:gnc-partition | $w(T)$ |
|---|---|---|---|
| Điểm Gauss, $n = 2$ | $5.58$ | $6.91$ | $3.38$ |
| Điểm Gauss, $n = 5$ | $8.53$ | $13.21$ | $5.64$ |
| Điểm Gauss, $n = 20$ | $18.15$ | $28.37$ | $12.46$ |
| Mục 12.1, $200$ điểm | $2.20$ | $2.87$ | $1.32$ |

Với những tập nhỏ này, tổng entropy với hằng số $4 \sqrt2$ cho các cận tốt bằng hoặc tốt hơn $5Q$. Với $50$ tập ngẫu nhiên của @exr:gnc-computing, tỉ số $Q/w(T)$ nằm giữa $1.2$ và $2.3$.

::: check chk:gnc-computing
1. Hãy chạy @alg:gnc-partition bằng tay cho các điểm $0, 1, 3$ trên đường thẳng.
2. Hai điểm trong danh sách có thể có khoảng cách $0$. Vì sao phương pháp cũng dừng trong trường hợp này?
:::
