---
title: Những ví dụ đầu tiên
source: content/G4-manifolds/01-smooth-manifolds/04-smf-examples.md
source_hash: "24653611"
translator: agent
reviewed_by: ""
---

Mục này xây dựng vốn đa tạp trơn mà phần còn lại của cuốn sách dùng đến. Phần lớn các ví dụ đến từ ba phép toán: lấy một tập con mở, lấy một đồ thị, lấy một tích. Ở cuối mục, ta trở lại với mặt cầu và chứng minh rằng hai tập bản đồ tự nhiên của nó cho cùng một cấu trúc trơn.

## Tập con mở và không gian vectơ

Không gian $\mathbb{R}^n$ có tập bản đồ chỉ gồm một bản đồ $(\mathbb{R}^n, \mathrm{id})$. Tập bản đồ cực đại của nó là cấu trúc trơn chuẩn của $\mathbb{R}^n$. Một bản đồ của $\mathbb{R}^n$ nằm trong cấu trúc này khi và chỉ khi nó là một vi phôi từ một tập mở của $\mathbb{R}^n$ lên một tập mở của $\mathbb{R}^n$.

::: proposition prop:smf-open-subset (Tập con mở)
Cho $M$ là một $n$-đa tạp trơn và $W \subseteq M$ là một tập mở. Các bản đồ $(U \cap W, \varphi|_{U \cap W})$, với $(U, \varphi)$ chạy qua các bản đồ trơn của $M$, tạo thành một tập bản đồ trơn của $W$. Với cấu trúc này, $W$ là một $n$-đa tạp trơn, một đa tạp con mở của $M$.
:::

::: proof
$W$ Hausdorff và đếm được thứ hai, vì nó là một không gian con của $M$. Tập $U \cap W$ mở trong $U$, nên $\varphi(U \cap W)$ mở trong $\mathbb{R}^n$, và thu hẹp của $\varphi$ là một phép đồng phôi từ $U \cap W$ lên tập đó. Các miền này phủ $W$. Ánh xạ chuyển của hai bản đồ thu hẹp là thu hẹp của một ánh xạ chuyển của $M$ trên một tập mở, nên nó trơn.
:::

Vậy mỗi tập mở của $\mathbb{R}^n$ là một đa tạp trơn, và mỗi tập mở của $S^2$ cũng vậy, chẳng hạn $S^2$ bỏ đi hai cực.

Một không gian vectơ thực $V$ có số chiều $n$ không có tọa độ nào được ưu tiên. Mỗi cơ sở $\mathbf{b}_1, \dots, \mathbf{b}_n$ cho một đẳng cấu tuyến tính $E \colon \mathbb{R}^n \to V$, $E(\mathbf{x}) = x^1 \mathbf{b}_1 + \dots + x^n \mathbf{b}_n$. Ta cho $V$ tôpô làm cho $E$ là một phép đồng phôi, và bản đồ $(V, E^{-1})$. Hai cơ sở cho hai bản đồ có ánh xạ chuyển $E'^{-1} \circ E$ tuyến tính và khả nghịch, nên trơn với nghịch đảo trơn. Vậy tôpô và cấu trúc trơn của $V$ không phụ thuộc vào cơ sở. Đây là cấu trúc trơn chuẩn của $V$. Một ví dụ là không gian $M(m \times n, \mathbb{R})$ các ma trận thực cỡ $m \times n$, một đa tạp có số chiều $mn$ với các phần tử làm tọa độ.

::: example ex:smf-gl (Các ma trận khả nghịch)
Các ma trận khả nghịch cỡ $n \times n$ tạo thành tập
$$ \mathrm{GL}_n(\mathbb{R}) = \{ A \in M(n \times n, \mathbb{R}) : \det A \ne 0 \} . $$
Định thức là một đa thức theo $n^2$ phần tử, nên nó liên tục, và $\mathrm{GL}_n(\mathbb{R})$ là tạo ảnh của tập mở $\mathbb{R} \setminus \{ 0 \}$. Vậy nó mở trong $\mathbb{R}^{n^2}$, và @prop:smf-open-subset biến nó thành một đa tạp trơn có số chiều $n^2$. Với $n = 1$, nó là $\mathbb{R} \setminus \{ 0 \}$, hai nửa đường thẳng mở. Với mỗi $n$, các tập $\det A > 0$ và $\det A < 0$ rời nhau, mở và khác rỗng, và chúng phủ $\mathrm{GL}_n(\mathbb{R})$. Vậy nó không liên thông.
:::

