---
title: "Tính toán"
source: content/D7-extremal-combinatorics/11-graph-limits/09-glim-computing.md
source_hash: "956dc19b"
translator: agent
reviewed_by: ""
---

## Mật độ của các hàm bậc thang

Tổng @eq:glim-step-density có $k^{v(H)}$ số hạng. Ta có thể làm tốt hơn nếu lấy tổng lần lượt theo từng đỉnh và lưu các tổng riêng. Cho $H$ có các đỉnh $1, \dots, h$. Với mỗi $v$, gọi $S_v$ là tập các đỉnh $u < v$ có một đỉnh kề trong $\{v, v+1, \dots, h\}$. Nếu các khối của $1, \dots, v-1$ đã được cố định, thì tổng theo các khối của $v, \dots, h$ chỉ phụ thuộc vào các khối của các đỉnh trong $S_v$.

::: algorithm alg:glim-density (Mật độ đồng cấu của một hàm bậc thang)
Đầu vào: một đồ thị $H$ có các đỉnh $1, \dots, h$, và một hàm bậc thang có các độ dài $\alpha_1, \dots, \alpha_k$ và các giá trị $w_{ij}$. Tính $\Sigma(1)$, trong đó $\Sigma(v)$ được định nghĩa khi đã cho các khối $\theta(1), \dots, \theta(v - 1)$:

1. Nếu $v = h + 1$, thì $\Sigma(v) = 1$.
2. Nếu $\Sigma(v)$ đã được lưu cho các khối hiện tại của các đỉnh trong $S_v$, thì lấy giá trị đã lưu.
3. Nếu không, cho $\Sigma(v)$ là tổng của $\alpha_i \prod_u w_{\theta(u) i} \cdot \Sigma(v + 1)$ theo mọi $i$, trong đó $u$ chạy qua các đỉnh kề $u < v$ của $v$, và $\Sigma(v+1)$ được tính với $\theta(v) = i$. Bỏ qua các số hạng có tích bằng 0. Lưu kết quả.

Kết quả là $t(H, W) = \Sigma(1)$.
:::

Bằng quy nạp từ $v = h + 1$ xuống $1$, ta thấy số $\Sigma(v)$ là tổng, theo mọi $\theta(v), \dots, \theta(h)$, của tích các nhân tử có chứa một trong các khối này. Do đó thuật toán đúng. Nếu mọi tập $S_v$ có không quá $s$ phần tử, thì với mỗi $v$ có không quá $k^s$ giá trị được lưu, và thời gian không vượt quá một hằng số phụ thuộc vào $H$ nhân với $k^{s+1}$. Với một chu trình theo thứ tự tự nhiên của nó, ta có $s = 2$, nên việc tính mật độ của một chu trình trong một đồ thị có $k$ đỉnh cần khoảng $k^3$ bước, với mọi độ dài. Đây là hàm `Density`:

```go file=examples/D7/limits/limits.go region=density
var sum func(v int) float64
sum = func(v int) float64 { // the sum over the blocks of v, v+1, ..., for given blocks of 0, ..., v-1
    if v == len(h.N) {
        return 1
    }
    key := 0
    for _, u := range act[v] {
        key = key*k + at[u]
    }
    if s := memo[v][key]; !math.IsNaN(s) {
        return s
    }
    s := 0.0
    for i := range k {
        p := w.Len[i]
        for _, u := range h.N[v] {
            p *= w.V[at[u]][i]
        }
        if p != 0 {
            at[v] = i
            s += p * sum(v+1)
        }
    }
    memo[v][key] = s
    return s
}
```

Ở đây `h.N[v]` liệt kê các đỉnh kề của $v$ đứng trước $v$, `act[v]` là $S_v$, và `at[u]` là $\theta(u)$. Các bài kiểm thử so sánh kết quả với phép đếm mọi ánh xạ trong các đồ thị thổi phồng của các đồ thị nhỏ, và kiểm tra cận @eq:glim-sidorenko cho các hàm bậc thang ngẫu nhiên.

## Các mẫu và chuẩn lát cắt

Theo @eq:glim-cut-steps, chuẩn lát cắt của một hàm bậc thang có $k$ khối là một giá trị lớn nhất trên $4^k$ cặp tập. Với $J$ cố định, ta dễ dàng tìm được $I$ tốt nhất: lấy mọi hàng có tổng dương trên $J$, hoặc mọi hàng có tổng âm. Do đó $2^k$ bước là đủ, và `CutNorm` làm như vậy với $k$ nhỏ. Với $k$ lớn, ta dùng một phép *tìm kiếm địa phương*. Hàm `CutSearch` bắt đầu với một tập ngẫu nhiên $J$, lấy $I$ tốt nhất cho $J$, rồi lấy $J$ tốt nhất cho $I$, và cứ thế tiếp tục, cho đến khi tổng không tăng nữa. Hàm làm như vậy cho cả hai dấu và cho nhiều điểm bắt đầu ngẫu nhiên, rồi giữ giá trị lớn nhất. Mỗi giá trị ứng với một cặp tập, nên kết quả là một cận dưới của chuẩn lát cắt. Kết quả này không chứng minh rằng chuẩn lát cắt là nhỏ.

Ta lấy các mẫu $G$ từ $W(x, y) = xy$ với các điểm $x_1, \dots, x_n$ và so sánh $W_G$ với hàm bậc thang $M$ của các giá trị $x_i x_j$, với 0 trên đường chéo, như trong chứng minh của @thm:glim-sampling. Bảng sau là kết quả của một bài kiểm thử với hạt giống 1.

| $n$ | $t(K_2, G)$ | $t(K_3, G)$ | $t(C_4, G)$ | kết quả tìm kiếm cho $\lVert W_G - M \rVert_\square$ | $\lVert W_G - M \rVert_1$ |
| --- | --- | --- | --- | --- | --- |
| 20 | 0.3550 | 0.0570 | 0.0311 | 0.0600 | 0.3797 |
| 80 | 0.2425 | 0.0300 | 0.0109 | 0.0264 | 0.2800 |
| 320 | 0.2433 | 0.0343 | 0.0115 | 0.0123 | 0.2737 |
| giới hạn | 0.2500 | 0.0370 | 0.0123 | 0 | 0.2778 |

Các mật độ tiến đến $\frac{1}{4}$, $\frac{1}{27}$ và $\frac{1}{81}$. Giá trị do phép tìm kiếm cho ra giảm khoảng một nửa khi $n$ tăng gấp 4 lần. Chuẩn $L^1$ không giảm. Giới hạn của chuẩn này là $\int 2 W (1 - W) = 2 \left( \frac{1}{4} - \frac{1}{9} \right) = \frac{5}{18}$, vì một phần tử có xác suất $w$ có khoảng cách trung bình đến $w$ là $2 w (1 - w)$.

::: check chk:glim-computing
1. Đánh số các đỉnh của chu trình độ dài 6 là $1, 2, \dots, 6$ theo thứ tự của chúng trên chu trình, hoặc cho các đỉnh của một phía đứng trước. Trong hai trường hợp này, các tập $S_v$ lớn bao nhiêu?
2. Cho $U$ là hàm bậc thang có hai khối độ dài $\frac{1}{2}$ và các giá trị $u_{11} = u_{22} = 1$ và $u_{12} = u_{21} = -1$. Phép tìm kiếm địa phương tìm được gì nếu bắt đầu với $J = \{1, 2\}$? Phép tìm kiếm này tìm được gì với $J = \{1\}$?
3. Giá trị kỳ vọng của $t(K_2, \mathbb{G}(20, W))$ với $W(x, y) = xy$ là bao nhiêu?
:::
