---
title: Các nhóm hình nền bằng máy tính
source: content/G2-classical-geometry/04-wallpaper-groups/07-wpg-compute.md
source_hash: "29ddb135"
translator: agent
reviewed_by: ""
---

Một chương trình có thể dựng một nhóm hình nền từ vài phần tử sinh, vẽ các hoa văn của nó và gọi tên nó. Gói `examples/G2/wallpaper` lưu một nhóm dưới dạng một cơ sở `U`, `V` của lưới của nó và một danh sách `Reps` gồm một phần tử $(A, \mathbf{b}_A)$ cho mỗi ma trận của nhóm điểm, như trong chứng minh của @thm:wpg-seventeen. Hàm `New` làm đóng danh sách dưới các phần tử sinh và lấy mỗi phần tịnh tiến theo modulo lưới. Nó báo lỗi khi hai phần tử có cùng ma trận sai khác nhau một vectơ nằm ngoài lưới, nên nó cũng kiểm tra rằng các hàng của @thm:wpg-seventeen là các nhóm. Các số là số dấu phẩy động, và mỗi phép thử bằng nhau cho phép sai số $10^{-9}$.

Thuật toán thứ nhất là chứng minh của @prop:wpg-reduced-basis. Nó bắt nguồn từ việc rút gọn các dạng toàn phương hai biến của Lagrange và Gauss [@gauss1801].

::: algorithm alg:wpg-lattice-reduce (Rút gọn một cơ sở của một lưới phẳng)
Đầu vào: một cơ sở $\mathbf{u}, \mathbf{v}$ của một lưới phẳng. Đầu ra: một cơ sở rút gọn của cùng lưới đó.

1. Nếu $\lVert \mathbf{v} \rVert < \lVert \mathbf{u} \rVert$, đổi chỗ $\mathbf{u}$ và $\mathbf{v}$.
2. Gọi $k$ là một số nguyên gần $\mathbf{u} \cdot \mathbf{v} / \lVert \mathbf{u} \rVert^2$ nhất, và thay $\mathbf{v}$ bởi $\mathbf{v} - k\mathbf{u}$.
3. Nếu $\lVert \mathbf{v} \rVert \ge \lVert \mathbf{u} \rVert$, trả về $\mathbf{u}, \mathbf{v}$. Nếu không, đổi chỗ $\mathbf{u}$ và $\mathbf{v}$ và quay lại bước 2.
:::

```go file=examples/G2/wallpaper/wallpaper.go region=lattice-reduce
// Reduce returns a reduced basis of the lattice with the basis u, v: a basis
// with |u| <= |v| and |<u, v>| <= |u|^2/2. Each step subtracts from v the
// multiple of u that makes v shortest, and swaps u and v if v is now shorter.
func Reduce(u, v Vec) (Vec, Vec) {
    if Norm2(v) < Norm2(u) {
        u, v = v, u
    }
    for {
        k := math.Round(Dot(u, v) / Norm2(u))
        v = Sub(v, Scale(k, u))
        if Norm2(v) >= Norm2(u)*(1-eps) {
            return u, v
        }
        u, v = v, u
    }
}
```

Mỗi lần đổi chỗ ở bước 3 làm $\lVert \mathbf{u} \rVert$ nhỏ đi, và chỉ có hữu hạn vectơ của lưới ngắn hơn $\mathbf{u}$ ban đầu, nên thuật toán dừng. Tệp kiểm thử chạy nó trên các cơ sở như $(101, 37)$, $(30, 11)$ và kiểm tra rằng kết quả là rút gọn và sinh ra cùng lưới. Sau đó hàm `LatticeType` đọc ra kiểu từ bảng của @thm:wpg-five-lattices.

Thuật toán thứ hai là sơ đồ của @fig:wpg-flowchart.

::: algorithm alg:wpg-identify (Gọi tên một nhóm hình nền)
Đầu vào: một nhóm hình nền, cho bởi một cơ sở của lưới của nó và một phần tử cho mỗi ma trận của nhóm điểm của nó. Đầu ra: tên của nó.

