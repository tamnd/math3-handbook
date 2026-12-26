---
title: Hệ quả và tính toán
source: content/P6-stochastic-calculus/04-levy-bdg/06-bdg-consequences.md
source_hash: "d77cedf9"
translator: agent
reviewed_by: ""
---

Trường hợp $p = 1$ của @thm:bdg-bdg được dùng nhiều nhất. Nó cho một tiêu chuẩn để một martingale địa phương là một martingale thật sự. Tiêu chuẩn này chỉ cần đến móc, và đòi hỏi ở móc ít hơn điều kiện $\mathbb{E} \langle M \rangle_\infty < \infty$.

::: corollary cor:bdg-martingale-criterion (Một tiêu chuẩn martingale dùng móc)
Cho $M$ là một martingale địa phương liên tục với $\mathbb{E} \lvert M_0 \rvert < \infty$ và $\mathbb{E} \langle M \rangle_\infty^{1/2} < \infty$. Khi đó $\sup_t \lvert M_t \rvert$ khả tích, và $M$ là một martingale khả tích đều. Nói riêng, $M_t \to M_\infty$ hầu chắc chắn và trong $L^1$, và $\mathbb{E} M_\infty = \mathbb{E} M_0$.
:::

::: proof
@thm:bdg-bdg với $p = 1$ và $\tau = \infty$, áp dụng cho $M - M_0$, cho $\mathbb{E} \sup_t \lvert M_t - M_0 \rvert \le C_1 \, \mathbb{E} \langle M \rangle_\infty^{1/2} < \infty$. Vậy $\lvert M_t \rvert \le \lvert M_0 \rvert + \sup_s \lvert M_s - M_0 \rvert$ với mọi $t$, và vế phải khả tích. Theo @prop:qvs-supermartingale, $M$ là một martingale, và một họ bị trội bởi một biến khả tích thì khả tích đều. Sự hội tụ suy ra từ @prop:ctm-convergence.
:::

Với một tích phân ngẫu nhiên $M = \int H \, dB$, điều kiện này là $\mathbb{E} (\int_0^\infty H_s^2 \, ds)^{1/2} < \infty$ (@exr:bdg-integral-ui). Tiêu chuẩn này còn dùng được theo chiều ngược lại, để chứng minh rằng một thời điểm dừng có trung bình lớn.

::: example ex:bdg-hitting-sqrt (Thời điểm chạm 1 không có mômen bậc 1/2)
Đặt $T = \inf\{t : B_t = 1\}$, thời điểm này hữu hạn hầu chắc chắn (@prop:ctm-recurrence). Quá trình được dừng $B^T$ là một martingale liên tục với $\langle B^T \rangle_\infty = T$, và $B^T_t \to B_T = 1$. Nếu $\mathbb{E} T^{1/2}$ hữu hạn, @cor:bdg-martingale-criterion sẽ cho $\mathbb{E} B_T = \mathbb{E} B_0 = 0$. Vậy $\mathbb{E} T^{1/2} = \infty$, mà không cần tính phân phối của $T$.
:::

