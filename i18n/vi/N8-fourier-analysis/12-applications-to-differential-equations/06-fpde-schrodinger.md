---
title: "Phương trình Schrödinger tự do"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/06-fpde-schrodinger.md
source_hash: "3329f589"
translator: agent
reviewed_by: ""
---

Trong cơ học lượng tử một hạt tại thời điểm $t$ được mô tả bởi một hàm phức $u(\cdot, t)$. Sai khác một thừa số không đổi, $|u(x, t)|^2$ là mật độ của xác suất tìm thấy nó tại $x$. Khi không có lực, và trong các đơn vị thích hợp, nó tuân theo **phương trình Schrödinger tự do**
$$ i u_t + \Delta u = 0 . $$ {#eq:fpde-schrodinger}
Theo bảng của @sec:fpde-examples nhân tử là $h_t(\xi) = e^{-4\pi^2 i t |\xi|^2}$. Nó là thừa số của phương trình truyền nhiệt tại thời gian ảo $it$. Bây giờ $|h_t| = 1$, và $t$ có thể âm.

::: theorem thm:fpde-schrodinger (Phương trình Schrödinger tự do) {lean="none: Mathlib has no Schrödinger equation for tempered distributions"}
Cho $f \in \mathcal{S}'(\mathbb{R}^n)$.

1. Có đúng một họ $u(t) \in \mathcal{S}'(\mathbb{R}^n)$, $t \in \mathbb{R}$, bị chặn trên mỗi khoảng $[-T, T]$, với $u'(t) = i \Delta u(t)$ và $u(0) = f$. Nó là $u(t) = T_{h_t} f$.
2. Nếu $f \in \mathcal{S}(\mathbb{R}^n)$, thì $u(t) \in \mathcal{S}(\mathbb{R}^n)$, và $u$ là một nghiệm của @eq:fpde-schrodinger có đạo hàm mọi cấp trên $\mathbb{R}^n \times \mathbb{R}$.
3. Nếu $f \in H^s(\mathbb{R}^n)$, thì $\lVert u(t) \rVert_{H^s} = \lVert f \rVert_{H^s}$ với mọi $t$. Nói riêng $\lVert u(t) \rVert_2 = \lVert f \rVert_2$ với $f \in L^2(\mathbb{R}^n)$.
:::

::: proof
Mỗi đạo hàm của $h_t$ theo $\xi$ là $h_t$ nhân với một đa thức theo $t$ và $\xi$. Vậy $h_t$ là hàm tăng ôn hòa, với cùng các hằng số cho mọi $|t| \le T$, và $h_t \psi$ có đạo hàm $-4\pi^2 i |\xi|^2 h_t \psi$ trong $\mathcal{S}(\mathbb{R}^n)$ đối với $t$. Như trong chứng minh của @thm:fpde-wave điều này cho sự tồn tại và phần 2.

Với tính duy nhất cho $u$ là một họ như vậy, $\chi \in \mathcal{S}(\mathbb{R}^n)$ và $\varphi_t = h_{-t} \chi$, nên $\varphi_t' = 4\pi^2 i |\xi|^2 \varphi_t$. Theo @lem:fpde-product đạo hàm của $\hat u(t)(\varphi_t)$ là $\hat u(t)(-4\pi^2 i |\xi|^2 \varphi_t + \varphi_t') = 0$. Vậy $\hat u(t)(h_{-t} \chi) = \hat f(\chi)$, và $\chi = h_t \psi$ cho $\hat u(t)(\psi) = \hat f(h_t \psi)$.

Phần 3 đúng vì $|h_t \hat f| = |\hat f|$ trong @eq:tdis-sobolev, và $H^0 = L^2$ với cùng chuẩn.
:::

Toán tử $T_{h_{-t}}$ đảo ngược $T_{h_t}$. Phương trình truyền nhiệt không thể được đảo ngược như vậy, như @exr:fpde-backward cho thấy.

