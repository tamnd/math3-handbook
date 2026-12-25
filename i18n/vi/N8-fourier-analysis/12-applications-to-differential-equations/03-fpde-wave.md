---
title: "Phương trình sóng"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/03-fpde-wave.md
source_hash: "1b8d7119"
translator: agent
reviewed_by: ""
---

Ta gọi là **phương trình sóng** phương trình $u_{tt} = \Delta u$ cho một hàm $u(x, t)$ với $x \in \mathbb{R}^n$ và $t \in \mathbb{R}$. Nó mô tả một sợi dây với $n = 1$, một màng với $n = 2$ và âm thanh với $n = 3$, trong các đơn vị mà tốc độ của sóng là $1$. Dữ kiện là vị trí $u = f$ và vận tốc $u_t = g$ tại $t = 0$. Tại mỗi tần số nghiệm là $\hat u(\cdot, t) = C_t \hat f + S_t \hat g$, trong đó
$$ C_t(\xi) = \cos(2\pi t |\xi|) , \qquad S_t(\xi) = \frac{\sin(2\pi t |\xi|)}{2\pi |\xi|} , \qquad S_t(0) = t . $$ {#eq:fpde-wave-factors}

## Nghiệm

Hàm $|\xi|$ không có đạo hàm tại $0$, nhưng $C_t$ và $S_t$ có đạo hàm mọi cấp. Các chuỗi lũy thừa của chúng là
$$ C_t(\xi) = \sum_{j \ge 0} \frac{(-1)^j (2\pi t)^{2j}}{(2j)!} \, |\xi|^{2j} , \qquad S_t(\xi) = \sum_{j \ge 0} \frac{(-1)^j (2\pi)^{2j} t^{2j + 1}}{(2j + 1)!} \, |\xi|^{2j} . $$
Chúng chỉ chứa các lũy thừa chẵn của $|\xi|$, và $|\xi|^2 = \xi_1^2 + \dots + \xi_n^2$ là một đa thức. Với $|\xi| \ge 1$ mỗi đạo hàm của $|\xi|$ có cấp ít nhất $1$ bị chặn. Vậy mỗi đạo hàm của $C_t$ và $S_t$ theo $\xi$ bị chặn, đều với $|t| \le T$. Do đó $C_t$ và $S_t$ là các hàm tăng ôn hòa và tác động trên $\mathcal{S}'(\mathbb{R}^n)$.

::: theorem thm:fpde-wave (Phương trình sóng) {lean="none: Mathlib has no wave equation for tempered distributions"}
Cho $f, g \in \mathcal{S}'(\mathbb{R}^n)$.

1. Có đúng một họ $u(t) \in \mathcal{S}'(\mathbb{R}^n)$, $t \in \mathbb{R}$, với $u''(t) = \Delta u(t)$, $u(0) = f$ và $u'(0) = g$, sao cho $u(t)$ và $u'(t)$ là các họ bị chặn trên mỗi khoảng $[-T, T]$. Nó được cho bởi $\hat u(t) = C_t \hat f + S_t \hat g$.
2. Nếu $f, g \in \mathcal{S}(\mathbb{R}^n)$, thì $u$ là một hàm có đạo hàm mọi cấp trên $\mathbb{R}^n \times \mathbb{R}$, $u_{tt} = \Delta u$, và $u(\cdot, t) \in \mathcal{S}(\mathbb{R}^n)$ với mỗi $t$.
:::

::: proof
Kế hoạch là chuyển $C_t$ và $S_t$ sang hàm thử, và chứng minh tính duy nhất bằng cách thử với một nghiệm đi ngược thời gian.

Sự tồn tại. Cho $\psi \in \mathcal{S}(\mathbb{R}^n)$. Theo các cận ở trên, $q_N(C_t \psi)$ và $q_N(S_t \psi)$ nhiều nhất là $C q_N(\psi)$ với $|t| \le T$. Theo công thức Taylor theo $t$, $C_t \psi$ và $S_t \psi$ có các đạo hàm đối với $t$ trong $\mathcal{S}(\mathbb{R}^n)$, đó là $-4\pi^2 |\xi|^2 S_t \psi$ và $C_t \psi$. Vậy $\hat u(t)(\psi) = \hat f(C_t \psi) + \hat g(S_t \psi)$ có đạo hàm cấp hai $\hat u(t)(-4\pi^2 |\xi|^2 \psi)$, với các giá trị $\hat f(\psi)$ và $\hat g(\psi)$ của hàm và của đạo hàm của nó tại $t = 0$. Biến đổi ngược cho $u$, với $u$ và $u'$ bị chặn trên $[-T, T]$.

Tính duy nhất. Cho $u$ là một họ như vậy bất kỳ, cố định $t$, và cho $\varphi_s = S_{t - s} \psi$. Khi đó $\varphi_s' = -C_{t - s} \psi$ và $\varphi_s'' = -4\pi^2 |\xi|^2 \varphi_s$. Theo @lem:fpde-product hàm $G(s) = \hat u'(s)(\varphi_s) - \hat u(s)(\varphi_s')$ có đạo hàm $\hat u''(s)(\varphi_s) - \hat u(s)(\varphi_s'') = \hat u(s)(-4\pi^2 |\xi|^2 \varphi_s + 4\pi^2 |\xi|^2 \varphi_s) = 0$. Tại $s = t$ ta có $\varphi_t = 0$ và $\varphi_t' = -\psi$, nên $G(t) = \hat u(t)(\psi)$. Tại $s = 0$ ta được $G(0) = \hat g(S_t \psi) + \hat f(C_t \psi)$. Vì $G(t) = G(0)$, dữ kiện xác định $\hat u(t)$.

Phần 2. Bây giờ $\hat u(\cdot, t) \in \mathcal{S}(\mathbb{R}^n)$, nên $u(\cdot, t) \in \mathcal{S}(\mathbb{R}^n)$ và $u(x, t) = \int \hat u(\xi, t) e^{2\pi i x \cdot \xi} \, d\xi$. Mọi đạo hàm theo $x$ và $t$ có thể được lấy dưới dấu tích phân (@thm:mct-parameter-derivative).
:::

## Một chiều

::: proposition prop:fpde-dalembert (Công thức d’Alembert) {lean="none: Mathlib has no d'Alembert formula for the wave equation"}
Cho $n = 1$, cho $f$ thuộc lớp $C^2$ và $g$ thuộc lớp $C^1$ trên $\mathbb{R}$. Khi đó
$$ u(x, t) = \frac{f(x + t) + f(x - t)}{2} + \frac12 \int_{x - t}^{x + t} g(y) \, dy $$ {#eq:fpde-dalembert}
thuộc lớp $C^2$, và nó là nghiệm $C^2$ duy nhất của $u_{tt} = u_{xx}$ trên $\mathbb{R}^2$ với $u(x, 0) = f(x)$ và $u_t(x, 0) = g(x)$. Với $f, g \in \mathcal{S}(\mathbb{R})$ nó là nghiệm của @thm:fpde-wave.
:::

::: proof
Hai lần lấy đạo hàm cho thấy @eq:fpde-dalembert là một nghiệm với dữ kiện này. Cho $u$ là một nghiệm $C^2$ bất kỳ, và $w = u_t + u_x$. Khi đó $w_t - w_x = u_{tt} - u_{xx} = 0$. Vậy $w$ không đổi trên các đường thẳng mà $x + t$ không đổi, và $w(x, t) = h(x + t)$ với $h = g + f'$. Trên một đường thẳng $x = a + s$, $t = s$, hàm $u$ có đạo hàm $w = h(a + 2s)$ theo $s$. Ta lấy tích phân từ $0$ đến $t$, với $a = x - t$:
$$ u(x, t) = f(x - t) + \int_0^t h(x - t + 2s) \, ds = f(x - t) + \frac12 \int_{x - t}^{x + t} \big( g(y) + f'(y) \big) \, dy . $$
Đây là @eq:fpde-dalembert. Hàm của @thm:fpde-wave cũng là một nghiệm $C^2$, nên nó là cùng hàm ấy.
:::

Các nhân tử nói cùng điều đó: $C_t(\xi) = \frac12 (e^{2\pi i t \xi} + e^{-2\pi i t \xi})$ là nửa tổng của hai phép tịnh tiến, và $S_t$ là biến đổi của $\frac12 \mathbf{1}_{[-t, t]}$ với $t > 0$. @fig:fpde-wave cho thấy hai số hạng.

::: figure fig:fpde-wave {fig=n8-fpde-wave width=0.95}
Hai phần của công thức d’Alembert tại $t = 0$ (nét mảnh), $1$ và $2.5$. Bên trái: $f = e^{-\pi x^2}$, $g = 0$. Bướu tách thành hai bướu cao bằng một nửa. Bên phải: $f = 0$, $g = e^{-\pi x^2}$. Nghiệm tăng đến gần $\frac12$ và ở lại đó giữa hai mặt sóng.
:::

Với $t > 0$ giá trị $u(x, t)$ chỉ phụ thuộc vào dữ kiện trong $[x - t, x + t]$. Vậy một tín hiệu đi với tốc độ nhiều nhất là $1$. Phương trình sóng không làm trơn: nếu $g = 0$ và $f$ có một điểm gãy, thì $u$ có hai điểm gãy tại mỗi thời điểm $t \ne 0$.

## Năng lượng

::: proposition prop:fpde-wave-energy (Năng lượng không đổi) {lean="none: Mathlib has no wave equation and no conservation of energy"}
Cho $f \in H^1(\mathbb{R}^n)$, $g \in L^2(\mathbb{R}^n)$, và cho $u$ là nghiệm của @thm:fpde-wave. Khi đó $u(t) \in H^1(\mathbb{R}^n)$ và $u'(t) \in L^2(\mathbb{R}^n)$ với mỗi $t$, và năng lượng
$$ E(t) = \frac12 \int_{\mathbb{R}^n} \big( |u'(t)|^2 + |\nabla u(t)|^2 \big) \, dx $$
không phụ thuộc vào $t$.
:::

::: proof
Cho $a(t) = 2\pi |\xi| \, \hat u(t)$, $b(t) = \hat u'(t)$ và $\alpha = 2\pi t |\xi|$. Theo @eq:fpde-wave-factors,
$$ a(t) = \cos \alpha \; a(0) + \sin \alpha \; b(0) , \qquad b(t) = -\sin \alpha \; a(0) + \cos \alpha \; b(0) . $$
Ở đây $a(0) = 2\pi|\xi| \hat f$ và $b(0) = \hat g$ nằm trong $L^2(\mathbb{R}^n)$, nên $a(t)$ và $b(t)$ cũng vậy. Ngoài ra $\hat u(t) \in L^2(\mathbb{R}^n)$, vì $|C_t| \le 1$ và $|S_t| \le |t|$. Ma trận này là một phép quay, nên $|a(t)|^2 + |b(t)|^2 = |a(0)|^2 + |b(0)|^2$ tại hầu hết mọi $\xi$. Theo định lý Plancherel $\int |\nabla u(t)|^2 = \int |a(t)|^2$ và $\int |u'(t)|^2 = \int |b(t)|^2$. Ta lấy tích phân theo $\xi$.
:::

## Ba chiều

Với $n = 3$ cho $M_t h(x)$ là trung bình của $h$ trên mặt cầu $|y - x| = t$. Nếu $f$ thuộc lớp $C^3$ và $g$ thuộc lớp $C^2$, thì với $t > 0$ nghiệm được cho bởi công thức Kirchhoff
$$ u(x, t) = \frac{\partial}{\partial t} \big( t \, M_t f(x) \big) + t \, M_t g(x) . $$ {#eq:fpde-kirchhoff}
Ở đây ta chỉ phát biểu nó [@kirchhoff1883], [@evans2010, Section 2.4.1]. @exr:fpde-kirchhoff dẫn ra nó với dữ kiện trong $\mathcal{S}(\mathbb{R}^3)$, và N9 chứng minh nó đúng như đã phát biểu bằng các trung bình trên các mặt cầu.

Cho $f$ và $g$ bằng không ở ngoài hình cầu bán kính $r$ quanh $0$. Mặt cầu bán kính $t$ quanh $x$ chỉ gặp hình cầu này nếu $t - r \le |x| \le t + r$. Vậy ở ngoài lớp vỏ này $u(x, t) = 0$ (@fig:fpde-light-cone). Đây là *mặt sóng sắc*: một người nghe tại $x$ nghe một âm thanh ngắn như một âm thanh ngắn.

::: figure fig:fpde-light-cone {fig=n8-fpde-light-cone width=0.75}
Các sóng trong $\mathbb{R}^3$ từ dữ kiện trong hình cầu bán kính $r = \frac12$, trên lát cắt $x_2 = x_3 = 0$. Nghiệm chỉ có thể khác không trong tập được tô $t - r \le |x| \le t + r$. Các đường nét đứt là $|x| = t$. Một người nghe tại $x_1 = 2$ nghe thấy sóng từ $t = 1.5$ đến $t = 2.5$.
:::

Mặt sóng không sắc trong mọi số chiều. Với $n = 1$ số hạng vận tốc của @eq:fpde-dalembert để lại giá trị $\frac12 \int g$ phía sau mặt sóng, như ở bên phải của @fig:fpde-wave. Với $n = 2$ nghiệm dùng dữ kiện trong cả hình tròn $|y - x| \le t$, và một sóng trên một màng để lại một cái đuôi. Trong mọi số chiều tốc độ nhiều nhất là $1$. Ta chỉ phát biểu các sự kiện này với $n \ge 2$, và N9 chứng minh chúng.

::: algorithm alg:fpde-wave (Phương trình sóng bằng hai thừa số)
1. đầu vào: các mẫu $f_j$ và $g_j$ trên $[-\frac L2, \frac L2)$ như trong @alg:fpde-heat, và một thời gian $t$
2. $c, d \leftarrow$ các biến đổi nhanh của $f$ và $g$
3. với mỗi $k$ cùng tần số $\xi$ của nó: $w \leftarrow 2\pi|\xi|$; $s \leftarrow \sin(wt)/w$ nếu $w > 0$, ngược lại $t$; $c_k \leftarrow \cos(wt) \, c_k + s \, d_k$
4. trả về biến đổi nhanh ngược của $c$
:::

```go file=examples/N8/pde/pde.go region=wave
c, d := Forward(f), Forward(g)
for k := range c {
    w := 2 * math.Pi * math.Abs(Freq(k, len(c), length))
    s := t
    if w > 0 {
        s = math.Sin(w*t) / w
    }
    c[k] = complex(math.Cos(w*t), 0)*c[k] + complex(s, 0)*d[k]
}
u := Backward(c)
```

Kết quả đúng chừng nào chưa có sóng nào từ một bản sao lân cận đến nơi. Một bước đạt đến mọi thời điểm $t$.

::: check chk:fpde-wave
1. Cho $n = 1$, $f = 0$, và cho $g$ là hàm chỉ thị của $[-1, 1]$. Tìm $u(0, t)$ với $t > 0$.
2. Vì sao $\sin(2\pi t|\xi|)$ khi không có mẫu số không phải là hàm tăng ôn hòa?
3. Cho $f \in L^2(\mathbb{R}^n)$ và $g = 0$. Chứng tỏ rằng $\lVert u(t) \rVert_2 \le \lVert f \rVert_2$. Có dấu bằng không?
:::
