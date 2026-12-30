---
title: Độ trễ
source: content/C23-mathematical-biology/01-single-population/07-popu-delay.md
source_hash: "1eb1041f"
translator: agent
reviewed_by: ""
---

Một con vật ăn hôm nay thì về sau mới sinh sản, và con non của nó còn lớn lên muộn hơn nữa. Vậy sự kìm hãm tăng trưởng tác động có độ trễ: sự đông đúc mà con trưởng thành chịu bây giờ phản ánh cỡ quần thể một thời gian trước. Độ trễ ảnh hưởng thế nào tới sự tiến đều đặn về $K$ của @thm:popu-carrying-capacity?

## Phương trình và lịch sử của nó

::: definition def:popu-hutchinson (Phương trình có trễ Hutchinson) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Cho $r, K, \tau > 0$. **Phương trình có trễ Hutchinson** là
$$ x'(t) = r x(t) \Big( 1 - \frac{x(t - \tau)}{K} \Big) , \qquad t \ge 0 , $$ {#eq:popu-hutchinson}
và một lịch sử $x(t) = \phi(t)$ khi $-\tau \le t \le 0$, trong đó $\phi$ liên tục, $\phi \ge 0$ và $\phi(0) > 0$. Một nghiệm là một hàm liên tục trên $[-\tau, \infty)$ bằng $\phi$ trên $[-\tau, 0]$, khả vi và thỏa @eq:popu-hutchinson trên $[0, \infty)$, với đạo hàm phải tại $0$.
:::

Phương trình mang tên Hutchinson [@hutchinson1948]. Trạng thái của nó tại thời điểm $t$ không phải là số $x(t)$, mà là cả đoạn lịch sử $x$ trên $[t - \tau, t]$.

::: proposition prop:popu-delay-bound (Sự tồn tại và một cận trên) {lean="none: Mathlib chưa có lý thuyết về phương trình có trễ"}
Phương trình @eq:popu-hutchinson có đúng một nghiệm, nghiệm đó dương trên $[0, \infty)$, và
$$ \limsup_{t \to \infty} x(t) \le K e^{r\tau} . $$
Nếu $x(t^*) = K$ với một $t^* \ge 0$, thì $x(t) \le K e^{r\tau}$ với mọi $t \ge t^*$.
:::

::: proof
Trên $[0, \tau]$, giá trị trễ $x(t - \tau) = \phi(t - \tau)$ đã biết, nên phương trình tuyến tính theo $x$. Nghiệm duy nhất của nó là
$$ x(t) = \phi(0) \exp \Big( \int_0^t r \Big( 1 - \frac{\phi(s - \tau)}{K} \Big) ds \Big) > 0 . $$
Cùng bước đó trên $[\tau, 2\tau]$, rồi trên $[2\tau, 3\tau]$, v.v., cho một nghiệm dương duy nhất trên $[0, \infty)$. Đây là phương pháp từng bước.

Đặt $u(t) = \ln(x(t)/K)$ với $t \ge 0$. Khi đó $u' = r(1 - x(t - \tau)/K) \le r$, vì $x \ge 0$ trên $[-\tau, \infty)$. Trước hết cho $u(t^*) = 0$ và $t > t^*$, và cho $t_1$ là không điểm cuối cùng của $u$ trong $[t^*, t]$. Nếu $u(t) > 0$ và $t - t_1 \le \tau$, thì $u(t) \le r(t - t_1) \le r\tau$. Nếu $u(t) > 0$ và $t - t_1 > \tau$, thì $u > 0$ trên $(t_1, t]$, nên $u' < 0$ trên $(t_1 + \tau, t]$, và $u(t) \le u(t_1 + \tau) \le r\tau$. Trong mọi trường hợp $u(t) \le r\tau$, và đó là khẳng định cuối cùng.

Nếu $u$ không có không điểm trong $[0, \infty)$, nó giữ một dấu. Nếu $u < 0$ thì $x < K$. Nếu $u > 0$ thì $u' < 0$ với $t \ge \tau$, nên $u$ giảm tới một giới hạn $L \ge 0$. Nếu $L > 0$ thì $u' \to -r(e^L - 1) < 0$ và $u \to -\infty$, vô lý. Vậy $u \to 0$, và cận này đúng trong mọi trường hợp.
:::