## Nhân và sự giảm

Với phương trình truyền nhiệt tại một thời gian phức $z$ có $\operatorname{Re} z > 0$ cho
$$ g_z(x) = \frac{1}{(4\pi z)^{n/2}} \, e^{-|x|^2/(4z)} , \qquad (4\pi z)^{-n/2} = |4\pi z|^{-n/2} e^{-i n \arg(z)/2} , \quad |\arg z| < \frac\pi2 . $$

::: proposition prop:fpde-dispersion (Nhân và cận tán sắc) {lean="none: Mathlib has no Schrödinger kernel and no dispersive bound"}
Cho $f \in L^1(\mathbb{R}^n)$ và $t \ne 0$. Nghiệm $u(t)$ của @thm:fpde-schrodinger là hàm
$$ u(x, t) = \frac{1}{(4\pi i t)^{n/2}} \int_{\mathbb{R}^n} e^{i|x - y|^2/(4t)} \, f(y) \, dy , \qquad \frac{1}{(4\pi i t)^{n/2}} = \frac{e^{-i\pi n \operatorname{sgn}(t)/4}}{(4\pi|t|)^{n/2}} , $$ {#eq:fpde-schrodinger-kernel}
và $|u(x, t)| \le (4\pi|t|)^{-n/2} \, \lVert f \rVert_1$ với mọi $x$.
:::

::: proof
Kế hoạch là tìm biến đổi của $g_z$ với $z$ phức, và cho $z = \varepsilon + it$ dần đến $it$.

Với $z > 0$ ta có $\hat g_z(\xi) = e^{-4\pi^2 z|\xi|^2}$ theo @eq:fpde-heat-kernel. Với $\xi$ cố định cả hai vế chỉnh hình theo $z$ với $\operatorname{Re} z > 0$, vế trái nhờ phép lấy đạo hàm dưới dấu tích phân. Vậy chúng trùng nhau ở đó (@thm:cif-identity).

Cho $z = \varepsilon + it$ với $\varepsilon > 0$. Hàm $g_z * f$ có biến đổi $e^{-4\pi^2 (\varepsilon + it)|\xi|^2} \hat f(\xi)$. Khi $\varepsilon \to 0$ biến đổi này dần đến $h_t \hat f$ tại mỗi $\xi$, và nó có độ lớn nhiều nhất là $\lVert f \rVert_1$. Vậy nó dần đến $h_t \hat f$ trong $\mathcal{S}'(\mathbb{R}^n)$ theo sự hội tụ bị trội, và $g_z * f \to u(t)$ trong $\mathcal{S}'(\mathbb{R}^n)$.

Bây giờ $|e^{-|x|^2/(4z)}| = e^{-\varepsilon|x|^2/(4|z|^2)} \le 1$, nên $|g_z| \le (4\pi|z|)^{-n/2} \le (4\pi|t|)^{-n/2}$. Khi $\varepsilon \to 0$, $\arg z \to \frac\pi2 \operatorname{sgn}(t)$. Theo sự hội tụ bị trội $(g_z * f)(x)$ dần đến vế phải của @eq:fpde-schrodinger-kernel với mỗi $x$, và mọi hàm này nhiều nhất là $(4\pi|t|)^{-n/2} \lVert f \rVert_1$. Vậy giới hạn trong $\mathcal{S}'(\mathbb{R}^n)$ cũng là hàm này.
:::

Nhân có giá trị tuyệt đối không đổi, nên nó không nằm trong $L^1(\mathbb{R}^n)$, và @thm:ftr-convolution không áp dụng được cho nó. Với $f \in L^1 \cap L^2$ tích phân $\int |u|^2$ không đổi, và $\sup |u|$ giảm như $|t|^{-n/2}$. Vậy nghiệm phải trải rộng ra. Các tần số khác nhau đi với các tốc độ khác nhau, và điều này được gọi là *sự tán sắc*.

## Một bó sóng

::: example ex:fpde-packet (Một bó sóng Gauss)
Cho $n = 1$ và $f(x) = e^{2\pi i k x} e^{-\pi x^2}$ với $k \in \mathbb{R}$, nên $\hat f(\xi) = e^{-\pi(\xi - k)^2}$. Trong biến đổi ngược của $h_t \hat f$ đặt $\xi = k + \eta$ và $w = 1 + 4\pi i t$:
$$ u(x, t) = e^{2\pi i k x - 4\pi^2 i k^2 t} \int e^{-\pi w \eta^2 + 2\pi i \eta (x - 4\pi k t)} \, d\eta = e^{2\pi i k x - 4\pi^2 i k^2 t} \, \frac{1}{\sqrt w} \, e^{-\pi(x - 4\pi k t)^2 / w} . $$
Ở đây $\sqrt w$ có phần thực dương, và ta đã dùng biến đổi của $g_z$ với $z = \frac{w}{4\pi}$. Vì $|w|^2 = 1 + 16\pi^2 t^2$ và $\operatorname{Re} \frac1w = |w|^{-2}$,
$$ |u(x, t)|^2 = \frac{1}{\sqrt{1 + 16\pi^2 t^2}} \, \exp\Big( -\frac{2\pi (x - 4\pi k t)^2}{1 + 16\pi^2 t^2} \Big) . $$
Tâm chuyển động với tốc độ $4\pi k$, và độ rộng tăng theo thừa số $\sqrt{1 + 16\pi^2 t^2}$. Diện tích dưới $|u|^2$ là $\frac{1}{\sqrt2}$ tại mọi thời điểm (@fig:fpde-schrodinger).
:::

::: figure fig:fpde-schrodinger {fig=n8-fpde-schrodinger width=0.9}
Mật độ $|u(x, t)|^2$ của bó sóng với $k = 1$ tại $t = 0$, $0.1$ và $0.25$. Các tâm là $0$, $1.257$ và $3.142$, và các chiều cao là $1$, $0.623$ và $0.303$. Đường cong nét đứt là phần thực của $u(x, 0)$.
:::

::: algorithm alg:fpde-schrodinger (Phương trình Schrödinger tự do trên một khoảng lớn)
1. đầu vào: các mẫu phức $f_j$ trên $[-\frac L2, \frac L2)$ như trong @alg:fpde-heat, và một thời gian $t$
2. $c \leftarrow$ biến đổi nhanh của $f$
3. với mỗi $k$ cùng tần số $\xi$ của nó: $c_k \leftarrow e^{-4\pi^2 i t \xi^2} c_k$
4. trả về biến đổi nhanh ngược của $c$, và so sánh chuẩn $L^2$ của nó với chuẩn của $f$
:::

```go file=examples/N8/pde/pde.go region=schrodinger
c := Forward(f)
for k := range c {
    xi := Freq(k, len(c), length)
    c[k] *= cmplx.Exp(complex(0, -4*math.Pi*math.Pi*t*xi*xi))
}
u := Backward(c)
```

Trong các thử nghiệm của chúng tôi chuẩn $\big( \frac LN \sum_j |u_j|^2 \big)^{1/2} = 2^{-1/4}$ của bó sóng giữ nguyên đến $12$ chữ số.

::: check chk:fpde-schrodinger
1. Cho $f(x) = e^{2\pi i k x}$ trên đường thẳng, một hàm trong $\mathcal{S}'(\mathbb{R})$. Tìm $u(x, t)$ và tốc độ của nó. So sánh với tốc độ của bó sóng.
2. Cho $u$ là nghiệm của @eq:fpde-schrodinger. $\overline{u(x, -t)}$ là nghiệm của phương trình nào?
3. Nghiệm với một $f \in \mathcal{S}(\mathbb{R}^n)$ nào đó, $f \ne 0$, có thể dần đến $0$ trong $L^2$ khi $t \to \infty$ không?
:::