Nhóm $SO(3)$ nằm trong $\mathrm{GL}_3(\mathbb{R})$, nhưng nó không mở trong đó: thay đổi một chút một phần tử của một phép quay sẽ cho một ma trận không trực giao. Vậy @prop:smf-open-subset không áp dụng được cho nó. @sec:smf-rotations cho nó các bản đồ theo một cách khác.

## Đồ thị

::: proposition prop:smf-graph-charts (Đồ thị của các ánh xạ trơn)
Cho $U \subseteq \mathbb{R}^n$ mở và $f \colon U \to \mathbb{R}^k$ trơn. Đồ thị của nó
$$ \Gamma(f) = \{ (\mathbf{x}, f(\mathbf{x})) : \mathbf{x} \in U \} \subseteq \mathbb{R}^{n+k} $$
với tôpô con là một $n$-đa tạp tôpô, và bản đồ duy nhất $\pi(\mathbf{x}, \mathbf{y}) = \mathbf{x}$ là một tập bản đồ trơn của nó.
:::

::: proof
$\Gamma(f)$ Hausdorff và đếm được thứ hai, vì nó là một không gian con của $\mathbb{R}^{n+k}$. Ánh xạ $\pi \colon \Gamma(f) \to U$ là thu hẹp của một ánh xạ tuyến tính, nên nó liên tục. Nó là song ánh, với nghịch đảo $\mathbf{x} \mapsto (\mathbf{x}, f(\mathbf{x}))$, vốn liên tục vì $f$ liên tục. Vậy $\pi$ là một phép đồng phôi lên tập mở $U$, và $\Gamma(f)$ là Euclid địa phương. Một tập bản đồ chỉ có một bản đồ là trơn.
:::

Bán cầu trên $\{ z > 0 \}$ của $S^2$ là đồ thị của $f(x, y) = \sqrt{1 - x^2 - y^2}$ trên đĩa đơn vị mở. Vậy các bản đồ đồ thị của @sec:smf-four-examples là các bản đồ loại này. Phần tiếp theo của mục chứng minh rằng chúng khớp với nhau.

## Tích

::: proposition prop:smf-product (Tích)
Cho $M_1, \dots, M_k$ là các đa tạp trơn có số chiều $n_1, \dots, n_k$. Các bản đồ tích
$$ \big( U_1 \times \dots \times U_k, \ \varphi_1 \times \dots \times \varphi_k \big) , $$
với $(U_i, \varphi_i)$ là các bản đồ trơn của $M_i$, tạo thành một tập bản đồ trơn của $M_1 \times \dots \times M_k$ với [[product-topology|tôpô tích]]. Với cấu trúc này, tích là một đa tạp trơn có số chiều $n_1 + \dots + n_k$.
:::

::: proof
Một tích hữu hạn các không gian Hausdorff là Hausdorff, và một tích hữu hạn các không gian đếm được thứ hai là đếm được thứ hai: các tích của những tập trong các cơ sở đếm được tạo thành một cơ sở đếm được. Tích của các phép đồng phôi $\varphi_i \colon U_i \to \varphi_i(U_i)$ là một phép đồng phôi từ tập mở $U_1 \times \dots \times U_k$ lên tập mở $\varphi_1(U_1) \times \dots \times \varphi_k(U_k)$ của $\mathbb{R}^{n_1 + \dots + n_k}$. Các miền này phủ tích. Ánh xạ chuyển của hai bản đồ tích là
$$ (\psi_1 \times \dots \times \psi_k) \circ (\varphi_1 \times \dots \times \varphi_k)^{-1} = (\psi_1 \circ \varphi_1^{-1}) \times \dots \times (\psi_k \circ \varphi_k^{-1}) , $$
và một ánh xạ có các thành phần là những hàm trơn của các nhóm biến riêng rẽ thì trơn.
:::