Chứng minh cho thấy cơ chế của sự vượt quá sức chứa. Khi $x < K$ quần thể tăng, và nó còn tăng thêm trong một khoảng thời gian bằng độ trễ sau khi vượt qua $K$, vì sự kìm hãm nhìn thấy cỡ cũ, nhỏ hơn. Sự tăng $u' \le r$ trong thời gian đó cho hệ số $e^{r\tau}$.

::: example ex:popu-delay-steps (Một bước tính bằng tay)
Lấy $\phi \equiv K/2$. Trên $[0, \tau]$ phương trình là $x' = rx/2$, nên $x(t) = (K/2) e^{rt/2}$. Tại $t = \tau$ quần thể là $(K/2) e^{r\tau/2}$. Với $r\tau = 1$ số này là $0.8244 K$, và với $r\tau = 2$ nó là $1.359 K$, đã vượt sức chứa.
:::

::: pitfall pit:popu-delay-history (Cỡ hiện tại không xác định tương lai)
Lấy $K = \tau = r = 1$. Lịch sử $\phi \equiv 1$ cho nghiệm hằng $1$. Lịch sử $\phi(t) = 1 + t/2$ trên $[-1, 0]$ cũng có $\phi(0) = 1$. Nhưng trên $[0, 1]$ nó cho $x' = x(1 - (1 + (t - 1)/2)) = x(1 - t)/2 > 0$, nên $x$ tăng lên trên $1$. Hai nghiệm có cùng giá trị tại $t = 0$ có tương lai khác nhau. Đối với một phương trình có trễ, giá trị ban đầu là hàm $\phi$, không phải số $x(0)$.
:::

## Ổn định tuyến tính

