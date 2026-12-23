---
title: "Đếm bằng máy"
source: content/G13-schemes/12-functor-of-points/08-fop-computing.md
source_hash: "c79d8f48"
translator: agent
reviewed_by: ""
---

## Các không gian con

Một không gian con của $\mathbb{F}_p^n$ là không gian hàng của đúng một ma trận ở [[reduced-echelon-form|dạng bậc thang rút gọn]] không có hàng không. Điều này cho một danh sách các điểm của một lược đồ Grassmann, không lặp lại điểm nào.

::: algorithm alg:fop-grassmannian (Các điểm của một lược đồ Grassmann)
*Đầu vào:* một số nguyên tố $p$ và $0 \le r \le n$. *Đầu ra:* một ma trận cỡ $r \times n$ với mỗi $W \in \operatorname{Gr}(r, n)(\mathbb{F}_p)$, có không gian hàng là $W$.

1. Duyệt qua các tập cột $j_1 < \dots < j_r$. Đây là các cột trụ.
2. Đặt ma trận đơn vị vào các cột trụ. Phần tử $(i, j)$ là tự do nếu $j > j_i$ và $j$ không phải là một cột trụ. Mọi phần tử khác là $0$.
3. Duyệt qua mọi giá trị của các phần tử tự do.
:::

*Vì sao thuật toán đúng.* Các ma trận của các bước 1 đến 3 là tất cả các ma trận hạng $r$ ở dạng bậc thang rút gọn. Mỗi không gian con có số chiều $r$ có đúng một ma trận như vậy. Chương trình trong `examples/G13/functors/` đếm qua các phần tử tự do giống như qua các chữ số của một số.

```go file=examples/G13/functors/functors.go region=subspaces
// Subspaces yields one reduced echelon matrix for each subspace of dimension r of F_p^n.
func Subspaces(p, r, n int) iter.Seq[[][]int] {
    return func(yield func([][]int) bool) {
        for _, pivots := range subsets(r, n) {
            m := make([][]int, r)
            var free []*int
            for i, c := range pivots {
                m[i] = make([]int, n)
                m[i][c] = 1
                for j := c + 1; j < n; j++ {
                    if !slices.Contains(pivots, j) {
                        free = append(free, &m[i][j])
                    }
                }
            }
            for more := true; more; more = next(free, p) {
                if !yield(m) {
                    return
                }
            }
        }
    }
}

// next adds 1 to the number with the given digits in base p. It returns false when all digits are 0 again.
func next(digits []*int, p int) bool {
    for _, d := range digits {
        if *d = (*d + 1) % p; *d != 0 {
            return true
        }
    }
    return false
}
```

Chương trình tìm thấy $35$ mặt phẳng trong $\mathbb{F}_2^4$, $130$ mặt phẳng trong $\mathbb{F}_3^4$ và $806$ mặt phẳng trong $\mathbb{F}_5^4$. Sáu tập cột trụ chia $\operatorname{Gr}(2, 4)$ thành các mảnh có $p^4, p^3, p^2, p^2, p, 1$ điểm, nên số điểm là
$$ (p^2 + 1)(p^2 + p + 1) . $$ {#eq:fop-count-gr24}

Điều gì xảy ra trên $\mathbb{Z}/p^e$? Các lược đồ này trơn với số chiều tương đối $d = r(n - r)$, và trong một bản đồ mỗi điểm modulo $p$ có $p^{(e - 1)d}$ phép nâng. Vậy $\operatorname{Gr}(2, 4)$ có $35 \cdot 2^4 = 560$ điểm với giá trị trong $\mathbb{Z}/4$.

## Các ma trận khả nghịch

::: algorithm alg:fop-units (Các điểm của nhóm tuyến tính tổng quát)
*Đầu vào:* các số $n \ge 1$ và $m \ge 2$. *Đầu ra:* số phần tử của $\operatorname{GL}_n(\mathbb{Z}/m)$.

1. Duyệt qua cả $m^{n^2}$ ma trận với các phần tử $0, \dots, m - 1$.
2. Tính định thức, và đếm ma trận đó nếu $\gcd(\det, m) = 1$.
:::

*Vì sao thuật toán đúng.* Một ma trận khả nghịch khi và chỉ khi định thức của nó khả nghịch. Ta có thể so sánh kết quả đếm với một công thức. Một ma trận khả nghịch modulo $m$ nếu nó khả nghịch modulo mỗi ước nguyên tố $p$ của $m$. Trên $\mathbb{F}_p$ ta chọn lần lượt từng cột, và tìm được $\prod_{i = 0}^{n - 1}(p^n - p^i)$ ma trận. Khi đó định lý phần dư Trung Hoa cho
$$ |\operatorname{GL}_n(\mathbb{Z}/m)| = m^{n^2}\prod_{p \mid m}\ \prod_{i = 1}^n\bigl(1 - p^{-i}\bigr) . $$ {#eq:fop-count-gl}
Với $n = 2$ và $m = 2, 3, 4$, thuật toán và công thức cho $6, 48, 96$. Các phép kiểm thử so sánh chúng với mọi $m \le 12$, và cả trong trường hợp $n = 3$ và $m \le 4$.

::: check chk:fop-computing
1. Liệt kê bảy ma trận rút gọn với $r = 1$, $n = 3$, $p = 2$.
2. Lược đồ $\operatorname{Gr}(1, 2)$ có bao nhiêu điểm trên $\mathbb{Z}/9$?
3. Tính $|\operatorname{GL}_2(\mathbb{Z}/8)|$ bằng @eq:fop-count-gl, và giải thích thương của nó chia cho $|\operatorname{GL}_2(\mathbb{Z}/4)|$.
:::
