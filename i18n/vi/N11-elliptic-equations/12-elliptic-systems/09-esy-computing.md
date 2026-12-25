---
title: "Tính toán với các hệ"
source: content/N11-elliptic-equations/12-elliptic-systems/09-esy-computing.md
source_hash: "9f51fefe"
translator: agent
reviewed_by: ""
---

## Kiểm tra một nghiệm

Với một số mũ như $\frac n2 \big( 1 - \frac{1}{\sqrt{(2n-2)^2+1}} \big)$, ta rất dễ sai dấu. Một chương trình có thể kiểm tra nó mà không cần công thức đạo hàm nào.

::: algorithm alg:esy-residual (Phần dư của một hệ bằng sai phân)
Đầu vào: một hàm ma trận $B$ xác định các hệ số $A \xi = \xi + (B : \xi) B$, một trường $u$, một điểm $x \ne 0$ và một bước $h$. Đầu ra: một xấp xỉ của $\operatorname{div}(A \nabla u)(x)$, mỗi phương trình một số.
1. Xấp xỉ mỗi đạo hàm $\partial_i g(y)$ bằng $\frac{1}{12h} \big( g(y - 2he_i) - 8 g(y - he_i) + 8 g(y + he_i) - g(y + 2he_i) \big)$. Sai số không vượt quá $C h^4$ với $g$ trơn.
2. Dùng quy tắc này để tính $\nabla u(y)$ và thông lượng $\nabla u + (B : \nabla u) B$ tại các điểm $y = x \pm he_i$ và $y = x \pm 2he_i$.
3. Dùng lại quy tắc này để tính divergence của thông lượng.
:::

```go file=examples/N11/systems/systems.go region=residual
// stencil is the difference quotient of order 4: points and weights.
var stencil = [4][2]float64{{-2, 1. / 12}, {-1, -8. / 12}, {1, 8. / 12}, {2, -1. / 12}}

func shifted(x []float64, j int, d float64) []float64 {
    y := append([]float64(nil), x...)
    y[j] += d
    return y
}

// Gradient has the entry d_i u^a in the row a and the column i.
func Gradient(u Field, x []float64, h float64) [][]float64 {
    g := zero(len(x))
    for i := range x {
        for _, s := range stencil {
            for a, v := range u(shifted(x, i, s[0]*h)) {
                g[a][i] += s[1] * v / h
            }
        }
    }
    return g
}

// Flux is A grad u = grad u + (B : grad u) B.
func Flux(b Coupling, u Field, x []float64, h float64) [][]float64 {
    g, m := Gradient(u, x, h), b(x)
    c := dot(m, g)
    for a := range g {
        for i := range g[a] {
            g[a][i] += c * m[a][i]
        }
    }
    return g
}

// Residual is the divergence of the flux at x, one number for each equation.
func Residual(b Coupling, u Field, x []float64, h float64) []float64 {
    r := make([]float64, len(x))
    for i := range x {
        for _, s := range stencil {
            for a, row := range Flux(b, u, shifted(x, i, s[0]*h), h) {
                r[a] += s[1] * row[i] / h
            }
        }
    }
    return r
}
```

