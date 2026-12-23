---
title: "Công thức nghịch đảo"
source: content/N8-fourier-analysis/05-fourier-transform/06-ftr-inversion.md
source_hash: "f52fd5f9"
translator: agent
reviewed_by: ""
---

Tổng Riemann @eq:ftr-riemann-sum gợi ý rằng $f$ được khôi phục từ $\hat f$ bằng chính tích phân đó với dấu ngược lại. Ta đặt tên cho tích phân ấy, chứng minh một công thức chuyển dấu mũ từ thừa số này sang thừa số kia, rồi chứng minh phép nghịch đảo.

::: definition def:ftr-inverse (Biến đổi ngược)
Cho $g \in L^1(\mathbb{R}^n)$. Biến đổi ngược của nó là hàm
$$ \check g(x) = \int_{\mathbb{R}^n} g(\xi) \, e^{2\pi i x \cdot \xi} \, d\xi , \qquad x \in \mathbb{R}^n . $$
:::

::: lean def:ftr-inverse
:::

Vậy $\check g(x) = \hat g(-x)$, và mọi điều đã chứng minh cho $\hat g$ đều đúng cho $\check g$.

::: theorem thm:ftr-multiplication (Công thức nhân)
Cho $f, g \in L^1(\mathbb{R}^n)$. Khi đó
$$ \int_{\mathbb{R}^n} \hat f(y) \, g(y) \, dy = \int_{\mathbb{R}^n} f(x) \, \hat g(x) \, dx . $$ {#eq:ftr-multiplication}
:::

::: proof
Cả hai tích phân đều hội tụ, vì $\hat f$ và $\hat g$ bị chặn. Hàm $f(x) g(y) e^{-2\pi i x \cdot y}$ khả tích trên $\mathbb{R}^n \times \mathbb{R}^n$, với tích phân của môđun bằng $\lVert f \rVert_1 \lVert g \rVert_1$. Lấy tích phân của nó theo $x$ trước cho vế trái, và theo $y$ trước cho vế phải, theo @thm:fub-fubini.
:::

::: lean thm:ftr-multiplication
:::

Đẳng thức này là **công thức nhân**. Chương 6 dùng nó để chứng minh định lý Plancherel trên $\mathcal{S}(\mathbb{R}^n)$. Chương 8 dùng nó để định nghĩa biến đổi của một phân bố ôn hòa $T$ bởi $\hat T(\varphi) = T(\hat \varphi)$.

Phép nghịch đảo cần một thứ thay cho phần tử đơn vị còn thiếu của tích chập (Mục 5.3). Trên đường tròn, Chương 2 đã dùng các nhân tốt: các hàm dương có trung bình $1$ mà khối lượng dồn về $0$ (@def:fejr-good-kernel). Trên $\mathbb{R}^n$, các hàm Gauss làm việc đó. Với $\delta > 0$, đặt
$$ G_\delta(x) = \delta^{-n/2} e^{-\pi |x|^2 / \delta} , \qquad \hat G_\delta(\xi) = e^{-\pi \delta |\xi|^2} , $$ {#eq:ftr-gauss-kernel}
trong đó biến đổi có được từ phần 2 của @thm:ftr-gaussian với $\frac{1}{\delta}$ thay cho $\delta$. Khi đó $G_\delta > 0$ và $\int G_\delta = \hat G_\delta(0) = 1$. Phép thế $x = \sqrt{\delta} \, y$ cho $\int_{|x| > \eta} G_\delta = \int_{|y| > \eta / \sqrt{\delta}} e^{-\pi |y|^2} \, dy$, và tích phân này dần tới $0$ khi $\delta \to 0$ với mỗi $\eta > 0$.

Đây là các tính chất 1 đến 3 của @def:fejr-good-kernel, với $\mathbb{R}^n$ thay cho đường tròn và $\delta \to 0$ thay cho $n \to \infty$. Chứng minh các phần 2 và 3 của @thm:fejr-good-kernel vẫn đúng mà không cần thay đổi. Tách tích phân $\int G_\delta(y) (f(x - y) - f(x)) \, dy$ tại $|y| = \eta$. Nếu $f$ bị chặn và liên tục đều thì $G_\delta * f \to f$ đều. Nếu $f \in L^1(\mathbb{R}^n)$ thì $\lVert G_\delta * f - f \rVert_1 \to 0$, theo tính liên tục của phép tịnh tiến (@prop:lsp-translation).

::: theorem thm:ftr-inversion (Nghịch đảo Fourier)
1. Cho $f \in \mathcal{S}(\mathbb{R}^n)$. Khi đó $f(x) = \int_{\mathbb{R}^n} \hat f(\xi) \, e^{2\pi i x \cdot \xi} \, d\xi$ với mọi $x$. Biến đổi Fourier là một song ánh từ $\mathcal{S}(\mathbb{R}^n)$ lên chính nó, với nghịch đảo $g \mapsto \check g$, và cả hai ánh xạ đều liên tục.
2. Cho $f \in L^1(\mathbb{R}^n)$ với $\hat f \in L^1(\mathbb{R}^n)$. Khi đó $f(x) = \int_{\mathbb{R}^n} \hat f(\xi) \, e^{2\pi i x \cdot \xi} \, d\xi$ với hầu hết mọi $x$, và tại mọi $x$ mà ở đó $f$ liên tục.
:::

::: lean thm:ftr-inversion
:::

Công thức $f = (\hat f)^\vee$ là **công thức nghịch đảo Fourier**. Nó nói rằng $f$ là một sự chồng chất của các sóng $e^{2\pi i x \cdot \xi}$ với các biên độ $\hat f(\xi)$.

::: proof
Kế hoạch gồm ba bước.

1. Công thức nhân viết $G_\delta * f$ thành tích phân của $\hat f$ nhân với một thừa số Gauss.
2. Khi $\delta \to 0$, tích phân đó dần tới $\check{\hat f}$ theo hội tụ bị trội.
3. Tính chất của nhân cho $G_\delta * f \to f$, đều hoặc trong $L^1$.

Bước 1. Cố định $x$ và đặt $g(\xi) = e^{2\pi i x \cdot \xi} e^{-\pi \delta |\xi|^2}$. Theo phần 2 của @thm:ftr-gaussian và phần 2 của @prop:ftr-rules, $\hat g(y) = G_\delta(y - x)$. Vì $G_\delta$ chẵn, @thm:ftr-multiplication cho
$$ \int_{\mathbb{R}^n} \hat f(\xi) \, e^{-\pi \delta |\xi|^2} e^{2\pi i x \cdot \xi} \, d\xi = \int_{\mathbb{R}^n} f(y) \, G_\delta(x - y) \, dy = (G_\delta * f)(x) . $$ {#eq:ftr-gauss-means}

Bước 2. Trong cả hai phần, $\hat f \in L^1$: ở phần 1 là theo @thm:ftr-schwartz-invariant. Hàm dưới dấu tích phân ở vế trái bị chặn bởi $|\hat f|$ và dần tới $\hat f(\xi) e^{2\pi i x \cdot \xi}$. Theo @thm:mct-dominated, vế trái dần tới $\check{\hat f}(x)$ với mọi $x$ khi $\delta \to 0$.

Bước 3. Ở phần 1, $f$ bị chặn và liên tục đều, nên $G_\delta * f(x) \to f(x)$ với mọi $x$. Điều này cho $f = \check{\hat f}$. Ánh xạ $g \mapsto \check g$ đưa $\mathcal{S}(\mathbb{R}^n)$ vào chính nó một cách liên tục, vì $\check g(x) = \hat g(-x)$. Áp dụng cho $f(-x)$, công thức cho $(\check f)^\wedge = f$. Vậy hai ánh xạ là nghịch đảo của nhau.

Ở phần 2, $G_\delta * f \to f$ trong $L^1$. Theo @thm:lsp-riesz-fischer, một dãy $\delta_k \to 0$ cho $G_{\delta_k} * f \to f$ hầu khắp nơi. Vậy $f = \check{\hat f}$ hầu khắp nơi. Hàm $\check{\hat f}$ liên tục theo @thm:ftr-riemann-lebesgue. Nếu $f$ liên tục tại $x$ thì mọi lân cận của $x$ đều chứa những điểm mà tại đó hai hàm bằng nhau, nên $f(x) = \check{\hat f}(x)$.
:::

Phần 1 còn cho $\hat{\hat f}(x) = f(-x)$ trên $\mathcal{S}(\mathbb{R}^n)$, nên bốn lần biến đổi cho ánh xạ đồng nhất. Chương 6 tìm các trị riêng $1$, $-i$, $-1$ và $i$ mà điều này cho phép. Giả thiết $\hat f \in L^1$ của phần 2 không đúng với hàm chỉ thị của một khoảng. Mục 5.7 nghịch đảo biến đổi đó dưới dạng một tích phân suy rộng.

::: corollary cor:ftr-injective (Tính duy nhất) {lean="none: Mathlib has Fourier inversion for continuous functions with integrable transform but no uniqueness for all of L1"}
Cho $f, g \in L^1(\mathbb{R}^n)$ với $\hat f = \hat g$. Khi đó $f = g$ hầu khắp nơi.
:::

::: proof
Biến đổi của $f - g$ là $0$, một hàm khả tích. Theo phần 2 của @thm:ftr-inversion, $f - g$ bằng $0$ hầu khắp nơi.
:::

Tích phân nghịch đảo có thể được tính trên $[-R, R]$ thay cho cả đường thẳng.

::: algorithm alg:ftr-inverse (Biến đổi ngược bằng công thức hình thang)
1. đầu vào: $g$, một điểm $x$, một nửa độ rộng $R$ và số bước $M$
2. đặt $h = 2R / M$ và $\xi_j = -R + jh$ với $j = 0, \dots, M$
3. trả về $h \sum_{j=0}^{M} w_j g(\xi_j) e^{2\pi i x \xi_j}$, với $w_0 = w_M = \frac12$ và các $w_j = 1$ còn lại
:::

```go file=examples/N8/ftrans/ftrans.go region=inverse
h := 2 * R / float64(M)
var s complex128
for j := 0; j <= M; j++ {
    xi := -R + float64(j)*h
    w := h
    if j == 0 || j == M {
        w = h / 2
    }
    s += complex(w*g(xi), 0) * cmplx.Exp(complex(0, 2*math.Pi*x*xi))
}
return s
```

Với $g(\xi) = \frac{2}{1 + 4\pi^2 \xi^2}$, tích phân trên $[-R, R]$ tại $x = 0$ bằng $\frac{2}{\pi} \arctan(2\pi R)$. @alg:ftr-inverse trả về $0.8995$ với $R = 1$ và $0.9747$ với $R = 4$. Giới hạn là $e^{0} = 1$, được tiến gần cỡ $1 - \frac{1}{\pi^2 R}$. @fig:ftr-inversion vẽ các tích phân bị cắt như những hàm của $x$. Chúng trơn, và chúng làm tròn góc của $e^{-|x|}$.

::: figure fig:ftr-inversion {fig=n8-ftr-inversion width=0.85}
Các tích phân $\int_{-R}^{R} \frac{2}{1 + 4\pi^2 \xi^2} \, e^{2\pi i x \xi} \, d\xi$ với $R = 1$ (nét chấm) và $R = 4$ (nét đứt), và giới hạn $e^{-|x|}$ của chúng (nét liền), trên $[-2, 2]$. Tại $x = 0$, chúng bằng $0.8995$ và $0.9747$. Xa $0$, các đường cong gần với $e^{-|x|}$, với những gợn nhỏ.
:::

::: check chk:ftr-inversion
1. Dùng @thm:ftr-multiplication với $f = g = e^{-\pi x^2}$ để kiểm tra nó trong một trường hợp.
2. Tính $\check g$ với $g(\xi) = e^{-\pi \xi^2} e^{2\pi i \xi}$.
3. Cho $f \in L^1(\mathbb{R})$ với $\hat f(\xi) = e^{-2\pi |\xi|}$. Hàm $f$ là gì, và vì sao nó là duy nhất?
:::
