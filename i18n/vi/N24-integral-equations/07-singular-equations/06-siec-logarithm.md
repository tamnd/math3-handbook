---
title: "Nhân lôgarit"
source: content/N24-integral-equations/07-singular-equations/06-siec-logarithm.md
source_hash: "2d1b6db5"
translator: agent
reviewed_by: ""
---

Một dải kim loại mỏng nằm trên khoảng $[-1, 1]$ của mặt phẳng và mang điện tích. Các điện tích tự sắp xếp thế nào nếu dải có thế vị $f$? Thế vị của một điện tích đơn vị tại $t$ là một bội của $-\log|x - t|$ (Chương 5). Vậy ta phải giải
$$ (L\varphi)(x) = -\frac1\pi \int_{-1}^1 \log|x - t| \, \varphi(t) \, dt = f(x) \qquad (-1 < x < 1) . $$ {#eq:siec-symm}
Đây là một phương trình loại một với nhân kỳ dị yếu, và $L$ là một toán tử compact. Một phương trình có dạng này trên một khoảng hoặc trên một đường cong kín là **phương trình Symm**. G. T. Symm dùng phương trình này năm 1963 để giải các bài toán thế vị trên máy tính [@symm1963]. Trên một khoảng, phương trình còn mang tên Torsten Carleman, người đã giải nó bằng một công thức năm 1922 [@carleman1922].

Phương trình này gần với mục trước, vì đạo hàm của $-\log|x - t|$ theo $x$ là $\frac{1}{t - x}$.

## Lại dùng các đa thức Chebyshev

Trên đường tròn, lôgarit có một chuỗi Fourier đơn giản. Với $0 < r < 1$, phần thực của $-\log(1 - z) = \sum \frac{z^n}{n}$ tại $z = re^{iu}$ là $-\log|1 - re^{iu}| = \sum_{n \ge 1} \frac{r^n}{n} \cos nu$. Cho $r \to 1$. Vế trái hội tụ trong $L^2(-\pi, \pi)$ theo định lý hội tụ bị trội, vì $|1 - e^{iu}| \le |1 - re^{iu}| + (1 - r) \le 2|1 - re^{iu}|$. Vậy
$$ -\log \Big| 2 \sin \frac u2 \Big| = -\log|1 - e^{iu}| = \sum_{n=1}^\infty \frac{\cos nu}{n} \quad \text{trong } L^2(-\pi, \pi) . $$ {#eq:siec-log-series}
Với toán tử lôgarit $S_0$ của @eq:layr-single trên đường tròn đơn vị, điều này có nghĩa là
$$ S_0 e^{ins} = \frac{1}{2|n|} \, e^{ins} \quad (n \ne 0) , \qquad S_0 1 = 0 , $$ {#eq:siec-log-circle}
như trong @ex:layr-single-circle. Trong mục này, $S_0$ luôn là toán tử của Chương 5.

::: proposition prop:siec-log-chebyshev (Lôgarit và các đa thức Chebyshev) {lean="none: một tích phân có lôgarit mà thư viện không có"}
1. Với $-1 \le x \le 1$,
$$ -\frac1\pi \int_{-1}^1 \log|x - t| \, \frac{T_n(t)}{\sqrt{1 - t^2}} \, dt = \begin{cases} \log 2 & \text{nếu } n = 0 , \\ \dfrac{T_n(x)}{n} & \text{nếu } n \ge 1 . \end{cases} $$ {#eq:siec-log-chebyshev}
2. Toán tử $L$ là một toán tử bị chặn từ $\mathcal{L}$ vào $C[-1, 1]$. Với $\varphi \in \mathcal{L}$ và $x, y \in (-1, 1)$,
$$ (L\varphi)(x) - (L\varphi)(y) = \int_y^x (T\varphi)(v) \, dv . $$ {#eq:siec-log-derivative}
Vậy $(L\varphi)' = T\varphi$ tại mỗi điểm nếu $\varphi$ còn liên tục Hölder địa phương.
:::

::: proof
*Phần 1.* Đặt $x = \cos\theta_0$ và $t = \cos\theta$. Khi đó
$$ |\cos\theta_0 - \cos\theta| = \frac12 \, \Big| 2 \sin \frac{\theta - \theta_0}{2} \Big| \, \Big| 2 \sin \frac{\theta + \theta_0}{2} \Big| . $$
Với hàm chẵn $h$ của @eq:siec-even, điều này cho
$$ (L\varphi)(\cos\theta_0) = \frac{\log 2}{\pi} \int_0^\pi h(\theta) \, d\theta - \frac1\pi \int_{-\pi}^\pi \log \Big| 2 \sin \frac{\theta - \theta_0}{2} \Big| \, h(\theta) \, d\theta . $$ {#eq:siec-log-to-circle}
Số hạng cuối là $2(S_0h)(\theta_0)$ trên đường tròn đơn vị. Với $\varphi = \frac{T_n}{\sqrt{1 - t^2}}$, ta có $h(\theta) = \cos n\theta$. Nếu $n = 0$, thì số hạng thứ nhất là $\log 2$ và số hạng thứ hai bằng 0. Nếu $n \ge 1$, thì số hạng thứ nhất bằng 0 và số hạng thứ hai là $\frac1n \cos n\theta_0$.

*Phần 2.* Theo @eq:siec-log-to-circle và bất đẳng thức Cauchy-Schwarz, $|L\varphi| \le M \lVert \varphi \rVert_{\mathcal{L}}$, vì lôgarit bình phương khả tích và có cùng một chuẩn với mọi $\theta_0$. Với một tổng hữu hạn $\varphi = \frac{1}{\sqrt{1 - t^2}} \sum a_n T_n$, phần 1 cho thấy $L\varphi$ là một đa thức có đạo hàm $\sum_{n \ge 1} \frac{a_n}{n} T_n' = \sum_{n \ge 1} a_n U_{n-1} = T\varphi$. Ở đây $T_n' = nU_{n-1}$ suy ra từ $T_n(\cos\theta) = \cos n\theta$. Vậy @eq:siec-log-derivative đúng với các tổng hữu hạn. Các tổng này trù mật trong $\mathcal{L}$, và cả hai vế đều liên tục theo $\varphi$, vì $\int |T\varphi| \le \sqrt\pi \, \lVert T\varphi \rVert_{\mathcal{L}}$. Nếu $\varphi$ liên tục Hölder địa phương, thì $T\varphi$ liên tục theo @lem:siec-principal-value, và ta có thể lấy đạo hàm.
:::

Vậy mật độ $\frac{1}{\pi\sqrt{1 - t^2}}$ có tổng điện tích 1 cho thế vị là hằng số trên dải. Đó là mật độ cân bằng của khoảng. Các điện tích dồn về các đầu mút (@fig:siec-log).

::: figure fig:siec-log {fig=n24-siec-log width=0.95}
Bên trái: mật độ $\frac{1}{\sqrt{1 - t^2}}$. Bên phải: thế vị lôgarit $L\varphi$ của nó trên đường thẳng. Thế vị này có giá trị không đổi $\log 2$ trên khoảng, và giảm ở bên ngoài. @exr:siec-log-outside hỏi công thức ở bên ngoài.
:::

## Độ dài ngoại lệ

Trên một khoảng có độ dài khác, xuất hiện một con số không chỉ là chuyện tỉ lệ. Cho $J = [c - h, c + h]$ có độ dài $\ell = 2h$. Ta tìm các mật độ $\varphi$ trên $J$ với
$$ \int_J |\varphi(t)|^2 \sqrt{h^2 - (t - c)^2} \, dt < \infty . $$ {#eq:siec-interval-class}

::: theorem thm:siec-symm (Phương trình Symm trên một khoảng) {lean="none: dựa trên prop:siec-log-chebyshev"}
Cho $f$ là một hàm trên $J$ có dạng
$$ f(x) = \sum_{n=0}^\infty f_n \, T_n \Big( \frac{x - c}{h} \Big) , \qquad \sum_{n=1}^\infty n^2 |f_n|^2 < \infty . $$ {#eq:siec-symm-data}
Xét phương trình
$$ -\frac1\pi \int_J \log|x - t| \, \varphi(t) \, dt = f(x) \qquad (x \in J) $$ {#eq:siec-symm-interval}
với các hàm $\varphi$ thỏa mãn @eq:siec-interval-class.

1. Nếu $\ell \ne 4$, thì có đúng một nghiệm,
$$ \varphi(t) = \frac{1}{\sqrt{h^2 - (t - c)^2}} \bigg( \frac{f_0}{\log(4/\ell)} + \sum_{n=1}^\infty n f_n \, T_n \Big( \frac{t - c}{h} \Big) \bigg) . $$ {#eq:siec-symm-solution}
2. Nếu $\ell = 4$, thì có nghiệm khi và chỉ khi $f_0 = 0$, tức là
$$ \int_J \frac{f(t)}{\sqrt{4 - (t - c)^2}} \, dt = 0 . $$ {#eq:siec-symm-condition}
Khi đó các nghiệm là $\varphi(t) = \dfrac{1}{\sqrt{4 - (t - c)^2}} \Big( C + \sum_{n \ge 1} n f_n \, T_n \big( \frac{t - c}{2} \big) \Big)$ với $C$ tùy ý.
3. Nếu $f$ không có dạng @eq:siec-symm-data, thì không có nghiệm nào thỏa mãn @eq:siec-interval-class.
:::

::: proof
Đặt $x = c + hu$, $t = c + hv$ và $\chi(v) = h \, \varphi(c + hv)$. Khi đó @eq:siec-interval-class nói rằng $\chi \in \mathcal{L}$, và vế trái của @eq:siec-symm-interval là
$$ -\frac1\pi \int_{-1}^1 \big( \log h + \log|u - v| \big) \chi(v) \, dv = -\frac{\log h}{\pi} \int_{-1}^1 \chi \, dv + (L\chi)(u) . $$
Cho $\chi = \frac{1}{\sqrt{1 - v^2}} \sum a_n T_n$. Theo @eq:siec-mean và @prop:siec-log-chebyshev, vế trái là
$$ a_0 \log \frac2h + \sum_{n=1}^\infty \frac{a_n}{n} \, T_n(u) , $$ {#eq:siec-symm-diagonal}
trong đó tổng hội tụ đều, vì $L$ bị chặn từ $\mathcal{L}$ vào $C[-1, 1]$. Với $u = \cos\theta$, đây là một chuỗi Fourier, nên hàm này xác định các hệ số. Do đó $\varphi$ là một nghiệm khi và chỉ khi $f$ có một khai triển với $f_0 = a_0 \log \frac2h$ và $f_n = \frac{a_n}{n}$ khi $n \ge 1$. Ta có $\sum |a_n|^2 < \infty$ khi và chỉ khi $\sum n^2|f_n|^2 < \infty$, và $\log\frac2h = \log\frac4\ell$ bằng 0 chỉ khi $\ell = 4$. Điều này cho cả ba phần. Điều kiện $f_0 = 0$ là @eq:siec-symm-condition theo công thức $f_0 = \frac1\pi \int_0^\pi f(c + h\cos\theta) \, d\theta$.
:::

Vì sao là 4? Mật độ $\frac{1}{\pi\sqrt{h^2 - (t - c)^2}}$ có tổng điện tích 1. Theo @eq:siec-symm-diagonal với $a_0 = \frac1\pi$, thế vị của mật độ này trên $J$ theo nghĩa của Chương 5, với hệ số $\frac{1}{2\pi}$, là $\frac{1}{2\pi} \log\frac2h$. Đây là một hằng số. Chương 5 chỉ định nghĩa dung lượng cho các đường cong kín. Ta định nghĩa dung lượng của một khoảng theo cùng cách, bằng @eq:layr-capacity. Khi đó
$$ c(J) = \frac h2 = \frac\ell4 . $$ {#eq:siec-interval-capacity}
Vậy khoảng ngoại lệ là khoảng có dung lượng 1, giống như với các đường cong kín trong @thm:layr-equilibrium. @exr:siec-capacity tìm lại cũng số ấy từ các elip.

::: example ex:siec-symm (Ba khoảng)
*Khoảng $[-1, 1]$ với $f = 1$.* Ở đây $\ell = 2$ và $f_0 = 1$, nên $\varphi(t) = \dfrac{1}{\log 2 \, \sqrt{1 - t^2}}$. Tổng điện tích là $\frac{\pi}{\log 2} = 4.5324$.

*Khoảng $[-2, 2]$ với $f = 1$.* Ở đây $\ell = 4$ và $f_0 = 1 \ne 0$. Không có nghiệm nào. Tổng điện tích của nghiệm trên một khoảng ngắn hơn, $\frac{\pi}{\log(4/\ell)}$, tăng không bị chặn khi $\ell \to 4$.

*Khoảng $[-2, 2]$ với $f(x) = x$.* Bây giờ $f = 2T_1(\frac x2)$, nên $f_0 = 0$ và $f_1 = 2$. Các nghiệm là $\varphi(t) = \dfrac{t + C}{\sqrt{4 - t^2}}$.
:::

::: algorithm alg:siec-symm (Phương trình Symm bằng các đa thức Chebyshev)
Đầu vào: hàm `f`, nửa độ dài `h` của khoảng $[-h, h]$, và số hệ số `n`. Hàm `Cosines` tính các hệ số của $f(hu)$ từ các giá trị tại các không điểm của $T_n$. Với $\theta_j = \frac{\pi(2j - 1)}{2n}$, các hệ số này là $\frac2n \sum_{j=1}^n f(h\cos\theta_j) \cos k\theta_j$ khi $k \ge 1$, và bằng một nửa biểu thức ấy khi $k = 0$. Đầu ra: các hệ số $d_k$ với $\varphi(t) = \frac{1}{\sqrt{h^2 - t^2}} \sum_k d_k T_k(\frac th)$. Đây là hàm `Symm` của gói `examples/N24/singular`.

```go file=examples/N24/singular/singular.go region=symm
d := Density(Cosines(func(u float64) float64 { return f(h * u) }, n))
for k := 1; k < n; k++ {
    d[k] *= float64(k)
}
d[0] /= math.Log(2 / h)
return d
```
:::

Chương trình cho các giá trị sau của tổng điện tích $\int_J \varphi \, dt$ với $f = 1$:

| độ dài $\ell$ | 1 | 2 | 3.9 | 3.99 | 4.01 | 4.1 | 8 |
|---|---|---|---|---|---|---|---|
| điện tích | 2.2662 | 4.5324 | 124.0863 | 1255.0656 | -1258.2072 | -127.2280 | -4.5324 |

Với $\ell > 4$, điện tích là âm, mặc dù thế vị trên dải là dương. Trong mặt phẳng, thế vị không bằng 0 ở vô cực, và dấu của nó phụ thuộc vào đơn vị độ dài.

::: pitfall pit:siec-units (Mét hay foot)
Độ dài ngoại lệ là 4 theo đơn vị mà ta dùng để đo. Một dải dài 4 m không gây khó khăn gì nếu đo bằng foot. Vậy sự thất bại là một tính chất của lôgarit $\log|x - t|$, mà đối số của nó đáng lẽ không được có đơn vị. Trong một chương trình, ta chọn đơn vị sao cho khoảng hoặc đường cong nhỏ hơn nhiều so với cỡ ngoại lệ. Một cách khác là tìm $\varphi$ và một hằng số $\omega$ sao cho $L\varphi = f + \omega$ và $\int \varphi \, dt = 0$. Với khoảng, cách này cho $a_0 = 0$ và $\omega = -f_0$, với mỗi độ dài.
:::

## Đường cong kín

Trên một đường cong kín $\Gamma$, ta dùng toán tử $S_0$ của @eq:layr-single. Chương 5 đã tìm hạt nhân trong $C(\Gamma)$. Bây giờ ta cũng có thể nói với những $f$ nào thì có nghiệm. Gọi $H^1(\Gamma)$ là không gian các hàm $f$ trên $\Gamma$ với
$$ f(\gamma(s)) = \sum_{n \in \mathbb{Z}} \hat f_n e^{ins} , \qquad \lVert f \rVert_{H^1}^2 = \sum_{n \in \mathbb{Z}} (1 + n^2) \, |\hat f_n|^2 < \infty . $$ {#eq:siec-sobolev}
Đó là một không gian Hilbert, vì $f \mapsto \big( \sqrt{1 + n^2} \, \hat f_n \big)$ biến nó lên $\ell^2(\mathbb{Z})$. Không gian này chứa mỗi $f$ mà $f \circ \gamma$ có đạo hàm liên tục, và với các hàm ấy, $\lVert f \rVert_{H^1}^2 = \frac{1}{2\pi} \big( \lVert f \circ \gamma \rVert^2 + \lVert (f \circ \gamma)' \rVert^2 \big)$ với chuẩn của $L^2(-\pi, \pi)$ (@prop:fser-derivative).

::: theorem thm:siec-symm-curve (Phương trình Symm trên một đường cong kín) {lean="none: dựa trên các thế vị lớp và toán tử S, mà thư viện không có"}
Cho $\Gamma$ là một đường cong kín thuộc lớp $C^2$ với dung lượng $c(\Gamma)$ và mật độ cân bằng $\psi_0$. Toán tử $S_0 \colon L^2(\Gamma) \to H^1(\Gamma)$ bị chặn, và là một toán tử Fredholm có chỉ số 0.

1. Nếu $c(\Gamma) \ne 1$, thì $S_0$ là đơn ánh và toàn ánh, và nghịch đảo của nó bị chặn.
2. Nếu $c(\Gamma) = 1$, thì hạt nhân của $S_0$ được sinh bởi $\psi_0$, và ảnh gồm mọi $f \in H^1(\Gamma)$ với $\int_\Gamma f\psi_0 \, ds = 0$.

Vậy $S_0$ biến $L^2(\Gamma)$ lên $H^1(\Gamma)$ khi và chỉ khi $c(\Gamma) \ne 1$.
:::

::: proof
Kế hoạch có ba bước. Trước hết ta so sánh $\Gamma$ với đường tròn đơn vị, nơi $S_0$ có dạng đường chéo, và tìm được chỉ số. Sau đó ta tìm hạt nhân đối với các mật độ có tổng điện tích 0. Cuối cùng, ta xử lý tổng điện tích bằng $\psi_0$.

*Bước 1. Chỉ số bằng 0.* Với $\psi \in L^2(\Gamma)$, đặt $g(\sigma) = \psi(\gamma(\sigma)) \, |\gamma'(\sigma)|$. Ánh xạ $\psi \mapsto g$ bị chặn và có nghịch đảo bị chặn, từ $L^2(\Gamma)$ vào $L^2(-\pi, \pi)$. Với
$$ q(s, \sigma) = \frac{\gamma(s) - \gamma(\sigma)}{2 \sin\frac{s - \sigma}{2}} $$ {#eq:siec-quotient}
ta có $(S_0\psi)(\gamma(s)) = (\Lambda g)(s) + (Rg)(s)$, trong đó
$$ (\Lambda g)(s) = -\frac{1}{2\pi} \int_{-\pi}^\pi \log \Big| 2 \sin\frac{s - \sigma}{2} \Big| \, g(\sigma) \, d\sigma , \qquad (Rg)(s) = -\frac{1}{2\pi} \int_{-\pi}^\pi \log|q(s, \sigma)| \, g(\sigma) \, d\sigma . $$
Theo @eq:siec-log-circle, $\Lambda e^{ins} = \frac{1}{2|n|} e^{ins}$ với $n \ne 0$, và $\Lambda 1 = 0$. Vậy $\Lambda$ bị chặn từ $L^2(-\pi, \pi)$ vào $H^1$. Hạt nhân của $\Lambda$ gồm các hằng số, và ảnh của nó là tập mọi $f \in H^1$ với $\hat f_0 = 0$. Hạt nhân và không gian thương đều có số chiều 1, và chỉ số của $\Lambda$ bằng 0.

Ta chỉ ra rằng $R$ là compact từ $L^2(-\pi, \pi)$ vào $H^1$. Hàm $|q|$ liên tục trên $\mathbb{R}^2$ với $|q(s, s)| = |\gamma'(s)|$. Hàm này có chu kỳ $2\pi$ theo cả hai biến, và không bao giờ bằng 0. Vậy $\log|q|$ liên tục. Với $s \ne \sigma$, đạo hàm của nó là
$$ \partial_s \log|q(s, \sigma)| = \operatorname{Re} \Big( \frac{\gamma'(s)}{\gamma(s) - \gamma(\sigma)} - \frac12 \cot\frac{s - \sigma}{2} \Big) = \operatorname{Re} w(\sigma, s) $$ {#eq:siec-log-quotient}
với hàm $w$ của @eq:plem-difference-kernel, trong đó hai biến đổi chỗ cho nhau. Theo @prop:plem-hilbert-kernel, $w$ liên tục ở mọi nơi. Vậy $\log|q|$ có đạo hàm liên tục theo $s$, kể cả tại $s = \sigma$, và
$$ (Rg)'(s) = -\frac{1}{2\pi} \int_{-\pi}^\pi \operatorname{Re} w(\sigma, s) \, g(\sigma) \, d\sigma . $$
Các toán tử $g \mapsto Rg$ và $g \mapsto (Rg)'$ có nhân liên tục, nên cả hai đều là compact trên $L^2(-\pi, \pi)$. Từ một dãy bị chặn, ta có thể chọn một dãy con $g_j$ sao cho $Rg_j$ và $(Rg_j)'$ hội tụ trong $L^2(-\pi, \pi)$. Theo công thức của chuẩn ở sau @eq:siec-sobolev, $Rg_j$ là một dãy Cauchy trong $H^1$, và hội tụ ở đó. Vậy $R$ là compact. Theo @thm:fred-index-stable, toán tử $\Lambda + R$ là một toán tử Fredholm có chỉ số 0, và $S_0$ cũng vậy.

*Bước 2. Tổng điện tích 0.* Cho $\psi \in L^2(\Gamma)$ với $S_0\psi = 0$ trên $\Gamma$ và $\int_\Gamma \psi \, ds = 0$. Ta chỉ ra rằng $\psi = 0$. Thế vị $u = S_0\psi$ liên tục trong mặt phẳng. Thật vậy, theo bất đẳng thức Cauchy-Schwarz, phần của tích phân trên $|x - y| < \varepsilon$ tiến tới 0 đều theo $x$. Thế vị này điều hòa trong phần bù của $\Gamma$, và $u(x) \to 0$ khi $|x| \to \infty$, vì tổng điện tích bằng 0. Vì $u = 0$ trên $\Gamma$, nguyên lý cực đại cho phần thực và phần ảo cho $u = 0$ ở miền trong và ở miền ngoài.

Bây giờ ta viết các điểm dưới dạng số phức. Với $z \notin \Gamma$, ta có $\big( \partial_x - i\partial_y \big) \log|z - \tau| = \frac{1}{z - \tau}$. Với $|d\tau| = \overline{\theta(\tau)} \, d\tau$, trong đó $\theta$ là vectơ tiếp tuyến đơn vị, điều này cho
$$ 0 = (\partial_x - i\partial_y) u(z) = \frac{1}{2\pi} \int_\Gamma \frac{\psi(\tau)}{\tau - z} \, |d\tau| = i \cdot \frac{1}{2\pi i} \int_\Gamma \frac{\overline{\theta(\tau)} \, \psi(\tau)}{\tau - z} \, d\tau . $$
Vậy tích phân Cauchy của mật độ $\bar\theta\psi$ bằng 0 ở miền trong và ở miền ngoài. Theo phần 3 của @thm:plem-l2, $S(\bar\theta\psi) = \bar\theta\psi$ và $S(\bar\theta\psi) = -\bar\theta\psi$. Do đó $\psi = 0$.

*Bước 3. Hai trường hợp.* Nhân của $S_0$ là thực và đối xứng, nên $\int_\Gamma (S_0\psi) \chi \, ds = \int_\Gamma \psi \, (S_0\chi) \, ds$. Với $\chi = \psi_0$, ta có $S_0\psi_0 = V$ trên $\Gamma$ (@thm:layr-equilibrium), nên
$$ \int_\Gamma (S_0\psi) \, \psi_0 \, ds = V \int_\Gamma \psi \, ds . $$ {#eq:siec-charge}
Theo @eq:layr-capacity, $V = 0$ khi và chỉ khi $c(\Gamma) = 1$.

Giả sử $V \ne 0$. Nếu $S_0\psi = 0$, thì $\int_\Gamma \psi \, ds = 0$ theo @eq:siec-charge, và $\psi = 0$ theo Bước 2. Vậy hạt nhân là $\{0\}$. Vì chỉ số bằng 0, $S_0$ là toàn ánh. Nghịch đảo của nó bị chặn theo @thm:omap-bounded-inverse.

Giả sử $V = 0$. Khi đó $S_0\psi_0 = 0$. Nếu $S_0\psi = 0$, thì mật độ $\psi - \big( \int_\Gamma \psi \, ds \big) \psi_0$ có tổng điện tích 0 và có thế vị 0 trên $\Gamma$. Theo Bước 2, mật độ này bằng 0. Vậy hạt nhân được sinh bởi $\psi_0$, và ảnh có đối chiều 1. Theo @eq:siec-charge, ảnh là tập con của không gian con $\int_\Gamma f\psi_0 \, ds = 0$ của $H^1(\Gamma)$. Không gian con này không phải là toàn bộ không gian, vì nó không chứa $f = 1$. Vậy nó chính là ảnh.
:::

Định lý cho biết phương trình loại một này đặt chỉnh theo nghĩa nào. Xét như một toán tử từ $L^2(\Gamma)$ vào $L^2(\Gamma)$, $S_0$ là compact, và nghịch đảo của nó không bị chặn. Xét như một toán tử vào $H^1(\Gamma)$, nó có nghịch đảo bị chặn. Vậy nghiệm $\psi$ tốt ngang với đạo hàm của $f$. Các sai số của $f$ chỉ gây hại nếu đạo hàm của chúng lớn. Mục 12.6 giải phương trình này bằng một chương trình.

::: check chk:siec-logarithm
1. Giải $L\varphi = T_3$ trên $[-1, 1]$.
2. Với những $f$ nào có dạng $f(x) = px + q$ thì phương trình trên $[0, 4]$ có nghiệm?
3. Các nhân tử $\frac1n$ trong @eq:siec-log-chebyshev trông giống các trị riêng. Vì sao các hàm $T_n$ không phải là hàm riêng của $L$?
:::