Theo @eq:esy-dg-divergence và @eq:esy-dg-polynomial, phần dư chính xác của $x \, |x|^{-p}$ trong hệ của De Giorgi là
$$ |\operatorname{div}(A \nabla u)| = |x|^{-p-1} \, \big| (n - 1)^2 (n - 2p)^2 - p (n - p) \big| . $$ {#eq:esy-residual}
Vì thế ta nhân phần dư tính được với $|x|^{1+p}$. Kết quả không phụ thuộc vào $x$.

::: example ex:esy-residual-table (Phần dư ở gần số mũ)
Với $h = 10^{-3} |x|$ và các điểm ngẫu nhiên trong $\frac14 \le |x| \le 1$, chương trình cho các giá trị sau với $p = \gamma + t$.

| $n$ | $t = -0.05$ | $t = -0.02$ | $t = 0$ | $t = 0.02$ | $t = 0.05$ |
| --- | --- | --- | --- | --- | --- |
| $3$ | $0.6610$ | $0.2542$ | dưới $10^{-6}$ | $0.2406$ | $0.5760$ |
| $4$ | $1.3091$ | $0.5014$ | dưới $10^{-6}$ | $0.4718$ | $1.1241$ |
| $5$ | $2.1781$ | $0.8322$ | dưới $10^{-6}$ | $0.7802$ | $1.8531$ |

Với $p \le \frac n2$, phần dư chỉ bằng $0$ tại $p = \gamma$, và ở gần $\gamma$ nó tăng gần như tuyến tính về cả hai phía. Cũng chương trình này xác nhận @prop:esy-giusti-miranda với $n = 3, \dots, 6$, với phần dư dưới $10^{-6}$.
:::

::: pitfall pit:esy-zero-residual (Phần dư bằng 0 chưa có nghĩa là nghiệm yếu)
Chương trình chỉ nhìn thấy các điểm $x \ne 0$. Trường $x \, |x|^{-(n - \gamma)}$ cũng có phần dư bằng $0$ ở đó, vì $n - \gamma$ là nghiệm kia của @eq:esy-dg-identity. Nhưng năng lượng của nó vô hạn, và nó không phải là một nghiệm yếu trong $B_1$.
:::

## Năng lượng trong các hình cầu nhỏ

Đại lượng thứ hai cần tính là $E(x, r)$ trong @eq:esy-scaled-energy. Với $n = 3$, chương trình cộng $|\nabla u|^2$ trên một lưới theo tọa độ cầu quanh $x$.

::: example ex:esy-energies (Điểm chính quy và điểm kỳ dị)
Các giá trị chính xác, đã làm tròn, của con nhím $\frac{x}{|x|}$ tại $0$, của con nhím tại một điểm $e$ với $|e| = 1$, và của trường của De Giorgi tại $0$ là như sau.

| $r$ | con nhím, $E(0, r)$ | con nhím, $E(e, r)$ | De Giorgi, $E(0, r)$ |
| --- | --- | --- | --- |
| $\frac12$ | $25.13$ | $2.212$ | $42.11$ |
| $\frac14$ | $25.13$ | $0.530$ | $50.86$ |
| $\frac18$ | $25.13$ | $0.131$ | $61.43$ |

Các giá trị tính được khớp với hai cột đầu tới ba chữ số. Trong cột thứ hai, khi bán kính giảm một nửa, năng lượng giảm $4$ lần, đúng như $r^2$. Trong cột cuối, ta có $E(0, r) = 4\pi \, \frac{2 + (1 - \gamma)^2}{3 - 2\gamma} \, r^{2 - 2\gamma}$, và đại lượng này tiến ra vô cực.
:::

## Một tấm đàn hồi

Với đàn hồi tuyến tính trong mặt phẳng, ta dùng phần tử tuyến tính, như trong Chương 3. Các ẩn là hai thành phần của độ dời tại mỗi đỉnh của lưới, và @thm:esy-korn cho thấy rằng ma trận xác định dương.

::: algorithm alg:esy-elastic (Đàn hồi phẳng với phần tử tuyến tính)
Đầu vào: các số $\lambda$ và $\mu$, một tải $f$, và $N$. Hình vuông đơn vị được chia thành $N^2$ hình vuông có cạnh $h = \frac1N$, và mỗi hình vuông được chia thành hai tam giác. Đầu ra: độ dời tại các đỉnh, khi biên bị ngàm.
1. Với mỗi tam giác, từ ba đỉnh của nó tính gradient hằng của $u$, rồi tính biến dạng và ứng suất $\sigma = \lambda (\operatorname{div} u) I + 2\mu e(u)$.
2. Lực tại đỉnh $k$ là tổng của $|T| \, \sigma \nabla \psi_k$ trên các tam giác có đỉnh $k$, trong đó $\psi_k$ là hàm cơ sở của đỉnh $k$. Trên biên, đặt lực này bằng $0$.
3. Giải hệ lực $=$ tải $h^2 f$ bằng phương pháp gradient liên hợp. Mỗi bước chỉ cần các lực của bước 2.
:::

```go file=examples/N11/systems/systems.go region=elastic
// element adds the forces of one triangle to w. Its nodes are k, v is the
// displacement, and g has the gradients of the three hat functions times h.
func (p Body) element(w, v [][2]float64, k [3]int, g [3][2]float64) {
    var d [2][2]float64
    for c := 0; c < 3; c++ {
        for a := 0; a < 2; a++ {
            d[a][0] += v[k[c]][a] * g[c][0]
            d[a][1] += v[k[c]][a] * g[c][1]
        }
    }
    tr, sh := p.Lambda*(d[0][0]+d[1][1]), p.Mu*(d[0][1]+d[1][0])
    s := [2][2]float64{{tr + 2*p.Mu*d[0][0], sh}, {sh, tr + 2*p.Mu*d[1][1]}}
    for c := 0; c < 3; c++ {
        for a := 0; a < 2; a++ { // the area is h^2/2, the factors h cancel
            w[k[c]][a] += (s[a][0]*g[c][0] + s[a][1]*g[c][1]) / 2
        }
    }
}
```

::: example ex:esy-elastic-error (Thử với một nghiệm đã biết)
Lấy $\lambda = 1.5$ và $\mu = 1$. Với độ dời $u = (\sin \pi x_1 \sin \pi x_2, 0)$, tải là
$$ f = \pi^2 \big( (\lambda + 3\mu) \sin \pi x_1 \sin \pi x_2 , \ -(\lambda + \mu) \cos \pi x_1 \cos \pi x_2 \big) . $$
Cần có một lực theo hướng thứ hai, mặc dù không có gì chuyển động theo hướng này. Sai số lớn nhất tại các đỉnh là

| $N$ | $8$ | $16$ | $32$ | $64$ |
| --- | --- | --- | --- | --- |
| sai số | $0.0250$ | $0.00627$ | $0.00157$ | $0.00039$ |

Sai số giảm $4$ lần sau mỗi bước, như với một phương trình có nghiệm trơn. Một phép thử với các độ dời ngẫu nhiên tại các đỉnh bên trong cho thấy bất đẳng thức Korn cho các phần tử: năng lượng $\int |\nabla v|^2 \, dx$ không bao giờ vượt quá $2 \int |e(v)|^2 \, dx$.
:::

::: check chk:esy-computing
1. Vì sao bước $h$ trong @ex:esy-residual-table tăng theo $|x|$?
2. Từ @eq:esy-residual, tính độ dốc của phần dư tại $t = 0$ với $n = 3$, và so sánh với bảng.
3. Tính $E(0, \frac{1}{16})$ cho trường của De Giorgi từ giá trị tại $\frac18$.
:::