Phần còn lại của mục này tính hai vế của @eq:bdg-bdg với $M = B$ và $\tau = 1$. Ở đây $\langle B \rangle_1 = 1$, nên tỉ số của hai vế chính là trung bình $\mathbb{E} (B^*_1)^p$. Cực đại của $B$, không có giá trị tuyệt đối, có được từ nguyên lý phản xạ. Theo @cor:ctm-maximum, $\sup_{s \le 1} B_s$ có phân phối của $\lvert B_1 \rvert$, nên
$$ \mathbb{E} \sup_{s \le 1} B_s = \mathbb{E} \lvert B_1 \rvert = \sqrt{2/\pi} = 0.7979 , \qquad \mathbb{E} \sup_{s \le 4} B_s = 2 \sqrt{2/\pi} = 1.5958 , $$ {#eq:bdg-sup-mean}
trong đó trung bình thứ hai suy ra từ trung bình thứ nhất nhờ phép co giãn (@thm:brown-invariance).

Cực đại của $\lvert B \rvert$ khó tính hơn, vì $B$ có thể chạm $1$ trước hoặc chạm $-1$ trước. Thời điểm thoát khỏi $(-1, 1)$ giải quyết bài toán này.

::: proposition prop:bdg-sup-abs (Trung bình của cực đại của |B|)
Cho $\tau$ là thời điểm $B$, xuất phát từ $0$, thoát khỏi $(-1, 1)$. Khi đó $B^*_1 = \sup_{s \le 1} \lvert B_s \rvert$ có phân phối của $\tau^{-1/2}$; ta có $\mathbb{E} \, e^{-\lambda \tau} = 1/\cosh \sqrt{2 \lambda}$ với $\lambda \ge 0$, và với $p > 0$,
$$ \mathbb{E} \, (B^*_1)^p = \frac{2^{1 - p/2}}{\Gamma(p/2)} \int_0^\infty \frac{u^{p-1}}{\cosh u} \, du . $$ {#eq:bdg-sup-moments}
Nói riêng, $\mathbb{E} \sup_{s \le 1} \lvert B_s \rvert = \sqrt{\pi/2} = 1.2533$.
:::

::: proof
Với $x > 0$, gọi $\tau_x$ là thời điểm thoát khỏi $(-x, x)$. Nhờ tính liên tục, $B^*_1 \ge x$ khi và chỉ khi $\tau_x \le 1$. Theo phép co giãn (@thm:brown-invariance), $\tau_x$ có phân phối của $x^2 \tau$, nên $\mathbb{P}(B^*_1 \ge x) = \mathbb{P}(x^2 \tau \le 1) = \mathbb{P}(\tau^{-1/2} \ge x)$. Đây là khẳng định thứ nhất. Biến đổi Laplace là @eq:ctm-exit-transform với $a = b = 1$.

Với $q > 0$ và $x > 0$, phép thế $s x = r$ cho $x^{-q} = \frac{1}{\Gamma(q)} \int_0^\infty s^{q-1} e^{-s x} \, ds$. Lấy $x = \tau$ và $q = p/2$, rồi lấy trung bình. Định lý Tonelli (@thm:fub-fubini) cho
$$ \mathbb{E} \, \tau^{-p/2} = \frac{1}{\Gamma(p/2)} \int_0^\infty s^{p/2 - 1} \, \mathbb{E} \, e^{-s \tau} \, ds = \frac{1}{\Gamma(p/2)} \int_0^\infty \frac{s^{p/2 - 1}}{\cosh \sqrt{2 s}} \, ds . $$
Phép thế $s = u^2/2$, với $ds = u \, du$ và $s^{p/2 - 1} = 2^{1 - p/2} u^{p-2}$, cho @eq:bdg-sup-moments. Với $p = 1$ tích phân bằng $\int_0^\infty du/\cosh u = [2 \arctan e^u]_0^\infty = 2 (\frac{\pi}{2} - \frac{\pi}{4}) = \frac{\pi}{2}$, và $\Gamma(\frac12) = \sqrt{\pi}$, nên trung bình là $\frac{\sqrt 2}{\sqrt \pi} \cdot \frac{\pi}{2} = \sqrt{\pi/2}$.
:::

::: example ex:bdg-ratio (Hai vế với chuyển động Brown)
Với $M = B$ và $\tau = 1$, vế phải $\mathbb{E} \langle B \rangle_1^{p/2}$ của @eq:bdg-bdg bằng $1$ với mọi $p$. Với $p = 1$ tỉ số $\mathbb{E} B^*_1 / \mathbb{E} \langle B \rangle_1^{1/2}$ là $1.2533$, nên $C_1 \ge 1.2533$. Với $p = 2$, @eq:bdg-sup-moments cho $\int_0^\infty u/\cosh u \, du = 2G$ với hằng số Catalan $G = 0.9160$, nên $\mathbb{E} (B^*_1)^2 = 1.8319$, nằm giữa các cận $1$ và $4$ của @eq:bdg-two. Với $p = 4$ trung bình là $5.9337$, so với hằng số $K_4^2 = 359.6$ của @eq:bdg-ito-bound. @fig:bdg-ratios vẽ trung bình này với $p \in (0, 4]$, cùng với trung bình $\mathbb{E} \lvert B_1 \rvert^p$, là một cận dưới vì $B^*_1 \ge \lvert B_1 \rvert$.
:::

::: figure fig:bdg-ratios {fig=p6-bdg-ratios width=0.75}
Trung bình $\mathbb{E} (B^*_1)^p$ của @eq:bdg-sup-moments với $p \in (0, 4]$ (nét liền), vế phải $\mathbb{E} \langle B \rangle_1^{p/2} = 1$ (đường nằm ngang), cận dưới $\mathbb{E} \lvert B_1 \rvert^p$ (nét đứt), và các trung bình mẫu từ $20000$ quỹ đạo (các chấm).
:::

::: example ex:bdg-sup-values (Các cực đại bằng mô phỏng)
Lấy $100000$ quỹ đạo với $100$ bước, và ở mỗi bước rút cực đại của cầu Brown giữa hai giá trị trên lưới bằng @alg:bdg-bridge, để không bỏ sót phần nào của quỹ đạo giữa các thời điểm của lưới. Trung bình mẫu của $\sup_{s \le 1} B_s$ là $0.7967$ với sai số chuẩn $0.0019$, so với $0.7979$. Trung bình của $\sup_{s \le 4} B_s$, từ một tập quỹ đạo thứ hai, là $1.6029$ với sai số chuẩn $0.0038$, so với $1.5958$. Với $\sup_{s \le 1} \lvert B_s \rvert$, ở mỗi bước ta lấy số lớn hơn trong hai cực đại của cầu, một của $B$ và một của $-B$, và trung bình là $1.2535$ với sai số chuẩn $0.0016$, so với $1.2533$. Hai cực đại này của một bước được rút độc lập với nhau. Cách làm này bỏ qua phân phối đồng thời của cực đại và cực tiểu, nhưng một bước có độ dài $0.01$ gần như không bao giờ đi xa cả lên lẫn xuống. Cả ba giá trị đều nằm trong phạm vi $2$ sai số chuẩn. Cực đại chỉ lấy trên các điểm của lưới thì quá nhỏ; @exr:bdg-grid-bias đo độ chệch này.
:::

::: algorithm alg:bdg-bridge (Cực đại của một cầu Brown)
Theo @ex:ctm-bridge, tịnh tiến đi $x$ và với điểm cuối $y - x$, một quỹ đạo đi từ $x$ tới $y$ trong thời gian $h$ có cực đại $m \ge a$ với xác suất $e^{-2 (a - x)(a - y)/h}$ khi $a \ge \max(x, y)$. Đặt biểu thức này bằng một biến đều $U$ và giải phương trình bậc hai theo $a$, ta rút được một giá trị của $m$. Hàm `BridgeMax` làm việc này.

```go file=examples/P6/maxima/maxima.go region=bridge
d := y - x
return (x + y + math.Sqrt(d*d-2*h*math.Log(s.Uniform()))) / 2
```
:::

Bản thân thời điểm thoát cũng mô phỏng được, với cùng bước cầu đó ở cả hai đầu của khoảng.

::: example ex:bdg-exit-time (Thời điểm thoát bằng mô phỏng)
Lấy $20000$ quỹ đạo với bước $h = 10^{-4}$, dừng tại bước đầu tiên mà quỹ đạo rời $(-1, 1)$, hoặc mà cầu giữa hai giá trị trên lưới vượt qua $1$ hay $-1$. Trung bình của thời điểm thoát là $0.9950$ với sai số chuẩn $0.0058$, và $\mathbb{E} \tau = 1$ theo @ex:qvs-exit-h2. Các trung bình mẫu của $e^{-\lambda \tau}$ với $\lambda = 0.5$, $1$, $2$ và $4$ lần lượt là $0.6496$, $0.4609$, $0.2672$ và $0.1184$, so với $1/\cosh \sqrt{2 \lambda} = 0.6481$, $0.4591$, $0.2658$ và $0.1178$ (@fig:bdg-exit-laplace). Trung bình của $\tau^{-1/2}$ là $1.2567$ với sai số chuẩn $0.0036$, một ước lượng thứ hai của $\sqrt{\pi/2}$ theo @prop:bdg-sup-abs. Khai triển $1/\cosh \sqrt{2\lambda} = 1 - \lambda + \frac56 \lambda^2 + O(\lambda^3)$ cho $\mathbb{E} \tau = 1$ và $\mathbb{E} \tau^2 = \frac53$.
:::

::: figure fig:bdg-exit-laplace {fig=p6-bdg-exit-laplace width=0.75}
Biến đổi Laplace $1/\cosh \sqrt{2 \lambda}$ của thời điểm thoát khỏi $(-1, 1)$ với $\lambda \in [0, 6]$ (nét liền), và các trung bình mẫu của $e^{-\lambda \tau}$ trên $4000$ thời điểm thoát mô phỏng (các chấm).
:::

::: check chk:bdg-consequences
1. $M_t = \int_0^t e^{-s} \, dB_s$ có phải là một martingale khả tích đều trên $[0, \infty)$ không?
2. $\mathbb{E} \sup_{s \le 9} \lvert B_s \rvert$ bằng bao nhiêu?
:::
