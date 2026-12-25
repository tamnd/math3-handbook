---
title: "Phần tử hữu hạn"
source: content/N11-elliptic-equations/03-weak-solutions/09-ewk-fem.md
source_hash: "da01a6d4"
translator: agent
reviewed_by: ""
---

## Các hàm trên một lưới

Một nghiệm yếu được xác định bởi vô hạn phương trình $a(u, v) = \ell(v)$. Ý tưởng của Galerkin là chỉ dùng hữu hạn phương trình. Cho $V \subset H_0^1(U)$ có số chiều hữu hạn, và tìm $u_V \in V$ sao cho $a(u_V, v) = \ell(v)$ với mọi $v \in V$. Nếu $a$ cưỡng bức trên $H_0^1(U)$, bài toán này có đúng một nghiệm theo @prop:hilb-galerkin, và nghiệm đó tốt gần bằng lựa chọn tốt nhất trong $V$. Còn lại là chọn $V$ sao cho các phương trình dễ viết và dễ giải.

Cho $U \subset \mathbb{R}^2$ là một đa giác và là một miền Lipschitz. Một *phép tam giác phân* $\mathcal{T}$ của $U$ là một tập hữu hạn các tam giác đóng có hợp là $\bar U$. Hai tam giác khác nhau hoặc không giao nhau, hoặc giao nhau tại một đỉnh chung, hoặc giao nhau theo một cạnh chung. *Kích thước lưới* $h$ của phép tam giác phân là độ dài cạnh dài nhất trong tất cả các tam giác. Gọi $V_\mathcal{T}$ là tập các hàm liên tục trên $\bar U$, tuyến tính trên mỗi tam giác và bằng $0$ trên $\partial U$. Các hàm như vậy là Lipschitz, nên $V_\mathcal{T} \subset H_0^1(U)$ theo @prop:esb-zero-boundary. Một hàm trong $V_\mathcal{T}$ được xác định bởi các giá trị của nó tại các đỉnh trong $U$. *Hàm cơ sở* $\varphi_i$ bằng $1$ tại đỉnh $p_i$ và bằng $0$ tại mọi đỉnh khác.

