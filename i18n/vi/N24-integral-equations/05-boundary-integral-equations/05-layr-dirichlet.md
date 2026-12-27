---
title: "Bài toán Dirichlet"
source: content/N24-integral-equations/05-boundary-integral-equations/05-layr-dirichlet.md
source_hash: "b4ea0350"
translator: agent
reviewed_by: ""
---

Cho $f \in C(\Gamma)$. Bài toán Dirichlet trong $\Omega$ là tìm một hàm liên tục trên $\Omega \cup \Gamma$, điều hòa trong $\Omega$ và bằng $f$ trên $\Gamma$ (@def:harm-dirichlet-problem). Ta thử $u = D\varphi$. Theo @thm:layr-double-jump, $u$ giải bài toán khi và chỉ khi
$$ \big( K - \tfrac12 \big) \varphi = f \qquad \text{trên } \Gamma . $$ {#eq:layr-dirichlet}
Đây là một **phương trình tích phân biên**: hàm ẩn xác định trên biên, và một phương trình trên biên thay cho một phương trình vi phân trong miền. Với elip, đó là @eq:layr-opening-equation. Sau khi nhân với $-2$, phương trình có dạng $\varphi - 2K\varphi = -2f$ của Chương 2, với $\lambda = 2$.

Nhân liên tục, nên ta dùng được định lý luân phiên Fredholm. Ta phải chỉ ra rằng phương trình với $f = 0$ chỉ có nghiệm 0. Với chính $K$, việc này không đơn giản. Với toán tử chuyển vị $K'$ thì việc này đơn giản, vì $K'$ gắn với đạo hàm theo pháp tuyến của một thế vị lớp đơn, và ở đó ta có đồng nhất thức Green.

::: theorem thm:layr-dirichlet (Bài toán Dirichlet) {lean="none: thư viện không có thế vị của các lớp và không có phương trình tích phân trên một đường cong"}
Với mỗi $f \in C(\Gamma)$, phương trình $(K - \frac12)\varphi = f$ có đúng một nghiệm $\varphi \in C(\Gamma)$, và $\lVert \varphi \rVert \le A \lVert f \rVert$ theo chuẩn cực đại, với một số $A$ chỉ phụ thuộc vào $\Gamma$. Hàm
$$ u = D\varphi \text{ trong } \Omega , \qquad u = f \text{ trên } \Gamma $$
là nghiệm duy nhất, liên tục trên $\Omega \cup \Gamma$, của bài toán Dirichlet với dữ kiện $f$.
:::

::: proof
Kế hoạch gồm bốn bước.

1. Mỗi nghiệm $\psi$ của $(K' - \frac12)\psi = 0$ có tổng điện tích bằng 0, nên $v = S_0\psi$ tiến tới 0 ở vô cực.
2. Đạo hàm theo pháp tuyến từ phía ngoài của $v$ bằng 0. Theo đồng nhất thức Green, $v = 0$ trong $\Omega'$, và do đó $v = 0$ trên $\Gamma$.
3. Khi đó $v = 0$ trong $\Omega$. Cả hai đạo hàm theo pháp tuyến bằng 0, nên hiệu $\psi$ của chúng bằng 0.
4. Định lý luân phiên Fredholm đưa ta từ $K'$ sang $K$.

*Bước 1.* Cho $\psi \in C(\Gamma)$ và $K'\psi = \frac12 \psi$. Ta lấy tích phân trên $\Gamma$ và dùng @eq:layr-adjoint-charge. Ta được $-\frac12 \int_\Gamma \psi \, ds = \frac12 \int_\Gamma \psi \, ds$, nên $\int_\Gamma \psi \, ds = 0$.

*Bước 2.* Theo @eq:layr-single-jump, $\partial_n^{\mathrm{ex}} v = K'\psi - \frac12 \psi = 0$. Theo @eq:layr-single-infinity và bước 1, $v$ thỏa mãn các giả thiết của phần 2 trong @lem:layr-parallel. Vậy $\int_{\Omega'} |\nabla v|^2 \, dx = 0$. Vì $\Omega'$ liên thông, $v$ là hằng số trong $\Omega'$, và hằng số ấy bằng 0, là giới hạn ở vô cực. Hàm $v$ liên tục trong mặt phẳng, nên $v = 0$ trên $\Gamma$.

*Bước 3.* Trong $\Omega$, hàm $v$ điều hòa với các giá trị biên bằng 0. Theo @cor:harm-uniqueness, $v = 0$ trong $\Omega$. Vậy ta cũng có $\partial_n^{\mathrm{in}} v = 0$, và $\psi = \partial_n^{\mathrm{in}} v - \partial_n^{\mathrm{ex}} v = 0$.

*Bước 4.* Ta dùng @thm:fdet-alternative cho nhân $2k$ trên $\Gamma$. Ta đã chỉ ra rằng $\psi = 2K'\psi$ chỉ có nghiệm 0. Theo phần 1 của định lý ấy, $\varphi = 2K\varphi$ chỉ có nghiệm 0, và theo phần 3, phương trình $\varphi - 2K\varphi = -2f$ có đúng một nghiệm với mỗi $f$, trong đó toán tử nghịch đảo bị chặn.

Theo @thm:layr-double-jump, hàm $u$ liên tục trên $\Omega \cup \Gamma$, và hàm này điều hòa trong $\Omega$. Bài toán Dirichlet không có nghiệm nào khác, theo @cor:harm-uniqueness.
:::

Định lý này là một định lý tồn tại cho một lớp rộng các miền, và cũng là một phương pháp tính. Ta không cần đạo hàm nào của $f$. Chứng minh dùng miền ngoài, mặc dù bài toán ở miền trong: tập liên thông $\Omega'$ cùng với điều kiện ở vô cực cho ta bước 2. Nếu $\Omega$ có một lỗ, thì phần bù không liên thông, chứng minh dừng lại ở bước ấy, và $K - \frac12$ quả thật có hạt nhân khác $0$ (@exr:layr-hole).

::: algorithm alg:layr-dirichlet (Bài toán Dirichlet với $N$ nút)
**Đầu vào:** một đường cong $\gamma$ cùng với $\gamma'$ và $\gamma''$, một hàm $f$ trên $\Gamma$, một điểm $x \in \Omega$ và một số nguyên $N$ đủ lớn (Chương 12).

**Đầu ra:** một giá trị xấp xỉ của $u(x)$.

1. Đặt $t_j = \frac{2\pi j}{N}$ với $0 \le j < N$. Tính các điểm $y_j = \gamma(t_j)$, các pháp tuyến, các độ cong $\kappa_j$ và các trọng số $w_j = \frac{2\pi}{N} |\gamma'(t_j)|$.
2. Lập ma trận có các phần tử $a_{ij} = k(y_i, y_j) \, w_j - \frac12 \delta_{ij}$, trong đó $k(y_i, y_i) = - \frac{\kappa_i}{4\pi}$.
3. Giải $\sum_j a_{ij} \varphi_j = f(y_i)$.
4. Trả về $\sum_j \frac{(x - y_j) \cdot n(y_j)}{2\pi |x - y_j|^2} \, \varphi_j w_j$.
:::

Chương trình Go `examples/N24/layers` làm việc này cho mỗi đường cong lớp $C^2$. Hàm thứ nhất là nhân, hàm thứ ba là các bước 2 và 3, và hàm cuối cùng là bước 4.

```go file=examples/N24/layers/layers.go region=nystrom
// Kernel returns the kernel of K for the nodes i and j: the derivative of
// Phi(x - y) along the normal at y, and its limit for i = j.
func (q Nodes) Kernel(i, j int) float64 {
    if i == j {
        return -q.Kappa[i] / (4 * math.Pi)
    }
    return q.dipole(q.X[i], q.Y[i], j)
}

// dipole returns (x - y).n(y)/(2 pi |x - y|^2) for the node y with index j.
func (q Nodes) dipole(x, y float64, j int) float64 {
    dx, dy := x-q.X[j], y-q.Y[j]
    return (dx*q.NX[j] + dy*q.NY[j]) / (2 * math.Pi * (dx*dx + dy*dy))
}

// Dirichlet solves (K - 1/2) phi = f at the nodes.
func (q Nodes) Dirichlet(f []float64) []float64 {
    a := make([][]float64, len(f))
    for i := range a {
        a[i] = make([]float64, len(f))
        for j := range a[i] {
            a[i][j] = q.Kernel(i, j) * q.W[j]
        }
        a[i][i] -= 0.5
    }
    return Solve(a, f)
}

// Double returns the double layer potential of phi at a point off the curve.
func (q Nodes) Double(phi []float64, x, y float64) float64 {
    u := 0.0
    for j := range phi {
        u += q.dipole(x, y, j) * phi[j] * q.W[j]
    }
    return u
}
```

Chương 12 chứng minh rằng các xấp xỉ hội tụ, và cho biết tốc độ hội tụ. Với một elip, nhân và $f$ là các hàm giải tích có chu kỳ $2\pi$, và sai số giảm như $e^{-cN}$, như bảng trong @sec:layr-opening cho thấy đối với điểm thứ nhất.

::: example ex:layr-disc-poisson (Tìm lại công thức Poisson)
Cho $\Gamma$ là đường tròn bán kính $r$ quanh 0. Theo @ex:layr-disc-kernel, phương trình là $- \frac12 \bar\varphi - \frac12 \varphi = f$, trong đó $\bar\varphi$ là trung bình của $\varphi$. Lấy trung bình hai vế, ta được $\bar\varphi = - \bar f$, và do đó $\varphi = -2f + \bar f$. Với $|x| < r$, tích phân của nhân bằng $-1$, nên
$$ D\varphi(x) = - 2 \int_\Gamma \frac{x \cdot y - r^2}{2\pi r \, |x - y|^2} \, f(y) \, ds(y) - \bar f = \int_\Gamma \frac{2r^2 - 2 x \cdot y - |x - y|^2}{2\pi r \, |x - y|^2} \, f(y) \, ds(y) . $$
Vì $|x - y|^2 = |x|^2 - 2x \cdot y + r^2$, biểu thức này là
$$ u(x) = \int_\Gamma \frac{r^2 - |x|^2}{2\pi r \, |x - y|^2} \, f(y) \, ds(y) , $$ {#eq:layr-poisson}
tức là công thức Poisson (@thm:harm-poisson-formula, sau một phép co giãn đưa bán kính về 1).
:::

::: example ex:layr-ellipse-density (Mật độ của ví dụ mở đầu)
Với $f = e^{x_1} \cos x_2$ trên elip có các bán trục 2 và 1, chương trình với 64 nút cho mật độ tại ba điểm.

| điểm | $f$ | $\varphi$ |
| --- | --- | --- |
| $(2, 0)$ | 7.3891 | $-11.0749$ |
| $(0, 1)$ | .5403 | .5096 |
| $(-2, 0)$ | .1353 | .4814 |

Mật độ không phải là hàm $f$ và không có ý nghĩa trực tiếp. Chẳng hạn, $\varphi$ dương tại $(0, 1)$, mặc dù $f = 1$ có mật độ $-1$. Mọi giá trị của $f$ đều tham gia vào mỗi giá trị của $\varphi$. Với $\varphi$ này, chương trình tìm được $u(.5, .3) = 1.5750835903$, và giá trị chính xác là $e^{.5} \cos .3 = 1.5750835903$.
:::

::: check chk:layr-dirichlet
1. Tìm $\varphi$ và $u$ ứng với hàm hằng $f = c$ trên một đường cong $\Gamma$ bất kỳ.
2. Cho $\Gamma$ là đường tròn đơn vị và $f = \cos 2\theta$. Tìm $\varphi$ từ @ex:layr-disc-poisson.
3. Hàm $f$ nhận giá trị thực. Vì sao $\varphi$ cũng nhận giá trị thực?
:::