Đặt $s = t/\tau$ và $u(s) = \ln(x(\tau s)/K)$, và viết $\alpha = r\tau$. Khi đó
$$ u'(s) = -\alpha \big( e^{u(s - 1)} - 1 \big) . $$ {#eq:popu-delay-scaled}
Chỉ tích $\alpha = r\tau$ là quan trọng. Gần $u = 0$ phương trình gần với $v'(s) = -\alpha v(s - 1)$, phương trình này có các nghiệm $e^{\lambda s}$ với các nghiệm $\lambda \in \mathbb{C}$ của
$$ \lambda + a e^{-\lambda} = 0 , \qquad a = \alpha . $$ {#eq:popu-characteristic}

::: theorem thm:popu-delay-roots (Các nghiệm trong nửa mặt phẳng trái) {lean="none: Mathlib có hàm mũ phức, nhưng mệnh đề này về các nghiệm của một phương trình siêu việt chưa được hình thức hóa"}
Cho $a > 0$. Mọi nghiệm của @eq:popu-characteristic có phần thực âm khi và chỉ khi $a < \pi/2$. Mọi nghiệm thực đều âm.
:::

::: proof
Một nghiệm thực có $\lambda = -a e^{-\lambda} < 0$.

Cho $0 < a < \pi/2$, và giả sử một nghiệm $\lambda = x + iy$ có $x \ge 0$. Khi đó $\lvert \lambda \rvert = a \lvert e^{-\lambda} \rvert = a e^{-x} \le a < \pi/2$, nên $\lvert y \rvert < \pi/2$ và $\cos y > 0$. Phần thực của @eq:popu-characteristic là $x + a e^{-x} \cos y = 0$, và điều này cho $x < 0$, vô lý.

Cho $a \ge \pi/2$. Với $a = \pi/2$, số $\lambda = i\pi/2$ là một nghiệm, vì $i\pi/2 + (\pi/2) e^{-i\pi/2} = i\pi/2 - i\pi/2 = 0$. Với $a > \pi/2$, xét
$$ G(y) = \frac{y}{\sin y} \, e^{-y \cot y} , \qquad \frac{\pi}{2} \le y < \pi . $$
Hàm này liên tục, $G(\pi/2) = \pi/2$, và $G(y) \to \infty$ khi $y \to \pi$, vì $\sin y \to 0^+$ và $-y \cot y \to \infty$. Vậy $G(y) = a$ với một $y \in (\pi/2, \pi)$. Đặt $x = -y \cot y > 0$ và $\lambda = x + iy$. Khi đó $a e^{-\lambda} = (y/\sin y) e^{x} e^{-x} e^{-iy} = y \cot y - iy$, nên $\lambda + a e^{-\lambda} = 0$, và $\lambda$ có phần thực dương.
:::

Tại $a = \pi/2$, các nghiệm $\pm i\pi/2$ đi qua trục ảo. Khi đó các nghiệm của phương trình tuyến tính dao động với chu kỳ $4$ theo $s$, tức là với chu kỳ $4\tau$ theo $t$. Khi $a$ tăng qua $\pi/2$, điểm cân bằng mất tính ổn định qua một rẽ nhánh Hopf, và một nghiệm tuần hoàn xuất hiện [@vandenbergjaquette2018].

Định lý về các nghiệm đặc trưng nói về phương trình tuyến tính. Nó không nói gì về các nghiệm bắt đầu xa $K$. Để chứng minh rằng chúng cũng tiến tới $K$, ta cần chính phương trình phi tuyến.

## Ổn định toàn cục cho đến r tau = 1

::: theorem thm:popu-delay-global (Sự hút toàn cục với độ trễ nhỏ) {lean="none: Mathlib chưa có lý thuyết về phương trình có trễ"}
Nếu $0 < r\tau \le 1$, mọi nghiệm của @eq:popu-hutchinson tiến tới $K$.
:::

Kế hoạch chứng minh có bốn bước.

1. Dưới dạng @eq:popu-delay-scaled, một nghiệm giữ một dấu kể từ lúc nào đó thì đơn điệu và tiến tới $0$.
2. Trong trường hợp còn lại, $u$ đổi dấu ở những thời điểm muộn tùy ý. Độ cao của một chuyến đi muộn lên trên $0$ bị chặn bởi độ sâu của các chuyến đi xuống dưới $0$, và ngược lại.
3. Hai cận cùng nhau cho $M \le \varphi(M)$ với giới hạn trên $M$, trong đó hàm $\varphi$ nằm dưới đường chéo khi $\alpha \le 1$.
4. Do đó $M = 0$, và khi đó giới hạn dưới cũng là $0$.

::: proof
Ta làm việc với @eq:popu-delay-scaled với $s \ge 1$, trong đó $\alpha = r\tau \le 1$ và mọi giá trị đều hữu hạn. Đặt $M = \limsup u$ và $m = \liminf u$.

Bước 1. Giả sử $u > 0$ với mọi $s \ge S$. Khi đó $u' < 0$ với $s \ge S + 1$, nên $u$ giảm tới một giới hạn $L \ge 0$. Nếu $L > 0$ thì $u' \to -\alpha(e^L - 1) < 0$ và $u \to -\infty$, vô lý. Vậy $u \to 0$. Nếu $u < 0$ với mọi $s \ge S$, thì $u$ tăng với $s \ge S + 1$ tới một giới hạn $L \le 0$, và $L < 0$ sẽ cho $u' \to \alpha(1 - e^L) > 0$ và $u \to \infty$. Vậy ta lại có $u \to 0$. Điều đó cũng đúng nếu $u = 0$ kể từ một thời điểm nào đó.

Bước 2. Trong trường hợp còn lại, $u$ có các không điểm $z_1 < z_2 < \cdots \to \infty$, và $m \le 0 \le M$. Theo @prop:popu-delay-bound, $u \le \alpha$ sau $z_1$, nên $M \le \alpha$. Ta chứng minh $m > -\infty$. Lấy một không điểm $z_j \ge z_1 + 1$, cho $s > z_j$ với $u(s) < 0$, và cho $s_1 \ge z_j$ là không điểm cuối cùng của $u$ trước $s$. Nếu $s - s_1 \le 1$ thì
$$ u(s) = -\alpha \int_{s_1}^{s} \big( e^{u(\sigma - 1)} - 1 \big) d\sigma \ge -\alpha \big( e^{\alpha} - 1 \big) , $$
vì $\sigma - 1 \ge z_1$ và $u \le \alpha$ sau $z_1$. Nếu $s - s_1 > 1$, thì $u(\sigma - 1) < 0$ với $\sigma \in (s_1 + 1, s]$, nên $u$ tăng ở đó, và $u(s) \ge u(s_1 + 1)$, giá trị này có cùng cận đó. Vậy $m \ge -\alpha(e^\alpha - 1)$.

Bây giờ cho $\varepsilon > 0$, và lấy $S$ đủ lớn để $m - \varepsilon \le u(s) \le M + \varepsilon$ với $s \ge S$. Lặp lại lập luận cho một thời điểm $s$ sau không điểm đầu tiên lớn hơn $S + 1$. Nếu $u(s) > 0$, tích phân trên $(s_1, \min(s, s_1 + 1))$ cho
$$ u(s) \le \alpha \big( 1 - e^{m - \varepsilon} \big) . $$
Nếu $u(s) < 0$, nó cho $u(s) \ge -\alpha \big( e^{M + \varepsilon} - 1 \big)$. Cho $s \to \infty$ rồi $\varepsilon \to 0$:
$$ M \le \alpha \big( 1 - e^{m} \big) , \qquad m \ge -\alpha \big( e^{M} - 1 \big) . $$ {#eq:popu-excursions}

Bước 3. Đặt cận thứ hai vào cận thứ nhất. Vì $1 - e^m$ giảm khi $m$ tăng, và $\alpha \le 1$,
$$ M \le \alpha \big( 1 - e^{-\alpha (e^M - 1)} \big) \le 1 - \exp \big( -(e^M - 1) \big) . $$
Giả sử $M > 0$. Nếu $M \ge 1$, vế phải nhỏ hơn $1 \le M$. Nếu $0 < M < 1$, so sánh các chuỗi
$$ e^M - 1 = \sum_{k \ge 1} \frac{M^k}{k!} < \sum_{k \ge 1} \frac{M^k}{k} = -\ln(1 - M) , $$
bất đẳng thức này đúng cho từng số hạng vì $k! \ge k$, với bất đẳng thức ngặt khi $k \ge 3$. Vậy $\exp(-(e^M - 1)) > 1 - M$, và vế phải nhỏ hơn $M$. Trong cả hai trường hợp $M < M$, vô lý.

Bước 4. Vậy $M = 0$, và @eq:popu-excursions cho $m \ge 0$. Do đó $u(s) \to 0$, và $x(t) = K e^{u(t/\tau)} \to K$.
:::

Lập luận chỉ dùng $\alpha \le 1$ trong Bước 3, và Bước 2 đúng với mọi $\alpha$. Wright chứng minh sự hút toàn cục với $\alpha \le 3/2$, và ông phỏng đoán nó đúng cho đến $\pi/2$ [@vandenbergjaquette2018]. Phép thế $y = e^u - 1$, tức là $x = K(1 + y)$, biến @eq:popu-delay-scaled thành phương trình Wright $y'(s) = -\alpha y(s - 1)(1 + y(s))$.

::: theorem thm:popu-wright (Phỏng đoán Wright, do van den Berg và Jaquette chứng minh) {lean="none: một chứng minh có máy tính hỗ trợ, phát biểu ở đây mà không chứng minh"}
Nếu $0 < r\tau \le \pi/2$, mọi nghiệm của @eq:popu-hutchinson với $\phi > 0$ trên $[-\tau, 0]$ tiến tới $K$ [@vandenbergjaquette2018, Theorem 1.5].
:::

Định lý cũng bao gồm một lịch sử $\phi \ge 0$ với $\phi(0) > 0$. Theo @prop:popu-delay-bound, nghiệm dương với $t \ge 0$, nên ta có thể bắt đầu tính thời gian từ $t = \tau$, với lịch sử dương trên $[0, \tau]$.

Chứng minh ghép ba phần. Phần đầu là lập luận của Wright với $\alpha \le 3/2$. Phần thứ hai là một chứng minh có máy tính hỗ trợ của Bánhelyi, Csendes, Krisztin và Neumaier với $\alpha \in [1.5, \pi/2 - 1.9633 \cdot 10^{-4}]$ [@banhelyi2014]. Phần thứ ba là một phân tích kỹ lưỡng lân cận của rẽ nhánh Hopf tại $\pi/2$. Với $\alpha > \pi/2$, phương trình Wright có các nghiệm tuần hoàn dao động chậm, như Jones chứng minh năm 1962, nên $K$ không còn hút mọi nghiệm [@vandenbergjaquette2018].

::: example ex:popu-delay (Bốn độ trễ)
Lấy $K = \tau = 1$ và $\phi \equiv 0.5$, và giải số @eq:popu-hutchinson với $\alpha = r = 0.3$, $1$, $1.4$ và $2$ (@fig:popu-delay). Các nghiệm ngoài cùng bên phải của @eq:popu-characteristic và các giá trị tại $t = 10$ là như sau.

| $\alpha$ | nghiệm ngoài cùng bên phải | $x(10)$ |
| --- | --- | --- |
| $0.3$ | $-0.4894$ | $0.9851$ |
| $1$ | $-0.3181 \pm 1.3372 i$ | $0.9830$ |
| $1.4$ | $-0.0817 \pm 1.5170 i$ | $1.1898$ |
| $2$ | $0.1728 \pm 1.6737 i$ | $2.8247$ |

Với $\alpha = 0.3$ nghiệm đặc trưng là thực, và $x$ tăng tới $1$ mà không cắt qua nó. Với $\alpha = 1$, giá trị biên của @thm:popu-delay-global, nghiệm vượt lên tới giá trị lớn nhất $1.2166$ tại $t = 2.44$, cao hơn sức chứa khoảng 22 phần trăm, rồi lắng xuống. Từ $\phi \equiv 0.01$ nó khớp với $1$ với sai số dưới $10^{-6}$ tại $t = 100$. Với $\alpha = 1.4$ các dao động co lại chậm. Với $\alpha = 2$ nghiệm dao động giữa khoảng $0.07$ và $2.90$, dưới cận $e^2 = 7.39$ của @prop:popu-delay-bound. Hàm `Delay` của phần ví dụ dùng phương pháp Runge-Kutta cấp bốn, với các giá trị trễ được nội suy.

```go file=examples/C23/growth/delay.go region=delay
// Delay integrates x'(t) = F(x(t), x(t - tau)) for t in [0, steps*h] with
// the start x = phi on [-tau, 0], by RK4 with the step h = tau/m. A delayed
// value at a half step comes from the cubic Hermite interpolation of the
// two nearest grid values and their slopes.
func Delay(F func(x, xd float64) float64, phi func(t float64) float64, tau float64, m, steps int) []float64 {
    h := tau / float64(m)
    x := make([]float64, steps+1)
    d := make([]float64, steps+1)
    x[0] = phi(0)
    at := func(i int) float64 { // x(ih)
        if i < 0 {
            return phi(float64(i) * h)
        }
        return x[i]
    }
    mid := func(i int) float64 { // x(ih + h/2)
        if i < 0 {
            return phi((float64(i) + 0.5) * h)
        }
        return (x[i]+x[i+1])/2 + h*(d[i]-d[i+1])/8
    }
    for i := range steps {
        j := i - m
        d[i] = F(x[i], at(j))
        xm := mid(j)
        k2 := F(x[i]+h/2*d[i], xm)
        k3 := F(x[i]+h/2*k2, xm)
        k4 := F(x[i]+h*k3, at(j+1))
        x[i+1] = x[i] + h/6*(d[i]+2*k2+2*k3+k4)
    }
    return x
}
```
:::

::: figure fig:popu-delay {fig=c23-popu-delay panels=2 width=1.0}
Các nghiệm của phương trình Hutchinson với $K = \tau = 1$ và $\phi \equiv 0.5$. (a) $\alpha = 0.3$ tăng tới $1$ mà không cắt qua nó, và $\alpha = 1$ vượt lên tới $1.22$ rồi lắng xuống. (b) $\alpha = 1.4$ dao động quanh $1$ với biên độ co lại chậm, và $\alpha = 2$ dao động giữa khoảng $0.07$ và $2.9$ mà không lắng xuống.
:::

::: check chk:popu-delay
1. Một quần thể có $r = 0.5$ mỗi ngày và một độ trễ $\tau = 3$ ngày. Nó có thuộc phạm vi của @thm:popu-delay-global, và của @thm:popu-wright không?
2. Kiểm tra rằng $\lambda = -1$ là một nghiệm của @eq:popu-characteristic với $a = 1/e$, và rằng nó là một nghiệm kép.
3. Cho biết cận của @prop:popu-delay-bound với $K = 100$, $r = 0.2$ và $\tau = 5$.
:::
