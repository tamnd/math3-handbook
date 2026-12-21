---
title: Độ cong của một lưới
source: content/G3-curves-and-surfaces/06-gauss-curvature/07-gcv-discrete.md
source_hash: "969f40a6"
translator: agent
reviewed_by: ""
---

Máy tính lưu một mặt dưới dạng một lưới tam giác: một danh sách các đỉnh $\mathbf{x}_i$ trong $\mathbb{R}^3$ và một danh sách các tam giác, mỗi tam giác cho bởi ba đỉnh. Một lưới không trơn. Pháp tuyến của nó không đổi trên mỗi tam giác và nhảy qua các cạnh, nên toán tử hình dạng của nó bằng $0$ bên trong các tam giác và không xác định trên các cạnh. Độ cong của nó nằm trên các cạnh và tại các đỉnh, và ta phải đo nó ở đó.

## Khuyết góc

Quanh một đỉnh trong $\mathbf{x}_i$ là các tam giác với các góc $\theta_1, \ldots, \theta_m$ tại $\mathbf{x}_i$. Nếu lưới phẳng gần $\mathbf{x}_i$, tổng các góc bằng $2\pi$.

::: definition def:gcv-angle-defect (Khuyết góc)
**Khuyết góc** của một lưới tại đỉnh $\mathbf{x}_i$ là $D_i = 2\pi - (\theta_1 + \cdots + \theta_m)$. Cho $A_i$ là một phần ba tổng diện tích của các tam giác tại $\mathbf{x}_i$. Thương $D_i/A_i$ là độ cong Gauss rời rạc tại $\mathbf{x}_i$.
:::

::: lean def:gcv-angle-defect
:::

Cắt các tam giác tại $\mathbf{x}_i$ dọc theo một cạnh và trải chúng phẳng ra trên mặt phẳng, mỗi tam giác giữ các độ dài cạnh của nó, như trong @fig:gcv-angle-defect. Nếu $D_i > 0$ chúng để lại một khe hở, và đỉnh là chóp của một mặt nón. Nếu $D_i < 0$ chúng chồng lên nhau, và đỉnh là một điểm yên ngựa. Nếu $D_i = 0$ chúng khép kín, và các tam giác có thể trải phẳng mà không bị kéo giãn.

::: figure fig:gcv-angle-defect {fig=g3-gcv-angle-defect width=0.85}
Bên trái: một đỉnh của một lưới với năm tam giác quanh nó. Bên phải: năm tam giác được cắt dọc theo một cạnh và trải phẳng với các độ dài cạnh được giữ nguyên. Tổng các góc tại đỉnh bằng $2\pi - D_i$, và khe hở là khuyết góc $D_i \approx 1.26$.
:::

Tại một đỉnh lồi, khuyết góc là một độ cong toàn phần, như trong @thm:gcv-area-ratio. Các pháp tuyến đơn vị của các mặt phẳng tiếp xúc với lưới tại $\mathbf{x}_i$ từ bên ngoài lấp đầy một đa giác trên $S^2$. Các đỉnh của nó là các pháp tuyến của các tam giác, và góc của nó tại pháp tuyến của một tam giác là $\pi - \theta_j$. Diện tích của một đa giác cầu với $m$ đỉnh bằng tổng các góc của nó trừ $(m - 2)\pi$, một công thức của Girard. Vậy diện tích của đa giác này là $\sum (\pi - \theta_j) - (m - 2)\pi = D_i$.

Một đỉnh của hình lập phương có ba góc vuông, nên khuyết góc của nó là $\pi/2$. Tám đỉnh cho $4\pi$, độ cong toàn phần của một mặt cầu. Các phép thử của @alg:gcv-discrete kiểm tra điều này, và chúng cũng thấy rằng tổng các khuyết góc của mỗi lưới của mặt xuyến bằng $0$, độ cong toàn phần của mặt xuyến. Chương 10 giải thích cả hai tổng.

## Công thức cotang

Độ cong trung bình của một mặt cho biết diện tích của nó thay đổi thế nào khi nó di chuyển dọc theo các pháp tuyến (@thm:gcv-steiner). Trên một lưới ta dời một đỉnh và theo dõi diện tích của các tam giác quanh nó.

