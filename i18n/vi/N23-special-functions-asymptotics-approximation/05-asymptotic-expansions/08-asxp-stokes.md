---
title: "Số hạng tốt nhất, và một bước nhảy"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/08-asxp-stokes.md
source_hash: "aeeedb46"
translator: agent
reviewed_by: ""
---

## Dừng ở đâu

Ta trở lại với $S(x)$ và các tổng $s_N(x)$ của $N$ số hạng đầu tiên. Gọi $R_N(x) = S(x) - s_N(x)$ là sai số. Công thức @eq:asxp-euler-remainder cho dấu của sai số, một cận trên và một cận dưới.

::: proposition prop:asxp-euler-error (Sai số của chuỗi Euler) {lean="none: Mathlib có tích phân gamma nhưng không có tích phân này"}
Cho $x > 0$ và $N \ge 0$. Khi đó $R_N(x)$ có dấu $(-1)^N$ của số hạng bị bỏ đầu tiên, và
$$ \frac{N! \, x^N}{1 + (N + 1) x} \le |R_N(x)| < N! \, x^N . $$ {#eq:asxp-two-bounds}
Nếu $0 < x \le 1$ và $N = \lfloor \frac1x \rfloor$ thì
$$ |R_N(x)| < \frac{e}{\sqrt x} \, e^{-1/x} . $$ {#eq:asxp-best}
:::

Số $N = \lfloor \frac1x \rfloor$ là lựa chọn tốt nhất trong cận $N! \, x^N$. Thương của cận ứng với $N$ và cận ứng với $N - 1$ là $Nx$. Vậy cận giảm chừng nào $N \le \frac1x$, và sau đó tăng.

::: proof
Theo @eq:asxp-euler-remainder, $(-1)^N R_N(x) = x^N \int_0^\infty \frac{t^N e^{-t}}{1 + xt} \, dt$. Tích phân này dương và nhỏ hơn $\int_0^\infty t^N e^{-t} \, dt = N!$. Từ đó ta có dấu và cận trên.

Để có cận dưới, đặt $m = N + 1$. Hàm $t \mapsto \frac{1}{1 + xt}$ lồi, nên đồ thị của nó nằm phía trên tiếp tuyến tại $m$:
$$ \frac{1}{1 + xt} \ge \frac{1}{1 + xm} - \frac{x (t - m)}{(1 + xm)^2} . $$
Ta nhân với $t^N e^{-t}$ và lấy tích phân. Vì $\int_0^\infty t^{N+1} e^{-t} \, dt = (N + 1)! = m \, N!$, số hạng chứa $t - m$ cho 0, và số hạng thứ nhất cho $\frac{N!}{1 + xm}$.

Bây giờ cho $N = \lfloor \frac1x \rfloor \ge 1$ và $y = \frac1x$, nên $N \le y \le N + 1$. Ta phải chỉ ra rằng $N! \, y^{-N} \le e \sqrt y \, e^{-y}$, tức là
$$ N! \, e^{\psi(y)} \le e \qquad \text{với} \qquad \psi(y) = y - \big( N + \tfrac12 \big) \ln y . $$
Hàm $\psi$ lồi, nên trên $[N, N+1]$ hàm này lớn nhất tại một đầu mút. Đặt $d_N = N! \, e^N N^{-N - 1/2}$. Tại $y = N$, vế trái là $d_N$. Tại $y = N + 1$, vế trái là $N! \, e^{N+1} (N + 1)^{-N - 1/2} = d_{N+1}$. Vậy chỉ cần có $d_1 \ge d_2 \ge \cdots$, vì $d_1 = e$. Ta có
$$ \ln \frac{d_N}{d_{N+1}} = \big( N + \tfrac12 \big) \ln \Big( 1 + \frac1N \Big) - 1 , \qquad \ln \Big( 1 + \frac1N \Big) = \int_N^{N+1} \frac{dt}{t} \ge \frac{1}{N + \frac12} . $$
Bước cuối đúng vì đồ thị của hàm lồi $\frac1t$ nằm phía trên tiếp tuyến tại trung điểm. Vậy $\ln \frac{d_N}{d_{N+1}} \ge 0$.
:::

Việc dừng một khai triển phân kỳ trước số hạng nhỏ nhất của nó được gọi là **ngắt tối ưu**. Đối với $S$, điều này có nghĩa là số hạng cuối cùng có chỉ số $n = N - 1$ với $N = \lfloor \frac1x \rfloor$. Theo @eq:asxp-two-bounds, khi đó sai số nằm giữa $\frac{1}{2 + x}$ lần và 1 lần số hạng bị bỏ đầu tiên. Vậy cận @eq:asxp-best không thể được cải thiện nhiều.

| $x$ | $N$ | Sai số $\lvert R_N(x) \rvert$ | Số hạng bị bỏ đầu tiên | Cận @eq:asxp-best |
| --- | --- | --- | --- | --- |
| $0.2$ | $5$ | $1.83 \cdot 10^{-2}$ | $3.84 \cdot 10^{-2}$ | $4.10 \cdot 10^{-2}$ |
| $0.1$ | $10$ | $1.77 \cdot 10^{-4}$ | $3.63 \cdot 10^{-4}$ | $3.90 \cdot 10^{-4}$ |
| $0.05$ | $20$ | $1.15 \cdot 10^{-8}$ | $2.32 \cdot 10^{-8}$ | $2.51 \cdot 10^{-8}$ |

Quy tắc này không cần công thức nào cho các số hạng. Trong gói chương trình Go `examples/N23/asymptotics`, hàm sau đây dừng ở số hạng đầu tiên nhỏ hơn số hạng đứng ngay sau nó.

```go file=examples/N23/asymptotics/asymptotics.go region=best
func SumBest(term func(n int) float64) (sum float64, n int, omitted float64) {
    t := term(0)
    for t != 0 {
        next := term(n + 1)
        if math.Abs(next) > math.Abs(t) {
            break
        }
        sum += t
        t = next
        n++
    }
    return sum, n, math.Abs(t)
}
```

Khi số các số hạng cố định, sai số có cỡ một lũy thừa của $x$. Với cách ngắt tối ưu, sai số nhỏ cỡ hàm mũ, như $e^{-1/x}$. Trong @sec:asxp-definition, các lũy thừa của $x$ không nhìn thấy hàm $e^{-1/x}$. Tổng riêng tốt nhất đạt đến cỡ này, nhưng không đi xa hơn.

## Quanh điểm 0

Hàm $S(x)$ có dáng điệu thế nào với $x$ phức? Hàm dưới dấu tích phân có một cực điểm tại $t = -\frac1x$. Với $x$ thuộc mặt phẳng có vết cắt, cực điểm này không nằm trên đường $[0, \infty)$. Nếu $x$ tiến đến nửa trục âm thì cực điểm tiến đến đường lấy tích phân, và ta phải quay đường ra xa cực điểm. @fig:asxp-jump cho thấy hai phía.

::: figure fig:asxp-jump {fig=n23-asxp-jump width=1}
Bên trái: mặt phẳng của $x$ với vết cắt $(-\infty, 0]$. Có thể đi tới điểm $-y$ từ phía trên, với giới hạn $S_+(-y)$, và từ phía dưới, với giới hạn $S_-(-y)$. Bên phải: mặt phẳng của $t$. Đường ứng với $S_+$ đi phía dưới cực điểm $t = \frac1y$ của hàm dưới dấu tích phân, và đường ứng với $S_-$ đi phía trên cực điểm này. Hiệu của hai giới hạn là một tích phân quanh cực điểm.
:::

::: proposition prop:asxp-euler-jump (Bước nhảy và hình quạt rộng hơn) {lean="none: Mathlib chỉ có định lý thặng dư trong các trường hợp đặc biệt"}
1. Tích phân @eq:asxp-integral hội tụ với mỗi $x$ thuộc mặt phẳng có vết cắt, và $S$ chỉnh hình trên đó. Với $y > 0$, các giới hạn $S_\pm(-y) = \lim_{\varepsilon \to 0+} S(-y \pm i\varepsilon)$ tồn tại, và
$$ S_+(-y) - S_-(-y) = - \frac{2\pi i}{y} \, e^{-1/y} . $$ {#eq:asxp-jump}
2. Hàm $S$ có một thác triển $\tilde S$ lên các điểm $x = r e^{i\theta}$ với $r > 0$ và $|\theta| < \frac{3\pi}2$ trên mặt Riemann của lôgarit. Với $0 < \delta < \pi$, $|\theta| \le \frac{3\pi}2 - \delta$ và mỗi $N \ge 0$
$$ \Big| \tilde S(x) - \sum_{n=0}^{N-1} (-1)^n n! \, x^n \Big| \le \frac{N! \, |x|^N}{(\sin \frac\delta2)^{N+2}} . $$ {#eq:asxp-large-sector}
3. Với $\pi < \theta < \frac{3\pi}2$, ta có $\tilde S(x) = S(x) + \frac{2\pi i}{x} \, e^{1/x}$. Ở đây $S(x)$ ở vế phải là giá trị trong mặt phẳng có vết cắt.
:::

::: proof
*Quay các đường.* Với $|\varphi| < \frac\pi2$ đặt
$$ S^{[\varphi]}(x) = \int_{\arg t = \varphi} \frac{e^{-t}}{1 + xt} \, dt . $$
Trên đường này $|e^{-t}| = e^{-|t| \cos \varphi}$, và $1 + xt \ne 0$ nếu $\theta + \varphi$ không phải là một bội lẻ của $\pi$. Với $-\pi < \theta + \varphi < \pi$, tích phân hội tụ, và là hàm chỉnh hình theo $x$ do @lem:gmfn-parameter. Với $\varphi = 0$, đây là $S$ trên mặt phẳng có vết cắt.

Cho $\varphi_1 < \varphi_2$ cùng thỏa mãn $-\pi < \theta + \varphi_j < \pi$. Khi đó $1 + xt \ne 0$ trong hình quạt đóng giữa hai đường. Tích phân trên cung $|t| = \rho$ trong hình quạt này tiến tới 0 khi $\rho \to \infty$, vì trên cung đó $e^{-t}$ nhỏ cỡ hàm mũ. Vậy $S^{[\varphi_1]}(x) = S^{[\varphi_2]}(x)$ theo @thm:cint-simply-connected. Như thế các hàm $S^{[\varphi]}$ khớp với nhau. Với mỗi $\theta$ thỏa mãn $|\theta| < \frac{3\pi}2$, có một góc $\varphi$ được phép. Điều này định nghĩa $\tilde S$.

*Cận.* Với $\theta + \varphi \in (-\pi, \pi)$, đồng nhất thức @eq:asxp-geometric với $u = xt$ cho, đối với tích phân trên tia,
$$ S^{[\varphi]}(x) - s_N(x) = (-x)^N \int_{\arg t = \varphi} \frac{t^N e^{-t}}{1 + xt} \, dt , $$
vì $\int_{\arg t = \varphi} t^n e^{-t} \, dt = n!$ nhờ cùng phép quay đường. Cho $0 \le \theta \le \frac{3\pi}2 - \delta$. Ta lấy $\varphi = 0$ nếu $\theta \le \pi - \frac\delta2$, và lấy $\varphi = -\frac\pi2 + \frac\delta2$ trong trường hợp còn lại. Trong cả hai trường hợp, $|\theta + \varphi| \le \pi - \frac\delta2$. Một điểm $w$ với $|\arg w| \le \pi - \frac\delta2$ cách $-1$ một khoảng ít nhất $\sin \frac\delta2$, nên $|1 + xt| \ge \sin \frac\delta2$. Và $\cos \varphi \ge \sin \frac\delta2$, nên $\int_0^\infty s^N e^{-s \cos \varphi} \, ds = \frac{N!}{(\cos \varphi)^{N+1}} \le \frac{N!}{(\sin \frac\delta2)^{N+1}}$. Tích của các cận này là @eq:asxp-large-sector. Với $\theta < 0$, ta lấy liên hợp.

*Bước nhảy.* Cố định $\varphi_0 \in (0, \frac\pi2)$. Với $x = -y + i\varepsilon$, góc $\theta$ nhỏ hơn $\pi$ một chút, và $\varphi = -\varphi_0$ được phép với mọi $\theta$ gần $\pi$. Vậy giới hạn là $S_+(-y) = S^{[-\varphi_0]}(-y)$. Tương tự, $S_-(-y) = S^{[\varphi_0]}(-y)$. Hiệu của chúng là tích phân của $\frac{e^{-t}}{1 - yt}$ trên đường đi từ vô cùng vào theo $\arg t = \varphi_0$ rồi đi ra vô cùng theo $\arg t = -\varphi_0$. Ta khép kín đường này bằng cung $|t| = \rho$ từ $-\varphi_0$ đến $\varphi_0$ ở bên phải. Đường cong đóng này đi vòng quanh $t = \frac1y$ một lần, ngược chiều kim đồng hồ. Thặng dư tại điểm đó là $-\frac1y e^{-1/y}$, và cung đóng góp 0 khi qua giới hạn. Định lý thặng dư (@thm:res-residue-theorem) cho @eq:asxp-jump.

*Bên kia vết cắt.* Xét $D(x) = \tilde S(x) - \frac{2\pi i}{x} e^{1/x}$ và hàm $\tilde S(x e^{-2\pi i})$ với $\pi - \varphi_0 < \theta < \frac{3\pi}2$. Cả hai đều chỉnh hình. Trên tia $\theta = \pi$, ta có $x = -y$ và $\frac{2\pi i}{x} e^{1/x} = -\frac{2\pi i}{y} e^{-1/y}$, nên theo @eq:asxp-jump cả hai hàm đều bằng $S_-(-y)$. Theo định lý đồng nhất (@thm:cif-identity), hai hàm trùng nhau ở mọi nơi. Với $\pi < \theta < \frac{3\pi}2$, hàm thứ hai là $S(x)$ trong mặt phẳng có vết cắt.
:::

::: example ex:asxp-jump (Giá trị tại -0.1)
Tại $x = -0.1$, mọi số hạng của chuỗi đều dương. Tổng của mười số hạng là $1.13159$, và tổng của mười một số hạng là $1.13195$. Hai giới hạn là
$$ S_\pm(-0.1) = 1.1314702 \mp 0.0014263 \, i . $$
Mọi tổng riêng đều thực, nhưng các giá trị của hàm thì không. Phần ảo là $\mp 10\pi \, e^{-10}$, bằng một nửa bước nhảy. Không tổng riêng nào cho thấy được phần ảo này. Phần này nhỏ hơn mọi lũy thừa của $x$, nhưng ở gần $x = -0.1$, nó lớn hơn sai số của phần thực, và sai số đó là $1.2 \cdot 10^{-4}$ với mười số hạng.
:::

## Hiện tượng Stokes

Ta theo dõi $\tilde S(x)$ trên một đường tròn nhỏ $|x| = r$, từ $\theta = 0$ trở lên. Theo @eq:asxp-large-sector, hàm này có cùng khai triển $1 - x + 2! \, x^2 - \cdots$ cho đến khi $\theta$ đến gần $\frac{3\pi}2$. Nhưng tại $\theta = \pi$ có một điều xảy ra mà khai triển này không cho thấy được. Với $\theta < \pi$, hàm là $S(x)$. Với $\theta > \pi$, hàm là
$$ \tilde S(x) = S(x) + \frac{2\pi i}{x} \, e^{1/x} . $$ {#eq:asxp-connection}

Tại $\theta = \pi$, số hạng mới nhỏ đến mức nhỏ nhất có thể, vì $\frac1x = -\frac1r$. Số hạng này nhỏ hơn mọi bậc của thang, nên khi số các số hạng cố định, nó ẩn sau sai số của tổng riêng nếu $r$ nhỏ. Độ lớn của nó là $\frac{2\pi}r e^{\cos \theta / r}$, và độ lớn này tăng khi $\theta$ tăng từ $\pi$ đến $2\pi$. Tại $\theta = \frac{3\pi}2$, độ lớn là $\frac{2\pi}r$, và không còn nhỏ nữa. Với $\frac{3\pi}2 < \theta < \frac{5\pi}2$, số hạng này lớn cỡ hàm mũ. Vế phải của @eq:asxp-connection vẫn cho thác triển của $\tilde S$ ở đó, nhưng chuỗi không phải là khai triển của thác triển này. Vậy góc $\frac{3\pi}2$ trong @prop:asxp-euler-jump là tốt nhất có thể.

Đây là **hiện tượng Stokes**. Cùng một hàm chỉnh hình cần những tổ hợp khác nhau của một khai triển phân kỳ và một hàm mũ trong những hình quạt khác nhau. Hệ số của hàm mũ thay đổi trên một tia mà tại đó hàm mũ nhỏ nhất, và ở đó các lũy thừa của $x$ không nhìn thấy hàm mũ. Trên cùng tia ấy, mọi số hạng của chuỗi phân kỳ có cùng dấu, hoặc cùng acgumen. Ta gọi tia đó là một *đường Stokes*. Sự thay đổi này làm cho hàm liên tục, chứ không làm cho hàm gián đoạn. Bước nhảy của tích phân $S$ và số hạng mới triệt tiêu lẫn nhau.

Stokes tìm ra điều này đối với các nghiệm của $w'' = xw$, phương trình Airy. Một phép đổi biến đưa phương trình này về dạng của @thm:asxp-irregular (@exr:asxp-liouville). Một nghiệm giảm về 0 khi $x \to +\infty$. Nếu bạn đi theo nghiệm này vòng quanh vô cùng, một bội của nghiệm kia xuất hiện theo cùng cách như số hạng trong @eq:asxp-connection. Phương trình là tuyến tính, nên bội này là một hằng số. Hằng số đó được gọi là một *nhân tử Stokes*. Đối với $S$, nhân tử này là $2\pi i$. Chương 6 tính các khai triển của các hàm Airy ở cả hai phía của 0.

::: pitfall pit:asxp-hidden (Các số hạng nhỏ có thể tăng)
Một hàm mũ nhỏ hơn mọi bậc của thang theo một hướng có thể là số hạng lớn nhất theo một hướng khác. Nếu bạn biết $f \sim \sum a_n z^n$ trong một hình quạt thì bạn không biết gì về $f$ ở ngoài hình quạt đó. Hãy luôn viết hình quạt bên cạnh khai triển.
:::

::: check chk:asxp-stokes
1. Bạn cần bao nhiêu số hạng của chuỗi để có xấp xỉ tốt nhất của $S(0.04)$, và @eq:asxp-best bảo đảm sai số nào?
2. Tính phần ảo của $S_+(-0.2)$.
3. Với những $\theta$ nào thỏa mãn $0 \le \theta < 3\pi$ thì số hạng $\frac{2\pi i}{x} e^{1/x}$ tiến tới 0 khi $x = re^{i\theta} \to 0$?
:::
