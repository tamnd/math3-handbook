---
title: "Tính thời gian quay lại và cấp số cộng"
source: content/N16-ergodic-theory/02-recurrence/08-prc-computing.md
source_hash: "d12a8eca"
translator: agent
reviewed_by: ""
---

## Phân phối của một thời gian quay lại

Ta theo dõi toàn bộ độ đo $\mu_A$. Trạng thái là $k$ lần tung cuối cùng, tức một số $s$ có $k$ chữ số nhị phân. Một lần tung dẫn từ $s$ tới $2s$ hoặc $2s + 1$ modulo $2^k$, mỗi khả năng với xác suất $\frac12$.

::: algorithm alg:prc-returns (Phân phối của thời gian quay lại một từ)
1. đầu vào: từ $w$, viết dưới dạng một số có $k$ chữ số nhị phân, và số bước $n$
2. đặt khối lượng $1$ tại trạng thái $w$, và $0$ tại các trạng thái khác
3. với $t = 1, \dots, n$: chuyển một nửa khối lượng của mỗi trạng thái $s$ tới $2s$ và một nửa tới $2s + 1$, modulo $2^k$. Khối lượng lúc này ở $w$ là $P(r = t)$; lấy nó ra
4. trả về các số $P(r = 1), \dots, P(r = n)$
:::

```go file=examples/N16/recurrence/recurrence.go region=returns
law := make([]float64, n+1)
mass := make([]float64, 1<<k)
mass[w] = 1
for t := 1; t <= n; t++ {
    next := make([]float64, 1<<k)
    for s, p := range mass {
        next[2*s%(1<<k)] += p / 2
        next[(2*s+1)%(1<<k)] += p / 2
    }
    law[t] = next[w]
    next[w] = 0
    mass = next
}
return law
```

Với $w = 000$ chương trình cho các số trong @eq:prc-law. Với mỗi từ trong tám từ gồm ba ký hiệu, tổng các $t P(r = t)$ tới $t = 600$ bằng $8$ với độ chính xác $12$ chữ số, đúng như định lý Kac nói.

Với phép quay vàng, ta lấy phân số $\frac{514229}{832040}$ của các số Fibonacci và đếm các điểm của $\mathbb{Z}/832040$. Với $A = \{0, \dots, 83203\}$, các thời gian quay lại $5$, $8$ và $13$ xuất hiện $8179$, $36836$ và $38189$ lần. Tổng của tất cả các thời gian quay lại là $832040$, như trong @eq:prc-kac.

## Các số van der Waerden

::: algorithm alg:prc-vdw (Các cách tô màu dài nhất bằng tìm kiếm quay lui)
1. đầu vào: số màu $r$ và độ dài $k$
2. bắt đầu với cách tô màu rỗng. Một cách tô màu $1, \dots, m$ là tốt nếu không có cấp số cộng $k$ số hạng nào chỉ có một màu
3. với một cách tô màu tốt của $1, \dots, m$ và mỗi màu $q$, tô màu $q$ cho $m + 1$. Nếu không có cấp số cộng nào kết thúc tại $m + 1$ chỉ có một màu, tiếp tục với cách tô màu mới theo bước 3
4. trả về $m$ lớn nhất trong mọi cách tô màu tốt đã tìm được. Số $W(r, k)$ là $m + 1$
:::

Quá trình tìm kiếm kết thúc theo @cor:prc-vdw-finite, và nó gặp mọi cách tô màu tốt, vì phần đầu của một cách tô màu tốt là tốt.

Hàm `Longest` của gói tìm được $W(2, 3) = 9$, $W(3, 3) = 27$ và $W(2, 4) = 35$ trong chưa đầy một giây. Có $3$, $8$ và $14$ cách tô màu dài nhất, nếu không phân biệt tên các màu.

::: check chk:prc-computing
1. Làm theo @alg:prc-returns bằng tay cho từ $01$ và tìm $P(r = 2)$ và $P(r = 3)$.
2. Vì sao chỉ cần kiểm tra các cấp số cộng kết thúc tại $m + 1$?
:::