::: proposition prop:gcv-cotangent (Gradient của diện tích)
Cho $\mathbf{x}_i$ là một đỉnh trong của một lưới, và cho $A$ là tổng diện tích của các tam giác tại $\mathbf{x}_i$, xem như một hàm của $\mathbf{x}_i$ khi các đỉnh khác cố định. Với mỗi cạnh từ $\mathbf{x}_i$ tới $\mathbf{x}_j$, cho $\alpha_{ij}$ và $\beta_{ij}$ là các góc đối diện với nó trong hai tam giác chứa nó. Khi đó
$$ \nabla_{\mathbf{x}_i} A = \frac{1}{2}\sum_j \big( \cot\alpha_{ij} + \cot\beta_{ij} \big) (\mathbf{x}_i - \mathbf{x}_j) . $$ {#eq:gcv-cotangent}
:::

::: proof
Lấy một tam giác $\mathbf{x}_i\mathbf{x}_j\mathbf{x}_k$, với các góc $\theta_j$ tại $\mathbf{x}_j$ và $\theta_k$ tại $\mathbf{x}_k$. Diện tích của nó bằng một nửa đáy $b = \lVert \mathbf{x}_k - \mathbf{x}_j \rVert$ nhân với chiều cao $h$, là khoảng cách từ $\mathbf{x}_i$ tới đường thẳng qua $\mathbf{x}_j$ và $\mathbf{x}_k$. Một chuyển động của $\mathbf{x}_i$ dọc theo đường thẳng này hoặc ra khỏi mặt phẳng của tam giác không làm thay đổi $h$ ở cấp một. Vậy gradient là $\frac{b}{2h}(\mathbf{x}_i - \mathbf{f})$, trong đó $\mathbf{f}$ là chân đường cao kẻ từ $\mathbf{x}_i$.

Chân đường cao chia đáy thành các độ dài có dấu $h\cot\theta_j$ tính từ $\mathbf{x}_j$ và $h\cot\theta_k$ tính từ $\mathbf{x}_k$. Vậy $b = h(\cot\theta_j + \cot\theta_k)$ và
$$ \mathbf{f} = \frac{\cot\theta_k\,\mathbf{x}_j + \cot\theta_j\,\mathbf{x}_k}{\cot\theta_j + \cot\theta_k} . $$
Khi đó gradient là $\frac12(\cot\theta_j + \cot\theta_k)(\mathbf{x}_i - \mathbf{f}) = \frac12\big( \cot\theta_k(\mathbf{x}_i - \mathbf{x}_j) + \cot\theta_j(\mathbf{x}_i - \mathbf{x}_k) \big)$. Góc $\theta_k$ đối diện với cạnh $\mathbf{x}_i\mathbf{x}_j$. Cộng lại theo các tam giác: mỗi cạnh từ $\mathbf{x}_i$ nằm trong hai tam giác, với các góc đối diện $\alpha_{ij}$ và $\beta_{ij}$.
:::

Cho $\mathbf{L}_i = -\nabla_{\mathbf{x}_i} A = \frac12\sum_j (\cot\alpha_{ij} + \cot\beta_{ij})(\mathbf{x}_j - \mathbf{x}_i)$. Trên một mặt trơn, chứng minh của @thm:gcv-steiner cho thấy một mảnh nhỏ có diện tích $A_i$ quanh một điểm, khi được dời một khoảng $t$ dọc theo các pháp tuyến của nó, thay đổi diện tích khoảng $-2HA_i\,t$. Trên lưới, việc dời $\mathbf{x}_i$ một đoạn $t\,\mathbf{N}_i$, với một pháp tuyến đơn vị $\mathbf{N}_i$ tại đỉnh, thay đổi diện tích khoảng $-t\,\langle \mathbf{L}_i, \mathbf{N}_i \rangle$. Vậy $\langle \mathbf{L}_i, \mathbf{N}_i \rangle/(2A_i)$ là **độ cong trung bình rời rạc**, và $\mathbf{L}_i/A_i$ là một dạng rời rạc của vectơ $2H\mathbf{N}$. Trên một hình sao phẳng gồm các tam giác, $\mathbf{L}_i = \mathbf{0}$. Một chuyển động của $\mathbf{x}_i$ trong mặt phẳng giữ nguyên diện tích của đa giác bao ngoài, và một chuyển động ra khỏi mặt phẳng không làm thay đổi diện tích ở cấp một.

## Tính độ cong bằng máy tính

::: algorithm alg:gcv-discrete (Các độ cong rời rạc của một lưới)
Đầu vào: một lưới đóng, với các đỉnh $\mathbf{x}_i$ và các tam giác.

1. Đặt $D_i = 2\pi$, $A_i = 0$ và $\mathbf{L}_i = \mathbf{0}$ cho mỗi đỉnh.
2. Với mỗi tam giác và mỗi đỉnh $\mathbf{x}_l$ trong ba đỉnh của nó, với cạnh đối diện $\mathbf{x}_i\mathbf{x}_j$: tìm góc $\theta$ tại $\mathbf{x}_l$ và cotang của nó. Trừ $\theta$ khỏi $D_l$, cộng một phần ba diện tích của tam giác vào $A_l$, cộng $\frac12\cot\theta\,(\mathbf{x}_j - \mathbf{x}_i)$ vào $\mathbf{L}_i$ và trừ nó khỏi $\mathbf{L}_j$.
3. Trả về $A_i$, $D_i$ và $\mathbf{L}_i$. Khi đó $D_i/A_i$ xấp xỉ $K$, và $\langle \mathbf{L}_i, \mathbf{N}_i \rangle/(2A_i)$ xấp xỉ $H$.
:::

::: lean alg:gcv-discrete
:::

Mỗi góc được tìm bằng `atan2` của chuẩn của một tích có hướng và một tích vô hướng, cách này chính xác cho cả góc nhỏ lẫn góc lớn.

```go file=examples/G3/mesh/mesh.go region=mesh
// Mesh is a triangle mesh: the vertices V and the triangles T, each a triple of indices into V. On a closed
// mesh every edge lies in exactly two triangles.
type Mesh struct {
    V []Vec
    T [][3]int
}

// angle returns the angle at a of the triangle a, b, c, and its cotangent.
func angle(a, b, c Vec) (theta, cot float64) {
    p, q := b.Sub(a), c.Sub(a)
    cos, sin := p.Dot(q), p.Cross(q).Norm()
    return math.Atan2(sin, cos), cos / sin
}
```

```go file=examples/G3/mesh/mesh.go region=discrete
// Curvatures returns, at each vertex i, the barycentric area A_i (a third of the areas of the triangles at i),
// the angle defect D_i = 2 pi minus the sum of the angles at i, and the cotangent vector
// L_i = (1/2) sum_j (cot alpha_ij + cot beta_ij) (x_j - x_i), where alpha_ij and beta_ij are the angles opposite
// the edge ij. D_i / A_i approximates K, and L_i / A_i approximates 2 H N.
func (m Mesh) Curvatures() (area, defect []float64, lap []Vec) {
    n := len(m.V)
    area, defect, lap = make([]float64, n), make([]float64, n), make([]Vec, n)
    for i := range defect {
        defect[i] = 2 * math.Pi
    }
    for _, t := range m.T {
        x := [3]Vec{m.V[t[0]], m.V[t[1]], m.V[t[2]]}
        a := x[1].Sub(x[0]).Cross(x[2].Sub(x[0])).Norm() / 2
        for k := 0; k < 3; k++ {
            i, j, l := k, (k+1)%3, (k+2)%3
            theta, cot := angle(x[l], x[i], x[j]) // the angle at l, opposite the edge ij
            defect[t[l]] -= theta
            area[t[l]] += a / 3
            d := x[j].Sub(x[i]).Scale(cot / 2)
            lap[t[i]] = lap[t[i]].Add(d)
            lap[t[j]] = lap[t[j]].Sub(d)
        }
    }
    return area, defect, lap
}
```

Các phép thử của gói dựng các lưới của mặt xuyến với $A = 2$ và $R = 0.8$ trên các lưới điểm gồm $n \times n/2$ điểm theo $(u, v)$, và so sánh $D_i/A_i$ và $\langle \mathbf{L}_i, \mathbf{N}_i \rangle/(2A_i)$ với @eq:gcv-torus. Khi mọi đường chéo của các ô vuông lưới cùng một chiều, mỗi đỉnh có sáu tam giác, và các sai số lớn nhất như sau.

| $n$ | sai số của $K$ | sai số của $H$ |
|---:|---:|---:|
| 16 | 0.060 | 0.024 |
| 32 | 0.0171 | 0.00674 |
| 64 | 0.00441 | 0.00173 |
| 128 | 0.00111 | 0.000437 |

Mỗi sai số giảm khoảng $4$ lần khi $n$ tăng gấp đôi, nên nó có cấp $1/n^2$. Khi các đường chéo xen kẽ như các ô của bàn cờ, các đỉnh có bốn hoặc tám tam giác, và các sai số vẫn ở gần $0.52$ với $K$ và $0.4$ với $H$ với mọi $n$. @fig:gcv-convergence cho thấy cả hai trường hợp.

::: figure fig:gcv-convergence {fig=g3-gcv-convergence width=0.7}
Các sai số lớn nhất của các độ cong rời rạc trên các lưới của mặt xuyến theo số bước lưới $n$, trên thang lôgarit. Chấm đặc: mọi đường chéo cùng một chiều. Chấm rỗng: các đường chéo xen kẽ. Nét liền: sai số của $K$; nét đứt: sai số của $H$.
:::

Vậy các độ cong rời rạc chỉ hội tụ trên các lưới có các tam giác được sắp xếp một cách đều đặn. Trên các lưới xen kẽ, sai số đến từ hình dạng của hình sao quanh mỗi đỉnh, và hình dạng này không đổi khi lưới mịn hơn. Tuy vậy, tổng các khuyết góc bằng $0$ trên mọi lưới của mặt xuyến. Một lưới giữ chính xác độ cong toàn phần, ngay cả ở nơi nó mất độ cong tại từng điểm.

::: check chk:gcv-discrete
1. Tìm khuyết góc tại một đỉnh của khối bát diện đều, và tổng trên sáu đỉnh của nó.
2. Sáu tam giác đều gặp nhau tại một đỉnh trong một mặt phẳng. Chứng tỏ rằng $D_i = 0$ và $\mathbf{L}_i = \mathbf{0}$.
:::