Đường tròn $S^1$ có hai bản đồ chiếu nổi của @sec:smf-charts, với $n = 1$. Nó cũng có các bản đồ góc. Ánh xạ $\theta \mapsto (\cos\theta, \sin\theta)$ là một phép đồng phôi từ $(0, 2\pi)$ lên $S^1 \setminus \{ (1, 0) \}$ và từ $(-\pi, \pi)$ lên $S^1 \setminus \{ (-1, 0) \}$. Các nghịch đảo $\alpha_0$ và $\alpha_\pi$ của chúng là các bản đồ. Trên nửa đường tròn trên, ánh xạ chuyển $\alpha_\pi \circ \alpha_0^{-1}$ là $\theta \mapsto \theta$, và trên nửa đường tròn dưới, nó là $\theta \mapsto \theta - 2\pi$. Vậy nó trơn, và tương tự nghịch đảo của nó trơn. @exr:smf-circle-charts chứng minh rằng các bản đồ góc tương thích với các bản đồ chiếu nổi. Vậy cả bốn bản đồ nằm trong cùng một cấu trúc trơn trên $S^1$.

::: example ex:smf-torus (Mặt xuyến $T^n$)
Mặt xuyến $T^n = S^1 \times \dots \times S^1$, với $n$ nhân tử, là một $n$-đa tạp trơn theo @prop:smf-product. Các tích của các bản đồ góc cho $2^n$ bản đồ, mỗi bản đồ ứng với một cách chọn khoảng $(0, 2\pi)$ hoặc $(-\pi, \pi)$ cho mỗi góc. Các ánh xạ chuyển của chúng là các phép tịnh tiến theo bội của $2\pi$ trên mỗi mảnh của miền. Với $n = 2$, đây là bốn bản đồ của @sec:smf-four-examples, qua phép đồng phôi từ $S^1 \times S^1$ lên mặt xuyến tròn xoay @eq:smf-torus. @fig:smf-torus-charts cho thấy bốn miền.
:::

::: figure fig:smf-torus-charts {fig=g4-smf-torus-charts width=1.0}
Bốn bản đồ góc của mặt xuyến. Mỗi ô tô bóng miền của một bản đồ. Bản đồ bỏ đi đường tròn quanh ống tại $u = 0$ hoặc $u = \pi$, và đường tròn quanh lỗ tại $v = 0$ hoặc $v = \pi$, như các chú thích ghi. Mỗi điểm của mặt xuyến nằm trong ít nhất một miền.
:::

Các tích khác cho thêm ví dụ: mặt trụ $S^1 \times \mathbb{R}$, đa tạp $S^2 \times S^1$ có số chiều $3$, và $S^2 \times S^2$ có số chiều $4$. Chương 3 chứng minh rằng mặt xuyến tròn xoay trong $\mathbb{R}^3$ tự nó là một đa tạp trơn, với cùng cấu trúc như $S^1 \times S^1$.

## Mặt cầu $S^n$

