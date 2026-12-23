---
title: "Tính toán"
source: content/G8-riemannian-geometry/12-bochner-method/08-boch-computing.md
source_hash: "4b782713"
translator: agent
reviewed_by: ""
---

## Các trị riêng trên một mặt cầu tròn xoay

Cho $S$ là một mặt cầu với mêtric $W(s)^2 ds^2 + A(s)^2 d\theta^2$, trong đó $A = 0$ tại hai cực và chỉ tại đó. Ta dùng biến $t$ với $dt = \frac{W}{A} \, ds$. Nó chạy từ $-\infty$ đến $\infty$, và mêtric là $A^2(dt^2 + d\theta^2)$. Với $f = u(t) \cos m\theta$, trong đó $m = 0, 1, 2, \dots$, ta có
$$ \Delta f = \frac{1}{A^2} (u'' - m^2 u) \cos m\theta , \qquad -\Delta f = \lambda f \iff u'' = (m^2 - \lambda A^2) u . $$ {#eq:boch-shooting}
Mỗi hàm riêng là một tổng của các hàm như vậy và các hàm với $\sin m\theta$, vì các hệ số Fourier của nó theo $\theta$ thỏa mãn cùng phương trình đó. Vậy ta cần các trị riêng với mỗi *tần số* $m$. Trị riêng nhỏ nhất với một $m$ cho trước có một hàm riêng $u_m > 0$, đây là một kết quả của lý thuyết Sturm. Gọi $\lambda$ là trị riêng nhỏ nhất của $m$, và $\lambda'$ là trị riêng nhỏ nhất của $l$. Từ @eq:boch-shooting ta được $(\lambda - \lambda') \int A^2 u_m u_l \, dt = (m^2 - l^2) \int u_m u_l \, dt$. Vậy trị riêng nhỏ nhất tăng theo $m$. Với $m = 0$, nó bằng $0$. Do đó $\lambda_1$ là trị riêng thứ hai với $m = 0$ hoặc trị riêng thứ nhất với $m = 1$.

::: algorithm alg:boch-eigenvalue (Trị riêng thứ nhất bằng phương pháp bắn)
Đầu vào: các hàm $A$ và $W$, một bước $h$, một tần số $m$ và một chỉ số $j$.

1. Tính $A^2$ tại các thời điểm $0, \frac{h}{2}, h, \dots$ từ một điểm gần cực thứ nhất đến một điểm gần cực thứ hai.
2. Với một số $\lambda$, giải @eq:boch-shooting với $u = 1$ và $u' = m$ lúc bắt đầu. Đây là nghiệm bị chặn tại cực. Đếm các không điểm của nó. Sau điểm cuối, $A$ gần như bằng $0$. Vậy ở đó $u$ là hàm bậc nhất hoặc là một tổ hợp của $e^{mt}$ và $e^{-mt}$. Cộng thêm một không điểm nếu $(u' + mu)u < 0$.
3. Số các không điểm là số các trị riêng nhỏ hơn $\lambda$. Chia đôi để tìm trị riêng thứ $j$.
:::

```go file=examples/G8/bochner/eigenvalue.go region=below

// Below returns the number of eigenvalues less than lam for the frequency m.
// The slice a2 has A^2 at the times 0, h/2, h, ... and v is the derivative of u.
func Below(a2 []float64, h, m, lam float64) int {
    u, v, zeros := 1.0, m, 0
    for i := 0; i+2 < len(a2); i += 2 {
        q0, q1, q2 := m*m-lam*a2[i], m*m-lam*a2[i+1], m*m-lam*a2[i+2]
        u1, v1 := v, q0*u
        u2, v2 := v+h/2*v1, q1*(u+h/2*u1)
        u3, v3 := v+h/2*v2, q1*(u+h/2*u2)
        u4, v4 := v+h*v3, q2*(u+h*u3)
        old := u
        u += h / 6 * (u1 + 2*u2 + 2*u3 + u4)
        v += h / 6 * (v1 + 2*v2 + 2*v3 + v4)
        if (u < 0) != (old < 0) {
            zeros++
        }
    }
    if (v+m*u)*u < 0 {
        zeros++
    }
    return zeros
}
```

Trong bước 3, ta dùng một kết quả thứ hai của lý thuyết này, cũng không kèm chứng minh. Nếu $\lambda$ tăng, thì các không điểm của $u$ dời về phía cực thứ nhất. Khi $\lambda$ đi qua một trị riêng, thêm một không điểm xuất hiện từ cực thứ hai.

Với mặt cầu đơn vị và $h = 0.02$, chương trình cho $\lambda_1 = 2$ với sai số không quá $10^{-8}$. Ta lấy các ellipsoid tròn xoay với các bán trục $1, 1, c$. Theo @ex:rcur-spheroid, $K$ nằm giữa $c^2$ và $c^{-2}$, nên $nk = 2\min(c^2, c^{-2})$.

| $c$ | $m = 0$, thứ hai | $m = 1$, thứ nhất | $\lambda_1$ | $nk$ |
| --- | --- | --- | --- | --- |
| $0.5$ | $3.7407$ | $2.5751$ | $2.5751$ | $0.5$ |
| $1$ | $2$ | $2$ | $2$ | $2$ |
| $2$ | $0.7288$ | $1.5336$ | $0.7288$ | $0.5$ |

Trên ellipsoid dài, hàm riêng thứ nhất chỉ phụ thuộc vào độ cao. Trên ellipsoid dẹt có hai hàm riêng độc lập, với $m = 1$ (@fig:boch-eigenvalue). Trong ba mặt này, chỉ mặt cầu đạt cận, đúng như @thm:boch-obata khẳng định.