Phương pháp Galerkin với các không gian như vậy là **phương pháp phần tử hữu hạn**. Với $u_\mathcal{T} = \sum_j z_j \varphi_j$, các phương trình là hệ tuyến tính
$$ \sum_j a(\varphi_j, \varphi_i) \, z_j = \ell(\varphi_i) , $$ {#eq:ewk-system}
với một phương trình cho mỗi đỉnh $p_i$ trong $U$. Số $a(\varphi_j, \varphi_i)$ bằng $0$ trừ khi $p_i$ và $p_j$ thuộc cùng một tam giác. Vậy ma trận chỉ có vài phần tử khác không trong mỗi hàng (@fig:ewk-fem).

::: figure fig:ewk-fem {fig=n11-ewk-fem width=0.95}
(a) Một lưới của hình vuông đơn vị với $h = \frac{\sqrt 2}{8}$. Sáu tam giác quanh một đỉnh mang hàm cơ sở của đỉnh đó. (b) Hàm cơ sở này có dạng một cái lều. (c) Sai số $\lVert \nabla (u - u_\mathcal{T}) \rVert$ cho $-\Delta u = 1$ theo bước $\frac1m$ của lưới, với $m = 4, 8, 16, 32, 64$, trên các thang lôgarit. Đường thẳng có độ dốc $1$.
:::

## Sai số

Để ước lượng sai số, ta so sánh $u$ với hàm $I u \in V_\mathcal{T}$ có cùng giá trị tại các đỉnh. Trên một miền Lipschitz trong mặt phẳng, các hàm trong $H^2$ liên tục trên bao đóng theo @thm:esm-embedding, nên $Iu$ được xác định.

::: lemma lem:ewk-interpolation-error (Sai số của phép nội suy tuyến tính)
Cho $K$ là một tam giác mở có cạnh dài nhất $h$ và mọi góc ít nhất là $\theta_0 > 0$. Với $u \in H^2(K)$, cho $Iu$ là hàm tuyến tính trùng với $u$ tại ba đỉnh. Khi đó
$$ \lVert \nabla (u - Iu) \rVert_{L^2(K)} \le C h \, \lVert D^2 u \rVert_{L^2(K)} , $$ {#eq:ewk-interpolation}
trong đó $C$ chỉ phụ thuộc vào $\theta_0$.
:::

::: proof
*Một tam giác.* Cho $\hat K$ có các đỉnh $(0, 0)$, $(1, 0)$, $(0, 1)$, và cho $w \in H^2(\hat K)$. Có một đa thức $p$ có bậc không vượt quá $1$ sao cho $w - p$, $\partial_1 (w - p)$ và $\partial_2 (w - p)$ có trung bình $0$. Áp dụng @thm:esm-poincare-wirtinger trước hết cho các đạo hàm, rồi cho $w - p$. Ta được $\lVert w - p \rVert_{H^2(\hat K)} \le C \lVert D^2 w \rVert_{L^2(\hat K)}$. Ánh xạ $I$ không làm thay đổi $p$, và $\lVert \nabla I g \rVert_{L^2(\hat K)} \le C \max |g| \le C' \lVert g \rVert_{H^2(\hat K)}$ theo @thm:esm-embedding. Với $g = w - p$ ta có $w - Iw = g - Ig$, nên
$$ \lVert \nabla (w - Iw) \rVert_{L^2(\hat K)} \le C_0 \lVert D^2 w \rVert_{L^2(\hat K)} . $$ {#eq:ewk-reference}

*Mọi tam giác.* Cho ánh xạ $x = P y + p_0$ biến $\hat K$ thành $K$, trong đó $p_0$ là một đầu mút của cạnh dài nhất của $K$. Các cột của $P$ là hai cạnh của $K$, nên $|P| \le \sqrt 2 \, h$ với chuẩn toán tử. Theo định lý sin, mỗi cạnh của $K$ ít nhất là $h \sin \theta_0$. Vậy đường cao ứng với cạnh dài nhất ít nhất là $h \sin^2 \theta_0$, và $|\det P| = 2 |K| \ge h^2 \sin^2 \theta_0$. Với một ma trận có hai hàng và hai cột, $|P^{-1}| = \frac{|P|}{|\det P|}$. Do đó $|P^{-1}| \le \frac{\sqrt 2}{h \sin^2 \theta_0}$.

Đặt $w(y) = u(Py + p_0)$. Khi đó $|\nabla u| \le |P^{-1}| \, |\nabla w|$ và $|D^2 w| \le |P|^2 \, |D^2 u|$ tại các điểm tương ứng, và phép nội suy giao hoán với ánh xạ này. Các thừa số $|\det P|$ trong các tích phân triệt tiêu nhau. Vậy @eq:ewk-reference cho @eq:ewk-interpolation với $C_0 |P^{-1}| |P|^2 \le \frac{2\sqrt 2 \, C_0}{\sin^2 \theta_0} \, h$.
:::

::: theorem thm:ewk-fem (Sai số của phương pháp phần tử hữu hạn)
Cho $U \subset \mathbb{R}^2$ là một đa giác và là một miền Lipschitz, và cho $\mathcal{T}$ là một phép tam giác phân có kích thước lưới $h$ và mọi góc ít nhất là $\theta_0$. Cho $A$ thỏa mãn @eq:ewk-elliptic, $\ell \in H^{-1}(U)$, và cho $u \in H_0^1(U)$ là nghiệm yếu của $-\operatorname{div}(A \nabla u) = \ell$, với xấp xỉ $u_\mathcal{T} \in V_\mathcal{T}$.

1. Ta có $\lVert \nabla (u - u_\mathcal{T}) \rVert \le \frac{a_1}{a_0} \lVert \nabla (u - v) \rVert$ với mọi $v \in V_\mathcal{T}$.
2. Nếu $u \in H^2(U)$, thì $\lVert \nabla (u - u_\mathcal{T}) \rVert \le C \, \frac{a_1}{a_0} \, h \, \lVert D^2 u \rVert$, trong đó $C$ chỉ phụ thuộc vào $\theta_0$.
3. Với mỗi $u \in H_0^1(U)$, sai số tiến tới $0$ khi $h \to 0$ và $\theta_0$ được giữ cố định.
:::

::: proof
*Phần 1.* Trong $H_0^1(U)$ với tích trong $D$, dạng này có các cận $a_1$ và $a_0$. Vậy đây là phần 3 của @prop:hilb-galerkin.

*Phần 2.* Hàm $Iu$ thuộc $V_\mathcal{T}$, vì $u$ liên tục trên $\bar U$ và bằng $0$ trên $\partial U$ (@thm:esb-trace-kernel). Bình phương @eq:ewk-interpolation rồi cộng trên mọi tam giác. Sau đó dùng phần 1 với $v = Iu$.

*Phần 3.* Cho $\varepsilon > 0$, và cho $\varphi \in C_c^\infty(U)$ với $\lVert \nabla (u - \varphi) \rVert \le \varepsilon$. Với $h$ nhỏ ta cũng có $\lVert \nabla (\varphi - I\varphi) \rVert \le C h \lVert D^2 \varphi \rVert \le \varepsilon$. Theo phần 1, sai số không vượt quá $2\varepsilon \, \frac{a_1}{a_0}$.
:::

Phần 2 cần $u \in H^2(U)$. Chương 4 chứng minh điều này cho $-\Delta u = f \in L^2(U)$ trong các đa giác lồi, và cho thấy điều này sai tại một đỉnh có góc lớn hơn $\pi$. Với các hệ số gián đoạn, nói chung nó cũng sai. Nếu lưới đi theo các bước nhảy và $u$ thuộc $H^2$ trên mỗi phần, cấp $h$ vẫn được giữ, vì chứng minh của phần 2 dùng được trên từng tam giác.

## Một chương trình

Trên một lưới đều của hình vuông đơn vị với $m$ bước theo mỗi hướng, mỗi hình vuông nhỏ được cắt bởi một đường chéo. Chương trình lưu một lưới dưới dạng một danh sách đỉnh và một danh sách tam giác, nên nó dùng được cho mọi đa giác.

::: algorithm alg:ewk-fem (Phần tử hữu hạn tuyến tính)
Đầu vào: một phép tam giác phân, và một hàm $f$. Đầu ra: các giá trị tại các đỉnh của nghiệm xấp xỉ của $-\Delta u = f$ với $u = 0$ trên $\partial U$. Với mỗi tam giác, tính diện tích và gradient của ba hàm cơ sở của nó. Tích của ma trận trong @eq:ewk-system với một vectơ là một tổng trên các tam giác, nên ma trận không bao giờ được lưu. Tính các tích phân $\int f \varphi_i$ bằng các giá trị tại trung điểm của các cạnh. Giải hệ bằng phương pháp gradient liên hợp.
:::

```go file=examples/N11/fem/fem.go region=element
// Element returns the area of a triangle and the gradients of the three linear
// functions that are 1 at one vertex and 0 at the other two.
func (m Mesh) Element(t [3]int) (float64, [3][2]float64) {
    var g [3][2]float64
    p, q, r := m.P[t[0]], m.P[t[1]], m.P[t[2]]
    det := (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
    for i := range g {
        q, r := m.P[t[(i+1)%3]], m.P[t[(i+2)%3]]
        g[i] = [2]float64{(q[1] - r[1]) / det, (r[0] - q[0]) / det}
    }
    return math.Abs(det) / 2, g
}

// Apply returns the vector of the numbers D(u, v), where v runs through the
// basis functions. At the fixed vertices it returns 0.
func (m Mesh) Apply(u []float64) []float64 {
    w := make([]float64, len(u))
    for _, t := range m.T {
        area, g := m.Element(t)
        var s [2]float64 // the gradient of u on this triangle
        for i := range t {
            s[0] += u[t[i]] * g[i][0]
            s[1] += u[t[i]] * g[i][1]
        }
        for i := range t {
            if !m.Fixed[t[i]] {
                w[t[i]] += area * (s[0]*g[i][0] + s[1]*g[i][1])
            }
        }
    }
    return w
}
```

```go file=examples/N11/fem/fem.go region=solve
// Solve returns the values at the vertices of the solution of -Laplace u = f by
// the method of conjugate gradients.
func (m Mesh) Solve(f func(x, y float64) float64) []float64 {
    r := m.Load(f)
    u, d := make([]float64, len(r)), append([]float64{}, r...)
    rr := dot(r, r)
    for stop := 1e-24 * rr; rr > stop; {
        w := m.Apply(d)
        alpha := rr / dot(d, w)
        for i := range u {
            u[i] += alpha * d[i]
            r[i] -= alpha * w[i]
        }
        old := rr
        rr = dot(r, r)
        for i := range d {
            d[i] = r[i] + rr/old*d[i]
        }
    }
    return u
}
```

::: example ex:ewk-square (Hình vuông đơn vị với $f = 1$)
Với $-\Delta u = 1$ trong hình vuông đơn vị và $u = 0$ trên biên, một chuỗi sin kép cho $u(\frac12, \frac12) = 0.07367$ và $\lVert \nabla u \rVert^2 = \int_U u \, dx = 0.035144$. Sai số trực giao với $V_\mathcal{T}$, nên $\lVert \nabla (u - u_\mathcal{T}) \rVert^2 = \lVert \nabla u \rVert^2 - \lVert \nabla u_\mathcal{T} \rVert^2$. Chương trình cho:

| $m$ | giá trị tại tâm | sai số $\lVert \nabla (u - u_\mathcal{T}) \rVert$ | thương |
| --- | --- | --- | --- |
| $4$ | $0.07031$ | $0.0796$ | |
| $8$ | $0.07278$ | $0.0415$ | $1.92$ |
| $16$ | $0.07345$ | $0.0210$ | $1.97$ |
| $32$ | $0.07361$ | $0.0105$ | $1.99$ |
| $64$ | $0.07366$ | $0.0053$ | $2.00$ |

Sai số trong chuẩn năng lượng giảm một nửa cùng với $h$, phù hợp với phần 2 của @thm:ewk-fem. Giá trị tại tâm tốt hơn: sai số của nó giảm khoảng $4$ lần sau mỗi bước. Chương 4 giải thích cấp hai trong $L^2$.
:::

::: pitfall pit:ewk-thin-triangles (Các tam giác mảnh)
Hằng số trong @eq:ewk-interpolation chứa $\sin^{-2} \theta_0$. Nếu một chương trình cứ chia đi chia lại các tam giác bằng các đường qua cùng một đỉnh, các góc tiến tới $0$, và một $h$ nhỏ hơn không nhất thiết cho một cận nhỏ hơn. Hãy làm mịn lưới bằng cách nối trung điểm của các cạnh: khi đó mỗi tam giác được chia thành bốn tam giác có cùng các góc.
:::

::: check chk:ewk-fem
1. Khi số chiều là $1$, cho $V$ là không gian các hàm tuyến tính từng khúc trên một lưới của $(0, 1)$, bằng $0$ ở hai đầu. Hãy chứng tỏ rằng với $-u'' = f$, nghiệm Galerkin trùng với $u$ tại mọi điểm lưới.
2. Với lưới đều của hình vuông đơn vị, hãy tính hàng của ma trận của $-\Delta$ ứng với một đỉnh trong.
3. Vì sao $\lVert \nabla u_\mathcal{T} \rVert \le \lVert \nabla u \rVert$ khi $a = D$?
:::