1. Tìm cấp lớn nhất $n$ của một ma trận quay trong $G_0$, và xác định $G_0$ có ma trận phản xạ hay không.
2. Với mỗi ma trận phản xạ $S$, xác định xem có phần tử nào với ma trận $S$ là một phép phản xạ hay không. Đếm các ma trận này: chúng là các hướng của các gương.
3. Xác định xem có phần tử $(S, \mathbf{b}_S + \boldsymbol{\lambda})$ nào là một phép đối xứng trượt có trục không phải là gương hay không.
4. Với $n \ge 2$, xác định xem mỗi tâm $(I - R)^{-1}(\mathbf{b}_R + \boldsymbol{\lambda})$ của một phép quay cấp $n$ có nằm trên một gương hay không.
5. Đi theo sơ đồ với các câu trả lời này.
:::

```go file=examples/G2/wallpaper/wallpaper.go region=identify
// Identify returns the name of a wallpaper group in the international
// notation. It asks the questions of the recognition chart: the largest order
// of a rotation, whether the point group has reflections, the directions of
// the mirrors, the glide axes that are not mirrors, and whether the centres of
// the largest rotations lie on mirrors.
func Identify(g *Group) string {
    refl := len(g.reflections()) > 0
    switch g.Order() {
    case 1:
        switch {
        case !refl:
            return "p1"
        case g.MirrorDirections() == 0:
            return "pg"
        case g.GlideOffMirror():
            return "cm"
        }
        return "pm"
    case 2:
        switch {
        case !refl:
            return "p2"
        case g.MirrorDirections() == 0:
            return "pgg"
        case g.MirrorDirections() == 1:
            return "pmg"
        case g.CentresOnMirrors(2):
            return "pmm"
        }
        return "cmm"
    case 3:
        switch {
        case !refl:
            return "p3"
        case g.CentresOnMirrors(3):
            return "p3m1"
        }
        return "p31m"
    case 4:
        switch {
        case !refl:
            return "p4"
        case g.CentresOnMirrors(4):
            return "p4m"
        }
        return "p4g"
    }
    if !refl {
        return "p6"
    }
    return "p6m"
}
```

Các bước 2 đến 4 chỉ cần hữu hạn $\boldsymbol{\lambda}$. Nếu ta thay $\boldsymbol{\lambda}$ bởi $\boldsymbol{\lambda} + 2\boldsymbol{\mu}$ với $\boldsymbol{\mu} \in \Lambda$, trục của $(S, \mathbf{b}_S + \boldsymbol{\lambda})$ dời đi bởi phép tịnh tiến $\tau_{\boldsymbol{\mu}}$ của nhóm, phép này biến gương thành gương. Vậy chỉ cần thử $\boldsymbol{\lambda}$ trong $\{0, \mathbf{u}, \mathbf{v}, \mathbf{u} + \mathbf{v}\}$, và với mỗi trục, kiểm tra xem có phần tử nào của $G$ với ma trận $S$ giữ cố định từng điểm của trục hay không. Ở bước 4, các tâm theo modulo $\Lambda$ tạo thành nhiều nhất $\lvert\det(I - R)\rvert \le 4$ lớp, và $\boldsymbol{\lambda} = i\mathbf{u} + j\mathbf{v}$ với $0 \le i, j \le 3$ gặp tất cả các lớp đó.

Tệp kiểm thử dựng mỗi nhóm của danh mục, tức mười bảy hàng của @thm:wpg-seventeen. Nó liên hợp mỗi nhóm bởi một phép đồng dạng gồm một phép quay một góc $37^\circ$, một phép co giãn và một phép dời. Nó cũng đổi cơ sở của lưới, và kiểm tra rằng `Identify` vẫn cho cùng một tên. Nó còn kiểm tra rằng `New` từ chối các phép quay cấp $5$, $7$, $8$, $10$ và $12$, như @thm:wpg-crystallographic nói, và rằng mỗi ký hiệu của @sec:wpg-recognize có giá bằng $2$.

::: check chk:wpg-compute
1. Chạy @alg:wpg-lattice-reduce bằng tay với $\mathbf{u} = (1, 0)$, $\mathbf{v} = (7, 1)$.
2. Vì sao `New` thất bại với phần tử sinh $R_{\pi/2}$ và lưới $\Lambda_6$?
:::