::: figure fig:boch-eigenvalue {fig=g8-boch-eigenvalue width=1.0}
Các hàm riêng thứ nhất trên các ellipsoid tròn xoay với $c = 0.5$, $1$ và $2$, cùng các đường mức tại $0$ (nét đậm) và tại các bội của $\frac14$ giá trị lớn nhất. Hàm này dương trên phần màu xanh. Các số là $\lambda_1$.
:::

## Một dạng điều hòa trên một mặt xuyến

Bây giờ, cho một mêtric với các hệ số $E, F, G$ trên $\mathbb{R}^2/\mathbb{Z}^2$. Ta phỏng theo @prop:boch-shortest trên một lưới.

::: algorithm alg:boch-harmonic (Dạng điều hòa của một lớp)
Đầu vào: mêtric, các số $a, b$, và một lưới gồm $N \times N$ điểm.

1. Một $1$-dạng gồm một số cho mỗi cạnh, là tích phân của dạng đó trên cạnh ấy. Một hàm có một giá trị tại mỗi nút, và $df$ là hiệu của các giá trị tại hai đầu mút. Dạng $\omega_0 = a \, dx + b \, dy$ là đóng: tổng quanh mỗi ô vuông bằng $0$.
2. Gọi $\|\omega\|^2$ là tổng trên các nút của $\sqrt{EG - F^2} \, |\omega|^2 / N^2$, trong đó $|\omega|^2$ là trung bình trên bốn cặp cạnh tại nút đó. Các thành phần của $\omega$ là các số của các cạnh nhân với $N$. Gọi $\delta$ là toán tử liên hợp của $d$ trên lưới.
3. Giải $\delta \, df = -\delta\omega_0$ bằng phương pháp gradient liên hợp, cho đến khi sai số của phương trình nhỏ hơn một dung sai cho trước. Trả về $\omega_0 + df$.
:::

```go file=examples/G8/bochner/harmonic.go region=harmonic

// Harmonic returns the harmonic form w + df in the class of the closed form w,
// and the number of steps. It solves delta(df) = -delta(w) by the method of
// conjugate gradients.
func (t Torus) Harmonic(w Form, tol float64) (Form, int) {
    f := make([]float64, len(w.P))
    r := t.Delta(w)
    for i := range r {
        r[i] = -r[i]
    }
    d, rr, steps := append([]float64{}, r...), dot(r, r), 0
    for ; math.Sqrt(rr) > tol; steps++ {
        q := t.Delta(t.D(d))
        a := rr / dot(d, q)
        for i := range f {
            f[i] += a * d[i]
            r[i] -= a * q[i]
        }
        old := rr
        rr = dot(r, r)
        for i := range d {
            d[i] = r[i] + rr/old*d[i]
        }
    }
    return t.Plus(w, 1, t.D(f)), steps
}
```

Tổng quanh mỗi ô vuông vẫn bằng $0$ với mọi $f$. Kết quả là dạng ngắn nhất trong lớp của nó trên lưới, nếu bỏ qua sai số làm tròn. Ta thử nghiệm mà không chứng minh rằng nó gần với dạng điều hòa của mêtric trơn.

Để thử nghiệm, lấy mặt xuyến có một chỗ nhô lên của @ex:hori-bump và lớp của $dx$ (@fig:boch-torus-form). Ở đó $\|dx\|^2 = 1.06471$. Dạng điều hòa $\eta$ có $\|\eta\|^2 = 1.00117$ với $N = 32$ và $1.00030$ với $N = 64$. Giá trị chính xác là $1$. Để thấy điều này, gọi $\eta'$ là dạng điều hòa trong lớp của $dy$. Phép phản xạ $x \mapsto -x$ và phép hoán đổi $x$ và $y$ là các phép đẳng cự, nên $(\eta, \eta') = 0$ và $\|\eta\| = \|\eta'\|$. Dạng $\star\eta$ điều hòa (@exr:boch-star), trực giao với $\eta$, và dài bằng $\eta$. Vậy $\star\eta = \pm\eta'$, và $\|\eta\|^2 = \int \eta \wedge \star\eta = \pm\int \eta \wedge \eta' = \pm\int dx \wedge dy = 1$.

::: figure fig:boch-torus-form {fig=g8-boch-torus-form width=0.9}
(a) Mặt xuyến có một chỗ nhô lên, vẽ như một đồ thị trên hình vuông đơn vị. (b) Các đường mức của $x$ (nét đứt) và của $x + f$, trong đó $\eta = dx + df$ là dạng điều hòa trong lớp của $dx$. Ta có $\eta(v) = 0$ với mỗi vectơ $v$ tiếp xúc với một đường. Các đường này đi vòng quanh chỗ nhô lên.
:::

Trong số chiều $2$, toán tử sao trên các $1$-dạng là một phép quay một góc $90°$. Nó không thay đổi khi ta nhân mêtric với $e^{2v}$. Vậy các $1$-dạng điều hòa chỉ phụ thuộc vào các góc. Với các số chiều khác, điều này sai.

::: check chk:boch-computing
1. Trên mặt cầu đơn vị, $A = 1/\cosh t$. Kiểm tra rằng $u = 1/\cosh t$ thỏa mãn @eq:boch-shooting với $m = 1$ và $\lambda = 2$.
2. Hàm $u$ nào ứng với $m = 0$ và $\lambda = 2$?
3. Trong @alg:boch-harmonic, với những dạng $\omega_0$ nào thì kết quả là $0$?
:::
