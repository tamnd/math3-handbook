---
title: "Khi định lý Frobenius thất bại: đỗ xe"
source: content/G4-manifolds/11-frobenius/06-frb-holonomy.md
source_hash: "8d695e85"
translator: agent
reviewed_by: ""
---

Một chiếc ô tô trên một bãi đỗ phẳng có vị trí $(x, y)$, là trung điểm của trục sau, và hướng $\varphi$. Các cấu hình của nó tạo thành đa tạp $3$ chiều $\mathbb{R}^2 \times S^1$. Ta dùng một mô hình đơn giản có thể lái thẳng và có thể xoay tại chỗ, như một chiếc xe lăn hay một robot hai bánh. Lái thẳng là trường $V$, và xoay là trường $S$:
$$ V = \cos\varphi \, \frac{\partial}{\partial x} + \sin\varphi \, \frac{\partial}{\partial y} , \qquad S = \frac{\partial}{\partial \varphi} . $$ {#eq:frb-car}
Các bánh xe không trượt ngang, nên vận tốc của xe nằm trong mặt phẳng sinh bởi $V$ và $S$. Trường mặt phẳng này là hạt nhân của $\theta = \sin\varphi \, dx - \cos\varphi \, dy$. Một chiếc ô tô thật di chuyển theo các tổ hợp của $V$ và $S$ với tốc độ quay bị chặn, trong cùng trường mặt phẳng đó.

## Chuyển động ngang

Theo @eq:vff-bracket-coordinates, với $S$ hằng,
$$ [V, S] = -\frac{\partial V}{\partial \varphi} = \sin\varphi \, \frac{\partial}{\partial x} - \cos\varphi \, \frac{\partial}{\partial y} . $$ {#eq:frb-sideways}
Đây là vectơ đơn vị vuông góc với hướng của xe, chỉ sang phải. Đó là chuyển động mà các bánh xe ngăn cấm, vì $\theta([V, S]) = 1$. Vậy trường mặt phẳng này không đối hợp. Thật ra $d\theta = \cos\varphi \, d\varphi \wedge dx + \sin\varphi \, d\varphi \wedge dy$ và $\theta \wedge d\theta = -dx \wedge dy \wedge d\varphi$, nên $\theta$ là một dạng tiếp xúc.

::: proposition prop:frb-parking (Đỗ xe song song) {lean="none: thư viện này chưa phát biểu kết quả này"}
Từ $p = (x, y, \varphi)$, bốn bước lái $t$, xoay $t$, lái $-t$, xoay $-t$ kết thúc tại $p + t^2 \, [V, S](p) + O(t^3)$. Từ $p = 0$, chúng kết thúc đúng tại $\big( t(1 - \cos t), \, -t\sin t, \, 0 \big)$.
:::

::: proof
Các dòng được tính chính xác: lái trong thời gian $t$ đưa $(x, y, \varphi)$ tới $(x + t\cos\varphi, \, y + t\sin\varphi, \, \varphi)$, và xoay cộng thêm $t$ vào $\varphi$. Từ $0$, bốn bước cho
$$ (t, 0, 0) , \quad (t, 0, t) , \quad (t - t\cos t, \, -t\sin t, \, t) , \quad (t - t\cos t, \, -t\sin t, \, 0) . $$
Vì $t(1 - \cos t) = t^3/2 + O(t^5)$ và $t \sin t = t^2 + O(t^4)$, độ hở là $(0, -t^2, 0) + O(t^3) = t^2 [V, S](0) + O(t^3)$. Tại một điểm tổng quát, khẳng định thứ nhất là @prop:vff-bracket-gap.
:::

Vậy một chu trình ngắn các bước dịch xe sang ngang, một lượng bậc hai theo $t$. Đây là lý do việc đỗ xe vào một chỗ hẹp cần nhiều lần tiến lùi: mỗi chu trình nhích sang ngang một chút. @fig:frb-parking vẽ một chu trình.

::: figure fig:frb-parking {fig=g4-frb-parking width=1.0}
Đỗ xe song song với các bước của @prop:frb-parking cho $t = 0.8$. (a) Chiếc xe trong mặt phẳng lúc bắt đầu và sau mỗi bước trong bốn bước, cùng đường đi của trục sau. Nó kết thúc với hướng ban đầu, dịch sang phải $t\sin t \approx 0.57$ và về phía trước $t(1 - \cos t) \approx 0.24$. (b) Cùng đường đi đó trong không gian cấu hình với các tọa độ $(x, y, \varphi)$, với các mặt phẳng sinh bởi $V$ và $S$ tại các góc. Mũi tên nét đứt nối điểm đầu với điểm cuối.
:::

::: algorithm alg:frb-parking (Độ hở của các bước đỗ xe)
Đầu vào: một cấu hình $p = (x, y, \varphi)$ và một thời gian $t$.

1. Lần lượt áp dụng các dòng chính xác của $V$, $S$, $-V$, $-S$ trong thời gian $t$.
2. Trừ đi $p$ để được độ hở, và so sánh độ hở chia cho $t^2$ với $[V, S](p)$ của @eq:frb-sideways.

Đầu ra: độ hở, và sai số của thương, là $O(t)$.
:::

```go file=examples/G4/frobenius/frobenius.go region=parking
// Drive and Steer are the two motions of the car on R^2 x S^1 with the coordinates (x, y, phi):
// drive is V = cos phi d/dx + sin phi d/dy and steer is S = d/dphi.
func Drive(p []float64) []float64 { return []float64{math.Cos(p[2]), math.Sin(p[2]), 0} }

// Steer turns the car in place.
func Steer(p []float64) []float64 { return []float64{0, 0, 1} }

// DriveFlow and SteerFlow are the exact flows of the two fields.
func DriveFlow(p []float64, t float64) []float64 {
    return []float64{p[0] + t*math.Cos(p[2]), p[1] + t*math.Sin(p[2]), p[2]}
}

// SteerFlow turns the car by the angle t.
func SteerFlow(p []float64, t float64) []float64 { return []float64{p[0], p[1], p[2] + t} }

// Park returns the gap of the four moves drive t, steer t, drive -t, steer -t from p. By @prop:vff-bracket-gap it
// is t^2 [V, S](p) + O(t^3), and [V, S] = sin phi d/dx - cos phi d/dy is the sideways motion.
func Park(p []float64, t float64) []float64 {
    q := SteerFlow(DriveFlow(SteerFlow(DriveFlow(p, t), t), -t), -t)
    return []float64{q[0] - p[0], q[1] - p[1], q[2] - p[2]}
}

// Sideways returns [V, S](p) = (sin phi, -cos phi, 0).
func Sideways(p []float64) []float64 { return []float64{math.Sin(p[2]), -math.Cos(p[2]), 0} }
```

Tại $p = (0.3, -0.2, 0.7)$, các phép thử kiểm tra rằng sai số của thương luôn nhỏ hơn $2t$ và giảm khi $t$ giảm một nửa, từ $t = 0.1$ đến $t = 0.025$. Hướng của xe trở về chính xác. Từ $0$, độ hở khớp với công thức của @prop:frb-parking đến $10^{-15}$.

## Định lý Chow

Móc Lie đã cho chiếc xe một hướng chuyển động thứ ba, ngoài $V$ và $S$. Định lý sau nói rằng các móc có bậc đủ cao luôn cho phép một đường cong tiếp xúc với một phân bố đi tới mọi điểm.

::: theorem thm:frb-chow (Định lý Chow) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $M$ liên thông, và cho $\mathcal{D}$ là một phân bố trên $M$ sao cho tại mỗi điểm $p$, các giá trị tại $p$ của các trường trong $\mathcal{D}$ và của các móc lặp của chúng sinh ra $T_pM$. Khi đó hai điểm bất kỳ của $M$ được nối bởi một đường cong trơn từng khúc tiếp xúc với $\mathcal{D}$.
:::

Đây là **định lý Chow**, mà ta phát biểu không chứng minh [@chow1939]. Rashevsky đã chứng minh nó một cách độc lập sớm hơn một năm [@rashevsky1938]. Điều kiện này ngược với tính đối hợp, khi các móc không thêm gì và các đường cong tiếp xúc với $\mathcal{D}$ nằm trong một lá. Với chiếc xe, $V$, $S$ và $[V, S]$ sinh ra không gian tiếp xúc tại mỗi điểm, nên từ mọi cấu hình có thể đi tới mọi cấu hình khác.

Với các mặt phẳng của cấu trúc tiếp xúc của @sec:frb-plane-fields, khung $X$, $Y$ và móc $-\partial/\partial z$ sinh ra không gian tiếp xúc, nên định lý Chow cũng áp dụng được ở đó. Ở đây ta có thể thấy các đường cong. Một đường cong tiếp xúc với $\ker(dz - y \, dx)$ có $dz = y \, dx$. Vậy nó được xác định bởi bóng của nó trên mặt phẳng $(x, y)$ và độ cao ban đầu. Nếu bóng là một vòng kín, độ cao thay đổi một lượng $\oint y \, dx$, mà theo định lý Green bằng trừ diện tích bao bởi một vòng đi ngược chiều kim đồng hồ. Để lên cao $h$ từ $(0, 0, 0)$, hãy đi theo một vòng kín bất kỳ có diện tích theo chiều kim đồng hồ bằng $h$.

::: check chk:frb-holonomy
1. Tính độ hở của bốn dòng của $X$ và $Y$ của @eq:frb-contact-frame từ một điểm $(x, y, z)$.
2. Nâng đường tròn đơn vị, đi một lần ngược chiều kim đồng hồ từ $(1, 0)$, thành một đường cong tiếp xúc với $\ker(dz - y \, dx)$ xuất phát từ $(1, 0, 0)$. Nó kết thúc ở đâu?
3. Tính $[S, [V, S]]$ và $[V, [V, S]]$ cho chiếc xe.
:::
