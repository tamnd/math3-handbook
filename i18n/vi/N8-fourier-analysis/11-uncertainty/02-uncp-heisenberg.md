---
title: "Bất đẳng thức Heisenberg"
source: content/N8-fourier-analysis/11-uncertainty/02-uncp-heisenberg.md
source_hash: "d22aa868"
translator: agent
reviewed_by: ""
---

Với $f \in L^2(\mathbb{R})$, $f \ne 0$, hàm $\frac{|f|^2}{\lVert f \rVert^2}$ là một mật độ xác suất. Trung bình của nó cho biết $f$ ở đâu, và độ lệch chuẩn của nó cho biết $f$ trải ra xa đến đâu từ đó.

::: definition def:uncp-spread (Trung bình và độ phân tán)
Cho $f \in L^2(\mathbb{R})$ với $f \ne 0$ và $xf \in L^2(\mathbb{R})$. Trung bình và độ phân tán của $f$ là
$$ \mu(f) = \frac{1}{\lVert f \rVert^2} \int_{\mathbb{R}} x \, |f(x)|^2 \, dx , \qquad \Delta(f) = \frac{\lVert (x - \mu(f)) f \rVert}{\lVert f \rVert} . $$ {#eq:uncp-spread}
Nếu $xf \notin L^2(\mathbb{R})$, ta đặt $\Delta(f) = \infty$.
:::

::: lean def:uncp-spread
:::

Tích phân thứ nhất hội tụ theo bất đẳng thức Cauchy-Schwarz. Một phép tịnh tiến của $f$ thay đổi $\mu(f)$ nhưng không thay đổi $\Delta(f)$, và một thừa số $e^{2\pi i \eta x}$ không thay đổi số nào.

## Bất đẳng thức cho các hàm Schwartz

Cho $f \in \mathcal{S}(\mathbb{R})$. Đạo hàm của $|f|^2 = \overline f f$ là $2 \operatorname{Re}(\overline f f')$. Tích phân từng phần cho
$$ \lVert f \rVert^2 = \int_{\mathbb{R}} |f(x)|^2 \, dx = -2 \operatorname{Re} \int_{\mathbb{R}} x \, \overline{f(x)} \, f'(x) \, dx \le 2 \, \lVert xf \rVert \, \lVert f' \rVert . $$ {#eq:uncp-parts}
Biến đổi của $f'$ là $2\pi i \xi \hat f$ (@prop:ftr-derivative), nên $\lVert f' \rVert = 2\pi \lVert \xi \hat f \rVert$ theo định lý Plancherel. Vậy $\lVert f \rVert^2 \le 4\pi \lVert xf \rVert \lVert \xi \hat f \rVert$. Để mở rộng điều này ra $L^2(\mathbb{R})$, ta cần một đạo hàm của $f$ dưới giả thiết duy nhất $\xi \hat f \in L^2(\mathbb{R})$.

::: lemma lem:uncp-derivative (Đạo hàm trong L²) {lean="none: Mathlib has no weak derivative in L2 by the transform"}
Cho $f \in L^2(\mathbb{R})$ với $\xi \hat f \in L^2(\mathbb{R})$. Cho $g \in L^2(\mathbb{R})$ là hàm có $\hat g = 2\pi i \xi \hat f$. Sau khi thay đổi trên một tập có độ đo không, $f$ liên tục, và $f(b) - f(a) = \int_a^b g(x) \, dx$ với mọi $a < b$.
:::

::: proof
Theo bất đẳng thức Cauchy-Schwarz cho $\frac{1}{1 + |\xi|}$ và $(1 + |\xi|) |\hat f|$, $\hat f$ khả tích. Vậy theo hai phần của @thm:plch-plancherel, $f$ hầu khắp nơi là biến đổi ngược của $\hat f$, được cho bởi tích phân, và hàm này liên tục. Ta lấy $f$ là hàm này. Vì $e^{2\pi i b \xi} - e^{2\pi i a \xi} = 2\pi i \xi \int_a^b e^{2\pi i x \xi} \, dx$, và tích phân cuối là liên hợp của biến đổi của $\mathbf{1}_{[a, b]}$,
$$ f(b) - f(a) = \int_{\mathbb{R}} \overline{\widehat{\mathbf{1}_{[a, b]}}(\xi)} \; 2\pi i \xi \hat f(\xi) \, d\xi = \langle \widehat{\mathbf{1}_{[a, b]}}, \hat g \rangle = \langle \mathbf{1}_{[a, b]}, g \rangle = \int_a^b g(x) \, dx , $$
theo phần 1 của @thm:plch-plancherel.
:::

Vậy trên mỗi khoảng bị chặn $f$ là tích phân của $g$, và các phần thực và phần ảo của nó liên tục tuyệt đối (@thm:ldiff-ftc).

::: theorem thm:uncp-heisenberg (Bất đẳng thức Heisenberg) {lean="none: Mathlib has no Heisenberg uncertainty inequality"}
Cho $f \in L^2(\mathbb{R})$ với $f \ne 0$. Khi đó
$$ \lVert f \rVert^2 \le 4\pi \, \lVert xf \rVert \, \lVert \xi \hat f \rVert , $$ {#eq:uncp-heisenberg}
trong đó một thừa số ở vế phải là $\infty$ nếu hàm của nó không nằm trong $L^2(\mathbb{R})$. Hơn nữa
$$ \Delta(f) \, \Delta(\hat f) \ge \frac{1}{4\pi} . $$ {#eq:uncp-heisenberg-spread}
:::

::: proof
Ta lấy tích phân từng phần trên $[-R, R]$, chứng tỏ rằng các số hạng biên dần đến $0$, rồi tịnh tiến và điều biến để có dạng thứ hai.

Không thừa số nào trong @eq:uncp-heisenberg bằng $0$, vì $xf = 0$ hầu khắp nơi chỉ với $f = 0$, và $\hat f \ne 0$ theo @thm:plch-plancherel. Vậy bất đẳng thức đúng nếu một thừa số là $\infty$. Cho cả hai hữu hạn, và lấy $f$ và $g$ như trong @lem:uncp-derivative. Tích của các hàm liên tục tuyệt đối trên $[-R, R]$ là liên tục tuyệt đối. Vậy $x|f|^2$ là tích phân của đạo hàm $|f|^2 + 2x \operatorname{Re}(\overline f g)$ của nó (@thm:ldiff-ftc), và
$$ R \big( |f(R)|^2 + |f(-R)|^2 \big) = \int_{-R}^{R} |f|^2 \, dx + 2 \operatorname{Re} \int_{-R}^R x \, \overline{f} \, g \, dx . $$ {#eq:uncp-boundary}
Các hàm $|f|^2$ và $x \overline f g$ khả tích, vì $f$, $xf$ và $g$ nằm trong $L^2(\mathbb{R})$. Vậy vế phải có một giới hạn $L$ khi $R \to \infty$, và $L \ge 0$ do vế trái. Nếu $L > 0$, thì $|f(R)|^2 + |f(-R)|^2 \ge \frac{L}{2R}$ với mọi $R$ lớn. Điều này mâu thuẫn với tính khả tích của $|f|^2$. Vậy $L = 0$, và
$$ \lVert f \rVert^2 = -2 \operatorname{Re} \langle xf, g \rangle \le 2 \, \lVert xf \rVert \, \lVert g \rVert = 4\pi \, \lVert xf \rVert \, \lVert \xi \hat f \rVert . $$ {#eq:uncp-cs}

Với dạng thứ hai ta có thể giả sử cả hai độ phân tán hữu hạn. Cho $h = \mu(f)$, $\eta = \mu(\hat f)$ và $k(x) = e^{-2\pi i \eta x} f(x + h)$. Theo @prop:ftr-rules, được mở rộng ra $L^2(\mathbb{R})$ do tính liên tục, $|\hat k(\xi)| = |\hat f(\xi + \eta)|$. Vậy $\lVert k \rVert = \lVert f \rVert$, $\lVert xk \rVert = \Delta(f) \lVert f \rVert$ và $\lVert \xi \hat k \rVert = \Delta(\hat f) \lVert f \rVert$. Bây giờ áp dụng @eq:uncp-heisenberg cho $k$.
:::

Bất đẳng thức @eq:uncp-heisenberg-spread là **nguyên lý bất định Heisenberg**. Trong cơ học lượng tử $|f|^2$ là mật độ của vị trí của một hạt, và $|\hat f|^2$ cho mật độ của động lượng $p = h\xi$ của nó, trong đó $h$ là hằng số Planck. Ở đó nó nói rằng tích của các độ lệch chuẩn của vị trí và động lượng ít nhất là $\frac{h}{4\pi}$.

::: proposition prop:uncp-equality (Trường hợp dấu bằng) {lean="none: Mathlib has no Heisenberg inequality and no case of equality"}
Cho $f \in L^2(\mathbb{R})$ với $f \ne 0$.

1. Trong @eq:uncp-heisenberg có dấu bằng khi và chỉ khi $f(x) = c \, e^{-\pi a x^2}$ hầu khắp nơi, với $a > 0$ và $c \ne 0$.
2. Trong @eq:uncp-heisenberg-spread có dấu bằng khi và chỉ khi $f(x) = c \, e^{2\pi i \eta x} e^{-\pi a (x - h)^2}$ hầu khắp nơi, với $a > 0$, $h, \eta \in \mathbb{R}$ và $c \ne 0$.
:::

::: proof
Cho có dấu bằng trong @eq:uncp-heisenberg. Cả hai thừa số hữu hạn, và @eq:uncp-cs là một đẳng thức. Vậy bất đẳng thức Cauchy-Schwarz là một đẳng thức với một tích trong âm, và $g = -\lambda x f$ với một hằng số $\lambda > 0$. Khi đó $g$ liên tục. Theo @lem:uncp-derivative $f$ khả vi với $f' = -\lambda x f$, nên $(f e^{\lambda x^2 / 2})' = 0$. Do đó $f = c \, e^{-\lambda x^2/2}$, và $a = \frac{\lambda}{2\pi}$.

Ngược lại, cho $f(x) = e^{-\pi a x^2}$. Khi đó $|f|^2 = e^{-2\pi a x^2}$ là một bội của mật độ chuẩn có phương sai $\frac{1}{4\pi a}$, nên $\lVert xf \rVert^2 = \frac{1}{4\pi a} \lVert f \rVert^2$. Biến đổi là một bội của $e^{-\pi \xi^2 / a}$, nên $\lVert \xi \hat f \rVert^2 = \frac{a}{4\pi} \lVert f \rVert^2$. Tích của các căn là $\frac{1}{4\pi} \lVert f \rVert^2$.

Phần 2 suy ra từ phần 1 cho hàm $k$ trong chứng minh của @thm:uncp-heisenberg. Với phần đảo, chú ý rằng hàm Gauss đã dời có các trung bình $h$ và $\eta$, nên $k$ của nó là một bội của $e^{-\pi a x^2}$.
:::

Vậy một hàm Gauss đã dời cho dấu bằng trong dạng thứ hai, nhưng không cho dấu bằng trong dạng thứ nhất.

## Ví dụ và tính toán

::: example ex:uncp-exponential (Hàm mũ hai phía)
Cho $f(x) = e^{-|x|}$. Khi đó $\lVert f \rVert^2 = 1$ và $\lVert xf \rVert^2 = 2 \int_0^\infty x^2 e^{-2x} \, dx = \frac12$. Theo @ex:ftr-four, $\xi \hat f(\xi) = \frac{2\xi}{1 + 4\pi^2\xi^2}$ nằm trong $L^2(\mathbb{R})$. Vậy @lem:uncp-derivative áp dụng được, với $g(x) = -\operatorname{sgn}(x) e^{-|x|}$, và $2\pi \lVert \xi \hat f \rVert = \lVert g \rVert = 1$. Cả hai trung bình bằng $0$, và
$$ \Delta(f) \, \Delta(\hat f) = \frac{1}{\sqrt2} \cdot \frac{1}{2\pi} = \frac{\sqrt2}{4\pi} = 0.1125395 . $$
Đây là $\sqrt2$ lần cận $\frac{1}{4\pi} = 0.0795775$. @fig:uncp-heisenberg cho thấy các độ phân tán như các hộp trong mặt phẳng của $x$ và $\xi$.
:::

::: figure fig:uncp-heisenberg {fig=n8-uncp-heisenberg width=0.9}
Các hộp $[-\Delta(f), \Delta(f)] \times [-\Delta(\hat f), \Delta(\hat f)]$. Bên trái: với $e^{-\pi x^2}$ (tô nền) và $e^{-\pi x^2/4}$ (nét đứt), cả hai có diện tích nhỏ nhất $\frac1\pi = 0.3183$. Bên phải: với $e^{-|x|}$, có diện tích $\frac{\sqrt2}{\pi} = 0.4502$, cùng đường cong chứa các đỉnh của các hộp có diện tích nhỏ nhất.
:::

Với hàm hộp $\mathbf{1}_{[-1/2, 1/2]}$, $\Delta(f) = \frac{1}{\sqrt{12}}$. Nhưng $|\xi \hat f(\xi)| = \frac{|\sin \pi \xi|}{\pi}$ không bình phương khả tích, nên $\Delta(\hat f) = \infty$. Một bước nhảy phải trả giá bằng một độ phân tán vô hạn của các tần số.

Tích phân cho $\lVert \xi \hat f \rVert$ hội tụ chậm khi $f$ có một điểm góc. Thuật toán dùng $\lVert f' \rVert = 2\pi \lVert \xi \hat f \rVert$ và các tỉ sai phân để thay thế.

::: algorithm alg:uncp-spreads (Hai độ phân tán bằng cầu phương)
1. đầu vào: $f$ có cả hai trung bình bằng $0$ và nhỏ ở ngoài $[-R, R]$, và một số $N$
2. đặt $h = \frac{2R}{N}$, $x_j = -R + jh$ và $y_j = f(x_j)$ với $j = 0, \dots, N$
3. đặt $n_0 = h \sum_j |y_j|^2$ và $n_1 = h \sum_j x_j^2 |y_j|^2$
4. đặt $n_2 = \frac1h \sum_{j < N} |y_{j+1} - y_j|^2$
5. trả về $\sqrt{n_1 / n_0}$ và $\frac{1}{2\pi} \sqrt{n_2 / n_0}$
:::

```go file=examples/N8/uncertainty/uncertainty.go region=spreads
h := 2 * r / float64(n)
var n0, n1, n2 float64
for j := 0; j <= n; j++ {
    x := -r + float64(j)*h
    y := f(x)
    n0 += h * y * y
    n1 += h * x * x * y * y
    if j < n {
        d := f(x+h) - y
        n2 += d * d / h
    }
}
return math.Sqrt(n1 / n0), math.Sqrt(n2/n0) / (2 * math.Pi)
```

Với $R = 20$ và $N = 100000$ các tích là $0.0795775$ cho hàm Gauss và $0.1125395$ cho $e^{-|x|}$. Với hàm hộp đầu ra thứ hai tăng không giới hạn: nó là $2.2508$ với $h = 10^{-2}$ và $22.508$ với $h = 10^{-4}$.

::: check chk:uncp-heisenberg
1. $\Delta(f)$ và $\Delta(\hat f)$ thay đổi thế nào khi $f(x)$ được thay bằng $f(2x)$?
2. Tìm $\Delta(f)$ và $\Delta(\hat f)$ với $f(x) = e^{-\pi x^2}$.
3. Vì sao không có $f \ne 0$ nào với $\lVert xf \rVert \le \frac{1}{10} \lVert f \rVert$ và $\lVert \xi \hat f \rVert \le \frac12 \lVert f \rVert$?
:::
