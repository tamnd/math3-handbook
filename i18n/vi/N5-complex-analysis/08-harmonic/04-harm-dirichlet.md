---
title: Bài toán Dirichlet trong đĩa
source: content/N5-complex-analysis/08-harmonic/04-harm-dirichlet.md
source_hash: "604a0845"
translator: agent
reviewed_by: ""
---

Tích phân Poisson của một hàm liên tục trên đường tròn là hàm điều hòa trong đĩa. Mục này chứng tỏ rằng nó nhận các giá trị cho trước trên đường tròn, nên nó giải bài toán Dirichlet.

## Sự tồn tại trong đĩa

::: theorem thm:harm-dirichlet-disc (Nghiệm của bài toán Dirichlet trong đĩa) {lean="none: Mathlib does not have the limit of the Poisson integral at the boundary; the proof is long"}
Cho $g$ liên tục trên $\mathbb{R}$ với chu kỳ $2\pi$. Đặt $u = P[g]$ trên $\mathbb{D}$ và $u(e^{i\theta}) = g(\theta)$ trên đường tròn. Khi đó $u$ điều hòa trên $\mathbb{D}$ và liên tục trên $\bar{\mathbb{D}}$. Nó là nghiệm duy nhất của bài toán Dirichlet cho $\mathbb{D}$ với các giá trị biên này.
:::

::: proof
@eq:harm-herglotz cho thấy $u$ điều hòa trên $\mathbb{D}$. Tính duy nhất là @cor:harm-uniqueness. Còn phải chứng tỏ rằng $u(z) \to g(\theta_0)$ khi $z \to e^{i\theta_0}$ từ bên trong đĩa.

Cho $\varepsilon > 0$, và đặt $M = \max |g|$. Hàm $g$ liên tục đều, nên có $\delta \in (0, \pi/2)$ với $|g(t) - g(\theta_0)| < \varepsilon$ khi $|t - \theta_0| < 2\delta$. Cho $z = re^{i\theta}$ với $|\theta - \theta_0| < \delta$. Theo phần 2 của @prop:harm-kernel-properties,
$$ u(z) - g(\theta_0) = \frac{1}{2\pi} \int_{\theta - \pi}^{\theta + \pi} P_r(\theta - t) \big( g(t) - g(\theta_0) \big) \, dt . $$
Tách tích phân. Ở nơi $|t - \theta| < \delta$ ta có $|t - \theta_0| < 2\delta$, và vì $P_r > 0$ với trung bình $1$, phần này có giá trị tuyệt đối không quá $\varepsilon$. Trên phần còn lại, $|g(t) - g(\theta_0)| \le 2M$, và phần này không quá $2M \max_{\delta \le |s| \le \pi} P_r(s)$. Theo phần 3 của @prop:harm-kernel-properties đại lượng này nhỏ hơn $\varepsilon$ khi $r$ gần $1$. Vậy $|u(z) - g(\theta_0)| < 2\varepsilon$ với mọi $z$ trong đĩa gần $e^{i\theta_0}$. Cùng với tính liên tục của $g$ trên đường tròn, điều này cho thấy $u$ liên tục tại $e^{i\theta_0}$.
:::

Chứng minh chỉ dùng ba tính chất của nhân. Một họ các hàm dương có trung bình $1$ và dồn khối lượng về $0$ là một đơn vị xấp xỉ. N8 gặp các đơn vị xấp xỉ khác trong lý thuyết chuỗi Fourier.

## Giá trị biên có bước nhảy

