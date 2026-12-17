---
title: Phép đẳng cự trên máy tính
source: content/G2-classical-geometry/02-plane-isometries/07-ipl-compute.md
source_hash: "beed9ea3"
translator: agent
reviewed_by: ""
---

Một chương trình có thể lưu một phép đẳng cự dưới dạng cặp $(A, b)$ của @thm:ipl-affine. Với các số dấu phẩy động, một phép thử như $A = I$ bị sai lệch do làm tròn. Thay vào đó, ta dùng các số hữu tỉ chính xác, kiểu `big.Rat` của Go. Nhiều phép đẳng cự có dữ liệu hữu tỉ. Phép phản xạ hoán đổi hai điểm hữu tỉ có một ma trận hữu tỉ, theo công thức của @def:ipl-reflection. Ma trận quay với $\cos\theta = 3/5$ và $\sin\theta = 4/5$ cũng vậy, và mọi ma trận quay khác sinh ra từ một bộ ba Pythagore cũng vậy. Một tích của các ánh xạ như vậy lại là hữu tỉ.

Gói `examples/G2/isom` có một kiểu `Isometry` với các trường `A` và `B`, và các hàm `Compose`, `Reflect` và `Bisector`. Lời gọi `Reflect(p, n)` cho phép phản xạ qua đường thẳng đi qua `p` có vectơ pháp tuyến `n`, và `Bisector(p, q)` cho phép phản xạ hoán đổi `p` và `q`.

::: algorithm alg:ipl-classify (Loại của một phép đẳng cự)
Đầu vào: một phép đẳng cự $f(x) = Ax + b$ với $A$ thuộc $O(2)$. Đầu ra: loại của nó trong @thm:ipl-chasles.

1. Nếu $\det A = 1$: trả về phép quay nếu $A \ne I$, ánh xạ đồng nhất nếu $b = 0$, và phép tịnh tiến trong các trường hợp còn lại.
2. Nếu $\det A = -1$: trả về phép phản xạ nếu $Ab + b = 0$, và phép đối xứng trượt trong trường hợp còn lại.
:::

Bước 2 dùng bình phương của $f$. Với một $f$ nghịch, ma trận $A$ là một $S_\varphi$ nào đó, và $S_\varphi^2 = I$, nên $f(f(x)) = x + (Ab + b)$. Bình phương của một phép phản xạ là ánh xạ đồng nhất, còn bình phương của một phép đối xứng trượt với vectơ $\mathbf{v}$ là $\tau_{2\mathbf{v}}$, không phải ánh xạ đồng nhất.

```go file=examples/G2/isom/isom.go region=classify
// Classify returns the type of the isometry f, by the theorem of Chasles.
func Classify(f Isometry) Kind {
    if f.A.Det().Sign() > 0 {
        switch {
        case !f.A.IsIdentity():
            return Rotation
        case f.B.IsZero():
            return Identity
        default:
            return Translation
        }
    }
    // f f is the translation by A B + B. It is the identity exactly
    // when f is a reflection.
    if f.A.Apply(f.B).Add(f.B).IsZero() {
        return Reflection
    }
    return Glide
}
```

Thuật toán thứ hai đi theo chứng minh của @thm:ipl-three-reflections với các điểm $O$, $\mathbf{e}_1$ và $\mathbf{e}_2$.

::: algorithm alg:ipl-decompose (Các phép phản xạ cho một phép đẳng cự)
Đầu vào: một phép đẳng cự $f$. Đầu ra: các phép phản xạ $r_1, \ldots, r_k$ với $k \le 3$ và $f = r_1 r_2 \cdots r_k$.

1. Cho $g = f$ và danh sách rỗng.
2. Lần lượt với $p = O$, $\mathbf{e}_1$, $\mathbf{e}_2$: nếu $g(p) \ne p$, cho $r$ là phép phản xạ hoán đổi $g(p)$ và $p$, thêm $r$ vào cuối danh sách, và thay $g$ bởi $rg$.
3. Trả về danh sách.
:::

```go file=examples/G2/isom/isom.go region=decompose
// Decompose returns reflections r1, ..., rk with k <= 3 and f = r1 r2 ... rk.
// Each step makes one more of the points O, E1, E2 fixed, as in the proof of
// the three reflections theorem.
func Decompose(f Isometry) []Isometry {
    var rs []Isometry
    g := f
    for _, p := range []Vec{V(0, 0), V(1, 0), V(0, 1)} {
        q := g.Apply(p)
        if !q.Equal(p) {
            r := Bisector(q, p)
            rs = append(rs, r)
            g = Compose(r, g)
        }
    }
    return rs
}
```

Danh sách ngắn nhất có thể. Nếu $f$ là một phép phản xạ và $f(O) \ne O$, gương của $f$ là đường trung trực của $O$ và $f(O)$, nên bước đầu tiên tìm ra chính $f$ và dừng lại. Điều tương tự đúng ở các bước sau. Một $f \ne \mathrm{id}$ thuận nhận một số chẵn phép phản xạ theo @cor:ipl-orientation, tức là hai. Một phép đối xứng trượt nhận ba, và đó là số ít nhất theo bảng của @sec:ipl-classification.

Tệp kiểm thử của gói kiểm tra cả hai thuật toán trên mỗi loại của @thm:ipl-chasles. Nó cũng dựng $200$ tích ngẫu nhiên của tối đa sáu phép phản xạ với dữ liệu là các số nguyên nhỏ. Với mỗi tích, nó kiểm tra rằng ma trận là trực giao, rằng định thức có dấu như trong @cor:ipl-orientation, và rằng các phép phản xạ của `Decompose` nhân lại cho đúng ánh xạ ban đầu.

::: check chk:ipl-compute
1. Chạy @alg:ipl-classify bằng tay với $f(x, y) = (y + 1, x + 1)$.
2. Chạy @alg:ipl-decompose bằng tay với phép tịnh tiến $\tau_{(2, 0)}$. Thuật toán tìm ra những gương nào?
3. Vì sao @alg:ipl-classify không cần kiểm tra $A \ne I$ ở bước 2?
:::