Cho $S^n = \{ \mathbf{x} \in \mathbb{R}^{n+1} : \lVert \mathbf{x} \rVert = 1 \}$, với các tọa độ $\mathbf{x} = (x^1, \dots, x^{n+1})$. Nó có hai tập bản đồ tự nhiên. Tập bản đồ chiếu nổi có hai bản đồ
$$ \varphi_N(\mathbf{x}) = \frac{(x^1, \dots, x^n)}{1 - x^{n+1}} , \qquad \varphi_S(\mathbf{x}) = \frac{(x^1, \dots, x^n)}{1 + x^{n+1}} , $$ {#eq:smf-stereo-n}
với nghịch đảo $\varphi_N^{-1}(\mathbf{u}) = \big( 2\mathbf{u}, \lVert \mathbf{u} \rVert^2 - 1 \big)/\big( \lVert \mathbf{u} \rVert^2 + 1 \big)$, như trong @ex:smf-stereographic. Tập bản đồ đồ thị có $2n + 2$ bản đồ. Với $i = 1, \dots, n + 1$, cho $U_i^\pm = \{ \mathbf{x} \in S^n : \pm x^i > 0 \}$, một bán cầu mở, và cho $\gamma_i^\pm \colon U_i^\pm \to B^n$ bỏ đi tọa độ $x^i$, trong đó $B^n$ là quả cầu đơn vị mở của $\mathbb{R}^n$. Nghịch đảo đặt tọa độ đó trở lại:
$$ (\gamma_i^\pm)^{-1}(u^1, \dots, u^n) = \big( u^1, \dots, u^{i-1}, \ \pm\sqrt{1 - \lVert \mathbf{u} \rVert^2}, \ u^i, \dots, u^n \big) . $$
Theo @prop:smf-graph-charts, mỗi $\gamma_i^\pm$ là một phép đồng phôi lên $B^n$.

Hai tập bản đồ có một đặc điểm chung. Mỗi bản đồ là thu hẹp trên $S^n$ của một ánh xạ trơn trên một tập mở của $\mathbb{R}^{n+1}$, và mỗi bản đồ ngược trơn khi xem là ánh xạ vào $\mathbb{R}^{n+1}$. Điều này đủ cho tính tương thích.

::: lemma lem:smf-ambient-charts (Các bản đồ đến từ không gian bao quanh)
Cho $M \subseteq \mathbb{R}^N$ là một $n$-đa tạp tôpô với tôpô con. Cho $(U, \varphi)$ và $(V, \psi)$ là các bản đồ của $M$ sao cho $\varphi^{-1}$ và $\psi^{-1}$ trơn khi xem là ánh xạ vào $\mathbb{R}^N$. Giả sử thêm rằng $\varphi$ và $\psi$ là thu hẹp của các ánh xạ trơn $\Phi$ và $\Psi$ xác định trên các tập mở $O_\varphi \supseteq U$ và $O_\psi \supseteq V$ của $\mathbb{R}^N$. Khi đó hai bản đồ tương thích trơn.
:::

::: proof
Trên tập mở $\varphi(U \cap V)$, ta có $\psi \circ \varphi^{-1} = \Psi \circ \varphi^{-1}$, vì $\varphi^{-1}$ lấy giá trị trong $U \cap V \subseteq O_\psi$. Đây là hợp của các ánh xạ trơn, nên nó trơn. Đổi chỗ hai bản đồ để có ánh xạ chuyển còn lại.
:::

::: theorem thm:smf-sphere (Một cấu trúc trơn trên mặt cầu)
Các bản đồ chiếu nổi và các bản đồ đồ thị của $S^n$ cùng nhau tạo thành một tập bản đồ trơn. Vậy tập bản đồ chiếu nổi và tập bản đồ đồ thị xác định cùng một cấu trúc trơn trên $S^n$, cấu trúc trơn chuẩn.
:::

::: proof
Ta kiểm tra các điều kiện của @lem:smf-ambient-charts. Công thức @eq:smf-stereo-n cho $\varphi_N$ có nghĩa trên tập mở $\{ x^{n+1} < 1 \}$ của $\mathbb{R}^{n+1}$, và nó trơn trên đó. Điều tương tự đúng cho $\varphi_S$ trên $\{ x^{n+1} > -1 \}$. Nghịch đảo $\varphi_N^{-1}$ là thương của các đa thức với mẫu ít nhất bằng $1$, nên nó trơn trên $\mathbb{R}^n$, và $\varphi_S^{-1}$ cũng vậy. Bản đồ $\gamma_i^\pm$ là thu hẹp của một ánh xạ tuyến tính của $\mathbb{R}^{n+1}$, ánh xạ bỏ đi một tọa độ. Nghịch đảo của nó trơn trên $B^n$, vì $1 - \lVert \mathbf{u} \rVert^2 > 0$ trên đó và căn bậc hai trơn trên $(0, \infty)$. Vậy hai bản đồ bất kỳ trong $2n + 4$ bản đồ là tương thích, và các bản đồ phủ $S^n$. Theo @thm:smf-maximal-atlas, tập bản đồ chiếu nổi, tập bản đồ đồ thị và hợp của chúng nằm trong cùng một tập bản đồ cực đại.
:::

Chứng minh không hề viết ra một ánh xạ chuyển nào. Dù vậy, một phép tính trực tiếp vẫn có ích, để kiểm tra và để có số liệu. Lấy $n = 2$. Tọa độ thứ ba của $\varphi_N^{-1}(\mathbf{u})$ là $(\lVert \mathbf{u} \rVert^2 - 1)/(\lVert \mathbf{u} \rVert^2 + 1)$, dương khi và chỉ khi $\lVert \mathbf{u} \rVert > 1$. Vậy phần chung của $U_N$ và bán cầu trên $U_3^+$ là tập $\lVert \mathbf{u} \rVert > 1$ trong bản đồ bắc, không phải đĩa đơn vị, và trên đó $\gamma_3^+ \circ \varphi_N^{-1}(\mathbf{u}) = 2\mathbf{u}/(\lVert \mathbf{u} \rVert^2 + 1)$. Những lỗi loại này, với miền sai, rất dễ mắc, và một phép thử bằng máy tính tìm ra chúng.

Gói `examples/G4/atlas` cho tám bản đồ của $S^2$ dưới dạng này. Nó chạy @alg:smf-transition trên mỗi cặp có thứ tự. Trong $8 \cdot 7 = 56$ cặp có thứ tự, đúng $50$ cặp chồng lên nhau: chỉ các bản đồ đồ thị đối nhau $U_i^+$ và $U_i^-$ là không gặp nhau. Trên mỗi phần chung, định thức Jacobi luôn cách xa $0$, như @thm:smf-sphere dự đoán.

```go file=examples/G4/atlas/atlas.go region=charts
// Chart is a chart of S^2: its domain as a test on points of S^2, the map Phi to R^2, the inverse Inv, and a test
// for the points of R^2 in the image.
type Chart struct {
    Name  string
    In    func(p Vec3) bool
    Phi   func(p Vec3) Vec2
    Inv   func(u Vec2) Vec3
    Image func(u Vec2) bool
}

// North is the stereographic projection from the north pole (0, 0, 1), defined on S^2 minus that pole.
var North = Chart{
    Name: "north",
    In:   func(p Vec3) bool { return p[2] < 1-1e-9 },
    Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 - p[2]), p[1] / (1 - p[2])} },
    Inv: func(u Vec2) Vec3 {
        r := u[0]*u[0] + u[1]*u[1]
        return Vec3{2 * u[0] / (r + 1), 2 * u[1] / (r + 1), (r - 1) / (r + 1)}
    },
    Image: func(u Vec2) bool { return true },
}

// South is the stereographic projection from the south pole (0, 0, -1), defined on S^2 minus that pole.
var South = Chart{
    Name: "south",
    In:   func(p Vec3) bool { return p[2] > -1+1e-9 },
    Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 + p[2]), p[1] / (1 + p[2])} },
    Inv: func(u Vec2) Vec3 {
        r := u[0]*u[0] + u[1]*u[1]
        return Vec3{2 * u[0] / (r + 1), 2 * u[1] / (r + 1), (1 - r) / (r + 1)}
    },
    Image: func(u Vec2) bool { return true },
}

// Graph returns the graph chart of S^2 on the open hemisphere where the coordinate i has the sign s (+1 or -1). The
// chart forgets the coordinate i, and the inverse puts it back as s sqrt(1 - |u|^2).
func Graph(i int, s float64) Chart {
    keep := [2]int{(i + 1) % 3, (i + 2) % 3}
    if keep[0] > keep[1] {
        keep[0], keep[1] = keep[1], keep[0]
    }
    name := [3]string{"x", "y", "z"}[i]
    if s > 0 {
        name += "+"
    } else {
        name += "-"
    }
    return Chart{
        Name: name,
        In:   func(p Vec3) bool { return s*p[i] > 1e-9 },
        Phi:  func(p Vec3) Vec2 { return Vec2{p[keep[0]], p[keep[1]]} },
        Inv: func(u Vec2) Vec3 {
            var p Vec3
            p[keep[0]], p[keep[1]] = u[0], u[1]
            p[i] = s * math.Sqrt(1-u[0]*u[0]-u[1]*u[1])
            return p
        },
        Image: func(u Vec2) bool { return u[0]*u[0]+u[1]*u[1] < 1 },
    }
}

// GraphAtlas returns the six graph charts of S^2.
func GraphAtlas() []Chart {
    var out []Chart
    for i := 0; i < 3; i++ {
        out = append(out, Graph(i, 1), Graph(i, -1))
    }
    return out
}

// Inversion is the closed form u / |u|^2 of the transition map from the north chart to the south chart.
func Inversion(u Vec2) Vec2 {
    r := u[0]*u[0] + u[1]*u[1]
    return Vec2{u[0] / r, u[1] / r}
}
```

::: check chk:smf-examples
1. Tập các ma trận cỡ $2 \times 2$ có hạng đúng bằng $1$ có phải là một tập con mở của $M(2 \times 2, \mathbb{R})$ không?
2. Tích $T^3$ nhận được bao nhiêu bản đồ góc từ hai bản đồ góc của $S^1$, và số chiều của nó là bao nhiêu?
3. Tính $\gamma_3^+ \circ \varphi_S^{-1}(\mathbf{u})$ cho $S^2$, và tìm tập các $\mathbf{u}$ mà tại đó nó xác định.
:::