Tích phân $P[g]$ có nghĩa khi $g$ chỉ liên tục từng khúc, và nó vẫn điều hòa trong đĩa. Cho $g = 1$ trên $(0, \pi)$ và $g = 0$ trên $(\pi, 2\pi)$. Một phép tính (@exr:harm-step) cho
$$ P[g](re^{i\theta}) = \frac{1}{2} + \frac{1}{\pi} \arctan \frac{2r \sin\theta}{1 - r^2} . $$ {#eq:harm-step}
@fig:harm-radius cho thấy hàm này trên ba đường tròn. Tại mỗi điểm liên tục của $g$ nó tiến tới $g$. Tại hai bước nhảy nó giữ ở trung bình $1/2$ của hai giá trị một phía.

::: figure fig:harm-radius {fig=n5-harm-radius width=0.6}
Tích phân Poisson $u(re^{i\theta})$ của các giá trị biên $1$ trên nửa trên và $0$ trên nửa dưới của đường tròn, như một hàm của $\theta \in [-\pi, \pi]$, với $r = 0.5$, $0.9$ và $0.99$. Khi $r \to 1$ các đường cong tiến gần tới hàm bậc thang. Tại $\theta = 0$ và $\theta = \pm\pi$ tất cả chúng đều đi qua $1/2$.
:::

## Bức tranh chuỗi Fourier

Cho $g$ là một đa thức lượng giác $g(t) = \sum_{|n| \le N} c_n e^{int}$. Theo @eq:harm-poisson-series tích phân Poisson của nó là $\sum_{|n| \le N} c_n r^{|n|} e^{in\theta}$. Với $n \ge 0$ số hạng $r^n e^{in\theta}$ là $z^n$, và với $n < 0$ nó là $\bar z^{|n|}$. Vậy nghiệm của bài toán Dirichlet với giá trị biên $g$ là một đa thức theo $x$ và $y$. Ta tìm nó từ $g$ bằng cách thay $e^{int}$ bởi $z^n$ và $e^{-int}$ bởi $\bar z^n$.

Điều này cho một chứng minh thứ hai của @thm:harm-dirichlet-disc. Theo @cor:sw-trigonometric có các đa thức lượng giác thực $g_k$ với $g_k \to g$ đều. Cho $u_k$ là các đa thức điều hòa với $u_k = g_k$ trên đường tròn. Theo nguyên lý cực đại, $\max_{\bar{\mathbb{D}}} |u_k - u_l| = \max |g_k - g_l|$. Vậy các $u_k$ tạo thành một dãy Cauchy đều trên $\bar{\mathbb{D}}$, và giới hạn liên tục trên $\bar{\mathbb{D}}$ và bằng $g$ trên đường tròn. Bên trong đĩa, $u_k = P[g_k] \to P[g]$, nên giới hạn là $P[g]$.

## Một hàm chỉnh hình từ phần thực của nó

Hàm $H[g]$ của @eq:harm-herglotz chỉnh hình với phần thực $P[g]$. Điều này khôi phục một hàm chỉnh hình từ các giá trị của phần thực của nó trên đường tròn.

::: proposition prop:harm-schwarz-formula (Công thức Schwarz)
Cho $f$ chỉnh hình trên một tập mở chứa $\bar{\mathbb{D}}$, và cho $u = \operatorname{Re} f$. Khi đó với $z \in \mathbb{D}$
$$ f(z) = \frac{1}{2\pi} \int_0^{2\pi} \frac{e^{it} + z}{e^{it} - z} \, u(e^{it}) \, dt + i \operatorname{Im} f(0) . $$
:::

::: proof
Cả hai vế đều chỉnh hình trên $\mathbb{D}$. Theo @thm:harm-poisson-formula và @eq:harm-herglotz chúng có cùng phần thực $u$. Hiệu của chúng có phần thực bằng $0$, nên nó là một hằng số thuần ảo theo @prop:hol-modulus-constant. Tại $z = 0$ tích phân là trung bình của $u$, tức là $\operatorname{Re} f(0)$. Vậy hiệu bằng $0$ tại $z = 0$.
:::

::: lean prop:harm-schwarz-formula
:::

Ví dụ, cho $u(e^{it}) = \cos t$. Khai triển $\frac{e^{it} + z}{e^{it} - z} = 1 + 2 \sum_{n \ge 1} z^n e^{-int}$ và lấy tích phân từng số hạng với $\cos t$. Chỉ còn số hạng với $n = 1$, và tích phân bằng $z$. Vậy các hàm chỉnh hình có phần thực $\cos t$ trên đường tròn là $z + ic$ với $c$ thực.

## Tính tích phân Poisson

Hàm dưới dấu tích phân của tích phân Poisson có chu kỳ $2\pi$ theo $t$. Công thức hình thang trên $N$ điểm cách đều là công cụ thích hợp, như trong Chương 4 (@prop:cif-trapezoid-error).

::: algorithm alg:harm-poisson (Tích phân Poisson bằng công thức hình thang)
Đầu vào: các giá trị biên $g$, một điểm $z = re^{i\theta}$ với $r < 1$, và một số nút $N$.

1. Với $k = 0, \dots, N - 1$, đặt $t_k = 2\pi k/N$.
2. Trả về $\frac{1}{N} \sum_{k = 0}^{N - 1} P_r(\theta - t_k) \, g(t_k)$.
:::

Hàm Go dưới đây làm điều này.

```go file=examples/N5/poisson/poisson.go region=poisson
var s float64
for k := 0; k < n; k++ {
    t := 2 * math.Pi * float64(k) / float64(n)
    s += Kernel(r, phi-t) * g(t)
}
return s / float64(n), nil
```

Các hệ số Fourier của $t \mapsto P_r(\theta - t)$ là $r^{|n|} e^{-in\theta}$. Vậy với một đa thức lượng giác $g$ bậc $d$, sai số không quá một hằng số nhân với $r^{N - d}$, và nó giảm nhanh khi $r$ không gần $1$. Các phép thử kiểm tra $u = x$, $x^2 - y^2$ và $1 + 3x^2 y - y^3$ tại ba điểm với $N = 64$; các sai số đều dưới $10^{-11}$.

Với một bước nhảy, nhân quyết định độ chính xác. Gần $r = 1$ đỉnh của nó có độ rộng $1 - r$, và các nút phải phân giải được nó. Với hàm bậc thang của @eq:harm-step tại $z = ir$, $N = 64$ cho sai số $2 \cdot 10^{-3}$ với $r = 0.9$, nhưng cho giá trị $3.2$ thay vì $0.997$ với $r = 0.99$. Với $N = 256$ sai số tại $r = 0.99$ vẫn là $0.17$. Ta cần $N$ lớn so với $1/(1 - r)$.

## Phương pháp giảm dư trên một lưới

Một phương pháp thứ hai không dùng công thức nào và áp dụng được trên mọi miền. Phủ đĩa bằng một lưới vuông bước $h$. Theo @prop:hder-five-point, giá trị của một hàm điều hòa tại một nút gần bằng trung bình các giá trị tại bốn nút lân cận. Phương pháp giảm dư làm cho điều này chính xác, từng bước một.

::: algorithm alg:harm-relax (Phương pháp giảm dư Jacobi)
Đầu vào: các giá trị biên $g$, một lưới bước $h = 2/m$ trên hình vuông $[-1, 1]^2$, và một ngưỡng sai số.

1. Tại mỗi nút nằm ngoài đĩa mở, cố định giá trị $g$ tại điểm gần nhất của đường tròn. Tại mỗi nút bên trong, bắt đầu với $0$.
2. Thay giá trị tại mỗi nút bên trong bằng trung bình các giá trị cũ tại bốn nút lân cận của nó.
3. Lặp lại bước 2 cho đến khi thay đổi lớn nhất nhỏ hơn ngưỡng sai số.
:::

```go file=examples/N5/poisson/poisson.go region=relax
var change float64
for i := 1; i < m; i++ {
    for j := 1; j < m; j++ {
        if !g.Inside[i][j] {
            continue
        }
        v := (g.U[i-1][j] + g.U[i+1][j] + g.U[i][j-1] + g.U[i][j+1]) / 4
        change = math.Max(change, math.Abs(v-g.U[i][j]))
        next[i][j] = v
    }
}
g.U, next = next, g.U
```

Với $g(t) = \cos 2t$ nghiệm là $x^2 - y^2$. Với $m = 20$, $40$ và $80$ và ngưỡng sai số $10^{-10}$, phương pháp giảm dư cần $309$, $1141$ và $4171$ vòng quét, và các sai số lớn nhất tại các nút là $0.057$, $0.040$ và $0.020$. Sai số có cấp $h$. Nó đến từ các nút gần đường tròn, các nút này lấy giá trị biên của một điểm ở khoảng cách tới $h$. Số vòng quét tăng như $m^2$. Với đĩa, tích phân Poisson nhanh hơn và chính xác hơn; với các miền khác phương pháp giảm dư vẫn dùng được.

::: check chk:harm-dirichlet
1. Giải bài toán Dirichlet trong đĩa với các giá trị biên $\sin^2 \theta$.
2. Tìm một hàm chỉnh hình $f$ trên $\mathbb{D}$ với $\operatorname{Re} f = \cos 2\theta + \sin \theta$ trên đường tròn và $f(0) = 0$.
3. Dùng @eq:harm-step để tìm $u(0)$ và giới hạn của $u(ir)$ khi $r \to 1$.
:::
