---
title: "Tính các hình cầu"
source: content/G17-geometric-group-theory/01-cayley-graphs/09-wmet-computing.md
source_hash: "360529ae"
translator: agent
reviewed_by: ""
---

Một máy tính có thể liệt kê một hình cầu nếu nó quyết định được khi nào hai từ gọi tên cùng một phần tử. Vậy ta lưu mỗi phần tử ở một dạng chuẩn tắc, và với các nhóm của @sec:wmet-gallery đó là một danh sách ngắn các số nguyên.

::: algorithm alg:wmet-ball (Hình cầu bán kính n)
Đầu vào: một tập hữu hạn $S$ các phần tử sinh, một dạng chuẩn tắc cho các phần tử, một chương trình tính các tích $g s^{\pm 1}$, và $n$. Đầu ra: độ dài của mỗi phần tử của $B(n)$.

1. Cho phần tử $1$ độ dài $0$. Cho danh sách $S_0$ chỉ chứa $1$.
2. Với $k = 1, \dots, n$, bắt đầu một danh sách rỗng $S_k$. Với mỗi $g$ trong $S_{k-1}$ và mỗi $s \in S$, tính $h = gs$ và $h = gs^{-1}$. Nếu $h$ chưa có độ dài, cho nó độ dài $k$ và đưa nó vào $S_k$.
:::

Đây là một phép tìm kiếm theo chiều rộng trong đồ thị Cayley. Mỗi phần tử có độ dài $k$ là $gs^{\pm 1}$ với một $g$ có độ dài $k - 1$, nên theo quy nạp, $S_k$ là mặt cầu bán kính $k$. Số các tích không quá $2|S| \, b(n - 1)$.

```go file=examples/G17/cayley/cayley.go region=ball
// Ball returns the length of each element of length at most n. The elements
// are normal forms, so equal elements are equal values. The list gens holds
// the generators and their inverses.
func Ball[E comparable](one E, gens []E, mul func(g, s E) E, n int) map[E]int {
    length := map[E]int{one: 0}
    sphere := []E{one}
    for k := 1; k <= n; k++ {
        var next []E
        for _, g := range sphere {
            for _, s := range gens {
                h := mul(g, s)
                if _, seen := length[h]; !seen {
                    length[h] = k
                    next = append(next, h)
                }
            }
        }
        sphere = next
    }
    return length
}
```

Với nhóm Heisenberg, dạng chuẩn tắc là $(p, q, r)$. Với $BS(1, 2)$, nó là $(k, d)$, và chương trình viết $d = m/2^j$ với $j$ nhỏ nhất có thể. Với nhóm người thắp đèn, nó gồm tập $A$, được lưu trong các bit của một từ máy, và vị trí $p$. Bảng dưới đây cho $b(n)$ với các phần tử sinh của @sec:wmet-gallery.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{Z}^2$ | 1 | 5 | 13 | 25 | 41 | 61 | 85 |
| $F_2$ | 1 | 5 | 17 | 53 | 161 | 485 | 1457 |
| $H(\mathbb{Z})$ | 1 | 5 | 17 | 53 | 135 | 299 | 593 |
| $L_2$ | 1 | 4 | 10 | 22 | 44 | 84 | 155 |
| $BS(1, 2)$ | 1 | 5 | 17 | 43 | 93 | 191 | 375 |

Cho đến $n = 3$, các hình cầu của $H(\mathbb{Z})$ và $F_2$ có cùng số phần tử. Vậy mọi từ rút gọn có từ $1$ đến $6$ chữ cái đều khác $1$ trong $H(\mathbb{Z})$. Từ $yxyx^{-1}y^{-1}xy^{-1}x^{-1}$ có $8$ chữ cái là dạng rút gọn của $[y, [x, y]]$, nên nó bằng $1$. Tại $n = 4$, các hình cầu khác nhau.

Một phần tử của $L_2$ với $20$ đèn sáng nằm quá xa đối với một phép tìm kiếm, nhưng @prop:wmet-lamplighter-length cho ngay độ dài của nó. Tệp `examples/G17/cayley/lamp.go` có công thức này. Phép thử của tệp so sánh công thức với phép tìm kiếm cho mọi phần tử có độ dài không quá $11$.

::: algorithm alg:wmet-lamplighter (Độ dài trong nhóm người thắp đèn)
Đầu vào: một tập hữu hạn $A$ các đèn sáng và vị trí $p$ của người đó. Đầu ra: độ dài $|(A, p)|$.

1. Tính $l = \min(A \cup \{ 0, p \})$ và $r = \max(A \cup \{ 0, p \})$.
2. Trả về $|A| + (r - l) + \min(r - l - p, \ r - l + p)$.
:::

::: check chk:wmet-computing
1. Với $F_2$ và $n = 3$, @alg:wmet-ball tính bao nhiêu tích?
2. Vì sao lưu các từ thay cho các dạng chuẩn tắc là không đủ?
3. Dùng @alg:wmet-lamplighter với $A = \{ -1, 0, 5 \}$ và $p = -2$.
:::
