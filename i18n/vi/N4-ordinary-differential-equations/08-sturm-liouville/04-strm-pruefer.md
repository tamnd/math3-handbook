---
title: "Góc Prüfer"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/04-strm-pruefer.md
source_hash: "23530f17"
translator: agent
reviewed_by: ""
---

Các định lý của Sturm so sánh hai phương trình mỗi lần. Để đếm các trị riêng, ta cần các không điểm của $y$ như một hàm của $\lambda$, với mọi $\lambda$ cùng một lúc. Năm 1926, Heinz Prüfer viết nghiệm trong tọa độ cực. Khi đó góc là nghiệm của một phương trình cấp một, và các không điểm của $y$ trở thành các thời điểm mà góc đi qua một bội của $\pi$.

## Tọa độ cực trong mặt phẳng pha

Cố định $\lambda$ và đặt $Q = \lambda w - q$. Một nghiệm thực $y \ne 0$ của $(p y')' + Q y = 0$ cho đường cong $t \mapsto \big( p(t) y'(t), y(t) \big)$ trong mặt phẳng. Theo @prop:strm-simple, đường cong này không bao giờ đi qua gốc tọa độ, nên nó có tọa độ cực.

::: definition def:strm-pruefer (Phép biến đổi Prüfer)
Cho $y \ne 0$ là một nghiệm thực của $(p y')' + Q y = 0$ trên $[a, b]$. **Phép biến đổi Prüfer** của nó là cặp hàm $\rho > 0$ và $\theta$, liên tục trên $[a, b]$, với
$$ y = \rho \sin\theta , \qquad p y' = \rho \cos\theta . $$ {#eq:strm-polar}
Hàm $\theta$ là góc Prüfer của $y$.
:::

::: lean def:strm-pruefer
:::

Bán kính là $\rho = \sqrt{y^2 + (p y')^2}$. Góc được xác định sai khác một bội của $2\pi$ tại một điểm, và sau đó trên toàn bộ $[a, b]$ nhờ tính liên tục, như góc của một đường cong kín trong N2. Lấy đạo hàm $\tan\theta = y / (p y')$, hoặc $\theta = \operatorname{atan2}(y, p y')$, ta được
$$ \theta' = \frac{(p y') \, y' - y \, (p y')'}{\rho^2} = \frac{(p y')^2 / p + Q y^2}{\rho^2} . $$
Với @eq:strm-polar, điều này trở thành
$$ \theta' = \frac{\cos^2\theta}{p} + Q \sin^2\theta , \qquad \rho' = \Big( \frac{1}{p} - Q \Big) \rho \sin\theta \cos\theta . $$ {#eq:strm-pruefer}
Phương trình thứ hai suy ra theo cùng cách từ $\rho \rho' = y y' + (p y') (p y')'$. Phương trình thứ nhất chỉ chứa $\theta$, không chứa $\rho$. Nó là một phương trình phi tuyến cấp một, và vế phải $f(t, \theta)$ của nó liên tục, với $|\partial f / \partial \theta| = |\sin 2\theta \, (Q - 1/p)| \le \max |Q| + \max 1/p$. Vậy theo lý thuyết của Chương 3, mỗi giá trị ban đầu $\theta(a)$ cho đúng một nghiệm trên $[a, b]$. Ngược lại, mỗi nghiệm $\theta$ của phương trình thứ nhất cho $\rho$ qua phương trình tuyến tính thứ hai, và $y = \rho \sin\theta$ là nghiệm của phương trình cấp hai.

Ba sự kiện suy ra từ @eq:strm-pruefer.

1. Các không điểm của $y$ là các điểm mà tại đó $\theta$ là một bội của $\pi$.
2. Tại một điểm như vậy $\theta' = 1 / p > 0$. Vậy $\theta$ đi qua mỗi mức $j \pi$ theo chiều đi lên, và một khi đã ở trên mức đó thì nó ở trên mãi.
3. Điều kiện biên $\cos\alpha \, y(a) - \sin\alpha \, p(a) y'(a) = 0$ được viết thành $\rho \sin(\theta(a) - \alpha) = 0$, tức là $\theta(a) \equiv \alpha \pmod{\pi}$. Tương tự, điều kiện tại $b$ là $\theta(b) \equiv \beta \pmod{\pi}$.

Với bài toán, ta cố định góc ban đầu $\theta(a) = \alpha \in [0, \pi)$, và viết $\theta(t, \lambda)$ cho nghiệm của @eq:strm-pruefer với $Q = \lambda w - q$. Nghiệm $y$ của phương trình với $y(a) = \sin\alpha$ và $p(a) y'(a) = \cos\alpha$ thỏa điều kiện tại $a$, và $\theta(\cdot, \lambda)$ là góc của nó. Theo sự kiện thứ hai, $\theta(t, \lambda) > 0$ với $t > a$: nếu $\alpha > 0$, góc không bao giờ giảm xuống được mức $0$, và nếu $\alpha = 0$, nó tăng lên ngay. Vậy $\lambda$ là một trị riêng đúng khi
$$ \theta(b, \lambda) = \beta + j \pi \quad \text{for some integer } j \ge 0 . $$ {#eq:strm-eigen-angle}
Đây là lý do ta lấy $\beta$ trong $(0, \pi]$: khi đó $\beta + j\pi$ với $j \ge 0$ chạy qua mọi giá trị trong $(0, \infty)$ thỏa $\equiv \beta \pmod \pi$.

## Một bổ đề so sánh cho góc

::: lemma lem:strm-angle-comparison (So sánh các góc)
Cho $f_1 \le f_2$ liên tục trên $[a, b] \times \mathbb{R}$, với $|f_2(t, \theta) - f_2(t, \psi)| \le K |\theta - \psi|$. Cho $\theta_1' = f_1(t, \theta_1)$ và $\theta_2' = f_2(t, \theta_2)$ trên $[a, b]$ với $\theta_1(a) \le \theta_2(a)$. Khi đó $\theta_1 \le \theta_2$ trên $[a, b]$.
:::

::: proof
Đặt $d = \theta_1 - \theta_2$. Khi đó $d' = f_1(t, \theta_1) - f_2(t, \theta_2) \le f_2(t, \theta_1) - f_2(t, \theta_2) \le K |d|$. Giả sử $d(t^*) > 0$ với một $t^*$ nào đó. Gọi $s$ là điểm cuối cùng trong $[a, t^*]$ với $d(s) \le 0$. Điểm này tồn tại vì $d(a) \le 0$, và $d(s) = 0$, $d > 0$ trên $(s, t^*]$. Ở đó $d' \le K d$, nên $(e^{-K t} d)' \le 0$, và $e^{-K t^*} d(t^*) \le e^{-K s} d(s) = 0$. Điều này sai.
:::

## Góc tăng theo tham số

::: proposition prop:strm-pruefer-monotone (Góc đơn điệu)
Với một bài toán Sturm-Liouville chính quy, hàm $\lambda \mapsto \theta(b, \lambda)$ liên tục và tăng thực sự trên $\mathbb{R}$, với
$$ \lim_{\lambda \to -\infty} \theta(b, \lambda) = 0 , \qquad \lim_{\lambda \to \infty} \theta(b, \lambda) = \infty . $$
:::

::: proof
Tính liên tục suy ra từ @prop:dep-parameters, vì $\lambda$ đi vào vế phải của @eq:strm-pruefer một cách liên tục. Với $\lambda_1 < \lambda_2$, các vế phải $f_1$ và $f_2$ của @eq:strm-pruefer chênh nhau $(\lambda_2 - \lambda_1) w \sin^2\theta \ge 0$, nên $\theta_1 \le \theta_2$ theo @lem:strm-angle-comparison, với $\theta_i = \theta(\cdot, \lambda_i)$. Để có tính tăng thực sự, đặt $d = \theta_2 - \theta_1 \ge 0$ và gọi $K$ là chặn của đạo hàm của $f_2$ theo $\theta$. Khi đó
$$ d' = \big( f_2(t, \theta_2) - f_2(t, \theta_1) \big) + (\lambda_2 - \lambda_1) w \sin^2 \theta_1 \ge -K d + (\lambda_2 - \lambda_1) w \sin^2\theta_1 , $$
nên $(e^{K t} d)' \ge (\lambda_2 - \lambda_1) e^{K t} w \sin^2\theta_1$. Vế phải liên tục, không âm, và chỉ bằng $0$ tại những nơi $\theta_1$ là một bội của $\pi$, điều mà theo sự kiện thứ hai ở trên chỉ xảy ra tại các điểm cô lập. Lấy tích phân từ $a$ ta được $e^{K b} d(b) > 0$.

Khi $\lambda \to \infty$, ta so sánh với một hệ số hằng. Đặt $P = \max p$, $m_w = \min w$, và lấy $\lambda$ đủ lớn để $M = \lambda m_w - \max q > 0$. Khi đó $f(t, \theta) \ge \cos^2\theta / P + M \sin^2\theta = g(\theta)$, và theo bổ đề $\theta(t, \lambda) \ge \psi(t)$, trong đó $\psi' = g(\psi)$ và $\psi(a) = \alpha$. Phương trình này tách biến được. Vì
$$ \int_0^\pi \frac{d\psi}{\cos^2\psi / P + M \sin^2\psi} = \pi \sqrt{\frac{P}{M}} , $$
góc $\psi$ cần thời gian $\pi \sqrt{P / M}$ để tăng thêm $\pi$. Vậy $\psi(b) \ge \big( \lfloor (b - a) \sqrt{M / P} / \pi \rfloor \big) \pi$, đại lượng này dần tới vô cùng cùng với $M$.

Khi $\lambda \to -\infty$, cho $0 < \varepsilon < \pi - \alpha$, và lấy $\lambda$ đủ âm để $Q = \lambda w - q \le -N$ trên $[a, b]$ với $N \sin^2 \varepsilon > \max(1/p) + 1$. Khi đó trong dải $\varepsilon \le \theta \le \pi - \varepsilon$, vế phải của @eq:strm-pruefer nhiều nhất là $\max(1/p) - N \sin^2\varepsilon$, một số âm $-C$ với $C \to \infty$ khi $\lambda \to -\infty$. Nếu $\alpha < \varepsilon$, góc không thể vượt lên qua mức $\varepsilon$, vì đạo hàm của nó ở đó âm, và do đó $0 < \theta(b, \lambda) < \varepsilon$. Nếu $\alpha \ge \varepsilon$, góc giảm với tốc độ ít nhất là $C$ cho tới khi nó đạt $\varepsilon$, việc này mất một thời gian nhiều nhất là $(\alpha - \varepsilon)/C$. Với $C$ lớn, thời gian này nhỏ hơn $b - a$, và một lần nữa $0 < \theta(b, \lambda) < \varepsilon$.
:::

@fig:strm-pruefer cho thấy $\theta(1, \lambda)$ với sợi dây của @ex:strm-euler, với $\alpha = 0$ và $\beta = \pi$. Nó tăng từ các giá trị gần $0$ và vượt qua các mức $\pi$, $2\pi$, $3\pi$ và $4\pi$ tại $\lambda = 20.79$, $82.42$, $185.13$ và $328.93$, tức là các trị riêng @eq:strm-euler. Đạo hàm $v = \partial\theta / \partial\lambda$ cũng là nghiệm của một phương trình tuyến tính: theo @cor:dep-parameter-derivative, $v' = (Q - 1/p) \sin(2\theta) \, v + w \sin^2\theta$ với $v(a) = 0$, và công thức biến thiên hằng số một lần nữa cho thấy $v(b) > 0$.

::: figure fig:strm-pruefer {fig=n4-strm-pruefer width=1.0}
Góc Prüfer $\theta(1, \lambda)$ của sợi dây $-y'' = \lambda w y$ với $w = 1/(1 + t)^2$ và $y(0) = 0$, với $-40 \le \lambda \le 380$. Nó tăng theo $\lambda$, dần tới $0$ khi $\lambda \to -\infty$, và gặp các mức $\pi$, $2\pi$, $3\pi$, $4\pi$ (chấm chấm) đúng tại các trị riêng $20.79$, $82.42$, $185.13$, $328.93$.
:::

## Bắn theo tham số

Mệnh đề biến bài toán trị riêng thành bài toán tìm nghiệm của một hàm tăng, như trong phương pháp bắn @alg:bvp-shooting. Ở đó ẩn là hệ số góc tại $a$. Ở đây ẩn là $\lambda$, và độ trượt được đo bằng góc tại $b$. @fig:strm-shooting cho thấy các nghiệm với $y(0) = 0$ và $y'(0) = 1$ của sợi dây với ba giá trị của $\lambda$. Dưới $\lambda_1$, nghiệm chưa giảm về $0$ tại $t = 1$, và trên giá trị đó, nghiệm cắt qua $0$ trước $t = 1$.

::: figure fig:strm-shooting {fig=n4-strm-shooting width=1.0}
Các nghiệm của $-y'' = \lambda y / (1 + t)^2$ với $y(0) = 0$ và $y'(0) = 1$ với $\lambda = 14$ (nét đứt), $\lambda = \lambda_1 = 20.79$ (nét liền) và $\lambda = 28$ (chấm chấm). Các giá trị cuối $y(1)$ là $0.206$, $0$ và $-0.131$. Chỉ trị riêng thỏa điều kiện $y(1) = 0$.
:::

Giá trị $y(1)$ không phải là một hàm tốt cho việc tìm kiếm, vì với $\lambda$ lớn nó dao động theo $\lambda$ và dấu của nó không cho biết trị riêng nào nằm gần. Góc đếm các không điểm, nên nó cho biết đó là trị riêng nào: trị riêng thứ $k$ là nghiệm của $\theta(b, \lambda) = \beta + (k - 1)\pi$, như mục sau chứng minh.

::: algorithm alg:strm-pruefer-shoot (Trị riêng bằng góc Prüfer)
1. đầu vào: các hàm $p$, $q$, $w$, khoảng $[a, b]$, các góc $\alpha$, $\beta$, chỉ số $k \ge 1$, số bước Runge-Kutta $n$ và một dung sai $\varepsilon$
2. đặt đích $\tau = \beta + (k - 1)\pi$, và định nghĩa $\Theta(\lambda)$ là giá trị tại $b$ của nghiệm của @eq:strm-pruefer với $\theta(a) = \alpha$, tính bằng @alg:foe-rk4 với $n$ bước
3. đặt $\ell = -1$; khi $\Theta(\ell) \ge \tau$, nhân đôi $\ell$
4. đặt $h = 1$; khi $\Theta(h) < \tau$, nhân đôi $h$
5. khi $h - \ell > \varepsilon \max(1, |h|)$:
6. $\quad$ đặt $m = (\ell + h)/2$; nếu $\Theta(m) < \tau$, đặt $\ell = m$, nếu không thì đặt $h = m$
7. trả về $(\ell + h)/2$
:::

Gói Go `sturm` của tập này có phương pháp này dưới dạng hàm `Eigenvalue`. Các vòng lặp của nó dừng với một lỗi sau $60$ lần nhân đôi, điều chỉ xảy ra khi bài toán không chính quy. Các bước 2 đến 7 là những dòng sau.

```go file=examples/N4/sturm/sturm.go region=pruefer-shoot
target := pr.Beta + float64(k-1)*math.Pi
lo, hi := -1.0, 1.0
for i := 0; pr.Theta(lo, n) >= target; i++ {
    if i == 60 {
        return 0, ErrNoBracket
    }
    lo *= 2
}
for i := 0; pr.Theta(hi, n) < target; i++ {
    if i == 60 {
        return 0, ErrNoBracket
    }
    hi *= 2
}
for hi-lo > tol*math.Max(1, math.Abs(hi)) {
    mid := (lo + hi) / 2
    if pr.Theta(mid, n) < target {
        lo = mid
    } else {
        hi = mid
    }
}
return (lo + hi) / 2, nil
```

Các bài kiểm thử của gói kiểm tra phương pháp trên ba bài toán có trị riêng đã biết: $-y'' = \lambda y$ trên $[0, 1]$ với các điều kiện Dirichlet, ở đó $\lambda_k = (k\pi)^2$, cùng phương trình đó với các điều kiện Neumann, ở đó $\lambda_k = ((k - 1)\pi)^2$, và sợi dây của @ex:strm-euler. Với $n = 4000$ bước và $\varepsilon = 10^{-12}$, năm trị riêng đầu tiên của sợi dây khớp với @eq:strm-euler với sai số tương đối $10^{-6}$, và hàm riêng thứ $k$ đổi dấu $k - 1$ lần. Một bài kiểm thử thứ tư lấy bài toán của @fig:strm-weyl, với một điều kiện loại ba, và kiểm tra rằng $\theta(b, \lambda)$ và các trị riêng tăng.

::: check chk:strm-pruefer
1. Tìm góc Prüfer của $y = \sin t$ với $p = 1$, và kiểm tra @eq:strm-pruefer với $Q = 1$.
2. Góc $\theta(a)$ nào ứng với điều kiện $y'(a) = 0$?
3. Với $-y'' = \lambda y$ trên $[0, \pi]$ với $y(0) = 0$, tính $\theta(\pi, 1)$ và $\theta(\pi, 4)$.
:::
