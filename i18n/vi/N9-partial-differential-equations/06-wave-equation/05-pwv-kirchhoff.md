---
title: "Công thức Kirchhoff"
source: content/N9-partial-differential-equations/06-wave-equation/05-pwv-kirchhoff.md
source_hash: "cdd42300"
translator: agent
reviewed_by: ""
---

## Công thức

Cho $n = 3$ và $c = 1$. Theo @cor:pwv-string, hàm $v = rM_u$ chuyển động như một dây với dữ kiện $rM_g$ và $rM_h$. Công thức d'Alembert cho $v$, và $v_r(0, t)$ chính là $u(x, t)$. Điều này cho ta biết $u$ phải là gì. Định lý nói rằng kết quả là một nghiệm. N8 phát biểu công thức này (@eq:fpde-kirchhoff) và chỉ chứng minh nó cho các hàm Schwartz, trong một bài tập.

::: theorem thm:pwv-kirchhoff (Công thức Kirchhoff) {lean="none: Mathlib has no spherical means and no surface integrals on spheres in R^3 with derivatives in the radius"}
Cho $g \in C^3(\mathbb{R}^3)$ và $h \in C^2(\mathbb{R}^3)$. Với $x \in \mathbb{R}^3$ và $t \ge 0$, đặt
$$ u(x, t) = \frac{\partial}{\partial t} \big( t \, M_g(x, t) \big) + t \, M_h(x, t) . $$ {#eq:pwv-kirchhoff}

1. Hàm $u$ thuộc lớp $C^2$ trên $\mathbb{R}^3 \times [0, \infty)$, và là nghiệm của $u_{tt} = \Delta u$ với $u(x, 0) = g(x)$ và $u_t(x, 0) = h(x)$.
2. Cho $T > 0$. Trên $\mathbb{R}^3 \times [0, T]$ không có nghiệm lớp $C^2$ nào khác với cùng dữ kiện này.
3. Khi $t > 0$
$$ u(x, t) = \frac{1}{4\pi t^2} \int_{\partial B(x, t)} \Big( g(y) + \nabla g(y) \cdot (y - x) + t \, h(y) \Big) \, dS(y) . $$ {#eq:pwv-kirchhoff-surface}
:::

Công thức dưới hai dạng này là **công thức Kirchhoff**.

::: proof
Kế hoạch như sau: ta chứng minh $tM_h$ là nghiệm của phương trình, rồi $\partial_t(tM_g)$ cũng vậy, sau đó kiểm tra hai giá trị ban đầu. Tính duy nhất là công thức d'Alembert cho hàm $rM$.

*Bước 1: hàm $tM_w$.* Cho $w \in C^k(\mathbb{R}^3)$ với $k \ge 2$ và $N_w(x, t) = tM_w(x, t)$. Theo @prop:pwv-epd, hàm này thuộc lớp $C^k$ trên $\mathbb{R}^3 \times \mathbb{R}$. Với $M = M_w$ và @eq:pwv-darboux cho $n = 3$,
$$ \partial_t^2 N_w = 2M_t + tM_{tt} = t \Big( M_{tt} + \frac2t M_t \Big) = t \, \Delta_x M = \Delta_x N_w \qquad (t \ne 0) . $$
Hai đầu của dãy đẳng thức liên tục theo $t$, nên phương trình cũng đúng tại $t = 0$, nơi cả hai đầu bằng $0$. Vậy $N_h$ thuộc lớp $C^2$ và là nghiệm của phương trình.

*Bước 2: hàm $\partial_t N_g$.* Vì $g \in C^3$, hàm $N_g$ thuộc lớp $C^3$ và $\partial_t N_g$ thuộc lớp $C^2$. Ta có thể đổi thứ tự các đạo hàm đến cấp $3$, nên $\partial_t^2 (\partial_t N_g) = \partial_t \Delta N_g = \Delta (\partial_t N_g)$. Do đó $u = \partial_t N_g + N_h$ thuộc lớp $C^2$ và là nghiệm của phương trình.

*Bước 3: các giá trị ban đầu.* Với $w = g$ và $w = h$ ta có $\partial_t N_w = M_w + t \, \partial_t M_w$, và biểu thức này bằng $w(x)$ tại $t = 0$. Ngoài ra $N_w(x, 0) = 0$, và theo Bước 1 thì $\partial_t^2 N_w(x, 0) = 0$. Do đó
$$ \begin{aligned} u(x, 0) &= \partial_t N_g(x, 0) + N_h(x, 0) = g(x) + 0 , \\ u_t(x, 0) &= \partial_t^2 N_g(x, 0) + \partial_t N_h(x, 0) = 0 + h(x) . \end{aligned} $$

*Bước 4: tính duy nhất.* Gọi $w$ là hiệu của hai nghiệm, và cố định $x$. Theo @cor:pwv-string, hàm $v(r, t) = rM_w(x, r, t)$ thuộc lớp $C^2$ trên $\mathbb{R} \times [0, T]$ và là nghiệm của $v_{tt} = v_{rr}$ với dữ kiện $0$. Theo phần 2 của @thm:pwv-dalembert, $v = 0$. Vậy $w(x, t) = v_r(0, t) = 0$.

*Bước 5: tích phân mặt.* Ta có $M_g(x, t) = \frac{1}{4\pi} \int_{S^2} g(x + tz) \, d\sigma(z)$, và ta có thể lấy đạo hàm dưới dấu tích phân. Vậy $\partial_t (tM_g)$ là trung bình trên $S^2$ của $g(x + tz) + t \nabla g(x + tz) \cdot z$. Đặt $y = x + tz$. Khi đó $tz = y - x$ và $dS(y) = t^2 \, d\sigma(z)$.
:::

Một lần nữa ta không cần điều kiện nào về sự tăng của $u$. Lý do nằm ở Bước 4. Giá trị $v(r, t)$ với $r$ nhỏ chỉ dùng dữ kiện $v(s, 0)$ với $|s| \le r + t$, nên giá trị $w(x, t)$ chỉ dùng dữ kiện trong hình cầu $\bar B(x, t)$. Những gì $w$ làm ở xa không kịp tới $x$. Với phương trình truyền nhiệt, có tốc độ lan truyền vô hạn, Chương 5 đã cần một điều kiện như vậy.

Với tốc độ $c$, @eq:pwv-scale cho
$$ u(x, t) = \frac{\partial}{\partial t} \big( t \, M_g(x, ct) \big) + t \, M_h(x, ct) . $$ {#eq:pwv-kirchhoff-speed}

Dữ kiện ở đây phải có nhiều hơn một đạo hàm so với trong định lý d'Alembert, vì công thức chứa $\nabla g$. @sec:pwv-focus chỉ ra rằng không thể bỏ các đạo hàm cấp ba của $g$ khỏi giả thiết. Với @eq:pwv-kirchhoff-surface, ta cũng thấy $u$ phụ thuộc vào dữ kiện ra sao:
$$ |u(x, t)| \le \sup |g| + t \sup |\nabla g| + t \sup |h| . $$ {#eq:pwv-kirchhoff-bound}

::: example ex:pwv-plane-wave (Sóng phẳng)
Cho $e \in \mathbb{R}^3$ là một vectơ đơn vị và $F \in C^3(\mathbb{R})$. Hàm $u = F(x \cdot e - t)$ là hằng trên các mặt phẳng trực giao với $e$ và di chuyển theo hướng $e$. Ta có $u_{tt} = F''$ và $\Delta u = |e|^2 F''$, nên đây là nghiệm ứng với $g(x) = F(x \cdot e)$ và $h(x) = -F'(x \cdot e)$. Theo tính duy nhất, công thức phải cho đúng hàm này. Với $F = \cos$ và $x = 0$, công thức nói rằng trung bình của $\cos(tz_1) - tz_1 \sin(tz_1) + t \sin(tz_1)$ trên mặt cầu bằng $\cos t$. Số hạng cuối lẻ theo $z_1$ và có trung bình $0$. Các số hạng còn lại có trung bình $\frac{d}{dt} \big( t \cdot \frac{\sin t}{t} \big) = \cos t$.
:::

## Âm thanh từ một hình cầu

::: example ex:pwv-sound (Âm thanh từ hình cầu đơn vị)
Cho $g = 0$, và cho $h = 1$ trên hình cầu đơn vị $B(0, 1)$ và $h = 0$ ở những chỗ khác. Đây không phải là một hàm lớp $C^2$, nên trước hết ta nói rõ công thức có nghĩa gì. Với $t > 0$, đặt $u(x, t) = tM_h(x, t)$. Lấy $h_k \in C^2(\mathbb{R}^3)$ với $0 \le h_k \le 1$ và $h_k(y) \to h(y)$ khi $|y| \ne 1$. Nếu $\partial B(x, t)$ không phải chính là mặt cầu đơn vị thì nó cắt mặt cầu đơn vị theo nhiều nhất một đường tròn, có diện tích $0$. Theo định lý hội tụ bị trội, $tM_{h_k}(x, t) \to tM_h(x, t)$. Vậy $u$ là giới hạn của các nghiệm ứng với $h_k$ tại mọi điểm trừ $x = 0$, $t = 1$.

Bây giờ $u(x, t)$ bằng $t$ nhân với tỉ lệ của mặt cầu $\partial B(x, t)$ nằm trong hình cầu đơn vị. Cho $d = |x| > 0$, và gọi $\theta$ là góc tại $x$ giữa $y - x$ và $-x$ (@fig:pwv-kirchhoff). Khi đó $|y|^2 = d^2 + t^2 - 2dt \cos\theta$, và $|y| < 1$ nghĩa là $\cos \theta > \frac{d^2 + t^2 - 1}{2dt}$. Phần của một mặt cầu có $\cos \theta > \kappa$ chiếm tỉ lệ $\frac{1 - \kappa}{2}$ của diện tích, với $|\kappa| \le 1$. Do đó
$$ u(x, t) = \frac t2 \Big( 1 - \frac{d^2 + t^2 - 1}{2dt} \Big) = \frac{1 - (d - t)^2}{4d} \qquad \text{nếu } |d - t| \le 1 \le d + t . $$ {#eq:pwv-sound}
Khi $d > 1$, giá trị bằng $0$ tại mọi thời điểm khác. Ở khoảng cách $d = 5$, âm thanh bắt đầu tại $t = 4$ và kết thúc tại $t = 6$. Tại $t = 5$, nó đạt giá trị lớn nhất $u = \frac{1}{20} = 0.05$.
:::

::: figure fig:pwv-kirchhoff {fig=n9-pwv-kirchhoff width=0.8}
Một lát cắt qua điểm $x$ ở khoảng cách $5$ từ tâm của hình cầu đơn vị. Phần của mặt cầu $\partial B(x, 5)$ nằm trong hình cầu chiếm tỉ lệ $\frac{1 - 0.98}{2} = 0.01$ của diện tích. Vậy $u(x, 5) = 5 \cdot 0.01 = 0.05$.
:::

## Công thức Kirchhoff bằng cầu phương

Với dữ kiện tổng quát, ta tính trung bình trên mặt cầu bằng một công thức tích: các điểm Gauss theo độ cao $z_3$, và các bước bằng nhau theo góc quanh trục thứ ba.

::: algorithm alg:pwv-kirchhoff (Công thức Kirchhoff trên máy tính)
Đầu vào: $g$, $\nabla g$, $h$, một điểm $x$, một thời điểm $t > 0$ và một số $m$. Đầu ra: một giá trị xấp xỉ của $u(x, t)$ với $c = 1$.

1. Lấy các nút $a_1, \dots, a_m$ và các trọng số $w_1, \dots, w_m$ của công thức Gauss-Legendre trên $[-1, 1]$, với $\sum_i w_i = 2$.
2. Với $1 \le i \le m$ và $0 \le j < 2m$, đặt $z = \big( \sqrt{1 - a_i^2} \cos \frac{j\pi}{m}, \, \sqrt{1 - a_i^2} \sin \frac{j\pi}{m}, \, a_i \big)$ và $y = x + tz$.
3. Trả về tổng của $\frac{w_i}{4m} \big( g(y) + t \nabla g(y) \cdot z + t \, h(y) \big)$ trên mọi $i$ và $j$.
:::

Trong chương trình, hàm `laplace.Mean` của Chương 3 thực hiện hai bước đầu.

```go file=examples/N9/wave/wave.go region=kirchhoff
// Kirchhoff returns u(x, t) in R^3 for the data g and h, with the gradient
// of g, by a rule with m heights and 2m angles.
func Kirchhoff(g func(Point) float64, grad func(Point) Point,
    h func(Point) float64, x Point, t float64, m int) float64 {
    return laplace.Mean(func(y Point) float64 {
        d := grad(y)
        s := g(y) + t*h(y)
        for i := range y {
            s += d[i] * (y[i] - x[i])
        }
        return s
    }, x, t, m)
}
```

Với sóng phẳng $\cos(x \cdot e - t)$, trong đó $e = \frac13 (1, 2, 2)$, tại $x = (0.3, -0.2, 0.5)$ và $t = 2$, công thức với $m = 12$ có sai số dưới $10^{-9}$. Với âm thanh của @ex:pwv-sound, hàm dưới dấu tích phân có bước nhảy, và công thức hội tụ chậm. Tại $x = (0, 0, 5)$ và $t = 5$, công thức với $m = 400$ cho $0.0489$ thay vì $0.05$.

::: check chk:pwv-kirchhoff
1. Dùng @eq:pwv-kirchhoff với $g = 0$ và $h(x) = |x|^2$. Hãy kiểm tra phương trình và dữ kiện.
2. Trong Bước 3 của chứng minh, vì sao $\partial_t^2 N_g = 0$ tại $t = 0$?
3. Trong @ex:pwv-sound, hãy tìm $u(0, t)$ khi $t \ne 1$. Hàm $u$ không liên tục tại đâu?
:::
